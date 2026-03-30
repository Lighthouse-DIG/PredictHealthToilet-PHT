from datetime import datetime

from asyncpg import Pool, Record

from pht_api.domain.analytics.aggregates import PopulationDehydration
from pht_api.domain.analytics.fields import (
    PopulationDehydrationExplanation,
    PopulationDehydrationId,
)
from pht_api.domain.analytics.repositories import PopulationDehydrationRepository
from pht_api.domain.user.fields import UserLanguage
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState


class PostgresPopulationDehydrationRepository(PopulationDehydrationRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def save(self, population_dehydration: PopulationDehydration) -> None:
        main_query = """
            INSERT INTO population_dehydration (
                id, country, state, city, hri_prediction, risk_percentage, is_heat_wave,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10)
            ON CONFLICT (id) DO UPDATE SET
                country = EXCLUDED.country,
                state = EXCLUDED.state,
                city = EXCLUDED.city,
                hri_prediction = EXCLUDED.hri_prediction,
                risk_percentage = EXCLUDED.risk_percentage,
                is_heat_wave = EXCLUDED.is_heat_wave,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        explanations_query = """
            INSERT INTO population_dehydration_explanations (
                population_dehydration_id, language, explanation,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6)
            ON CONFLICT (population_dehydration_id, language) DO UPDATE SET
                explanation = EXCLUDED.explanation,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                main_query,
                str(population_dehydration.id),
                str(population_dehydration.country),
                population_dehydration.state.value,
                population_dehydration.city.value,
                population_dehydration.hri_prediction,
                population_dehydration.risk_percentage,
                population_dehydration.is_heat_wave,
                population_dehydration.created_at,
                population_dehydration.updated_at,
                population_dehydration.deleted_at,
            )
            for exp in population_dehydration.explanations:
                await conn.execute(
                    explanations_query,
                    str(population_dehydration.id),
                    exp.language.value,
                    exp.explanation,
                    population_dehydration.created_at,
                    population_dehydration.updated_at,
                    population_dehydration.deleted_at,
                )

    async def exists_by_id(self, id_: PopulationDehydrationId) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM population_dehydration WHERE id = $1::uuid AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, str(id_))

    async def find_latest_by_location_and_since(self, country: str, state: str, city: str, since: datetime) -> PopulationDehydration | None:
        main_query = """
            SELECT * FROM population_dehydration
            WHERE country = $1 AND state = $2 AND city = $3
              AND created_at >= $4 AND deleted_at IS NULL
            ORDER BY created_at DESC
            LIMIT 1
        """
        explanations_query = """
            SELECT * FROM population_dehydration_explanations
            WHERE population_dehydration_id = $1::uuid AND deleted_at IS NULL
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            row = await conn.fetchrow(main_query, country, state, city, since)
            if not row:
                return None
            exp_rows = await conn.fetch(explanations_query, str(row["id"]))
            return self._row_to_population_dehydration(row, list(exp_rows))

    @staticmethod
    def _row_to_population_dehydration(row: Record, exp_rows: list[Record]) -> PopulationDehydration:
        state = AddressSpainState(row["state"])
        return PopulationDehydration(
            id_=PopulationDehydrationId(str(row["id"])),
            country=AddressSpainCountry(row["country"]),
            state=state,
            city=AddressSpainCity(value=row["city"], state=state),
            hri_prediction=int(row["hri_prediction"]),
            risk_percentage=float(row["risk_percentage"]),
            is_heat_wave=bool(row["is_heat_wave"]),
            explanations=[
                PopulationDehydrationExplanation(
                    language=UserLanguage(explanation["language"]),
                    explanation=explanation["explanation"],
                )
                for explanation in exp_rows
            ],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            deleted_at=row["deleted_at"],
        )
