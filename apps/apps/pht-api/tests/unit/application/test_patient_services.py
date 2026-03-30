from unittest.mock import AsyncMock, MagicMock

import pytest

from pht_api.application.patient_services import (
    PatientAlertThresholdsDeleterService,
    PatientBiomarkersReaderService,
    PatientDailyProfileCompleterService,
    PatientDailyProfileUpdaterService,
    PatientDehydrationStatesReaderService,
    PatientDeleterService,
    PatientHistoryCompleterService,
    PatientHistoryUpdaterService,
    PatientListerService,
    PatientPopulationDehydrationReaderService,
    PatientPractitionerAssignService,
    PatientPractitionersListerService,
    PatientPractitionerUnassignService,
    PatientReaderService,
)
from pht_api.domain.analytics.aggregates import Biomarker, DehydrationState
from pht_api.domain.analytics.fields import (
    BiomarkerHydrationScoreExplanation,
    BiomarkerId,
    DehydrationStateExplanation,
    DehydrationStateId,
)
from pht_api.domain.analytics.repositories import BiomarkerRepository, DehydrationStateRepository, PopulationDehydrationRepository
from pht_api.domain.patient.aggregates import Patient, PatientAlertThresholds
from pht_api.domain.patient.errors import (
    PatientAlertThresholdsNotFoundError,
    PatientDailyProfileAlreadyCompletedError,
    PatientDailyProfileNotCompletedError,
    PatientHistoryAlreadyCompletedError,
    PatientHistoryNotCompletedError,
    PatientNotFoundError,
)
from pht_api.domain.patient.fields import PatientDailyProfileDemandLevel
from pht_api.domain.patient.repositories import PatientAlertThresholdsRepository, PatientRepository
from pht_api.domain.persona.errors import PersonaExternalIdRequiredError, PersonaNotFoundError, PersonaReadError, PractitionerAlreadyAssignedError, PractitionerNotAssignedError
from pht_api.domain.persona.fields import PersonaType
from pht_api.domain.persona.repositories import PersonaRepository
from pht_api.domain.practitioner.aggregates import Practitioner
from pht_api.domain.practitioner.errors import PractitionerNotFoundError
from pht_api.domain.practitioner.repositories import PractitionerRepository
from pht_api.domain.user.fields import UserLanguage
from pht_api.shared.events import EventBus
from pht_api.shared.timestamps import now_utc
from tests.fixtures.patient_fields_mother import (
    PatientDailyProfileMother,
    PatientHistoryMother,
    PatientMother,
)
from tests.fixtures.persona_fields_mother import PersonaExternalIdMother, PersonaIdMother, PersonaMother


