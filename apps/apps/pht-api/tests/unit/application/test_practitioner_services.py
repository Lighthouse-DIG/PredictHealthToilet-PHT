from unittest.mock import AsyncMock, MagicMock

import pytest

from pht_api.application.practitioner_services import (
    PractitionerDeleterService,
    PractitionerGuardService,
    PractitionerListerService,
    PractitionerPatientsListerService,
    PractitionerReaderService,
)
from pht_api.domain.patient.repositories import PatientRepository
from pht_api.domain.persona.errors import PersonaNotFoundError, PersonaReadError
from pht_api.domain.persona.fields import PersonaType
from pht_api.domain.persona.repositories import PersonaRepository
from pht_api.domain.practitioner.aggregates import Practitioner
from pht_api.domain.practitioner.errors import PractitionerNotFoundError
from pht_api.domain.practitioner.repositories import PractitionerRepository
from pht_api.shared.events import EventBus
from tests.fixtures.patient_fields_mother import PatientMother
from tests.fixtures.persona_fields_mother import (
    PersonaIdMother,
    PersonaMother,
)


class TestPractitionerGuardService:
    def setup_method(self) -> None:
        self._persona_repository = MagicMock(spec=PersonaRepository)
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._service = PractitionerGuardService(
            persona_repository=self._persona_repository,
            practitioner_repository=self._practitioner_repository,
        )

    async def test_execute_returns_when_actor_is_same_as_practitioner(self) -> None:
        practitioner_id = PersonaIdMother.random()
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER, id_=practitioner_id),
        )
        practitioner.pull_events()
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        await self._service.execute(actor_id=practitioner_id, practitioner_id=practitioner_id)

        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner_id)
        self._persona_repository.search_by_id.assert_not_called()

    async def test_execute_raises_when_self_view_but_practitioner_not_found(self) -> None:
        practitioner_id = PersonaIdMother.random()
        self._practitioner_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PractitionerNotFoundError) as exc_info:
            await self._service.execute(actor_id=practitioner_id, practitioner_id=practitioner_id)

        assert str(practitioner_id) in str(exc_info.value)

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_id = PersonaIdMother.random()
        practitioner_id = PersonaIdMother.random()
        self._persona_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(actor_id=actor_id, practitioner_id=practitioner_id)

        assert str(actor_id) in str(exc_info.value)
        self._persona_repository.search_by_id.assert_called_once_with(actor_id)

    async def test_execute_raises_when_practitioner_not_found(self) -> None:
        actor = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        actor.pull_events()
        practitioner_id = PersonaIdMother.random()
        self._persona_repository.search_by_id = AsyncMock(return_value=actor)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PractitionerNotFoundError) as exc_info:
            await self._service.execute(actor_id=actor.id, practitioner_id=practitioner_id)

        assert str(practitioner_id) in str(exc_info.value)

    async def test_execute_raises_when_patient_views_unassigned_practitioner(self) -> None:
        patient = PersonaMother.create(type_=PersonaType.PATIENT)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient.pull_events()
        practitioner.pull_events()
        patient._practitioners_ids = set()
        self._persona_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        with pytest.raises(PersonaReadError) as exc_info:
            await self._service.execute(actor_id=patient.id, practitioner_id=practitioner.id)

        assert str(practitioner.id) in str(exc_info.value)

    async def test_execute_succeeds_when_patient_views_assigned_practitioner(self) -> None:
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        practitioner.pull_events()
        patient = PersonaMother.create(type_=PersonaType.PATIENT)
        patient.pull_events()
        patient._practitioners_ids = {practitioner.id}
        self._persona_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        await self._service.execute(actor_id=patient.id, practitioner_id=practitioner.id)

        self._persona_repository.search_by_id.assert_called_once_with(patient.id)
        self._practitioner_repository.search_by_id.assert_any_call(practitioner.id)

    async def test_execute_raises_when_practitioner_views_other_practitioner(self) -> None:
        actor = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        other = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        actor.pull_events()
        other.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=actor)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=other)

        with pytest.raises(PersonaReadError) as exc_info:
            await self._service.execute(actor_id=actor.id, practitioner_id=other.id)

        assert str(other.id) in str(exc_info.value)

    async def test_execute_succeeds_when_administrator_views_any_practitioner(self) -> None:
        administrator = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        administrator.pull_events()
        practitioner.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=administrator)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        await self._service.execute(actor_id=administrator.id, practitioner_id=practitioner.id)

        self._persona_repository.search_by_id.assert_called_once_with(administrator.id)
        self._practitioner_repository.search_by_id.assert_any_call(practitioner.id)


