from datetime import timedelta
from typing import Self

from pydantic import BaseModel

from pht_api.application.persona_services import PersonaReaderOutput
from pht_api.domain.analytics.repositories import BiomarkerRepository, DehydrationStateRepository, PopulationDehydrationRepository
from pht_api.domain.patient.aggregates import Patient, PatientAlertThresholds
from pht_api.domain.patient.errors import (
    PatientAlertThresholdsAlreadyExistError,
    PatientAlertThresholdsNotFoundError,
    PatientDailyProfileAlreadyCompletedError,
    PatientNotFoundError,
)
from pht_api.domain.patient.fields import PatientDailyProfile, PatientHistory
from pht_api.domain.patient.repositories import PatientAlertThresholdsRepository, PatientRepository
from pht_api.domain.persona.errors import PersonaExternalIdRequiredError, PersonaNotFoundError, PersonaReadError
from pht_api.domain.persona.fields import PersonaId, PersonaType
from pht_api.domain.persona.repositories import PersonaRepository
from pht_api.domain.practitioner.aggregates import Practitioner
from pht_api.domain.practitioner.errors import PractitionerNotFoundError
from pht_api.domain.practitioner.repositories import PractitionerRepository
from pht_api.shared.events import EventBus
from pht_api.shared.timestamps import now_utc


class PatientReaderDailyProfileOutput(BaseModel):
    id: str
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


class PatientReaderHistoryOutput(BaseModel):
    is_diabetic: bool
    has_heart_disease: bool
    takes_sglt2_inhibitors: bool
    takes_diuretics: bool
    created_at: str
    updated_at: str


class PatientReaderOutput(PersonaReaderOutput):
    daily_profile: PatientReaderDailyProfileOutput | None
    history: PatientReaderHistoryOutput | None

    @classmethod
    def from_patient(cls, patient: Patient) -> Self:
        return cls(
            **PersonaReaderOutput.from_persona(patient).model_dump(),
            daily_profile=PatientReaderDailyProfileOutput(
                id=str(patient.daily_profile.id),
                activity_type=patient.daily_profile.activity_type.value,
                activity_level=patient.daily_profile.activity_level.value,
                had_fever=patient.daily_profile.had_fever,
                had_digestive_symptoms=patient.daily_profile.had_digestive_symptoms,
                had_sweating=patient.daily_profile.had_sweating,
                took_alcohol=patient.daily_profile.took_alcohol,
                consumed_caffeine=patient.daily_profile.consumed_caffeine.value,
                dizziness=patient.daily_profile.dizziness,
                energy_level=patient.daily_profile.energy_level.value,
                created_at=patient.daily_profile.created_at.isoformat(),
                updated_at=patient.daily_profile.updated_at.isoformat(),
            )
            if patient.daily_profile
            else None,
            history=PatientReaderHistoryOutput(
                is_diabetic=patient.history.is_diabetic,
                has_heart_disease=patient.history.has_heart_disease,
                takes_sglt2_inhibitors=patient.history.takes_sglt2_inhibitors,
                takes_diuretics=patient.history.takes_diuretics,
                created_at=patient.history.created_at.isoformat(),
                updated_at=patient.history.updated_at.isoformat(),
            )
            if patient.history
            else None,
        )


class PatientReaderService:
    __slots__ = ("_repository",)

    def __init__(self, repository: PatientRepository) -> None:
        self._repository = repository

    async def execute(self, id_: PersonaId) -> PatientReaderOutput:
        patient = await self._repository.search_by_id(id_)
        if not patient:
            raise PatientNotFoundError.create(id_)

        return PatientReaderOutput.from_patient(patient)


class PatientListerService:
    __slots__ = ("_persona_repository", "_repository")

    def __init__(self, repository: PatientRepository, persona_repository: PersonaRepository) -> None:
        self._repository = repository
        self._persona_repository = persona_repository

    async def execute(self, actor_id: PersonaId) -> list[PatientReaderOutput]:
        actor = await self._persona_repository.search_by_id(actor_id)
        if not actor:
            raise PersonaNotFoundError.create(actor_id)

        if actor.type is PersonaType.PRACTITIONER:
            patients = await self._repository.list_by_ids(list(actor.patients_ids))
        else:
            patients = await self._repository.list_all()

        return [PatientReaderOutput.from_patient(p) for p in patients]


