from datetime import datetime

from asyncpg import Pool, Record

from pht_api.domain.analytics.aggregates import DehydrationState
from pht_api.domain.analytics.fields import DehydrationStateExplanation, DehydrationStateId
from pht_api.domain.analytics.repositories import DehydrationStateRepository
from pht_api.domain.persona.fields import PersonaExternalId
from pht_api.domain.user.fields import UserLanguage
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx


class PostgresDehydrationStateRepository(DehydrationStateRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def save(self, dehydration_state: DehydrationState) -> None:
        state_query = """
            INSERT INTO dehydration_states (
                id, patient_id, state,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6)
            ON CONFLICT (id) DO UPDATE SET
                patient_id = EXCLUDED.patient_id,
                state = EXCLUDED.state,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        explanations_query = """
            INSERT INTO dehydration_state_explanations (
                dehydration_state_id, language, explanation, recommendation,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7)
            ON CONFLICT (dehydration_state_id, language) DO UPDATE SET
                explanation = EXCLUDED.explanation,
                recommendation = EXCLUDED.recommendation,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                state_query,
                str(dehydration_state.id),
                str(dehydration_state.patient_id),
                dehydration_state.state,
                dehydration_state.created_at,
                dehydration_state.updated_at,
                dehydration_state.deleted_at,
            )
            for exp in dehydration_state.explanations:
                await conn.execute(
                    explanations_query,
                    str(dehydration_state.id),
                    exp.language.value,
                    exp.explanation,
                    exp.recommendation,
                    dehydration_state.created_at,
                    dehydration_state.updated_at,
                    dehydration_state.deleted_at,
                )

    async def exists_by_id(self, id_: DehydrationStateId) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM dehydration_states WHERE id = $1 AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, str(id_))

    async def list_by_patient_and_since(self, external_id: PersonaExternalId, since: datetime) -> list[DehydrationState]:
        query = """
            SELECT * FROM dehydration_states
            WHERE patient_id = $1 AND created_at >= $2 AND deleted_at IS NULL
            ORDER BY created_at DESC
        """
        explanations_query = """
            SELECT * FROM dehydration_state_explanations
            WHERE dehydration_state_id = ANY($1::varchar[]) AND deleted_at IS NULL
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query, external_id, since)
            if not rows:
                return []
            ids = [str(row["id"]) for row in rows]
            exp_rows = await conn.fetch(explanations_query, ids)
            exp_by_id: dict[str, list[Record]] = {}
            for explanation in exp_rows:
                sid = str(explanation["dehydration_state_id"])
                exp_by_id.setdefault(sid, []).append(explanation)
            return [self._row_to_dehydration_state(row, exp_by_id.get(str(row["id"]), [])) for row in rows]

    @staticmethod
    def _row_to_dehydration_state(row: Record, exp_rows: list[Record]) -> DehydrationState:
        return DehydrationState(
            id_=DehydrationStateId(str(row["id"])),
            patient_id=PersonaExternalId(row["patient_id"]),
            state=int(row["state"]),
            explanations=[
                DehydrationStateExplanation(
                    language=UserLanguage(explanation["language"]),
                    explanation=explanation["explanation"],
                    recommendation=explanation["recommendation"],
                )
                for explanation in exp_rows
            ],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            deleted_at=row["deleted_at"],
        )
