from pht_api.domain.patient.fields import (
    PatientDailyProfileActivityType,
    PatientDailyProfileDemandLevel,
)
from tests.fixtures.patient_fields_mother import PatientDailyProfileMother, PatientHistoryMother


class TestPatientDailyProfileActivityType:
    def test_enum_values(self) -> None:
        assert PatientDailyProfileActivityType.NONE == 0
        assert PatientDailyProfileActivityType.WALKING_LIGHT == 1
        assert PatientDailyProfileActivityType.WALKING_LONG == 2
        assert PatientDailyProfileActivityType.STRENGTH_TRAINING == 3
        assert PatientDailyProfileActivityType.CARDIO_MODERATE == 4
        assert PatientDailyProfileActivityType.CARDIO_INTENSE == 5
        assert PatientDailyProfileActivityType.SPORT_TEAM == 6
        assert PatientDailyProfileActivityType.ENDURANCE == 7
        assert PatientDailyProfileActivityType.OUTDOOR_WORK == 8
        assert PatientDailyProfileActivityType.SWIMMING == 9
        assert PatientDailyProfileActivityType.HOT_YOGA_SAUNA == 10
        assert PatientDailyProfileActivityType.OTHER == 11


class TestPatientDailyProfileDemandLevel:
    def test_enum_values(self) -> None:
        assert PatientDailyProfileDemandLevel.LOW == 0
        assert PatientDailyProfileDemandLevel.MEDIUM == 1
        assert PatientDailyProfileDemandLevel.HIGH == 2


class TestPatientDailyProfile:
    def test_create_with_defaults(self) -> None:
        profile = PatientDailyProfileMother.create()

        assert profile.activity_type == PatientDailyProfileActivityType.NONE
        assert profile.activity_level == PatientDailyProfileDemandLevel.LOW
        assert profile.had_fever is False
        assert profile.had_digestive_symptoms is False
        assert profile.had_sweating is False
        assert profile.took_alcohol is False
        assert profile.consumed_caffeine == PatientDailyProfileDemandLevel.LOW
        assert profile.dizziness is False
        assert profile.created_at is not None
        assert profile.updated_at is not None
        assert profile.deleted_at is None

    def test_create_with_custom_values(self) -> None:
        profile = PatientDailyProfileMother.create(
            activity_type=PatientDailyProfileActivityType.SWIMMING,
            activity_level=PatientDailyProfileDemandLevel.HIGH,
            had_fever=True,
            had_sweating=True,
            consumed_caffeine=PatientDailyProfileDemandLevel.MEDIUM,
        )

        assert profile.activity_type == PatientDailyProfileActivityType.SWIMMING
        assert profile.activity_level == PatientDailyProfileDemandLevel.HIGH
        assert profile.had_fever is True
        assert profile.had_sweating is True
        assert profile.consumed_caffeine == PatientDailyProfileDemandLevel.MEDIUM


class TestPatientHistory:
    def test_create_with_defaults(self) -> None:
        history = PatientHistoryMother.create()

        assert history.is_diabetic is False
        assert history.has_heart_disease is False
        assert history.takes_sglt2_inhibitors is False
        assert history.takes_diuretics is False
        assert history.created_at is not None
        assert history.updated_at is not None
        assert history.deleted_at is None

    def test_create_with_custom_values(self) -> None:
        history = PatientHistoryMother.create(
            is_diabetic=True,
            has_heart_disease=True,
            takes_sglt2_inhibitors=False,
            takes_diuretics=True,
        )

        assert history.is_diabetic is True
        assert history.has_heart_disease is True
        assert history.takes_sglt2_inhibitors is False
        assert history.takes_diuretics is True