class PractitionerMinimalOutput(BaseModel):
    id: str
    given_name: str
    family_name: str
    typology: str | None

    @classmethod
    def from_practitioner(cls, practitioner: Practitioner) -> Self:
        return cls(
            id=str(practitioner.id),
            given_name=practitioner.given_name.value,
            family_name=practitioner.family_name.value,
            typology=practitioner.practitioner_typology.value if practitioner.practitioner_typology else None,
        )


class PatientPractitionersListerService:
    __slots__ = ("_patient_repository", "_persona_repository", "_practitioner_repository")

    def __init__(
        self,
        persona_repository: PersonaRepository,
        patient_repository: PatientRepository,
        practitioner_repository: PractitionerRepository,
    ) -> None:
        self._persona_repository = persona_repository
        self._patient_repository = patient_repository
        self._practitioner_repository = practitioner_repository

    async def execute(self, actor_id: PersonaId, patient_id: PersonaId) -> list[PractitionerMinimalOutput]:
        actor = await self._persona_repository.search_by_id(actor_id)
        if not actor:
            raise PersonaNotFoundError.create(actor_id)

        if actor.type is PersonaType.PATIENT and actor.id != patient_id:
            raise PersonaReadError.forbidden(patient_id)

        patient = await self._patient_repository.search_by_id(patient_id)
        if not patient:
            raise PatientNotFoundError.create(patient_id)

        practitioners = await self._practitioner_repository.list_by_ids(list(patient.practitioners_ids))
        return [PractitionerMinimalOutput.from_practitioner(p) for p in practitioners]


class PatientDailyProfileCompleterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, id_: PersonaId, patient_daily_profile: PatientDailyProfile) -> None:
        patient = await self._repository.search_by_id(id_)
        if not patient:
            raise PatientNotFoundError.create(id_)

        if patient.daily_profile is not None:
            raise PatientDailyProfileAlreadyCompletedError.create(id_)

        patient.complete_daily_profile(patient_daily_profile)

        await self._repository.save(patient)

        await self._event_bus.publish(*patient.pull_events())


class PatientHistoryCompleterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, id_: PersonaId, patient_history: PatientHistory) -> None:
        patient = await self._repository.search_by_id(id_)
        if not patient:
            raise PatientNotFoundError.create(id_)

        patient.complete_history(patient_history)

        await self._repository.save(patient)

        await self._event_bus.publish(*patient.pull_events())


class PatientDailyProfileUpdaterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, id_: PersonaId, patient_daily_profile: PatientDailyProfile) -> None:
        patient = await self._repository.search_by_id(id_)
        if not patient:
            raise PatientNotFoundError.create(id_)

        patient.update_daily_profile(patient_daily_profile)

        await self._repository.save(patient)

        await self._event_bus.publish(*patient.pull_events())


class PatientHistoryUpdaterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, id_: PersonaId, patient_history: PatientHistory) -> None:
        patient = await self._repository.search_by_id(id_)
        if not patient:
            raise PatientNotFoundError.create(id_)

        patient.update_history(patient_history)

        await self._repository.save(patient)

        await self._event_bus.publish(*patient.pull_events())


class PatientPractitionerAssignService:
    __slots__ = ("_event_bus", "_patient_repository", "_practitioner_repository")

    def __init__(
        self,
        patient_repository: PatientRepository,
        practitioner_repository: PractitionerRepository,
        event_bus: EventBus,
    ) -> None:
        self._patient_repository = patient_repository
        self._practitioner_repository = practitioner_repository
        self._event_bus = event_bus

    async def execute(self, patient_id: PersonaId, practitioner_id: PersonaId) -> None:
        patient = await self._patient_repository.search_by_id(patient_id)
        if not patient:
            raise PatientNotFoundError.create(patient_id)

        practitioner = await self._practitioner_repository.search_by_id(practitioner_id)
        if not practitioner:
            raise PractitionerNotFoundError.create(practitioner_id)

        patient.assign_practitioner(practitioner_id)
        practitioner.assign_patient(patient_id)

        await self._patient_repository.save(patient)
        await self._practitioner_repository.save(practitioner)

        await self._event_bus.publish(*patient.pull_events(), *practitioner.pull_events())


