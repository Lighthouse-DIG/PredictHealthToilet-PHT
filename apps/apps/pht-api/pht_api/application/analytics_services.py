from datetime import datetime, timedelta
from typing import NamedTuple

from pht_api.domain.analytics.aggregates import (
    Biomarker,
    DehydrationState,
    PopulationDehydration,
)
from pht_api.domain.analytics.errors import (
    BiomarkerAlreadyExistsError,
    BiomarkerExplanationsIncompleteError,
    DehydrationStateAlreadyExistsError,
    DehydrationStateExplanationsIncompleteError,
    PopulationDehydrationAlreadyExistsError,
    PopulationDehydrationExplanationsIncompleteError,
)
from pht_api.domain.analytics.fields import (
    BiomarkerHydrationScoreExplanation,
    BiomarkerId,
    DehydrationStateExplanation,
    DehydrationStateId,
    PopulationDehydrationExplanation,
    PopulationDehydrationId,
)
from pht_api.domain.analytics.repositories import (
    BiomarkerRepository,
    DehydrationStateRepository,
    PopulationDehydrationRepository,
)
from pht_api.domain.patient.errors import PatientNotFoundError
from pht_api.domain.patient.repositories import PatientRepository
from pht_api.domain.persona.fields import PersonaExternalId
from pht_api.domain.user.fields import UserLanguage
from pht_api.shared.events import EventBus
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState
from pht_api.shared.timestamps import now_utc

_REQUIRED_EXPLANATION_LANGUAGES = set(UserLanguage)


class BiomarkerCreatorService:
    __slots__ = ("_event_bus", "_patient_repository", "_repository")

    def __init__(
        self,
        repository: BiomarkerRepository,
        patient_repository: PatientRepository,
        event_bus: EventBus,
    ) -> None:
        self._repository = repository
        self._patient_repository = patient_repository
        self._event_bus = event_bus

    async def execute(
        self,
        id_: BiomarkerId,
        patient_id: PersonaExternalId,
        usg: float,
        conductivity: float,
        volume: float,
        flowmetry: float,
        hematuria: float,
        ph: float,
        colorimetry: int,
        hydration_score: int,
        score_explanations: list[BiomarkerHydrationScoreExplanation],
        occurred_at: datetime,
    ) -> None:
        if await self._repository.exists_by_id(id_):
            raise BiomarkerAlreadyExistsError.create(id_)

        provided_languages = {exp.language for exp in score_explanations}
        missing_languages = _REQUIRED_EXPLANATION_LANGUAGES - provided_languages
        for missing_language in missing_languages:
            score_explanations.append(BiomarkerHydrationScoreExplanation(language=missing_language, explanation=""))
        if len(score_explanations) != len(_REQUIRED_EXPLANATION_LANGUAGES):
            raise BiomarkerExplanationsIncompleteError.create_wrong_count(len(_REQUIRED_EXPLANATION_LANGUAGES), len(score_explanations))

        biomarker = Biomarker.create(
            id_=id_,
            patient_id=patient_id,
            usg=usg,
            conductivity=conductivity,
            volume=volume,
            flowmetry=flowmetry,
            hematuria=hematuria,
            ph=ph,
            colorimetry=colorimetry,
            hydration_score=hydration_score,
            score_explanations=score_explanations,
            occurred_at=occurred_at,
        )

        await self._repository.save(biomarker)

        await self._event_bus.publish(*biomarker.pull_events())


class DehydrationStateCreatorService:
    __slots__ = ("_event_bus", "_patient_repository", "_repository")

    def __init__(
        self,
        repository: DehydrationStateRepository,
        patient_repository: PatientRepository,
        event_bus: EventBus,
    ) -> None:
        self._repository = repository
        self._patient_repository = patient_repository
        self._event_bus = event_bus

    async def execute(
        self,
        id_: DehydrationStateId,
        patient_id: PersonaExternalId,
        state: int,
        explanations: list[DehydrationStateExplanation],
    ) -> None:
        if await self._repository.exists_by_id(id_):
            raise DehydrationStateAlreadyExistsError.create(id_)

        provided_languages = {exp.language for exp in explanations}
        missing = _REQUIRED_EXPLANATION_LANGUAGES - provided_languages
        if missing:
            raise DehydrationStateExplanationsIncompleteError.create(missing)
        if len(explanations) != len(_REQUIRED_EXPLANATION_LANGUAGES):
            raise DehydrationStateExplanationsIncompleteError.create_wrong_count(len(_REQUIRED_EXPLANATION_LANGUAGES), len(explanations))

        dehydration_state = DehydrationState.create(
            id_=id_,
            patient_id=patient_id,
            state=state,
            explanations=explanations,
        )

        await self._repository.save(dehydration_state)

        await self._event_bus.publish(*dehydration_state.pull_events())