class TestPatientReaderService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientRepository)
        self._service = PatientReaderService(repository=self._repository)

    async def test_execute_returns_patient_output_when_found(self) -> None:
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)

        result = await self._service.execute(id_=patient.id)

        self._repository.search_by_id.assert_called_once_with(patient.id)
        assert result.id == str(patient.id)
        assert result.type == "patient"
        assert result.daily_profile is not None
        assert result.history is not None

    async def test_execute_returns_output_without_profile_and_history_when_none(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)

        result = await self._service.execute(id_=patient.id)

        assert result.daily_profile is None
        assert result.history is None

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(id_=patient_id)

        assert str(patient_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(patient_id)


class TestPatientDailyProfileCompleterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientDailyProfileCompleterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_completes_and_saves_publishes(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        daily_profile = PatientDailyProfileMother.random()
        self._repository.search_by_id = AsyncMock(return_value=patient)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(id_=patient.id, patient_daily_profile=daily_profile)

        self._repository.search_by_id.assert_called_once_with(patient.id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.daily_profile == daily_profile
        self._event_bus.publish.assert_called_once()
        assert self._event_bus.publish.call_args[0][0].type == "pht.patient_daily_profile.completed"

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(
                id_=patient_id,
                patient_daily_profile=PatientDailyProfileMother.random(),
            )

        assert str(patient_id) in str(exc_info.value)
        self._repository.save.assert_not_called()

    async def test_execute_raises_when_daily_profile_already_completed(self) -> None:
        patient = PatientMother.with_daily_profile()
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)

        with pytest.raises(PatientDailyProfileAlreadyCompletedError) as exc_info:
            await self._service.execute(
                id_=patient.id,
                patient_daily_profile=PatientDailyProfileMother.random(),
            )

        assert str(patient.id) in str(exc_info.value)
        self._repository.save.assert_not_called()


class TestPatientHistoryCompleterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientHistoryCompleterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_completes_and_saves_publishes(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        history = PatientHistoryMother.random()
        self._repository.search_by_id = AsyncMock(return_value=patient)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(id_=patient.id, patient_history=history)

        self._repository.search_by_id.assert_called_once_with(patient.id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.history == history
        self._event_bus.publish.assert_called_once()
        assert self._event_bus.publish.call_args[0][0].type == "pht.patient_history.completed"

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(
                id_=patient_id,
                patient_history=PatientHistoryMother.random(),
            )

        assert str(patient_id) in str(exc_info.value)
        self._repository.save.assert_not_called()

    async def test_execute_raises_when_history_already_completed(self) -> None:
        patient = PatientMother.with_history()
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)

        with pytest.raises(PatientHistoryAlreadyCompletedError) as exc_info:
            await self._service.execute(
                id_=patient.id,
                patient_history=PatientHistoryMother.random(),
            )

        assert str(patient.id) in str(exc_info.value)
        self._repository.save.assert_not_called()


class TestPatientDailyProfileUpdaterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientDailyProfileUpdaterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_updates_and_saves_publishes(self) -> None:
        patient = PatientMother.with_daily_profile()
        patient.pull_events()
        new_profile = PatientDailyProfileMother.create(
            consumed_caffeine=PatientDailyProfileDemandLevel.HIGH,
        )
        self._repository.search_by_id = AsyncMock(return_value=patient)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(id_=patient.id, patient_daily_profile=new_profile)

        self._repository.search_by_id.assert_called_once_with(patient.id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.daily_profile == new_profile
        self._event_bus.publish.assert_called_once()
        assert self._event_bus.publish.call_args[0][0].type == "pht.patient_daily_profile.updated"

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(
                id_=patient_id,
                patient_daily_profile=PatientDailyProfileMother.random(),
            )

        assert str(patient_id) in str(exc_info.value)
        self._repository.save.assert_not_called()

    async def test_execute_raises_when_daily_profile_not_completed(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)

        with pytest.raises(PatientDailyProfileNotCompletedError) as exc_info:
            await self._service.execute(
                id_=patient.id,
                patient_daily_profile=PatientDailyProfileMother.random(),
            )

        assert str(patient.id) in str(exc_info.value)
        self._repository.save.assert_not_called()


class TestPatientHistoryUpdaterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientHistoryUpdaterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_updates_and_saves_publishes(self) -> None:
        patient = PatientMother.with_history()
        patient.pull_events()
        new_history = PatientHistoryMother.create(is_diabetic=True, has_heart_disease=True)
        self._repository.search_by_id = AsyncMock(return_value=patient)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(id_=patient.id, patient_history=new_history)

        self._repository.search_by_id.assert_called_once_with(patient.id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.history == new_history
        self._event_bus.publish.assert_called_once()
        assert self._event_bus.publish.call_args[0][0].type == "pht.patient_history.updated"

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(
                id_=patient_id,
                patient_history=PatientHistoryMother.random(),
            )

        assert str(patient_id) in str(exc_info.value)
        self._repository.save.assert_not_called()

    async def test_execute_raises_when_history_not_completed(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)

        with pytest.raises(PatientHistoryNotCompletedError) as exc_info:
            await self._service.execute(
                id_=patient.id,
                patient_history=PatientHistoryMother.random(),
            )

        assert str(patient.id) in str(exc_info.value)
        self._repository.save.assert_not_called()


class TestPatientListerService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientRepository)
        self._persona_repository = MagicMock(spec=PersonaRepository)
        self._service = PatientListerService(repository=self._repository, persona_repository=self._persona_repository)

    async def test_execute_returns_empty_list_when_no_patients(self) -> None:
        self._repository.list_all = AsyncMock(return_value=[])
        self._persona_repository.search_by_id = AsyncMock(return_value=PersonaMother.create(type_=PersonaType.ADMINISTRATOR))

        result = await self._service.execute(actor_id=PersonaIdMother.random())

        self._persona_repository.search_by_id.assert_called_once()
        self._repository.list_all.assert_called_once()
        assert result == []

    async def test_execute_returns_patient_reader_outputs(self) -> None:
        patient1 = PatientMother.create(daily_profile=None, history=None)
        patient2 = PatientMother.with_profile_and_history()
        patient1.pull_events()
        patient2.pull_events()
        self._repository.list_all = AsyncMock(return_value=[patient1, patient2])
        self._persona_repository.search_by_id = AsyncMock(return_value=PersonaMother.create(type_=PersonaType.ADMINISTRATOR))

        result = await self._service.execute(actor_id=PersonaIdMother.random())

        self._persona_repository.search_by_id.assert_called_once()
        self._repository.list_all.assert_called_once()
        assert len(result) == 2
        assert result[0].id == str(patient1.id)
        assert result[0].type == "patient"
        assert result[0].daily_profile is None
        assert result[0].history is None
        assert result[1].id == str(patient2.id)
        assert result[1].daily_profile is not None
        assert result[1].history is not None


class TestPatientDeleterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientDeleterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_soft_deletes_and_saves_and_publishes(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(id_=patient.id)

        self._repository.search_by_id.assert_called_once_with(patient.id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.deleted_at is not None
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert len(call_args) > 0
        assert any(e.type == "pht.personas.deleted" for e in call_args)

    async def test_execute_soft_deletes_daily_profile_and_history_when_present(self) -> None:
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=patient)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(id_=patient.id)

        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.deleted_at is not None
        assert saved.daily_profile is not None
        assert saved.daily_profile.deleted_at is not None
        assert saved.history is not None
        assert saved.history.deleted_at is not None

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(id_=patient_id)

        assert str(patient_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(patient_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()


class TestPatientAlertThresholdsDeleterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PatientAlertThresholdsRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientAlertThresholdsDeleterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_soft_deletes_and_saves_and_publishes(self) -> None:
        patient_id = PersonaIdMother.random()
        thresholds = PatientAlertThresholds.create(
            patient_id=patient_id,
            hydration_alert_enabled=True,
            biomarker_alert_enabled=True,
            usg=[1.015, 1.016],
            conductivity=[18.0, 18.1],
            volume=[200.0, 201.0],
            flowmetry=[12.0, 12.1],
            hematuria=[0.0, 0.1],
            ph=[6.2, 6.3],
            colorimetry=[1, 2],
            hydration_score=[75, 76],
        )
        self._repository.find_by_patient_id = AsyncMock(return_value=thresholds)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(patient_id=patient_id)

        self._repository.find_by_patient_id.assert_called_once_with(patient_id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.deleted_at is not None
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert len(call_args) > 0
        assert any(e.type == "pht.patient_alert_thresholds.deleted" for e in call_args)

    async def test_execute_raises_when_thresholds_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._repository.find_by_patient_id = AsyncMock(return_value=None)

        with pytest.raises(PatientAlertThresholdsNotFoundError) as exc_info:
            await self._service.execute(patient_id=patient_id)

        assert str(patient_id) in str(exc_info.value)
        self._repository.find_by_patient_id.assert_called_once_with(patient_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()


class TestPatientBiomarkersReaderService:
    def setup_method(self) -> None:
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._biomarker_repository = MagicMock(spec=BiomarkerRepository)
        self._service = PatientBiomarkersReaderService(
            patient_repository=self._patient_repository,
            biomarker_repository=self._biomarker_repository,
        )

    async def test_execute_returns_list_of_biomarkers_when_found(self) -> None:
        persona = PersonaMother.create(
            type_=PersonaType.PATIENT,
            external_id=PersonaExternalIdMother.random(),
        )
        patient = Patient.from_persona(persona, None, None)
        patient.pull_events()
        biomarker = Biomarker.create(
            id_=BiomarkerId("b0a1b2c3-d4e5-4f6a-8b9c-0d1e2f3a4b5c"),
            patient_id=patient.external_id,
            usg=1.015,
            conductivity=18.0,
            volume=200.0,
            flowmetry=12.0,
            hematuria=0.0,
            ph=6.2,
            colorimetry=1,
            hydration_score=75,
            score_explanations=[
                BiomarkerHydrationScoreExplanation(language=UserLanguage.EN, explanation="Well hydrated."),
                BiomarkerHydrationScoreExplanation(language=UserLanguage.ES, explanation="Bien hidratado."),
            ],
            occurred_at=now_utc(),
        )
        biomarker.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._biomarker_repository.list_by_patient_and_since = AsyncMock(return_value=[biomarker])

        result = await self._service.execute(patient_id=patient.id, hours_ago=72)

        self._patient_repository.search_by_id.assert_called_once_with(patient.id)
        self._biomarker_repository.list_by_patient_and_since.assert_called_once()
        call_args = self._biomarker_repository.list_by_patient_and_since.call_args[0]
        assert call_args[0] == patient.external_id
        assert len(result) == 1
        assert result[0].id == str(biomarker.id)
        assert result[0].usg == biomarker.usg
        assert result[0].hydration_score == biomarker.hydration_score
        assert result[0].created_at == biomarker.created_at.isoformat()
        assert result[0].occurred_at == biomarker.occurred_at.isoformat()

    async def test_execute_returns_empty_list_when_no_biomarkers_in_window(self) -> None:
        persona = PersonaMother.create(
            type_=PersonaType.PATIENT,
            external_id=PersonaExternalIdMother.random(),
        )
        patient = Patient.from_persona(persona, None, None)
        patient.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._biomarker_repository.list_by_patient_and_since = AsyncMock(return_value=[])

        result = await self._service.execute(patient_id=patient.id, hours_ago=72)

        assert result == []

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._patient_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(patient_id=patient_id, hours_ago=72)

        assert str(patient_id) in str(exc_info.value)
        self._patient_repository.search_by_id.assert_called_once_with(patient_id)
        self._biomarker_repository.list_by_patient_and_since.assert_not_called()

    async def test_execute_raises_when_patient_has_no_external_id(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)

        with pytest.raises(PersonaExternalIdRequiredError) as exc_info:
            await self._service.execute(patient_id=patient.id, hours_ago=72)

        assert str(patient.id) in str(exc_info.value)
        self._biomarker_repository.list_by_patient_and_since.assert_not_called()


class TestPatientDehydrationStatesReaderService:
    def setup_method(self) -> None:
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._dehydration_state_repository = MagicMock(spec=DehydrationStateRepository)
        self._service = PatientDehydrationStatesReaderService(
            patient_repository=self._patient_repository,
            dehydration_state_repository=self._dehydration_state_repository,
        )

    async def test_execute_returns_list_of_dehydration_states_when_found(self) -> None:
        persona = PersonaMother.create(
            type_=PersonaType.PATIENT,
            external_id=PersonaExternalIdMother.random(),
        )
        patient = Patient.from_persona(persona, None, None)
        patient.pull_events()
        dehydration_state = DehydrationState.create(
            id_=DehydrationStateId("ds-id-001"),
            patient_id=patient.external_id,
            state=0,
            explanations=[
                DehydrationStateExplanation(language=UserLanguage.EN, explanation="Normal.", recommendation="Stay hydrated."),
                DehydrationStateExplanation(language=UserLanguage.ES, explanation="Normal.", recommendation="Mantener."),
                DehydrationStateExplanation(language=UserLanguage.CA, explanation="Normal.", recommendation="Mantenir."),
            ],
        )
        dehydration_state.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._dehydration_state_repository.list_by_patient_and_since = AsyncMock(return_value=[dehydration_state])

        result = await self._service.execute(patient_id=patient.id, hours_ago=168)

        self._patient_repository.search_by_id.assert_called_once_with(patient.id)
        self._dehydration_state_repository.list_by_patient_and_since.assert_called_once()
        call_args = self._dehydration_state_repository.list_by_patient_and_since.call_args[0]
        assert call_args[0] == patient.external_id
        assert len(result) == 1
        assert result[0].id == str(dehydration_state.id)
        assert result[0].state == dehydration_state.state
        assert result[0].created_at == dehydration_state.created_at.isoformat()

    async def test_execute_returns_empty_list_when_no_dehydration_states_in_window(self) -> None:
        persona = PersonaMother.create(
            type_=PersonaType.PATIENT,
            external_id=PersonaExternalIdMother.random(),
        )
        patient = Patient.from_persona(persona, None, None)
        patient.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._dehydration_state_repository.list_by_patient_and_since = AsyncMock(return_value=[])

        result = await self._service.execute(patient_id=patient.id, hours_ago=168)

        assert result == []

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        self._patient_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(patient_id=patient_id, hours_ago=168)

        assert str(patient_id) in str(exc_info.value)
        self._dehydration_state_repository.list_by_patient_and_since.assert_not_called()

    async def test_execute_raises_when_patient_has_no_external_id(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        patient.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)

        with pytest.raises(PersonaExternalIdRequiredError) as exc_info:
            await self._service.execute(patient_id=patient.id, hours_ago=168)

        assert str(patient.id) in str(exc_info.value)
        self._dehydration_state_repository.list_by_patient_and_since.assert_not_called()


class TestPatientPopulationDehydrationReaderService:
    def setup_method(self) -> None:
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._population_dehydration_repository = MagicMock(spec=PopulationDehydrationRepository)
        self._service = PatientPopulationDehydrationReaderService(
            patient_repository=self._patient_repository,
            population_dehydration_repository=self._population_dehydration_repository,
        )

    async def test_execute_returns_output_when_found(self) -> None:
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        pd = MagicMock()
        pd.id = "a1b2c3d4-e5f6-4789-a012-3456789abcde"
        pd.country = "ES"
        pd.state.value = "08"
        pd.city.value = "079"
        pd.hri_prediction = 2
        pd.risk_percentage = 15.5
        pd.is_heat_wave = False
        pd.created_at.isoformat.return_value = "2025-01-01T12:00:00+00:00"
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._population_dehydration_repository.find_latest_by_location_and_since = AsyncMock(return_value=pd)

        result = await self._service.execute(patient_id=patient.id, hours_ago=72)

        self._patient_repository.search_by_id.assert_called_once_with(patient.id)
        self._population_dehydration_repository.find_latest_by_location_and_since.assert_called_once()
        call_args = self._population_dehydration_repository.find_latest_by_location_and_since.call_args[0]
        assert call_args[0] == str(patient.address.country)
        assert call_args[1] == str(patient.address.state.value)
        assert call_args[2] == str(patient.address.city.value)
        assert result is not None
        assert result.id == str(pd.id)
        assert result.country == "ES"
        assert result.hri_prediction == 2

    async def test_execute_returns_none_when_no_patient(self) -> None:
        patient_id = PersonaIdMother.random()
        self._patient_repository.search_by_id = AsyncMock(return_value=None)

        result = await self._service.execute(patient_id=patient_id, hours_ago=72)

        assert result is None
        self._population_dehydration_repository.find_latest_by_location_and_since.assert_not_called()

    async def test_execute_returns_none_when_no_population_dehydration_data(self) -> None:
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._population_dehydration_repository.find_latest_by_location_and_since = AsyncMock(return_value=None)

        result = await self._service.execute(patient_id=patient.id, hours_ago=72)

        assert result is None


class TestPatientPractitionerAssignService:
    def setup_method(self) -> None:
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientPractitionerAssignService(
            patient_repository=self._patient_repository,
            practitioner_repository=self._practitioner_repository,
            event_bus=self._event_bus,
        )

    async def test_execute_assigns_practitioner_and_saves_both(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None, consent=True)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient.pull_events()
        practitioner.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)
        self._patient_repository.save = AsyncMock()
        self._practitioner_repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(patient_id=patient.id, practitioner_id=practitioner.id)

        self._patient_repository.search_by_id.assert_called_once_with(patient.id)
        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner.id)
        self._patient_repository.save.assert_called_once()
        self._practitioner_repository.save.assert_called_once()
        saved_patient = self._patient_repository.save.call_args[0][0]
        assert practitioner.id in saved_patient.practitioners_ids
        saved_practitioner = self._practitioner_repository.save.call_args[0][0]
        assert patient.id in saved_practitioner.patients_ids
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert any(e.type == "pht.personas.practitioner_assigned" for e in call_args)
        assigned = next(e for e in call_args if e.type == "pht.personas.practitioner_assigned")
        assert assigned.attributes["patient_id"] == str(patient.id)
        assert assigned.attributes["practitioner_id"] == str(practitioner.id)

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        practitioner_id = PersonaIdMother.random()
        self._patient_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(patient_id=patient_id, practitioner_id=practitioner_id)

        assert str(patient_id) in str(exc_info.value)
        self._patient_repository.search_by_id.assert_called_once_with(patient_id)
        self._practitioner_repository.search_by_id.assert_not_called()
        self._patient_repository.save.assert_not_called()

    async def test_execute_raises_when_practitioner_not_found(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        practitioner_id = PersonaIdMother.random()
        patient.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PractitionerNotFoundError) as exc_info:
            await self._service.execute(patient_id=patient.id, practitioner_id=practitioner_id)

        assert str(practitioner_id) in str(exc_info.value)
        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner_id)
        self._patient_repository.save.assert_not_called()

    async def test_execute_raises_when_practitioner_already_assigned(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None, consent=True)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient._practitioners_ids = {practitioner.id}
        practitioner._patients_ids = {patient.id}
        patient.pull_events()
        practitioner.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        with pytest.raises(PractitionerAlreadyAssignedError) as exc_info:
            await self._service.execute(patient_id=patient.id, practitioner_id=practitioner.id)

        assert str(patient.id) in str(exc_info.value)
        assert str(practitioner.id) in str(exc_info.value)
        self._patient_repository.save.assert_not_called()
        self._practitioner_repository.save.assert_not_called()


class TestPatientPractitionersListerService:
    def setup_method(self) -> None:
        self._persona_repository = MagicMock(spec=PersonaRepository)
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._service = PatientPractitionersListerService(
            persona_repository=self._persona_repository,
            patient_repository=self._patient_repository,
            practitioner_repository=self._practitioner_repository,
        )

    async def test_execute_returns_practitioners_when_actor_is_admin(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        patient = PatientMother.create(daily_profile=None, history=None)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        admin.pull_events()
        patient._practitioners_ids = {practitioner.id}
        patient.pull_events()
        practitioner.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=admin)
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.list_by_ids = AsyncMock(return_value=[practitioner])

        result = await self._service.execute(actor_id=admin.id, patient_id=patient.id)

        assert len(result) == 1
        assert result[0].id == str(practitioner.id)
        assert result[0].given_name == practitioner.given_name.value
        assert result[0].family_name == practitioner.family_name.value

    async def test_execute_returns_practitioners_when_patient_requests_self(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient._practitioners_ids = {practitioner.id}
        patient.pull_events()
        practitioner.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=patient)
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.list_by_ids = AsyncMock(return_value=[practitioner])

        result = await self._service.execute(actor_id=patient.id, patient_id=patient.id)

        assert len(result) == 1
        assert result[0].id == str(practitioner.id)

    async def test_execute_raises_when_patient_requests_another_patient(self) -> None:
        patient_actor = PersonaMother.create(type_=PersonaType.PATIENT)
        other_patient_id = PersonaIdMother.random()
        patient_actor.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=patient_actor)

        with pytest.raises(PersonaReadError):
            await self._service.execute(actor_id=patient_actor.id, patient_id=other_patient_id)

        self._patient_repository.search_by_id.assert_not_called()

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_id = PersonaIdMother.random()
        patient_id = PersonaIdMother.random()
        self._persona_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(actor_id=actor_id, patient_id=patient_id)

        assert str(actor_id) in str(exc_info.value)

    async def test_execute_raises_when_patient_not_found(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        patient_id = PersonaIdMother.random()
        admin.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=admin)
        self._patient_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(actor_id=admin.id, patient_id=patient_id)

        assert str(patient_id) in str(exc_info.value)

    async def test_execute_returns_empty_when_patient_has_no_practitioners(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        patient = PatientMother.create(daily_profile=None, history=None)
        patient._practitioners_ids = set()
        admin.pull_events()
        patient.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=admin)
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)

        result = await self._service.execute(actor_id=admin.id, patient_id=patient.id)

        assert result == []


class TestPatientPractitionerUnassignService:
    def setup_method(self) -> None:
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PatientPractitionerUnassignService(
            patient_repository=self._patient_repository,
            practitioner_repository=self._practitioner_repository,
            event_bus=self._event_bus,
        )

    async def test_execute_unassigns_practitioner_and_saves_both(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None, consent=True)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient._practitioners_ids = {practitioner.id}
        practitioner._patients_ids = {patient.id}
        patient.pull_events()
        practitioner.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)
        self._patient_repository.save = AsyncMock()
        self._practitioner_repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(patient_id=patient.id, practitioner_id=practitioner.id)

        self._patient_repository.save.assert_called_once()
        self._practitioner_repository.save.assert_called_once()
        saved_patient = self._patient_repository.save.call_args[0][0]
        assert practitioner.id not in saved_patient.practitioners_ids
        saved_practitioner = self._practitioner_repository.save.call_args[0][0]
        assert patient.id not in saved_practitioner.patients_ids
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert any(e.type == "pht.personas.practitioner_unassigned" for e in call_args)
        unassigned = next(e for e in call_args if e.type == "pht.personas.practitioner_unassigned")
        assert unassigned.attributes["patient_id"] == str(patient.id)
        assert unassigned.attributes["practitioner_id"] == str(practitioner.id)

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id = PersonaIdMother.random()
        practitioner_id = PersonaIdMother.random()
        self._patient_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(patient_id=patient_id, practitioner_id=practitioner_id)

        assert str(patient_id) in str(exc_info.value)
        self._patient_repository.save.assert_not_called()

    async def test_execute_raises_when_practitioner_not_found(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None)
        practitioner_id = PersonaIdMother.random()
        patient.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PractitionerNotFoundError) as exc_info:
            await self._service.execute(patient_id=patient.id, practitioner_id=practitioner_id)

        assert str(practitioner_id) in str(exc_info.value)
        self._patient_repository.save.assert_not_called()

    async def test_execute_raises_when_practitioner_not_assigned(self) -> None:
        patient = PatientMother.create(daily_profile=None, history=None, consent=True)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient._practitioners_ids = set()
        practitioner._patients_ids = set()
        patient.pull_events()
        practitioner.pull_events()
        self._patient_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        with pytest.raises(PractitionerNotAssignedError) as exc_info:
            await self._service.execute(patient_id=patient.id, practitioner_id=practitioner.id)

        assert str(patient.id) in str(exc_info.value)
        assert str(practitioner.id) in str(exc_info.value)
        self._patient_repository.save.assert_not_called()
        self._practitioner_repository.save.assert_not_called()
