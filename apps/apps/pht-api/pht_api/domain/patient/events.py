from datetime import datetime
from typing import Self

from pht_api.domain.patient.fields import PatientDailyProfile, PatientHistory
from pht_api.domain.persona.fields import PersonaId
from pht_api.shared.events import Event


class PatientDailyProfileCompletedEvent(Event):
    type: str = "pht.patient_daily_profile.completed"

    @classmethod
    def create(cls, id_: PersonaId, daily_profile: PatientDailyProfile) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "activity_type": daily_profile.activity_type.value,
                "activity_level": daily_profile.activity_level.value,
                "had_fever": daily_profile.had_fever,
                "had_digestive_symptoms": daily_profile.had_digestive_symptoms,
                "had_sweating": daily_profile.had_sweating,
                "took_alcohol": daily_profile.took_alcohol,
                "consumed_caffeine": daily_profile.consumed_caffeine.value,
                "dizziness": daily_profile.dizziness,
                "created_at": daily_profile.created_at.isoformat(),
            },
        )


class PatientHistoryCompletedEvent(Event):
    type: str = "pht.patient_history.completed"

    @classmethod
    def create(cls, id_: PersonaId, history: PatientHistory) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "is_diabetic": history.is_diabetic,
                "has_heart_disease": history.has_heart_disease,
                "takes_sglt2_inhibitors": history.takes_sglt2_inhibitors,
                "takes_diuretics": history.takes_diuretics,
                "created_at": history.created_at.isoformat(),
            },
        )


class PatientDailyProfileUpdatedEvent(Event):
    type: str = "pht.patient_daily_profile.updated"

    @classmethod
    def create(cls, id_: PersonaId, daily_profile: PatientDailyProfile) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "activity_type": daily_profile.activity_type.value,
                "activity_level": daily_profile.activity_level.value,
                "had_fever": daily_profile.had_fever,
                "had_digestive_symptoms": daily_profile.had_digestive_symptoms,
                "had_sweating": daily_profile.had_sweating,
                "took_alcohol": daily_profile.took_alcohol,
                "consumed_caffeine": daily_profile.consumed_caffeine.value,
                "dizziness": daily_profile.dizziness,
                "created_at": daily_profile.created_at.isoformat(),
                "updated_at": daily_profile.updated_at.isoformat(),
            },
        )


class PatientHistoryUpdatedEvent(Event):
    type: str = "pht.patient_history.updated"

    @classmethod
    def create(cls, id_: PersonaId, history: PatientHistory) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "is_diabetic": history.is_diabetic,
                "has_heart_disease": history.has_heart_disease,
                "takes_sglt2_inhibitors": history.takes_sglt2_inhibitors,
                "takes_diuretics": history.takes_diuretics,
                "created_at": history.created_at.isoformat(),
                "updated_at": history.updated_at.isoformat(),
            },
        )


class PatientAlertThresholdsCreatedEvent(Event):
    type: str = "pht.patient_alert_thresholds.created"

    @classmethod
    def create(
        cls,
        patient_id: PersonaId,
        hydration_alert_enabled: bool,
        biomarker_alert_enabled: bool,
        usg: list[float],
        conductivity: list[float],
        volume: list[float],
        flowmetry: list[float],
        hematuria: list[float],
        ph: list[float],
        colorimetry: list[int],
        hydration_score: list[int],
        created_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "patient_id": str(patient_id),
                "hydration_alert_enabled": hydration_alert_enabled,
                "biomarker_alert_enabled": biomarker_alert_enabled,
                "usg": usg,
                "conductivity": conductivity,
                "volume": volume,
                "flowmetry": flowmetry,
                "hematuria": hematuria,
                "ph": ph,
                "colorimetry": colorimetry,
                "hydration_score": hydration_score,
                "created_at": created_at.isoformat(),
            },
        )


class PatientAlertThresholdsUpdatedEvent(Event):
    type: str = "pht.patient_alert_thresholds.updated"

    @classmethod
    def create(
        cls,
        patient_id: PersonaId,
        hydration_alert_enabled: bool,
        biomarker_alert_enabled: bool,
        usg: list[float],
        conductivity: list[float],
        volume: list[float],
        flowmetry: list[float],
        hematuria: list[float],
        ph: list[float],
        colorimetry: list[int],
        hydration_score: list[int],
        updated_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "patient_id": str(patient_id),
                "hydration_alert_enabled": hydration_alert_enabled,
                "biomarker_alert_enabled": biomarker_alert_enabled,
                "usg": usg,
                "conductivity": conductivity,
                "volume": volume,
                "flowmetry": flowmetry,
                "hematuria": hematuria,
                "ph": ph,
                "colorimetry": colorimetry,
                "hydration_score": hydration_score,
                "updated_at": updated_at.isoformat(),
            },
        )


class PatientAlertThresholdsDeletedEvent(Event):
    type: str = "pht.patient_alert_thresholds.deleted"

    @classmethod
    def create(cls, patient_id: PersonaId, deleted_at: datetime) -> Self:
        return cls(
            attributes={
                "patient_id": str(patient_id),
                "deleted_at": deleted_at.isoformat(),
            },
        )