class PatientPractitionerUnassignService:
    __slots__ = ("_event_bus", "_patient_repository", "_practitioner_repository")

    def __init__(
        self,
        patient_repository: PatientRepository,
        practitioner_repository: PractitionerRepository,
        event_bus: EventBus,
    ) -> None:
        self._patient_repository = patient_repository
        self._practitioner_repository = practitioner_repository
        self._event_bus = event_bus

    async def execute(self, patient_id: PersonaId, practitioner_id: PersonaId) -> None:
        patient = await self._patient_repository.search_by_id(patient_id)
        if not patient:
            raise PatientNotFoundError.create(patient_id)

        practitioner = await self._practitioner_repository.search_by_id(practitioner_id)
        if not practitioner:
            raise PractitionerNotFoundError.create(practitioner_id)

        patient.unassign_practitioner(practitioner_id)
        practitioner.unassign_patient(patient_id)

        await self._patient_repository.save(patient)
        await self._practitioner_repository.save(practitioner)

        await self._event_bus.publish(*patient.pull_events(), *practitioner.pull_events())


class PatientDeleterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, id_: PersonaId) -> None:
        patient = await self._repository.search_by_id(id_)
        if not patient:
            raise PatientNotFoundError.create(id_)

        patient.mark_as_deleted()

        await self._repository.save(patient)

        await self._event_bus.publish(*patient.pull_events())


class PatientAlertThresholdsReaderOutput(BaseModel):
    patient_id: str
    hydration_alert_enabled: bool
    biomarker_alert_enabled: bool
    usg: list[float]
    conductivity: list[float]
    volume: list[float]
    flowmetry: list[float]
    hematuria: list[float]
    ph: list[float]
    colorimetry: list[int]
    hydration_score: list[int]
    created_at: str
    updated_at: str


class PatientAlertThresholdsReaderService:
    __slots__ = ("_repository",)

    def __init__(self, repository: PatientAlertThresholdsRepository) -> None:
        self._repository = repository

    async def execute(self, patient_id: PersonaId) -> PatientAlertThresholdsReaderOutput:
        thresholds = await self._repository.find_by_patient_id(patient_id)
        if not thresholds:
            raise PatientAlertThresholdsNotFoundError.create(patient_id)
        return PatientAlertThresholdsReaderOutput(
            patient_id=str(thresholds.patient_id),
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
            created_at=thresholds.created_at.isoformat(),
            updated_at=thresholds.updated_at.isoformat(),
        )


class PatientBiomarkerOutput(BaseModel):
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


