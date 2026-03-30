from asyncpg import Pool, Record

from pht_api.domain.persona.aggregates import Persona
from pht_api.domain.persona.fields import (
    PersonaAddress,
    PersonaAddressUse,
    PersonaBirthDate,
    PersonaExternalId,
    PersonaFamilyName,
    PersonaGender,
    PersonaGivenName,
    PersonaId,
    PersonaType,
    PractitionerTypology,
)
from pht_api.domain.persona.repositories import PersonaRepository
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState


def persona_row_to_persona(row: Record) -> Persona:
    return Persona(
        id_=PersonaId(str(row["id"])),
        type_=PersonaType(row["type"]),
        given_name=PersonaGivenName(value=row["given_name"]),
        family_name=PersonaFamilyName(value=row["family_name"]),
        birth_date=PersonaBirthDate(value=row["birth_date"]),
        gender=PersonaGender(row["gender"]),
        address=PersonaAddress(
            use=PersonaAddressUse(row["address"]["use"]),
            country=AddressSpainCountry(row["address"]["country"]),
            state=AddressSpainState(row["address"]["state"]),
            city=AddressSpainCity(value=row["address"]["city"], state=AddressSpainState(row["address"]["state"])),
            postal_code=row["address"]["postal_code"],
        ),
        patients_ids=set(row["patients_ids"]),
        practitioners_ids=set(row["practitioners_ids"]),
        practitioner_typology=PractitionerTypology(row["typology"]) if row["typology"] else None,
        consent=bool(row["consent"]),
        external_id=PersonaExternalId(row["external_id"]) if row.get("external_id") else None,
        created_at=row["created_at"],
        updated_at=row["updated_at"],
        deleted_at=row["deleted_at"],
    )


class PostgresPersonaRepository(PersonaRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def exists(self, persona_id: PersonaId) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM personas WHERE id = $1 AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, str(persona_id))

    async def list_all(self) -> list[Persona]:
        query = "SELECT * FROM personas WHERE deleted_at IS NULL ORDER BY created_at DESC"
        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query)
            return [persona_row_to_persona(row) for row in rows]

    async def search_by_id(self, persona_id: PersonaId) -> Persona | None:
        query = "SELECT * FROM personas WHERE id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            if row := await conn.fetchrow(query, str(persona_id)):
                return persona_row_to_persona(row)
            return None

    async def save(self, persona: Persona) -> None:
        query = """
            INSERT INTO personas (
                id, type, given_name, family_name, birth_date, gender,
                address, patients_ids, practitioners_ids, typology, consent, external_id,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13, $14, $15)
            ON CONFLICT (id) DO UPDATE
            SET type = EXCLUDED.type,
                given_name = EXCLUDED.given_name,
                family_name = EXCLUDED.family_name,
                birth_date = EXCLUDED.birth_date,
                gender = EXCLUDED.gender,
                address = EXCLUDED.address,
                patients_ids = EXCLUDED.patients_ids,
                practitioners_ids = EXCLUDED.practitioners_ids,
                typology = EXCLUDED.typology,
                consent = EXCLUDED.consent,
                external_id = EXCLUDED.external_id,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                query,
                str(persona.id),
                persona.type.value,
                persona.given_name.value,
                persona.family_name.value,
                persona.birth_date.value,
                persona.gender.value,
                {
                    "use": persona.address.use.value,
                    "country": str(persona.address.country),
                    "state": persona.address.state.value,
                    "city": persona.address.city.value,
                    "postal_code": persona.address.postal_code,
                },
                [str(patient_id) for patient_id in persona.patients_ids],
                [str(practitioner_id) for practitioner_id in persona.practitioners_ids],
                persona.practitioner_typology.value if persona.practitioner_typology else None,
                persona.consent,
                persona.external_id,
                persona.created_at,
                persona.updated_at,
                persona.deleted_at,
            )