class PopulationDehydrationCreatorService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PopulationDehydrationRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(
        self,
        id_: PopulationDehydrationId,
        country: AddressSpainCountry,
        state: AddressSpainState,
        city: AddressSpainCity,
        hri_prediction: int,
        risk_percentage: float,
        is_heat_wave: bool,
        explanations: list[PopulationDehydrationExplanation],
    ) -> None:
        if await self._repository.exists_by_id(id_):
            raise PopulationDehydrationAlreadyExistsError.create(id_)

        provided_languages = {exp.language for exp in explanations}
        missing = _REQUIRED_EXPLANATION_LANGUAGES - provided_languages
        if missing:
            raise PopulationDehydrationExplanationsIncompleteError.create(missing)
        if len(explanations) != len(_REQUIRED_EXPLANATION_LANGUAGES):
            raise PopulationDehydrationExplanationsIncompleteError.create_wrong_count(len(_REQUIRED_EXPLANATION_LANGUAGES), len(explanations))

        population_dehydration = PopulationDehydration.create(
            id_=id_,
            country=country,
            state=state,
            city=city,
            hri_prediction=hri_prediction,
            risk_percentage=risk_percentage,
            is_heat_wave=is_heat_wave,
            explanations=explanations,
        )

        await self._repository.save(population_dehydration)

        await self._event_bus.publish(*population_dehydration.pull_events())


class PatientAnalyticsDailyProfileOutput(NamedTuple):
    activity_type: int
    activity_level: int
    had_fever: bool
    had_digestive_symptoms: bool
    had_sweating: bool
    took_alcohol: bool
    consumed_caffeine: int
    dizziness: bool
    energy_level: int
    created_at: str
    updated_at: str


class PatientAnalyticsHistoryOutput(NamedTuple):
    is_diabetic: bool
    has_heart_disease: bool
    takes_sglt2_inhibitors: bool
    takes_diuretics: bool
    created_at: str
    updated_at: str


class PatientAnalyticsPopulationDehydrationOutput(NamedTuple):
    is_heat_wave: bool
    created_at: str


class PatientAnalyticsBiomarkerOutput(NamedTuple):
    id: str
    usg: float
    conductivity: float
    volume: float
    flowmetry: float
    hematuria: float
    ph: float
    colorimetry: int
    hydration_score: int
    created_at: str
    occurred_at: str


class PatientAnalyticsDehydrationStateOutput(NamedTuple):
    id: str
    state: int
    created_at: str


class PatientAnalyticsAddressOutput(NamedTuple):
    country: AddressSpainCountry
    state: AddressSpainState
    city: AddressSpainCity


class PatientAnalyticsOutput(NamedTuple):
    id: str
    address: PatientAnalyticsAddressOutput | None
    daily_profiles: list[PatientAnalyticsDailyProfileOutput]
    history: PatientAnalyticsHistoryOutput | None
    population_dehydration: PatientAnalyticsPopulationDehydrationOutput | None
    biomarkers: list[PatientAnalyticsBiomarkerOutput]
    dehydration_states: list[PatientAnalyticsDehydrationStateOutput]
    created_at: str
    updated_at: str


