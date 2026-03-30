import pytest

from pht_api.domain.patient.errors import (
    PatientDailyProfileAlreadyCompletedError,
    PatientDailyProfileNotCompletedError,
    PatientHistoryAlreadyCompletedError,
    PatientHistoryNotCompletedError,
)
from pht_api.domain.patient.events import (
    PatientDailyProfileCompletedEvent,
    PatientDailyProfileUpdatedEvent,
    PatientHistoryCompletedEvent,
    PatientHistoryUpdatedEvent,
)
from pht_api.domain.patient.fields import PatientDailyProfileActivityType, PatientDailyProfileDemandLevel
from tests.fixtures.patient_fields_mother import PatientDailyProfileMother, PatientHistoryMother, PatientMother


class TestPatient:
    def test_create_has_none_daily_profile_and_history(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)

        assert patient.daily_profile is None
        assert patient.history is None
        assert patient.type.value == "patient"

    def test_complete_daily_profile_records_event(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        daily_profile = PatientDailyProfileMother.random()

        patient.complete_daily_profile(daily_profile)

        assert patient.daily_profile == daily_profile
        events = patient.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], PatientDailyProfileCompletedEvent)
        assert events[0].type == "pht.patient_daily_profile.completed"

    def test_complete_daily_profile_raises_when_already_completed(self) -> None:
        patient = PatientMother.with_daily_profile()
        patient.pull_events()

        with pytest.raises(PatientDailyProfileAlreadyCompletedError) as exc_info:
            patient.complete_daily_profile(PatientDailyProfileMother.random())

        assert str(patient.id) in str(exc_info.value)

    def test_complete_history_records_event(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        history = PatientHistoryMother.random()

        patient.complete_history(history)

        assert patient.history == history
        events = patient.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], PatientHistoryCompletedEvent)
        assert events[0].type == "pht.patient_history.completed"

    def test_complete_history_raises_when_already_completed(self) -> None:
        patient = PatientMother.with_history()
        patient.pull_events()

        with pytest.raises(PatientHistoryAlreadyCompletedError) as exc_info:
            patient.complete_history(PatientHistoryMother.random())

        assert str(patient.id) in str(exc_info.value)

    def test_update_daily_profile_records_event(self) -> None:
        patient = PatientMother.with_daily_profile()
        patient.pull_events()
        new_profile = PatientDailyProfileMother.create(
            activity_type=PatientDailyProfileActivityType.WALKING_LIGHT,
            activity_level=PatientDailyProfileDemandLevel.HIGH,
        )

        patient.update_daily_profile(new_profile)

        assert patient.daily_profile == new_profile
        events = patient.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], PatientDailyProfileUpdatedEvent)
        assert events[0].type == "pht.patient_daily_profile.updated"

    def test_update_daily_profile_raises_when_not_completed(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()

        with pytest.raises(PatientDailyProfileNotCompletedError) as exc_info:
            patient.update_daily_profile(PatientDailyProfileMother.random())

        assert str(patient.id) in str(exc_info.value)

    def test_update_history_records_event(self) -> None:
        patient = PatientMother.with_history()
        patient.pull_events()
        new_history = PatientHistoryMother.create(is_diabetic=True, has_heart_disease=True)

        patient.update_history(new_history)

        assert patient.history == new_history
        events = patient.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], PatientHistoryUpdatedEvent)
        assert events[0].type == "pht.patient_history.updated"

    def test_update_history_raises_when_not_completed(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()

        with pytest.raises(PatientHistoryNotCompletedError) as exc_info:
            patient.update_history(PatientHistoryMother.random())

        assert str(patient.id) in str(exc_info.value)