class PatientBiomarkersReaderService:
    __slots__ = ("_biomarker_repository", "_patient_repository")

    def __init__(self, patient_repository: PatientRepository, biomarker_repository: BiomarkerRepository) -> None:
        self._patient_repository = patient_repository
        self._biomarker_repository = biomarker_repository

    async def execute(self, patient_id: PersonaId, hours_ago: int) -> list[PatientBiomarkerOutput]:
        patient = await self._patient_repository.search_by_id(patient_id)
        if not patient:
            raise PatientNotFoundError.create(patient_id)
        if patient._external_id is None:
            raise PersonaExternalIdRequiredError.create(patient_id)

        since = now_utc() - timedelta(hours=hours_ago)
        biomarkers = await self._biomarker_repository.list_by_patient_and_since(patient.external_id, since)

        return [
            PatientBiomarkerOutput(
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


class PatientDehydrationStateOutput(BaseModel):
    id: str
    state: int
    created_at: str


class PatientDehydrationStatesReaderService:
    __slots__ = ("_dehydration_state_repository", "_patient_repository")

    def __init__(
        self,
        patient_repository: PatientRepository,
        dehydration_state_repository: DehydrationStateRepository,
    ) -> None:
        self._patient_repository = patient_repository
        self._dehydration_state_repository = dehydration_state_repository

    async def execute(self, patient_id: PersonaId, hours_ago: int) -> list[PatientDehydrationStateOutput]:
        patient = await self._patient_repository.search_by_id(patient_id)
        if not patient:
            raise PatientNotFoundError.create(patient_id)
        if patient.external_id is None:
            raise PersonaExternalIdRequiredError.create(patient_id)

        since = now_utc() - timedelta(hours=hours_ago)
        dehydration_states = await self._dehydration_state_repository.list_by_patient_and_since(patient.external_id, since)

        return [
            PatientDehydrationStateOutput(
                id=str(ds.id),
                state=ds.state,
                created_at=ds.created_at.isoformat(),
            )
            for ds in dehydration_states
        ]


class PatientPopulationDehydrationOutput(BaseModel):
    id: str
    country: str
    state: str
    city: str
    hri_prediction: int
    risk_percentage: float
    is_heat_wave: bool
    created_at: str


class PatientPopulationDehydrationReaderService:
    __slots__ = ("_patient_repository", "_population_dehydration_repository")

    def __init__(
        self,
        patient_repository: PatientRepository,
        population_dehydration_repository: PopulationDehydrationRepository,
    ) -> None:
        self._patient_repository = patient_repository
        self._population_dehydration_repository = population_dehydration_repository

    async def execute(self, patient_id: PersonaId, hours_ago: int) -> PatientPopulationDehydrationOutput | None:
        patient = await self._patient_repository.search_by_id(patient_id)
        if not patient or not patient.address:
            return None
        since = now_utc() - timedelta(hours=hours_ago)
        pd = await self._population_dehydration_repository.find_latest_by_location_and_since(
            str(patient.address.country),
            str(patient.address.state.value),
            str(patient.address.city.value),
            since,
        )
        if not pd:
            return None
        return PatientPopulationDehydrationOutput(
            id=str(pd.id),
            country=str(pd.country),
            state=pd.state.value,
            city=pd.city.value,
            hri_prediction=pd.hri_prediction,
            risk_percentage=pd.risk_percentage,
            is_heat_wave=pd.is_heat_wave,
            created_at=pd.created_at.isoformat(),
        )


class PatientAlertThresholdsCreatorService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientAlertThresholdsRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(
        self,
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
    ) -> None:
        if await self._repository.exists_by_patient_id(patient_id):
            raise PatientAlertThresholdsAlreadyExistError.create(patient_id)

        thresholds = PatientAlertThresholds.create(
            patient_id=patient_id,
            hydration_alert_enabled=hydration_alert_enabled,
            biomarker_alert_enabled=biomarker_alert_enabled,
            usg=usg,
            conductivity=conductivity,
            volume=volume,
            flowmetry=flowmetry,
            hematuria=hematuria,
            ph=ph,
            colorimetry=colorimetry,
            hydration_score=hydration_score,
        )
        await self._repository.save(thresholds)

        await self._event_bus.publish(*thresholds.pull_events())


class PatientAlertThresholdsUpdaterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientAlertThresholdsRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(
        self,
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
    ) -> None:
        thresholds = await self._repository.find_by_patient_id(patient_id)
        if not thresholds:
            raise PatientAlertThresholdsNotFoundError.create(patient_id)

        thresholds.update(
            hydration_alert_enabled=hydration_alert_enabled,
            biomarker_alert_enabled=biomarker_alert_enabled,
            usg=usg,
            conductivity=conductivity,
            volume=volume,
            flowmetry=flowmetry,
            hematuria=hematuria,
            ph=ph,
            colorimetry=colorimetry,
            hydration_score=hydration_score,
        )

        await self._repository.save(thresholds)

        await self._event_bus.publish(*thresholds.pull_events())


class PatientAlertThresholdsDeleterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PatientAlertThresholdsRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, patient_id: PersonaId) -> None:
        thresholds = await self._repository.find_by_patient_id(patient_id)
        if not thresholds:
            raise PatientAlertThresholdsNotFoundError.create(patient_id)

        thresholds.mark_as_deleted()

        await self._repository.save(thresholds)

        await self._event_bus.publish(*thresholds.pull_events())