class PatientAnalyticsReaderService:
    __slots__ = (
        "_biomarker_repository",
        "_dehydration_state_repository",
        "_patient_repository",
        "_population_dehydration_repository",
    )

    def __init__(
        self,
        patient_repository: PatientRepository,
        biomarker_repository: BiomarkerRepository,
        dehydration_state_repository: DehydrationStateRepository,
        population_dehydration_repository: PopulationDehydrationRepository,
    ) -> None:
        self._patient_repository = patient_repository
        self._biomarker_repository = biomarker_repository
        self._dehydration_state_repository = dehydration_state_repository
        self._population_dehydration_repository = population_dehydration_repository

    async def execute(self, patient_id: PersonaExternalId, hours_ago: int) -> PatientAnalyticsOutput:
        patient = await self._patient_repository.find_by_external_id_for_analytics(patient_id)
        if patient is None:
            raise PatientNotFoundError.by_external_id(patient_id)

        now = now_utc()
        since = now - timedelta(hours=hours_ago)

        daily_profile_rows = await self._patient_repository.list_daily_profiles_by_patient_and_since(patient_id, since)
        daily_profiles = [
            PatientAnalyticsDailyProfileOutput(
                activity_type=dp.activity_type,
                activity_level=dp.activity_level,
                had_fever=dp.had_fever,
                had_digestive_symptoms=dp.had_digestive_symptoms,
                had_sweating=dp.had_sweating,
                took_alcohol=dp.took_alcohol,
                consumed_caffeine=dp.consumed_caffeine.value,
                dizziness=dp.dizziness,
                energy_level=dp.energy_level,
                created_at=dp.created_at.isoformat(),
                updated_at=dp.updated_at.isoformat(),
            )
            for dp in daily_profile_rows
        ]

        history_out: PatientAnalyticsHistoryOutput | None = None
        if patient and patient.history:
            history_out = PatientAnalyticsHistoryOutput(
                is_diabetic=patient.history.is_diabetic,
                has_heart_disease=patient.history.has_heart_disease,
                takes_sglt2_inhibitors=patient.history.takes_sglt2_inhibitors,
                takes_diuretics=patient.history.takes_diuretics,
                created_at=patient.history.created_at.isoformat(),
                updated_at=patient.history.updated_at.isoformat(),
            )

        population_dehydration_out: PatientAnalyticsPopulationDehydrationOutput | None = None
        if (
            patient
            and patient.address
            and (
                population_dehydration := await self._population_dehydration_repository.find_latest_by_location_and_since(
                    str(patient.address.country),
                    str(patient.address.state),
                    str(patient.address.city),
                    since,
                )
            )
        ):
            population_dehydration_out = PatientAnalyticsPopulationDehydrationOutput(
                is_heat_wave=population_dehydration.is_heat_wave,
                created_at=population_dehydration.created_at.isoformat(),
            )

        biomarkers = await self._biomarker_repository.list_by_patient_and_since(patient_id, since)
        biomarkers_out = [
            PatientAnalyticsBiomarkerOutput(
                id=str(biomarker.id),
                usg=biomarker.usg,
                conductivity=biomarker.conductivity,
                volume=biomarker.volume,
                flowmetry=biomarker.flowmetry,
                hematuria=biomarker.hematuria,
                ph=biomarker.ph,
                colorimetry=biomarker.colorimetry,
                hydration_score=biomarker.hydration_score,
                created_at=biomarker.created_at.isoformat(),
                occurred_at=biomarker.occurred_at.isoformat(),
            )
            for biomarker in biomarkers
        ]

        dehydration_states = await self._dehydration_state_repository.list_by_patient_and_since(patient_id, since)
        dehydration_states_out = [
            PatientAnalyticsDehydrationStateOutput(
                id=str(ds.id),
                state=ds.state,
                created_at=ds.created_at.isoformat(),
            )
            for ds in dehydration_states
        ]

        return PatientAnalyticsOutput(
            id=str(patient_id),
            address=PatientAnalyticsAddressOutput(
                country=patient.address.country,
                state=patient.address.state,
                city=patient.address.city,
            )
            if patient
            else None,
            daily_profiles=daily_profiles,
            history=history_out,
            population_dehydration=population_dehydration_out,
            biomarkers=biomarkers_out,
            dehydration_states=dehydration_states_out,
            created_at=patient.created_at.isoformat() if patient else now.isoformat(),
            updated_at=patient.updated_at.isoformat() if patient else now.isoformat(),
        )