class TestPractitionerListerService:
    def setup_method(self) -> None:
        self._persona_repository = MagicMock(spec=PersonaRepository)
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._service = PractitionerListerService(
            persona_repository=self._persona_repository,
            practitioner_repository=self._practitioner_repository,
        )

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_id = PersonaIdMother.random()
        self._persona_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(actor_id=actor_id)

        assert str(actor_id) in str(exc_info.value)
        self._persona_repository.search_by_id.assert_called_once_with(actor_id)

    async def test_execute_returns_assigned_practitioners_when_actor_is_patient(self) -> None:
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        practitioner.pull_events()
        patient = PersonaMother.create(type_=PersonaType.PATIENT)
        patient.pull_events()
        patient._practitioners_ids = {practitioner.id}
        self._persona_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.list_by_ids = AsyncMock(return_value=[practitioner])

        result = await self._service.execute(actor_id=patient.id)

        self._persona_repository.search_by_id.assert_called_once_with(patient.id)
        self._practitioner_repository.list_by_ids.assert_called_once()
        ids_arg = self._practitioner_repository.list_by_ids.call_args[0][0]
        assert set(ids_arg) == {practitioner.id}
        assert len(result) == 1
        assert result[0].id == str(practitioner.id)
        assert result[0].type == "practitioner"

    async def test_execute_returns_empty_list_when_patient_has_no_practitioners(self) -> None:
        patient = PersonaMother.create(type_=PersonaType.PATIENT)
        patient.pull_events()
        patient._practitioners_ids = set()
        self._persona_repository.search_by_id = AsyncMock(return_value=patient)
        self._practitioner_repository.list_by_ids = AsyncMock(return_value=[])

        result = await self._service.execute(actor_id=patient.id)

        assert result == []
        self._practitioner_repository.list_by_ids.assert_called_once_with([])

    async def test_execute_returns_self_when_actor_is_practitioner(self) -> None:
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        practitioner.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=practitioner)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        result = await self._service.execute(actor_id=practitioner.id)

        self._persona_repository.search_by_id.assert_called_once_with(practitioner.id)
        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner.id)
        assert len(result) == 1
        assert result[0].id == str(practitioner.id)
        assert result[0].type == "practitioner"

    async def test_execute_returns_all_practitioners_when_actor_is_administrator(self) -> None:
        practitioner1 = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        practitioner2 = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        practitioner1.pull_events()
        practitioner2.pull_events()
        administrator = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        administrator.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=administrator)
        self._practitioner_repository.list_all = AsyncMock(
            return_value=[practitioner1, practitioner2],
        )

        result = await self._service.execute(actor_id=administrator.id)

        self._persona_repository.search_by_id.assert_called_once_with(administrator.id)
        self._practitioner_repository.list_all.assert_called_once()
        assert len(result) == 2
        assert result[0].id == str(practitioner1.id)
        assert result[1].id == str(practitioner2.id)


class TestPractitionerReaderService:
    def setup_method(self) -> None:
        self._guard = MagicMock(spec=PractitionerGuardService)
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._service = PractitionerReaderService(
            guard=self._guard,
            practitioner_repository=self._practitioner_repository,
        )

    async def test_execute_calls_guard_then_returns_practitioner_output(self) -> None:
        actor_id = PersonaIdMother.random()
        practitioner_id = PersonaIdMother.random()
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER, id_=practitioner_id),
        )
        practitioner.pull_events()
        self._guard.execute = AsyncMock()
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        result = await self._service.execute(
            actor_id=actor_id,
            practitioner_id=practitioner_id,
        )

        self._guard.execute.assert_called_once_with(
            actor_id=actor_id,
            practitioner_id=practitioner_id,
        )
        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner_id)
        assert result.id == str(practitioner.id)
        assert result.type == "practitioner"

    async def test_execute_raises_when_practitioner_not_found_after_guard(self) -> None:
        actor_id = PersonaIdMother.random()
        practitioner_id = PersonaIdMother.random()
        self._guard.execute = AsyncMock()
        self._practitioner_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PractitionerNotFoundError) as exc_info:
            await self._service.execute(
                actor_id=actor_id,
                practitioner_id=practitioner_id,
            )

        assert str(practitioner_id) in str(exc_info.value)
        self._guard.execute.assert_called_once_with(
            actor_id=actor_id,
            practitioner_id=practitioner_id,
        )
        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner_id)


