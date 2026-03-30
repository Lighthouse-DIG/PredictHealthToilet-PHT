from datetime import datetime
from uuid import uuid4

from asyncpg import Pool

from pht_api.domain.measurement.repositories import MeasurementPatientRepository
from pht_api.domain.persona.events import PersonaCreatedEvent
from pht_api.domain.persona.fields import PersonaAddress, PersonaAddressUse, PersonaBirthDate, PersonaFamilyName, PersonaGender, PersonaGivenName, PersonaId, PersonaType
from pht_api.domain.user.events import UserCreatedEvent
from pht_api.domain.user.fields import UserEmail, UserId, UserLanguage, Username, UserScope, UserScopes
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx
from pht_api.shared.events import EventBus
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState
from pht_api.shared.password_hasher import PasswordHasher
from pht_api.shared.timestamps import now_utc


class PostgresMeasurementPatientRepository(MeasurementPatientRepository):
    __slots__ = ("_event_bus", "_password_hasher", "_pool")

    def __init__(self, pool: Pool, password_hasher: PasswordHasher, event_bus: EventBus) -> None:
        self._pool = pool
        self._password_hasher = password_hasher
        self._event_bus = event_bus

    async def exists(self, user_id: str) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM personas WHERE external_id = $1 AND type = 'patient' AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, user_id)

    async def _save_user(self, user_id: str, username: str, now: datetime) -> None:
        email = f"{user_id}@example.com"
        user_scopes = [str(UserScope.ROLE_PATIENT.value)]
        query = """
        INSERT INTO users (id, username, email, password, scopes, preferred_language, created_at, updated_at, deleted_at)
        VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9)
        ON CONFLICT (id) DO UPDATE
        SET username = EXCLUDED.username,
            email = EXCLUDED.email,
            password = EXCLUDED.password,
            scopes = EXCLUDED.scopes,
            preferred_language = EXCLUDED.preferred_language,
            updated_at = EXCLUDED.updated_at,
            deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                query,
                user_id,
                username,
                email,
                await self._password_hasher.hash("1234asdf"),
                user_scopes,
                UserLanguage.EN.value,
                now,
                now,
                None,
            )
            await self._event_bus.publish(UserCreatedEvent.create(UserId(user_id), Username(value=username), UserEmail(value=email), UserScopes.from_primitives(user_scopes), UserLanguage.EN, now))

    async def _save_persona(self, user_id: str, external_id: str, now: datetime) -> None:
        birthdate = datetime(2000, 1, 1)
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
                user_id,
                PersonaType.PATIENT.value,
                "Unknown",
                "Unknown",
                birthdate,
                PersonaGender.UNKNOWN.value,
                {
                    "use": PersonaAddressUse.HOME.value,
                    "country": AddressSpainCountry("ES"),
                    "state": AddressSpainState.BARCELONA.value,
                    "city": AddressSpainCity(value="019", state=AddressSpainState.BARCELONA).value,
                    "postal_code": "0",
                },
                [],
                [],
                None,
                False,
                external_id,
                now,
                now,
                None,
            )
            await self._event_bus.publish(
                PersonaCreatedEvent.create(
                    PersonaId(user_id),
                    PersonaType.PATIENT,
                    PersonaGivenName(value="Unknown"),
                    PersonaFamilyName(value="Unknown"),
                    PersonaBirthDate(value=birthdate),
                    PersonaGender.UNKNOWN,
                    PersonaAddress(use=PersonaAddressUse.HOME, country=AddressSpainCountry("ES"), state=AddressSpainState.BARCELONA, city=AddressSpainCity(value="019", state=AddressSpainState.BARCELONA), postal_code="0"),
                    None,
                    now,
                ),
            )

    async def save(self, user_id: str) -> None:
        if not user_id:
            return  # do not create a user if the "user_id" is not provided
        now = now_utc()
        persona_id = str(uuid4())
        await self._save_user(persona_id, user_id, now)
        await self._save_persona(persona_id, user_id, now)
