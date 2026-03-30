from typing import cast
from unittest.mock import AsyncMock, MagicMock

import pytest

from pht_api.application.analytics_services import (
    BiomarkerCreatorService,
    PatientAnalyticsReaderService,
)
from pht_api.domain.analytics.errors import (
    BiomarkerAlreadyExistsError,
    BiomarkerExplanationsIncompleteError,
)
from pht_api.domain.analytics.fields import BiomarkerHydrationScoreExplanation, BiomarkerId
from pht_api.domain.analytics.repositories import (
    BiomarkerRepository,
    DehydrationStateRepository,
    PopulationDehydrationRepository,
)
from pht_api.domain.patient.errors import PatientNotFoundError
from pht_api.domain.patient.fields import PatientDailyProfile, PatientHistory
from pht_api.domain.patient.repositories import PatientRepository
from pht_api.domain.persona.fields import PersonaExternalId
from pht_api.domain.user.fields import UserLanguage
from pht_api.shared.events import EventBus
from pht_api.shared.timestamps import now_utc
from tests.fixtures.patient_fields_mother import PatientMother
from tests.fixtures.persona_fields_mother import PersonaExternalIdMother, PersonaIdMother


def _all_language_explanations() -> list[BiomarkerHydrationScoreExplanation]:
    return [
        BiomarkerHydrationScoreExplanation(language=UserLanguage.EN, explanation="Good."),
        BiomarkerHydrationScoreExplanation(language=UserLanguage.ES, explanation="Bien."),
        BiomarkerHydrationScoreExplanation(language=UserLanguage.CA, explanation="Bé."),
    ]


