import pytest

from pht_api.domain.persona.aggregates import Persona
from pht_api.domain.persona.errors import (
    PersonaPractitionerTypologyNotAllowedError,
    PersonaPractitionerTypologyRequiredError,
    PractitionerAlreadyAssignedError,
    PractitionerNotAssignedError,
)
from pht_api.domain.persona.events import (
    PersonaUpdatedEvent,
    PractitionerAssignedToPatientEvent,
    PractitionerUnassignedFromPatientEvent,
)
from pht_api.domain.persona.fields import PersonaType, PractitionerTypology
from pht_api.shared.timestamps import now_utc
from tests.fixtures.persona_fields_mother import (
    PersonaAddressMother,
    PersonaBirthDateMother,
    PersonaFamilyNameMother,
    PersonaGenderMother,
    PersonaGivenNameMother,
    PersonaIdMother,
    PersonaMother,
    PractitionerTypologyMother,
)


class TestPersona:
    def test_create_patient(self) -> None:
        persona_id = PersonaIdMother.random()
        given_name = PersonaGivenNameMother.random()
        family_name = PersonaFamilyNameMother.random()
        birth_date = PersonaBirthDateMother.random()
        gender = PersonaGenderMother.random()
        address = PersonaAddressMother.random()

        before_creation = now_utc()
        persona = PersonaMother.create(
            id_=persona_id,
            type_=PersonaType.PATIENT,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            practitioner_typology=None,
        )
        after_creation = now_utc()

        assert persona.id == persona_id
        assert persona.type == PersonaType.PATIENT
        assert persona.given_name == given_name
        assert persona.family_name == family_name
        assert persona.birth_date == birth_date
        assert persona.gender == gender
        assert persona.address == address
        assert persona.practitioner_typology is None
        assert persona.patients_ids == set()
        assert persona.practitioners_ids == set()
        assert persona.created_at >= before_creation
        assert persona.created_at <= after_creation
        assert persona.updated_at == persona.created_at
        assert persona.deleted_at is None
        assert persona.is_active is True
        assert persona.is_patient is True
        assert persona.is_practitioner is False
        assert persona.is_administrator is False

    def test_create_practitioner_with_typology(self) -> None:
        persona_id = PersonaIdMother.random()
        typology = PractitionerTypologyMother.create(PractitionerTypology.DOCTOR)

        persona = PersonaMother.create(
            id_=persona_id,
            type_=PersonaType.PRACTITIONER,
            practitioner_typology=typology,
        )

        assert persona.id == persona_id
        assert persona.type == PersonaType.PRACTITIONER
        assert persona.practitioner_typology == typology
        assert persona.is_practitioner is True
        assert persona.is_patient is False
        assert persona.is_administrator is False

    def test_create_administrator(self) -> None:
        persona = PersonaMother.create(type_=PersonaType.ADMINISTRATOR, practitioner_typology=None)

        assert persona.type == PersonaType.ADMINISTRATOR
        assert persona.practitioner_typology is None
        assert persona.is_administrator is True

    def test_create_raises_when_practitioner_without_typology(self) -> None:
        persona_id = PersonaIdMother.random()

        with pytest.raises(PersonaPractitionerTypologyRequiredError) as exc_info:
            Persona.create(
                id_=persona_id,
                type_=PersonaType.PRACTITIONER,
                given_name=PersonaGivenNameMother.random(),
                family_name=PersonaFamilyNameMother.random(),
                birth_date=PersonaBirthDateMother.random(),
                gender=PersonaGenderMother.random(),
                address=PersonaAddressMother.random(),
                practitioner_typology=None,
                consent=True,
            )

        assert str(persona_id) in str(exc_info.value)

    def test_create_raises_when_patient_with_typology(self) -> None:
        persona_id = PersonaIdMother.random()
        typology = PractitionerTypologyMother.create(PractitionerTypology.NURSE)

        with pytest.raises(PersonaPractitionerTypologyNotAllowedError) as exc_info:
            Persona.create(
                id_=persona_id,
                type_=PersonaType.PATIENT,
                given_name=PersonaGivenNameMother.random(),
                family_name=PersonaFamilyNameMother.random(),
                birth_date=PersonaBirthDateMother.random(),
                gender=PersonaGenderMother.random(),
                address=PersonaAddressMother.random(),
                practitioner_typology=typology,
                consent=None,
            )

        assert str(persona_id) in str(exc_info.value)

    def test_create_raises_when_administrator_with_typology(self) -> None:
        persona_id = PersonaIdMother.random()
        typology = PractitionerTypologyMother.create(PractitionerTypology.DOCTOR)

        with pytest.raises(PersonaPractitionerTypologyNotAllowedError) as exc_info:
            Persona.create(
                id_=persona_id,
                type_=PersonaType.ADMINISTRATOR,
                given_name=PersonaGivenNameMother.random(),
                family_name=PersonaFamilyNameMother.random(),
                birth_date=PersonaBirthDateMother.random(),
                gender=PersonaGenderMother.random(),
                address=PersonaAddressMother.random(),
                practitioner_typology=typology,
                consent=None,
            )

        assert str(persona_id) in str(exc_info.value)

    def test_update(self) -> None:
        persona = PersonaMother.create(type_=PersonaType.PATIENT)
        persona.pull_events()

        new_given_name = PersonaGivenNameMother.create("Updated")
        new_family_name = PersonaFamilyNameMother.create("Name")
        new_birth_date = PersonaBirthDateMother.random()
        new_gender = PersonaGenderMother.random()
        new_address = PersonaAddressMother.create(city="081")

        persona.update(
            given_name=new_given_name,
            family_name=new_family_name,
            birth_date=new_birth_date,
            gender=new_gender,
            address=new_address,
            practitioner_typology=None,
            external_id=None,
        )

        assert persona.given_name == new_given_name
        assert persona.family_name == new_family_name
        assert persona.birth_date == new_birth_date
        assert persona.gender == new_gender
        assert persona.address == new_address

        events = persona.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], PersonaUpdatedEvent)
        assert events[0].type == "pht.personas.updated"

    def test_has_patient_returns_true_when_patient_in_list(self) -> None:
        patient_id = PersonaIdMother.random()
        practitioner = PersonaMother.practitioner_with_patient(patient_id)

        assert practitioner.has_patient(patient_id) is True

    def test_has_patient_returns_false_when_patient_not_in_list(self) -> None:
        practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        other_id = PersonaIdMother.random()

        assert practitioner.has_patient(other_id) is False

    def test_assign_practitioner_adds_to_list_and_updates_timestamp(self) -> None:
        patient = PersonaMother.create(type_=PersonaType.PATIENT, consent=True)
        practitioner_id = PersonaIdMother.random()
        patient.pull_events()

        patient.assign_practitioner(practitioner_id)

        assert practitioner_id in patient.practitioners_ids
        assert patient.updated_at >= patient.created_at

        events = patient.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], PractitionerAssignedToPatientEvent)
        assert events[0].type == "pht.personas.practitioner_assigned"
        assert events[0].attributes["patient_id"] == str(patient.id)
        assert events[0].attributes["practitioner_id"] == str(practitioner_id)
        assert "updated_at" in events[0].attributes

    def test_assign_practitioner_raises_when_already_assigned(self) -> None:
        patient = PersonaMother.create(type_=PersonaType.PATIENT, consent=True)
        practitioner_id = PersonaIdMother.random()
        patient._practitioners_ids = {practitioner_id}
        patient.pull_events()

        with pytest.raises(PractitionerAlreadyAssignedError) as exc_info:
            patient.assign_practitioner(practitioner_id)

        assert str(patient.id) in str(exc_info.value)
        assert str(practitioner_id) in str(exc_info.value)
        assert len(patient.pull_events()) == 0  # no event recorded when raising

    def test_unassign_practitioner_removes_from_list(self) -> None:
        patient = PersonaMother.create(type_=PersonaType.PATIENT, consent=True)
        practitioner_id = PersonaIdMother.random()
        patient._practitioners_ids = {practitioner_id}
        patient.pull_events()

        patient.unassign_practitioner(practitioner_id)

        assert practitioner_id not in patient.practitioners_ids

        events = patient.pull_events()
        assert len(events) == 1
        assert isinstance(events[0], PractitionerUnassignedFromPatientEvent)
        assert events[0].type == "pht.personas.practitioner_unassigned"
        assert events[0].attributes["patient_id"] == str(patient.id)
        assert events[0].attributes["practitioner_id"] == str(practitioner_id)
        assert "updated_at" in events[0].attributes

    def test_unassign_practitioner_raises_when_not_assigned(self) -> None:
        patient = PersonaMother.create(type_=PersonaType.PATIENT, consent=True)
        practitioner_id = PersonaIdMother.random()
        patient.pull_events()

        with pytest.raises(PractitionerNotAssignedError) as exc_info:
            patient.unassign_practitioner(practitioner_id)

        assert str(patient.id) in str(exc_info.value)
        assert str(practitioner_id) in str(exc_info.value)
        assert len(patient.pull_events()) == 0  # no event recorded when raising

    def test_assign_patient_adds_to_list(self) -> None:
        practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        patient_id = PersonaIdMother.random()
        practitioner.pull_events()

        practitioner.assign_patient(patient_id)

        assert patient_id in practitioner.patients_ids

    def test_assign_patient_raises_when_already_assigned(self) -> None:
        practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        patient_id = PersonaIdMother.random()
        practitioner._patients_ids = {patient_id}
        practitioner.pull_events()

        with pytest.raises(PractitionerAlreadyAssignedError):
            practitioner.assign_patient(patient_id)

    def test_unassign_patient_raises_when_not_assigned(self) -> None:
        practitioner = PersonaMother.create(type_=PersonaType.PRACTITIONER)
        patient_id = PersonaIdMother.random()
        practitioner.pull_events()

        with pytest.raises(PractitionerNotAssignedError):
            practitioner.unassign_patient(patient_id)
