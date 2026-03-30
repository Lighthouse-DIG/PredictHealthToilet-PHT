from asyncpg import Pool, Record

from pht_api.domain.patient.aggregates import PatientAlertThresholds
from pht_api.domain.patient.repositories import PatientAlertThresholdsRepository
from pht_api.domain.persona.fields import PersonaId
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx


class PostgresPatientAlertThresholdsRepository(PatientAlertThresholdsRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def find_by_patient_id(self, patient_id: PersonaId) -> PatientAlertThresholds | None:
        query = """
            SELECT patient_id, hydration_alert_enabled, biomarker_alert_enabled,
                   usg, conductivity, volume, flowmetry, hematuria, ph, colorimetry, hydration_score,
                   created_at, updated_at, deleted_at
            FROM patient_alert_thresholds
            WHERE patient_id = $1 AND deleted_at IS NULL
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            row = await conn.fetchrow(query, str(patient_id))
            return self._row_to_thresholds(row) if row else None

    async def exists_by_patient_id(self, patient_id: PersonaId) -> bool:
        query = "SELECT EXISTS(SELECT 1 FROM patient_alert_thresholds WHERE patient_id = $1 AND deleted_at IS NULL)"
        async with postgres_database_connection_ctx(self._pool) as conn:
            return await conn.fetchval(query, str(patient_id))

    async def save(self, thresholds: PatientAlertThresholds) -> None:
        query = """
            INSERT INTO patient_alert_thresholds (
                patient_id, hydration_alert_enabled, biomarker_alert_enabled,
                usg, conductivity, volume, flowmetry, hematuria, ph, colorimetry, hydration_score,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13, $14)
            ON CONFLICT (patient_id) DO UPDATE SET
                hydration_alert_enabled = EXCLUDED.hydration_alert_enabled,
                biomarker_alert_enabled = EXCLUDED.biomarker_alert_enabled,
                usg = EXCLUDED.usg,
                conductivity = EXCLUDED.conductivity,
                volume = EXCLUDED.volume,
                flowmetry = EXCLUDED.flowmetry,
                hematuria = EXCLUDED.hematuria,
                ph = EXCLUDED.ph,
                colorimetry = EXCLUDED.colorimetry,
                hydration_score = EXCLUDED.hydration_score,
                updated_at = EXCLUDED.updated_at,
                deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                query,
                str(thresholds.patient_id),
                thresholds.hydration_alert_enabled,
                thresholds.biomarker_alert_enabled,
                thresholds.usg,
                thresholds.conductivity,
                thresholds.volume,
                thresholds.flowmetry,
                thresholds.hematuria,
                thresholds.ph,
                thresholds.colorimetry,
                thresholds.hydration_score,
                thresholds.created_at,
                thresholds.updated_at,
                thresholds.deleted_at,
            )

    @staticmethod
    def _row_to_thresholds(row: Record | None) -> PatientAlertThresholds | None:
        if not row:
            return None
        return PatientAlertThresholds(
            patient_id=PersonaId(str(row["patient_id"])),
            hydration_alert_enabled=row["hydration_alert_enabled"],
            biomarker_alert_enabled=row["biomarker_alert_enabled"],
            usg=row["usg"],
            conductivity=row["conductivity"],
            volume=row["volume"],
            flowmetry=row["flowmetry"],
            hematuria=row["hematuria"],
            ph=row["ph"],
            colorimetry=row["colorimetry"],
            hydration_score=row["hydration_score"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            deleted_at=row["deleted_at"],
        )
