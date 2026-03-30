from unittest.mock import AsyncMock, MagicMock

import pytest

from pht_api.application.persona_services import (
    PersonaConsentAcceptorService,
    PersonaCreatorService,
    PersonaDeleterService,
    PersonaGuardService,
    PersonaListerService,
    PersonaUpdaterService,
)
from pht_api.domain.persona.errors import PersonaAlreadyExistsError, PersonaNotFoundError, PersonaReadError
from pht_api.domain.persona.fields import PersonaType
from pht_api.domain.persona.repositories import PersonaRepository
from pht_api.shared.events import EventBus
from tests.fixtures.persona_fields_mother import (
    PersonaAddressMother,
    PersonaBirthDateMother,
    PersonaExternalIdMother,
    PersonaFamilyNameMother,
    PersonaGenderMother,
    PersonaGivenNameMother,
    PersonaIdMother,
    PersonaMother,
    PractitionerTypologyMother,
)


class TestPersonaCreatorService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PersonaRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PersonaCreatorService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_creates_persona_successfully(self) -> None:
        persona_id = PersonaIdMother.random()
        given_name = PersonaGivenNameMother.random()
        family_name = PersonaFamilyNameMother.random()
        birth_date = PersonaBirthDateMother.random()
        gender = PersonaGenderMother.random()
        address = PersonaAddressMother.random()

        self._repository.exists = AsyncMock(return_value=False)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            id_=persona_id,
            type_=PersonaType.PATIENT,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            practitioner_typology=None,
            external_id=PersonaExternalIdMother.random(),
        )

        self._repository.exists.assert_called_once_with(persona_id)
        self._repository.save.assert_called_once()
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) == 1
        assert call_args[0][0].type == "pht.personas.created"

    async def test_execute_raises_error_when_persona_exists(self) -> None:
        persona_id = PersonaIdMother.random()

        self._repository.exists = AsyncMock(return_value=True)

        with pytest.raises(PersonaAlreadyExistsError) as exc_info:
            await self._service.execute(
                id_=persona_id,
                type_=PersonaType.PATIENT,
                given_name=PersonaGivenNameMother.random(),
                family_name=PersonaFamilyNameMother.random(),
                birth_date=PersonaBirthDateMother.random(),
                gender=PersonaGenderMother.random(),
                address=PersonaAddressMother.random(),
                practitioner_typology=None,
                external_id=None,
            )

        assert str(persona_id) in str(exc_info.value)
        self._repository.exists.assert_called_once_with(persona_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()

    async def test_execute_saves_and_publishes_events(self) -> None:
        persona_id = PersonaIdMother.random()

        self._repository.exists = AsyncMock(return_value=False)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            id_=persona_id,
            type_=PersonaType.PRACTITIONER,
            given_name=PersonaGivenNameMother.random(),
            family_name=PersonaFamilyNameMother.random(),
            birth_date=PersonaBirthDateMother.random(),
            gender=PersonaGenderMother.random(),
            address=PersonaAddressMother.random(),
            practitioner_typology=PractitionerTypologyMother.random(),
            external_id=None,
        )

        self._repository.save.assert_called_once()
        saved_persona = self._repository.save.call_args[0][0]
        assert saved_persona.id == persona_id
        assert saved_persona.type == PersonaType.PRACTITIONER
        self._event_bus.publish.assert_called_once()


class TestPersonaUpdaterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PersonaRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PersonaUpdaterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_updates_persona_successfully(self) -> None:
        persona = PersonaMother.create(type_=PersonaType.PATIENT)
        persona.pull_events()
        new_given_name = PersonaGivenNameMother.create("Updated")
        new_family_name = PersonaFamilyNameMother.create("Name")
        new_birth_date = PersonaBirthDateMother.random()
        new_gender = PersonaGenderMother.random()
        new_address = PersonaAddressMother.random()

        self._repository.search_by_id = AsyncMock(return_value=persona)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(
            id_=persona.id,
            given_name=new_given_name,
            family_name=new_family_name,
            birth_date=new_birth_date,
            gender=new_gender,
            address=new_address,
            practitioner_typology=None,
            external_id=None,
        )

        self._repository.search_by_id.assert_called_once_with(persona.id)
        self._repository.save.assert_called_once()
        saved_persona = self._repository.save.call_args[0][0]
        assert saved_persona.given_name == new_given_name
        assert saved_persona.family_name == new_family_name
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args
        assert len(call_args[0]) == 1
        assert call_args[0][0].type == "pht.personas.updated"

    async def test_execute_raises_when_persona_not_found(self) -> None:
        persona_id = PersonaIdMother.random()

        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(
                id_=persona_id,
                given_name=PersonaGivenNameMother.random(),
                family_name=PersonaFamilyNameMother.random(),
                birth_date=PersonaBirthDateMother.random(),
                gender=PersonaGenderMother.random(),
                address=PersonaAddressMother.random(),
                practitioner_typology=None,
                external_id=None,
            )

        assert str(persona_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(persona_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()


class TestPersonaGuardService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PersonaRepository)
        self._service = PersonaGuardService(repository=self._repository)

    async def test_execute_returns_early_when_actor_is_same_as_persona(self) -> None:
        persona_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock()

        await self._service.execute(actor_id=persona_id, id_=persona_id, types=PersonaType.all())

        self._repository.search_by_id.assert_not_called()

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_id = PersonaIdMother.random()
        persona_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(
                actor_id=actor_id,
                id_=persona_id,
                types=PersonaType.all(),
            )

        assert str(actor_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(actor_id)

    async def test_execute_raises_when_actor_type_not_in_types(self) -> None:
        actor = PersonaMother.create(type_=PersonaType.PATIENT)
        actor.pull_events()
        persona_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=actor)

        with pytest.raises(PersonaReadError) as exc_info:
            await self._service.execute(
                actor_id=actor.id,
                id_=persona_id,
                types={PersonaType.ADMINISTRATOR, PersonaType.PRACTITIONER},
            )

        assert str(persona_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(actor.id)

    async def test_execute_raises_when_persona_not_found(self) -> None:
        actor = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        actor.pull_events()
        persona_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(side_effect=[actor, None])

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(
                actor_id=actor.id,
                id_=persona_id,
                types=PersonaType.all(),
            )

        assert str(persona_id) in str(exc_info.value)
        self._repository.search_by_id.assert_any_call(actor.id)
        self._repository.search_by_id.assert_any_call(persona_id)

    async def test_execute_raises_when_patient_tries_to_read_non_patient(self) -> None:
        patient_actor = PersonaMother.create(type_=PersonaType.PATIENT)
        patient_actor.pull_events()
        other_persona = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        other_persona.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[patient_actor, other_persona])

        with pytest.raises(PersonaReadError) as exc_info:
            await self._service.execute(
                actor_id=patient_actor.id,
                id_=other_persona.id,
                types=PersonaType.all(),
            )

        assert str(other_persona.id) in str(exc_info.value)

    async def test_execute_raises_when_practitioner_tries_to_read_unassigned_patient(self) -> None:
        practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        practitioner.pull_events()
        patient_id = PersonaIdMother.random()
        patient = PersonaMother.create(type_=PersonaType.PATIENT, id_=patient_id)
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[practitioner, patient])

        with pytest.raises(PersonaReadError) as exc_info:
            await self._service.execute(
                actor_id=practitioner.id,
                id_=patient.id,
                types=PersonaType.all(),
            )

        assert str(patient.id) in str(exc_info.value)

    async def test_execute_succeeds_when_administrator_reads_any_persona(self) -> None:
        administrator = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        administrator.pull_events()
        persona = PersonaMother.create(type_=PersonaType.PATIENT)
        persona.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[administrator, persona])

        await self._service.execute(
            actor_id=administrator.id,
            id_=persona.id,
            types=PersonaType.all(),
        )

        self._repository.search_by_id.assert_any_call(administrator.id)
        self._repository.search_by_id.assert_any_call(persona.id)

    async def test_execute_succeeds_when_practitioner_reads_assigned_patient(self) -> None:
        patient = PersonaMother.create(type_=PersonaType.PATIENT)
        practitioner = PersonaMother.practitioner_with_patient(patient.id)
        patient.pull_events()
        practitioner.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[practitioner, patient])

        await self._service.execute(
            actor_id=practitioner.id,
            id_=patient.id,
            types=PersonaType.all(),
        )

        self._repository.search_by_id.assert_any_call(practitioner.id)
        self._repository.search_by_id.assert_any_call(patient.id)


