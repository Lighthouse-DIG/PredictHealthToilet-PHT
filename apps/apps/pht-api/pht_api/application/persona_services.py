from typing import Self

from pydantic import BaseModel

from pht_api.domain.persona.aggregates import Persona
from pht_api.domain.persona.errors import PersonaAlreadyExistsError, PersonaNotFoundError, PersonaReadError
from pht_api.domain.persona.fields import (
    PersonaAddress,
    PersonaBirthDate,
    PersonaExternalId,
    PersonaFamilyName,
    PersonaGender,
    PersonaGivenName,
    PersonaId,
    PersonaType,
    PractitionerTypology,
)
from pht_api.domain.persona.repositories import PersonaRepository
from pht_api.shared.events import EventBus


class PersonaCreatorService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PersonaRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(
        self,
        id_: PersonaId,
        type_: PersonaType,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        practitioner_typology: PractitionerTypology | None,
        external_id: PersonaExternalId | None,
    ) -> None:
        if await self._repository.exists(id_):
            raise PersonaAlreadyExistsError.create(id_)

        persona = Persona.create(
            id_=id_,
            type_=type_,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            practitioner_typology=practitioner_typology,
            external_id=external_id,
        )

        await self._repository.save(persona)

        await self._event_bus.publish(*persona.pull_events())


class PersonaGuardService:
    __slots__ = ("_repository",)

    def __init__(self, repository: PersonaRepository) -> None:
        self._repository = repository

    async def execute(self, actor_id: PersonaId, id_: PersonaId, types: set[PersonaType]) -> None:
        if actor_id == id_:
            return

        actor = await self._repository.search_by_id(actor_id)
        if not actor:
            raise PersonaNotFoundError.create(actor_id)

        if actor.type not in types:
            raise PersonaReadError.forbidden(id_)

        persona = await self._repository.search_by_id(id_)
        if not persona:
            raise PersonaNotFoundError.create(id_)

        if actor.type is PersonaType.PATIENT and persona.type is not PersonaType.PATIENT:
            raise PersonaReadError.forbidden(id_)

        if actor.type is PersonaType.PRACTITIONER and not actor.has_patient(id_):
            raise PersonaReadError.forbidden(id_)


class PersonaReaderAddressOutput(BaseModel):
    use: str
    country: str
    state: str
    city: str
    postal_code: str


class PersonaReaderOutput(BaseModel):
    id: str
    type: str
    given_name: str
    family_name: str
    birth_date: str
    gender: str
    address: PersonaReaderAddressOutput
    patients_ids: list[str]
    practitioners_ids: list[str]
    practitioner_typology: str | None
    consent: bool | None
    external_id: str | None
    created_at: str
    updated_at: str

    @classmethod
    def from_persona(cls, persona: Persona) -> Self:
        return cls(
            id=str(persona.id),
            type=persona.type.value,
            given_name=persona.given_name.value,
            family_name=persona.family_name.value,
            birth_date=persona.birth_date.value.isoformat(),
            gender=persona.gender.value,
            address=PersonaReaderAddressOutput(
                use=persona.address.use,
                country=persona.address.country,
                state=persona.address.state,
                city=persona.address.city.value,
                postal_code=persona.address.postal_code,
            ),
            patients_ids=[str(pid) for pid in persona.patients_ids],
            practitioners_ids=[str(pid) for pid in persona.practitioners_ids],
            practitioner_typology=persona.practitioner_typology.value if persona.practitioner_typology else None,
            consent=persona.consent,
            external_id=str(persona.external_id) if persona.external_id is not None else None,
            created_at=persona.created_at.isoformat(),
            updated_at=persona.updated_at.isoformat(),
        )


class PersonaReaderService:
    __slots__ = ("_repository",)

    def __init__(self, repository: PersonaRepository) -> None:
        self._repository = repository

    async def execute(self, id_: PersonaId) -> PersonaReaderOutput:
        persona = await self._repository.search_by_id(id_)
        if not persona:
            raise PersonaNotFoundError.create(id_)

        return PersonaReaderOutput.from_persona(persona)


class PersonaListerService:
    __slots__ = ("_repository",)

    def __init__(self, repository: PersonaRepository) -> None:
        self._repository = repository

    async def execute(self) -> list[PersonaReaderOutput]:
        personas = await self._repository.list_all()

        return [PersonaReaderOutput.from_persona(p) for p in personas]


class PersonaUpdaterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PersonaRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(
        self,
        id_: PersonaId,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        practitioner_typology: PractitionerTypology | None,
        external_id: PersonaExternalId | None,
    ) -> None:
        persona = await self._repository.search_by_id(id_)
        if not persona:
            raise PersonaNotFoundError.create(id_)

        persona.update(
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            practitioner_typology=practitioner_typology,
            external_id=external_id,
        )

        await self._repository.save(persona)

        await self._event_bus.publish(*persona.pull_events())


class PersonaConsentAcceptorService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PersonaRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, actor_id: PersonaId, persona_id: PersonaId) -> None:
        actor = await self._repository.search_by_id(actor_id)
        if not actor:
            raise PersonaNotFoundError.create(actor_id)

        persona = await self._repository.search_by_id(persona_id)
        if not persona:
            raise PersonaNotFoundError.create(persona_id)

        if persona.type not in (PersonaType.PATIENT, PersonaType.PRACTITIONER):
            raise PersonaReadError.forbidden(persona_id)

        if actor.type is PersonaType.PATIENT and actor_id != persona_id:
            raise PersonaReadError.forbidden(persona_id)

        if persona.type is PersonaType.PATIENT and actor_id != persona_id:
            raise PersonaReadError.forbidden(persona_id)

        if persona.type is PersonaType.PRACTITIONER and actor.type is PersonaType.PRACTITIONER and actor_id != persona_id:
            raise PersonaReadError.forbidden(persona_id)

        persona.accept_consent()

        await self._repository.save(persona)

        await self._event_bus.publish(*persona.pull_events())


class PersonaDeleterService:
    __slots__ = ("_event_bus", "_repository")

    def __init__(self, repository: PersonaRepository, event_bus: EventBus) -> None:
        self._repository = repository
        self._event_bus = event_bus

    async def execute(self, id_: PersonaId) -> None:
        persona = await self._repository.search_by_id(id_)
        if not persona:
            raise PersonaNotFoundError.create(id_)

        persona.mark_as_deleted()

        await self._repository.save(persona)

        await self._event_bus.publish(*persona.pull_events())
