from pht_api.domain.patient.events import (
    PatientAlertThresholdsCreatedEvent,
    PatientAlertThresholdsUpdatedEvent,
    PatientDailyProfileCompletedEvent,
    PatientDailyProfileUpdatedEvent,
    PatientHistoryCompletedEvent,
    PatientHistoryUpdatedEvent,
)
from tests.fixtures.patient_fields_mother import PatientAlertThresholdsMother, PatientDailyProfileMother, PatientHistoryMother
from tests.fixtures.persona_fields_mother import PersonaIdMother


class TestPatientDailyProfileCompletedEvent:
    def test_create_event(self) -> None:
        patient_id = PersonaIdMother.random()
        daily_profile = PatientDailyProfileMother.create(had_fever=True, dizziness=True)

        event = PatientDailyProfileCompletedEvent.create(patient_id, daily_profile)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.patient_daily_profile.completed"
        assert event.attributes["id"] == str(patient_id)
        assert event.attributes["had_fever"] is True
        assert event.attributes["dizziness"] is True
        assert "created_at" in event.attributes


class TestPatientHistoryCompletedEvent:
    def test_create_event(self) -> None:
        patient_id = PersonaIdMother.random()
        history = PatientHistoryMother.create(is_diabetic=True, takes_diuretics=True)

        event = PatientHistoryCompletedEvent.create(patient_id, history)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.patient_history.completed"
        assert event.attributes["id"] == str(patient_id)
        assert event.attributes["is_diabetic"] is True
        assert event.attributes["takes_diuretics"] is True
        assert "created_at" in event.attributes


class TestPatientDailyProfileUpdatedEvent:
    def test_create_event(self) -> None:
        patient_id = PersonaIdMother.random()
        daily_profile = PatientDailyProfileMother.random()

        event = PatientDailyProfileUpdatedEvent.create(patient_id, daily_profile)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.patient_daily_profile.updated"
        assert event.attributes["id"] == str(patient_id)
        assert "created_at" in event.attributes
        assert "updated_at" in event.attributes


class TestPatientHistoryUpdatedEvent:
    def test_create_event(self) -> None:
        patient_id = PersonaIdMother.random()
        history = PatientHistoryMother.random()

        event = PatientHistoryUpdatedEvent.create(patient_id, history)

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.patient_history.updated"
        assert event.attributes["id"] == str(patient_id)
        assert "created_at" in event.attributes
        assert "updated_at" in event.attributes


class TestPatientAlertThresholdsCreatedEvent:
    def test_create_event(self) -> None:
        patient_id = PersonaIdMother.random()
        thresholds = PatientAlertThresholdsMother.create(
            patient_id=patient_id,
            hydration_alert_enabled=True,
            biomarker_alert_enabled=True,
            usg=[0.5, 1.0],
            conductivity=[0.3],
            volume=[0.8],
            flowmetry=[0.1, 0.2],
            hematuria=[0.0],
            ph=[7.0],
            colorimetry=[0, 1],
            hydration_score=[1],
        )

        event = PatientAlertThresholdsCreatedEvent.create(
            patient_id=patient_id,
            hydration_alert_enabled=thresholds.hydration_alert_enabled,
            biomarker_alert_enabled=thresholds.biomarker_alert_enabled,
            usg=thresholds.usg,
            conductivity=thresholds.conductivity,
            volume=thresholds.volume,
            flowmetry=thresholds.flowmetry,
            hematuria=thresholds.hematuria,
            ph=thresholds.ph,
            colorimetry=thresholds.colorimetry,
            hydration_score=thresholds.hydration_score,
            created_at=thresholds.created_at,
        )

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.patient_alert_thresholds.created"
        assert event.attributes["patient_id"] == str(patient_id)
        assert event.attributes["hydration_alert_enabled"] is True
        assert event.attributes["biomarker_alert_enabled"] is True
        assert event.attributes["usg"] == thresholds.usg
        assert event.attributes["conductivity"] == thresholds.conductivity
        assert event.attributes["volume"] == thresholds.volume
        assert event.attributes["flowmetry"] == thresholds.flowmetry
        assert event.attributes["hematuria"] == thresholds.hematuria
        assert event.attributes["ph"] == thresholds.ph
        assert event.attributes["colorimetry"] == thresholds.colorimetry
        assert event.attributes["hydration_score"] == thresholds.hydration_score
        assert "created_at" in event.attributes


class TestPatientAlertThresholdsUpdatedEvent:
    def test_create_event(self) -> None:
        patient_id = PersonaIdMother.random()
        thresholds = PatientAlertThresholdsMother.random()

        event = PatientAlertThresholdsUpdatedEvent.create(
            patient_id=patient_id,
            hydration_alert_enabled=thresholds.hydration_alert_enabled,
            biomarker_alert_enabled=thresholds.biomarker_alert_enabled,
            usg=thresholds.usg,
            conductivity=thresholds.conductivity,
            volume=thresholds.volume,
            flowmetry=thresholds.flowmetry,
            hematuria=thresholds.hematuria,
            ph=thresholds.ph,
            colorimetry=thresholds.colorimetry,
            hydration_score=thresholds.hydration_score,
            updated_at=thresholds.updated_at,
        )

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.patient_alert_thresholds.updated"
        assert event.attributes["patient_id"] == str(patient_id)