class TestPersonaListerService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PersonaRepository)
        self._service = PersonaListerService(repository=self._repository)

    async def test_execute_returns_empty_list_when_no_personas(self) -> None:
        self._repository.list_all = AsyncMock(return_value=[])

        result = await self._service.execute()

        self._repository.list_all.assert_called_once()
        assert result == []

    async def test_execute_returns_persona_reader_outputs(self) -> None:
        persona1 = PersonaMother.create(type_=PersonaType.PATIENT)
        persona2 = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        persona1.pull_events()
        persona2.pull_events()
        self._repository.list_all = AsyncMock(return_value=[persona1, persona2])

        result = await self._service.execute()

        self._repository.list_all.assert_called_once()
        assert len(result) == 2
        assert result[0].id == str(persona1.id)
        assert result[0].type == "patient"
        assert result[1].id == str(persona2.id)
        assert result[1].type == "administrator"


class TestPersonaDeleterService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PersonaRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PersonaDeleterService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_soft_deletes_and_saves_and_publishes(self) -> None:
        persona = PersonaMother.create(type_=PersonaType.PATIENT)
        persona.pull_events()
        self._repository.search_by_id = AsyncMock(return_value=persona)
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(id_=persona.id)

        self._repository.search_by_id.assert_called_once_with(persona.id)
        self._repository.save.assert_called_once()
        saved_persona = self._repository.save.call_args[0][0]
        assert saved_persona.deleted_at is not None
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert len(call_args) > 0
        assert any(e.type == "pht.personas.deleted" for e in call_args)

    async def test_execute_raises_when_persona_not_found(self) -> None:
        persona_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(id_=persona_id)

        assert str(persona_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(persona_id)
        self._repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()


class TestPersonaConsentAcceptorService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=PersonaRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PersonaConsentAcceptorService(
            repository=self._repository,
            event_bus=self._event_bus,
        )

    async def test_execute_accepts_consent_when_actor_is_admin_and_target_is_practitioner(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        admin.pull_events()
        practitioner.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[admin, practitioner])
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(actor_id=admin.id, persona_id=practitioner.id)

        self._repository.search_by_id.assert_any_call(admin.id)
        self._repository.search_by_id.assert_any_call(practitioner.id)
        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.consent is True
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert any(e.type == "pht.personas.consent_accepted" for e in call_args)

    async def test_execute_accepts_consent_when_practitioner_accepts_own(self) -> None:
        practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        practitioner.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[practitioner, practitioner])
        self._repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(actor_id=practitioner.id, persona_id=practitioner.id)

        self._repository.save.assert_called_once()
        saved = self._repository.save.call_args[0][0]
        assert saved.consent is True
        self._event_bus.publish.assert_called_once()

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_id = PersonaIdMother.random()
        persona_id = PersonaIdMother.random()
        self._repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(actor_id=actor_id, persona_id=persona_id)

        assert str(actor_id) in str(exc_info.value)
        self._repository.search_by_id.assert_called_once_with(actor_id)
        self._repository.save.assert_not_called()

    async def test_execute_raises_when_persona_not_found(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        persona_id = PersonaIdMother.random()
        admin.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[admin, None])

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(actor_id=admin.id, persona_id=persona_id)

        assert str(persona_id) in str(exc_info.value)
        self._repository.save.assert_not_called()

    async def test_execute_raises_forbidden_when_target_is_not_practitioner(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        patient = PersonaMother.create(type_=PersonaType.PATIENT)
        admin.pull_events()
        patient.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[admin, patient])

        with pytest.raises(PersonaReadError) as exc_info:
            await self._service.execute(actor_id=admin.id, persona_id=patient.id)

        assert str(patient.id) in str(exc_info.value)
        self._repository.save.assert_not_called()

    async def test_execute_raises_forbidden_when_practitioner_tries_another_practitioner(self) -> None:
        practitioner_actor = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        other_practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        practitioner_actor.pull_events()
        other_practitioner.pull_events()
        self._repository.search_by_id = AsyncMock(side_effect=[practitioner_actor, other_practitioner])

        with pytest.raises(PersonaReadError) as exc_info:
            await self._service.execute(
                actor_id=practitioner_actor.id,
                persona_id=other_practitioner.id,
            )

        assert str(other_practitioner.id) in str(exc_info.value)
        self._repository.save.assert_not_called()
