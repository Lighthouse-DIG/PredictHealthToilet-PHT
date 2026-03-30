from typing import Self

from pydantic import BaseModel

from pht_api.application.persona_services import PersonaReaderOutput
from pht_api.domain.patient.aggregates import Patient
from pht_api.domain.patient.repositories import PatientRepository
from pht_api.domain.persona.errors import PersonaNotFoundError, PersonaReadError
from pht_api.domain.persona.fields import PersonaId, PersonaType
from pht_api.domain.persona.repositories import PersonaRepository
from pht_api.domain.practitioner.errors import PractitionerNotFoundError
from pht_api.domain.practitioner.repositories import PractitionerRepository
from pht_api.shared.events import EventBus


class PatientMinimalOutput(BaseModel):
    id: str
    given_name: str
    family_name: str
    consent: bool

    @classmethod
    def from_patient(cls, patient: Patient) -> Self:
        return cls(
            id=str(patient.id),
            given_name=patient.given_name.value,
            family_name=patient.family_name.value,
            consent=patient.consent if patient.consent is not None else False,
        )


class PractitionerPatientsListerService:
    __slots__ = ("_patient_repository", "_persona_repository", "_practitioner_repository")

    def __init__(
        self,
        persona_repository: PersonaRepository,
        practitioner_repository: PractitionerRepository,
        patient_repository: PatientRepository,
    ) -> None:
        self._persona_repository = persona_repository
        self._practitioner_repository = practitioner_repository
        self._patient_repository = patient_repository

    async def execute(self, actor_id: PersonaId, practitioner_id: PersonaId) -> list[PatientMinimalOutput]:
        actor = await self._persona_repository.search_by_id(actor_id)
        if not actor:
            raise PersonaNotFoundError.create(actor_id)

        if actor.type is PersonaType.PRACTITIONER and actor.id != practitioner_id:
            raise PersonaReadError.forbidden(practitioner_id)

        practitioner = await self._practitioner_repository.search_by_id(practitioner_id)
        if not practitioner:
            raise PractitionerNotFoundError.create(practitioner_id)

        patients = await self._patient_repository.list_by_ids(list(practitioner.patients_ids))
        return [PatientMinimalOutput.from_patient(p) for p in patients]


class PractitionerGuardService:
    __slots__ = ("_persona_repository", "_practitioner_repository")

    def __init__(
        self,
        persona_repository: PersonaRepository,
        practitioner_repository: PractitionerRepository,
    ) -> None:
        self._persona_repository = persona_repository
        self._practitioner_repository = practitioner_repository

    async def execute(self, actor_id: PersonaId, practitioner_id: PersonaId) -> None:
        if actor_id == practitioner_id:
            practitioner = await self._practitioner_repository.search_by_id(practitioner_id)
            if not practitioner:
                raise PractitionerNotFoundError.create(practitioner_id)
            return

        actor = await self._persona_repository.search_by_id(actor_id)
        if not actor:
            raise PersonaNotFoundError.create(actor_id)

        practitioner = await self._practitioner_repository.search_by_id(practitioner_id)
        if not practitioner:
            raise PractitionerNotFoundError.create(practitioner_id)

        if actor.type is PersonaType.PATIENT:
            if not actor.has_practitioner(practitioner_id):
                raise PersonaReadError.forbidden(practitioner_id)
            return

        if actor.type is PersonaType.PRACTITIONER:
            raise PersonaReadError.forbidden(practitioner_id)


class PractitionerListerService:
    __slots__ = ("_persona_repository", "_practitioner_repository")

    def __init__(
        self,
        persona_repository: PersonaRepository,
        practitioner_repository: PractitionerRepository,
    ) -> None:
        self._persona_repository = persona_repository
        self._practitioner_repository = practitioner_repository

    async def execute(self, actor_id: PersonaId) -> list[PersonaReaderOutput]:
        actor = await self._persona_repository.search_by_id(actor_id)
        if not actor:
            raise PersonaNotFoundError.create(actor_id)

        if actor.type is PersonaType.PATIENT:
            practitioners = await self._practitioner_repository.list_by_ids(
                list(actor.practitioners_ids),
            )
            return [PersonaReaderOutput.from_persona(p) for p in practitioners]

        if actor.type is PersonaType.PRACTITIONER:
            practitioner = await self._practitioner_repository.search_by_id(actor_id)
            if not practitioner:
                raise PractitionerNotFoundError.create(actor_id)
            return [PersonaReaderOutput.from_persona(practitioner)]

        if actor.type is PersonaType.ADMINISTRATOR:
            practitioners = await self._practitioner_repository.list_all()
            return [PersonaReaderOutput.from_persona(p) for p in practitioners]

        return []


class PractitionerReaderService:
    __slots__ = ("_guard", "_practitioner_repository")

    def __init__(
        self,
        guard: PractitionerGuardService,
        practitioner_repository: PractitionerRepository,
    ) -> None:
        self._guard = guard
        self._practitioner_repository = practitioner_repository

    async def execute(self, actor_id: PersonaId, practitioner_id: PersonaId) -> PersonaReaderOutput:
        await self._guard.execute(actor_id=actor_id, practitioner_id=practitioner_id)
        practitioner = await self._practitioner_repository.search_by_id(practitioner_id)
        if not practitioner:
            raise PractitionerNotFoundError.create(practitioner_id)
        return PersonaReaderOutput.from_persona(practitioner)


class PractitionerDeleterService:
    __slots__ = ("_event_bus", "_practitioner_repository")

    def __init__(self, practitioner_repository: PractitionerRepository, event_bus: EventBus) -> None:
        self._practitioner_repository = practitioner_repository
        self._event_bus = event_bus

        self._practitioner_repository = practitioner_repository

    async def execute(self, practitioner_id: PersonaId) -> None:
        practitioner = await self._practitioner_repository.search_by_id(practitioner_id)
        if not practitioner:
            raise PractitionerNotFoundError.create(practitioner_id)

        practitioner.mark_as_deleted()

        await self._practitioner_repository.save(practitioner)

        await self._event_bus.publish(*practitioner.pull_events())
