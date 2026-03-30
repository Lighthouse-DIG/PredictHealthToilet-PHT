from datetime import datetime
from typing import Any

from asyncpg import Pool, Record

from pht_api.domain.patient.aggregates import Patient
from pht_api.domain.patient.fields import PatientDailyProfile, PatientDailyProfileActivityType, PatientDailyProfileDemandLevel, PatientDailyProfileEnergyLevel, PatientHistory
from pht_api.domain.patient.repositories import PatientRepository
from pht_api.domain.persona.fields import PersonaExternalId, PersonaId
from pht_api.infrastructure.postgres_persona_repository import persona_row_to_persona
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx


class PostgresPatientRepository(PatientRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def list_all(self) -> list[Patient]:
        query = "SELECT * FROM personas WHERE type = 'patient' AND deleted_at IS NULL ORDER BY created_at DESC"
        daily_profile_query = "SELECT * FROM patient_daily_profiles WHERE patient_id = $1 AND created_at::date = CURRENT_DATE AND deleted_at IS NULL"
        history_query = "SELECT * FROM patient_histories WHERE id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            persona_rows = await conn.fetch(query)
            result: list[Patient] = []
            for row in persona_rows:
                raw: dict[str, Record | None] = {
                    "persona": row,
                    "daily_profile": await conn.fetchrow(daily_profile_query, str(row["id"])),
                    "history": await conn.fetchrow(history_query, str(row["id"])),
                }
                result.append(self._row_to_patient(raw))
            return result

    async def list_by_ids(self, ids: list[PersonaId]) -> list[Patient]:
        if not ids:
            return []
        query = """
            SELECT * FROM personas
            WHERE type = 'patient' AND deleted_at IS NULL AND id = ANY($1::uuid[])
            ORDER BY created_at DESC
        """
        daily_profile_query = "SELECT * FROM patient_daily_profiles WHERE patient_id = $1 AND updated_at::date = CURRENT_DATE AND deleted_at IS NULL"
        history_query = "SELECT * FROM patient_histories WHERE id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            persona_rows = await conn.fetch(query, [str(pid) for pid in ids])
            result: list[Patient] = []
            for row in persona_rows:
                raw: dict[str, Record | None] = {
                    "persona": row,
                    "daily_profile": await conn.fetchrow(daily_profile_query, str(row["id"])),
                    "history": await conn.fetchrow(history_query, str(row["id"])),
                }
                result.append(self._row_to_patient(raw))
            return result

    async def search_by_id(self, id_: PersonaId) -> Patient | None:
        query = "SELECT * FROM personas WHERE type = 'patient' AND id = $1 AND deleted_at IS NULL"
        daily_profile_query = "SELECT * FROM patient_daily_profiles WHERE patient_id = $1 AND updated_at::date = CURRENT_DATE AND deleted_at IS NULL"
        history_query = "SELECT * FROM patient_histories WHERE id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            raw = {
                "persona": None,
                "daily_profile": None,
                "history": None,
            }
            if row := await conn.fetchrow(query, str(id_)):
                raw["persona"] = row
            if not raw["persona"]:
                return None
            raw["daily_profile"] = await conn.fetchrow(daily_profile_query, str(id_))
            raw["history"] = await conn.fetchrow(history_query, str(id_))
            return self._row_to_patient(raw)

    async def find_by_id_for_analytics(self, id_: PersonaId) -> Patient | None:
        query = "SELECT * FROM personas WHERE type = 'patient' AND id = $1 AND deleted_at IS NULL"
        daily_profile_query = "SELECT * FROM patient_daily_profiles WHERE patient_id = $1 AND created_at::date = CURRENT_DATE AND deleted_at IS NULL"
        history_query = "SELECT * FROM patient_histories WHERE id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            raw: dict[str, Record | None] = {
                "persona": None,
                "daily_profile": None,
                "history": None,
            }
            if row := await conn.fetchrow(query, str(id_)):
                raw["persona"] = row
            if not raw["persona"]:
                return None
            raw["daily_profile"] = await conn.fetchrow(daily_profile_query, str(id_))
            raw["history"] = await conn.fetchrow(history_query, str(id_))
            return self._row_to_patient(raw)

    async def find_by_external_id_for_analytics(self, external_id: PersonaExternalId) -> Patient | None:
        query = "SELECT * FROM personas WHERE type = 'patient' AND external_id = $1 AND deleted_at IS NULL"
        daily_profile_query = "SELECT * FROM patient_daily_profiles WHERE patient_id = $1 AND created_at::date = CURRENT_DATE AND deleted_at IS NULL"
        history_query = "SELECT * FROM patient_histories WHERE id = $1 AND deleted_at IS NULL"
        async with postgres_database_connection_ctx(self._pool) as conn:
            raw: dict[str, Record | None] = {
                "persona": None,
                "daily_profile": None,
                "history": None,
            }
            if row := await conn.fetchrow(query, external_id):
                raw["persona"] = row
            if not raw["persona"]:
                return None
            persona_id = str(raw["persona"]["id"])
            raw["daily_profile"] = await conn.fetchrow(daily_profile_query, persona_id)
            raw["history"] = await conn.fetchrow(history_query, persona_id)
            return self._row_to_patient(raw)

    async def list_daily_profiles_by_patient_and_since(self, external_id: PersonaExternalId, since: datetime) -> list[PatientDailyProfile]:
        query = """
            SELECT pdp.*
            FROM personas p
            INNER JOIN patient_daily_profiles pdp ON p.id = pdp.patient_id
            WHERE p.external_id = $1
            AND pdp.created_at >= $2
            AND pdp.deleted_at IS NULL AND p.deleted_at IS NULL
            ORDER BY pdp.created_at DESC
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query, external_id, since)
            result: list[PatientDailyProfile] = []
            for row in rows:
                if profile := self._row_to_daily_profile(row):
                    result.append(profile)
            return result

    async def save(self, patient: Patient) -> None:
        query = """
            UPDATE personas
            SET created_at = $2,
                updated_at = $3,
                deleted_at = $4,
                practitioners_ids = $5
            WHERE id = $1 and type = 'patient'
        """
        daily_profile_query = """
            INSERT INTO patient_daily_profiles (
                id, patient_id,activity_type, activity_level, had_fever, had_digestive_symptoms, had_sweating,
                took_alcohol, consumed_caffeine, dizziness, energy_level, created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13, $14)
            ON CONFLICT (id) DO UPDATE
            SET patient_id = EXCLUDED.patient_id,
            activity_type = EXCLUDED.activity_type,
            activity_level = EXCLUDED.activity_level,
            had_fever = EXCLUDED.had_fever,
            had_digestive_symptoms = EXCLUDED.had_digestive_symptoms,
            had_sweating = EXCLUDED.had_sweating,
            took_alcohol = EXCLUDED.took_alcohol,
            consumed_caffeine = EXCLUDED.consumed_caffeine,
            dizziness = EXCLUDED.dizziness,
            energy_level = EXCLUDED.energy_level,
            updated_at = EXCLUDED.updated_at,
            deleted_at = EXCLUDED.deleted_at
        """
        history_query = """
            INSERT INTO patient_histories (
                id, is_diabetic, has_heart_disease, takes_sglt2_inhibitors, takes_diuretics,
                created_at, updated_at, deleted_at
            )
            VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
            ON CONFLICT (id) DO UPDATE
            SET is_diabetic = EXCLUDED.is_diabetic,
            has_heart_disease = EXCLUDED.has_heart_disease,
            takes_sglt2_inhibitors = EXCLUDED.takes_sglt2_inhibitors,
            takes_diuretics = EXCLUDED.takes_diuretics,
            updated_at = EXCLUDED.updated_at,
            deleted_at = EXCLUDED.deleted_at
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            await conn.execute(
                query,
                str(patient.id),
                patient.created_at,
                patient.updated_at,
                patient.deleted_at,
                [str(pid) for pid in patient.practitioners_ids],
            )
            if patient.daily_profile:
                await conn.execute(
                    daily_profile_query,
                    str(patient.daily_profile.id),
                    str(patient.id),
                    patient.daily_profile.activity_type.value,
                    patient.daily_profile.activity_level.value,
                    patient.daily_profile.had_fever,
                    patient.daily_profile.had_digestive_symptoms,
                    patient.daily_profile.had_sweating,
                    patient.daily_profile.took_alcohol,
                    patient.daily_profile.consumed_caffeine.value,
                    patient.daily_profile.dizziness,
                    patient.daily_profile.energy_level.value,
                    patient.daily_profile.created_at,
                    patient.daily_profile.updated_at,
                    patient.daily_profile.deleted_at,
                )
            if patient.history:
                await conn.execute(
                    history_query,
                    str(patient.id),
                    patient.history.is_diabetic,
                    patient.history.has_heart_disease,
                    patient.history.takes_sglt2_inhibitors,
                    patient.history.takes_diuretics,
                    patient.history.created_at,
                    patient.history.updated_at,
                    patient.history.deleted_at,
                )

    @staticmethod
    def _row_to_daily_profile(row: Record | None) -> PatientDailyProfile | None:
        if not row:
            return None
        return PatientDailyProfile(
            id=str(row["id"]),
            activity_type=PatientDailyProfileActivityType(row["activity_type"]),
            activity_level=PatientDailyProfileDemandLevel(row["activity_level"]),
            had_fever=row["had_fever"],
            had_digestive_symptoms=row["had_digestive_symptoms"],
            had_sweating=row["had_sweating"],
            took_alcohol=row["took_alcohol"],
            consumed_caffeine=PatientDailyProfileDemandLevel(row["consumed_caffeine"]),
            dizziness=row["dizziness"],
            energy_level=PatientDailyProfileEnergyLevel(row["energy_level"]),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            deleted_at=row["deleted_at"],
        )

    @staticmethod
    def _row_to_history(row: Record | None) -> PatientHistory | None:
        if not row:
            return None
        return PatientHistory(
            is_diabetic=row["is_diabetic"],
            has_heart_disease=row["has_heart_disease"],
            takes_sglt2_inhibitors=row["takes_sglt2_inhibitors"],
            takes_diuretics=row["takes_diuretics"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            deleted_at=row["deleted_at"],
        )

    @classmethod
    def _row_to_patient(cls, raw: dict[str, Any]) -> Patient:
        return Patient.from_persona(
            persona=persona_row_to_persona(raw["persona"]),
            daily_profile=cls._row_to_daily_profile(raw["daily_profile"]),
            history=cls._row_to_history(raw["history"]),
        )
