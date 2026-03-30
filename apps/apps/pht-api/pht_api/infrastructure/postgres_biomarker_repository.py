from datetime import datetime

from asyncpg import Pool, Record

from pht_api.domain.analytics.aggregates import Biomarker
from pht_api.domain.analytics.fields import BiomarkerHydrationScoreExplanation, BiomarkerId
from pht_api.domain.analytics.repositories import BiomarkerRepository
from pht_api.domain.persona.fields import PersonaExternalId
from pht_api.domain.user.fields import UserLanguage
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx


class PostgresBiomarkerRepository(BiomarkerRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def save(self, biomarker: Biomarker) -> None:
        biomarker_query = """
            INSERT INTO biomarkers (
                id, patient_id, usg, conductivity, volume, flowmetry,
                hematuria, ph, colorimetry, hydration_score, occurred_at,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13, $14)
            ON CONFLICT (id) DO UPDATE SET
                patient_id = EXCLUDED.patient_id,
                usg = EXCLUDED.usg,
                conductivity = EXCLUDED.conductivity,
                volume = EXCLUDED.volume,
                flowmetry = EXCLUDED.flowmetry,
                hematuria = EXCLUDED.hematuria,
                ph = EXCLUDED.ph,
                colorimetry = EXCLUDED.colorimetry,
                hydration_score = EXCLUDED.hydration_score,
                occurred_at = EXCLUDED.occurred_at,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        explanations_query = """
            INSERT INTO biomarker_hydration_score_explanations (
                biomarker_id, language, explanation, created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6)
            ON CONFLICT (biomarker_id, language) DO UPDATE SET
                explanation = EXCLUDED.explanation,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                biomarker_query,
                str(biomarker.id),
                str(biomarker.patient_id),
                biomarker.usg,
                biomarker.conductivity,
                biomarker.volume,
                biomarker.flowmetry,
                biomarker.hematuria,
                biomarker.ph,
                biomarker.colorimetry,
                biomarker.hydration_score,
                biomarker.occurred_at,
                biomarker.created_at,
                biomarker.updated_at,
                biomarker.deleted_at,
            )
            for explanation in biomarker.score_explanations:
                await conn.execute(
                    explanations_query,
                    str(biomarker.id),
                    explanation.language.value,
                    explanation.explanation,
                    biomarker.created_at,
                    biomarker.updated_at,
                    biomarker.deleted_at,
                )

    async def search_by_id(self, id_: BiomarkerId) -> Biomarker | None:
        query = "SELECT * FROM biomarkers WHERE id = $1 AND deleted_at IS NULL"
        explanations_query = """
            SELECT * FROM biomarker_hydration_score_explanations
            WHERE biomarker_id = $1 AND deleted_at IS NULL
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            row = await conn.fetchrow(query, str(id_))
            if not row:
                return None
            explanations_rows = await conn.fetch(explanations_query, str(id_))
            return self._row_to_biomarker(row, explanations_rows)

    async def exists_by_id(self, id_: BiomarkerId) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM biomarkers WHERE id = $1 AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, str(id_))

    async def list_by_patient_and_since(self, external_id: PersonaExternalId, since: datetime) -> list[Biomarker]:
        query = """
            SELECT * FROM biomarkers
            WHERE patient_id = $1 AND created_at >= $2 AND deleted_at IS NULL
            ORDER BY created_at DESC
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query, external_id, since)
            return [self._row_to_biomarker(row, []) for row in rows]

    async def find_latest_by_patient_external_id(self, external_id: PersonaExternalId) -> Biomarker | None:
        query = """
            SELECT * FROM biomarkers
            WHERE patient_id = $1 AND deleted_at IS NULL
            ORDER BY created_at DESC
            LIMIT 1
        """
        explanations_query = """
            SELECT * FROM biomarker_hydration_score_explanations
            WHERE biomarker_id = $1 AND deleted_at IS NULL
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            row = await conn.fetchrow(query, str(external_id))
            if not row:
                return None
            explanations_rows = await conn.fetch(explanations_query, str(row["id"]))
            return self._row_to_biomarker(row, list(explanations_rows))

    @staticmethod
    def _row_to_biomarker(row: Record, explanations_rows: list[Record]) -> Biomarker:
        return Biomarker(
            id_=BiomarkerId(str(row["id"])),
            patient_id=PersonaExternalId(str(row["patient_id"])),
            usg=float(row["usg"]),
            conductivity=float(row["conductivity"]),
            volume=float(row["volume"]),
            flowmetry=float(row["flowmetry"]),
            hematuria=float(row["hematuria"]),
            ph=float(row["ph"]),
            colorimetry=int(row["colorimetry"]),
            hydration_score=int(row["hydration_score"]),
            score_explanations=[BiomarkerHydrationScoreExplanation(language=UserLanguage(explanation["language"]), explanation=explanation["explanation"]) for explanation in explanations_rows],
            occurred_at=row["occurred_at"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            deleted_at=row["deleted_at"],
        )