class TestPractitionerPatientsListerService:
    def setup_method(self) -> None:
        self._persona_repository = MagicMock(spec=PersonaRepository)
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._patient_repository = MagicMock(spec=PatientRepository)
        self._service = PractitionerPatientsListerService(
            persona_repository=self._persona_repository,
            practitioner_repository=self._practitioner_repository,
            patient_repository=self._patient_repository,
        )

    async def test_execute_returns_patients_when_actor_is_admin(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient = PatientMother.create(daily_profile=None, history=None)
        admin.pull_events()
        practitioner._patients_ids = {patient.id}
        practitioner.pull_events()
        patient.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=admin)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)
        self._patient_repository.list_by_ids = AsyncMock(return_value=[patient])

        result = await self._service.execute(
            actor_id=admin.id,
            practitioner_id=practitioner.id,
        )

        assert len(result) == 1
        assert result[0].id == str(patient.id)
        assert result[0].given_name == patient.given_name.value
        assert result[0].family_name == patient.family_name.value

    async def test_execute_returns_patients_when_practitioner_requests_self(self) -> None:
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        patient = PatientMother.create(daily_profile=None, history=None)
        practitioner._patients_ids = {patient.id}
        practitioner.pull_events()
        patient.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=practitioner)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)
        self._patient_repository.list_by_ids = AsyncMock(return_value=[patient])

        result = await self._service.execute(
            actor_id=practitioner.id,
            practitioner_id=practitioner.id,
        )

        assert len(result) == 1
        assert result[0].id == str(patient.id)

    async def test_execute_raises_when_practitioner_requests_another_practitioner(self) -> None:
        practitioner_actor = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        other_practitioner_id = PersonaIdMother.random()
        practitioner_actor.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=practitioner_actor)

        with pytest.raises(PersonaReadError):
            await self._service.execute(
                actor_id=practitioner_actor.id,
                practitioner_id=other_practitioner_id,
            )

        self._practitioner_repository.search_by_id.assert_not_called()

    async def test_execute_raises_when_actor_not_found(self) -> None:
        actor_id = PersonaIdMother.random()
        practitioner_id = PersonaIdMother.random()
        self._persona_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PersonaNotFoundError) as exc_info:
            await self._service.execute(actor_id=actor_id, practitioner_id=practitioner_id)

        assert str(actor_id) in str(exc_info.value)

    async def test_execute_raises_when_practitioner_not_found(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        practitioner_id = PersonaIdMother.random()
        admin.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=admin)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PractitionerNotFoundError) as exc_info:
            await self._service.execute(actor_id=admin.id, practitioner_id=practitioner_id)

        assert str(practitioner_id) in str(exc_info.value)

    async def test_execute_returns_empty_when_practitioner_has_no_patients(self) -> None:
        admin = PersonaMother.create(type_=PersonaType.ADMINISTRATOR)
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        practitioner._patients_ids = set()
        admin.pull_events()
        practitioner.pull_events()
        self._persona_repository.search_by_id = AsyncMock(return_value=admin)
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)

        result = await self._service.execute(actor_id=admin.id, practitioner_id=practitioner.id)

        assert result == []


class TestPractitionerDeleterService:
    def setup_method(self) -> None:
        self._practitioner_repository = MagicMock(spec=PractitionerRepository)
        self._event_bus = MagicMock(spec=EventBus)
        self._service = PractitionerDeleterService(
            practitioner_repository=self._practitioner_repository,
            event_bus=self._event_bus,
        )

    async def test_execute_soft_deletes_and_saves_and_publishes(self) -> None:
        practitioner = Practitioner.from_persona(
            PersonaMother.create(type_=PersonaType.PRACTITIONER),
        )
        practitioner.pull_events()
        self._practitioner_repository.search_by_id = AsyncMock(return_value=practitioner)
        self._practitioner_repository.save = AsyncMock()
        self._event_bus.publish = AsyncMock()

        await self._service.execute(practitioner_id=practitioner.id)

        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner.id)
        self._practitioner_repository.save.assert_called_once()
        saved = self._practitioner_repository.save.call_args[0][0]
        assert saved.deleted_at is not None
        self._event_bus.publish.assert_called_once()
        call_args = self._event_bus.publish.call_args[0]
        assert len(call_args) > 0
        assert any(e.type == "pht.personas.deleted" for e in call_args)

    async def test_execute_raises_when_practitioner_not_found(self) -> None:
        practitioner_id = PersonaIdMother.random()
        self._practitioner_repository.search_by_id = AsyncMock(return_value=None)

        with pytest.raises(PractitionerNotFoundError) as exc_info:
            await self._service.execute(practitioner_id=practitioner_id)

        assert str(practitioner_id) in str(exc_info.value)
        self._practitioner_repository.search_by_id.assert_called_once_with(practitioner_id)
        self._practitioner_repository.save.assert_not_called()
        self._event_bus.publish.assert_not_called()
