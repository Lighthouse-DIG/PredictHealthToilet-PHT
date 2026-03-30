from asyncpg import Pool, Record

from pht_api.domain.persona.fields import PersonaId
from pht_api.domain.practitioner.aggregates import Practitioner
from pht_api.domain.practitioner.repositories import PractitionerRepository
from pht_api.infrastructure.postgres_persona_repository import persona_row_to_persona
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx


class PostgresPractitionerRepository(PractitionerRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def list_all(self) -> list[Practitioner]:
        query = "SELECT * FROM personas WHERE type = 'practitioner' AND deleted_at IS NULL ORDER BY created_at DESC"
        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query)
            return [self._row_to_practitioner(row) for row in rows]

    async def list_by_ids(self, ids: list[PersonaId]) -> list[Practitioner]:
        if not ids:
            return []
        query = """
            SELECT * FROM personas
            WHERE type = 'practitioner' AND deleted_at IS NULL AND id = ANY($1::uuid[])
            ORDER BY created_at DESC
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query, [str(pid) for pid in ids])
            return [self._row_to_practitioner(row) for row in rows]

    async def search_by_id(self, id_: PersonaId) -> Practitioner | None:
        query = "SELECT * FROM personas WHERE type = 'practitioner' AND id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            if row := await conn.fetchrow(query, str(id_)):
                return self._row_to_practitioner(row)
            return None

    async def save(self, practitioner: Practitioner) -> None:
        query = """
            UPDATE personas
            SET created_at = $2,
                updated_at = $3,
                deleted_at = $4,
                patients_ids = $5
            WHERE id = $1 and type = 'practitioner'
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                query,
                str(practitioner.id),
                practitioner.created_at,
                practitioner.updated_at,
                practitioner.deleted_at,
                [str(pid) for pid in practitioner.patients_ids],
            )

    @classmethod
    def _row_to_practitioner(cls, row: Record) -> Practitioner:
        return Practitioner.from_persona(persona=persona_row_to_persona(row))