class TestBiomarkerCreatorService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=BiomarkerRepository)
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = BiomarkerCreatorService(
            repository=self._repository,
            patient_repository=self._patient_repository,
            event_bus=self._event_bus,
        )

    async def test_execute_creates_saves_and_publishes_when_patient_resolved_by_id(self) -> None:
        biomarker_id = BiomarkerId("b0a1b2c3-d4e5-4f6a-8b9c-0d1e2f3a4b5c")
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        patient_id_str = str(patient.id)
        patient_external_id = PersonaExternalId(patient_id_str)
        score_explanations = _all_language_explanations()
        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            id_=biomarker_id,
            patient_id=patient_external_id,
            usg=1.010,
            conductivity=15.0,
            volume=200.0,
            flowmetry=12.0,
            hematuria=0.0,
            ph=6.2,
            colorimetry=1,
            hydration_score=80,
            score_explanations=score_explanations,
            occurred_at=now_utc(),
        )

        self._repository.exists_by_id.assert_called_once_with(biomarker_id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.id == biomarker_id
        assert saved.patient_id == patient_external_id
        assert saved.hydration_score == 80
        assert len(saved.score_explanations) == 3
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert any(e.type == "pht.analytics.biomarker_created" for e in call_args)

    async def test_execute_creates_saves_and_publishes_when_patient_resolved_by_external_id(self) -> None:
        biomarker_id = BiomarkerId("b0a1b2c3-d4e5-4f6a-8b9c-0d1e2f3a4b5c")
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        external_id = PersonaExternalId("ext-001")
        score_explanations = _all_language_explanations()
        self._repository.exists_by_id = AsyncMock(return_value=False)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            id_=biomarker_id,
            patient_id=external_id,
            usg=1.010,
            conductivity=15.0,
            volume=200.0,
            flowmetry=12.0,
            hematuria=0.0,
            ph=6.2,
            colorimetry=1,
            hydration_score=80,
            score_explanations=score_explanations,
            occurred_at=now_utc(),
        )

        saved = self._repository.save.call_args[0][0]
        assert saved.patient_id == external_id

    async def test_execute_raises_when_biomarker_already_exists(self) -> None:
        biomarker_id = BiomarkerId("existing-id")
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        self._patient_repository.find_by_id_for_analytics = AsyncMock(return_value=patient)
        self._patient_repository.find_by_external_id_for_analytics = AsyncMock(return_value=None)
        self._repository.exists_by_id = AsyncMock(return_value=True)

        with pytest.raises(BiomarkerAlreadyExistsError) as exc_info:
            await self._service.execute(
                id_=biomarker_id,
                patient_id=PersonaExternalId(str(patient.id)),
                usg=1.0,
                conductivity=0.0,
                volume=0.0,
                flowmetry=0.0,
                hematuria=0.0,
                ph=7.0,
                colorimetry=0,
                hydration_score=50,
                score_explanations=_all_language_explanations(),
                occurred_at=now_utc(),
            )

        assert str(biomarker_id) in str(exc_info.value)
        self._repository.exists_by_id.assert_called_once_with(biomarker_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_raises_when_explanations_duplicate_language(self) -> None:
        biomarker_id = BiomarkerId("b0a1b2c3-d4e5-4f6a-8b9c-0d1e2f3a4b5c")
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        # Four items: EN twice, ES, CA
        score_explanations = [
            BiomarkerHydrationScoreExplanation(language=UserLanguage.EN, explanation="Good."),
            BiomarkerHydrationScoreExplanation(language=UserLanguage.EN, explanation="Good (dup)."),
            BiomarkerHydrationScoreExplanation(language=UserLanguage.ES, explanation="Bien."),
            BiomarkerHydrationScoreExplanation(language=UserLanguage.CA, explanation="Bé."),
        ]
        self._patient_repository.find_by_id_for_analytics = AsyncMock(return_value=patient)
        self._patient_repository.find_by_external_id_for_analytics = AsyncMock(return_value=None)
        self._repository.exists_by_id = AsyncMock(return_value=False)

        with pytest.raises(BiomarkerExplanationsIncompleteError) as exc_info:
            await self._service.execute(
                id_=biomarker_id,
                patient_id=PersonaExternalId(str(patient.id)),
                usg=1.0,
                conductivity=0.0,
                volume=0.0,
                flowmetry=0.0,
                hematuria=0.0,
                ph=7.0,
                colorimetry=0,
                hydration_score=50,
                score_explanations=score_explanations,
                occurred_at=now_utc(),
            )

        assert "Expected 3" in str(exc_info.value)
        assert "got 4" in str(exc_info.value)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()


class TestPatientAnalyticsReaderService:
    def setup_method(self) -> None:
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._biomarker_repository = MagicMock(spec=BiomarkerRepository)
        self._dehydration_state_repository = MagicMock(spec=DehydrationStateRepository)
        self._population_dehydration_repository = MagicMock(spec=PopulationDehydrationRepository)
        self._service = PatientAnalyticsReaderService(
            patient_repository=self._patient_repository,
            biomarker_repository=self._biomarker_repository,
            dehydration_state_repository=self._dehydration_state_repository,
            population_dehydration_repository=self._population_dehydration_repository,
        )

    async def test_execute_returns_analytics_output_when_patient_found_by_id(self) -> None:
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        patient_id = PersonaExternalId(str(patient.id))
        self._patient_repository.find_by_external_id_for_analytics = AsyncMock(return_value=patient)
        self._patient_repository.list_daily_profiles_by_patient_and_since = AsyncMock(return_value=[patient.daily_profile] if patient.daily_profile else [])
        self._biomarker_repository.list_by_patient_and_since = AsyncMock(return_value=[])
        self._dehydration_state_repository.list_by_patient_and_since = AsyncMock(return_value=[])
        self._population_dehydration_repository.find_latest_by_location_and_since = AsyncMock(return_value=None)

        result = await self._service.execute(patient_id, hours_ago=72)

        self._patient_repository.find_by_external_id_for_analytics.assert_called_once_with(patient_id)
        assert result.id == str(patient.external_id) if patient.external_id is not None else str(patient.id)
        assert result.address is not None
        assert result.address.country == patient.address.country
        assert result.address.state == patient.address.state
        assert result.address.city == patient.address.city
        assert len(result.daily_profiles) == 1
        assert result.daily_profiles[0].activity_type == cast(PatientDailyProfile, patient.daily_profile).activity_type
        assert result.daily_profiles[0].created_at == cast(PatientDailyProfile, patient.daily_profile).created_at.isoformat()
        assert result.daily_profiles[0].updated_at == cast(PatientDailyProfile, patient.daily_profile).updated_at.isoformat()
        assert result.history is not None
        assert result.history.is_diabetic == cast(PatientHistory, patient.history).is_diabetic
        assert result.history.created_at == cast(PatientHistory, patient.history).created_at.isoformat()
        assert result.history.updated_at == cast(PatientHistory, patient.history).updated_at.isoformat()
        assert result.population_dehydration is None
        assert result.biomarkers == []
        assert result.dehydration_states == []
        assert result.created_at == patient.created_at.isoformat()
        assert result.updated_at == patient.updated_at.isoformat()

    async def test_execute_raises_when_patient_not_found(self) -> None:
        patient_id_or_external_id = PersonaExternalId(str(PersonaIdMother.random()))
        self._patient_repository.find_by_external_id_for_analytics = AsyncMock(return_value=None)

        with pytest.raises(PatientNotFoundError) as exc_info:
            await self._service.execute(patient_id_or_external_id, hours_ago=72)

        assert str(patient_id_or_external_id) in str(exc_info.value)
        self._patient_repository.find_by_external_id_for_analytics.assert_called_once_with(patient_id_or_external_id)
        self._biomarker_repository.list_by_patient_and_since.assert_not_called()
        self._dehydration_state_repository.list_by_patient_and_since.assert_not_called()
        self._population_dehydration_repository.find_latest_by_location_and_since.assert_not_called()

    async def test_execute_returns_empty_daily_profiles_when_query_returns_none(self) -> None:
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        patient_id = PersonaExternalId(str(patient.id))
        self._patient_repository.find_by_external_id_for_analytics = AsyncMock(return_value=patient)
        self._patient_repository.list_daily_profiles_by_patient_and_since = AsyncMock(return_value=[])
        self._biomarker_repository.list_by_patient_and_since = AsyncMock(return_value=[])
        self._dehydration_state_repository.list_by_patient_and_since = AsyncMock(return_value=[])
        self._population_dehydration_repository.find_latest_by_location_and_since = AsyncMock(return_value=None)

        result = await self._service.execute(patient_id, hours_ago=72)

        self._patient_repository.list_daily_profiles_by_patient_and_since.assert_called_once()
        assert result.daily_profiles == []
        assert result.history is not None

    async def test_execute_returns_analytics_output_when_patient_found_by_external_id(self) -> None:
        patient = PatientMother.with_profile_and_history()
        patient.pull_events()
        external_id = PersonaExternalIdMother.random()
        self._patient_repository.find_by_external_id_for_analytics = AsyncMock(return_value=patient)
        self._patient_repository.list_daily_profiles_by_patient_and_since = AsyncMock(return_value=[])
        self._biomarker_repository.list_by_patient_and_since = AsyncMock(return_value=[])
        self._dehydration_state_repository.list_by_patient_and_since = AsyncMock(return_value=[])
        self._population_dehydration_repository.find_latest_by_location_and_since = AsyncMock(return_value=None)

        result = await self._service.execute(external_id, hours_ago=72)

        self._patient_repository.find_by_external_id_for_analytics.assert_called_once_with(external_id)
        assert result.id == str(patient.external_id) if patient.external_id is not None else str(patient.id)
        assert result.address is not None
        assert result.address.country == patient.address.country
