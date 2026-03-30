from datetime import date

from pht_api.domain.persona.events import PersonaCreatedEvent, PersonaUpdatedEvent
from pht_api.domain.persona.fields import PersonaGender, PersonaType, PractitionerTypology
from pht_api.shared.timestamps import now_utc
from tests.fixtures.persona_fields_mother import (
    PersonaAddressMother,
    PersonaBirthDateMother,
    PersonaFamilyNameMother,
    PersonaGenderMother,
    PersonaGivenNameMother,
    PersonaIdMother,
    PersonaTypeMother,
    PractitionerTypologyMother,
)


class TestPersonaCreatedEvent:
    def test_create_event(self) -> None:
        persona_id = PersonaIdMother.random()
        type_ = PersonaTypeMother.create(PersonaType.PATIENT)
        given_name = PersonaGivenNameMother.create("Jane")
        family_name = PersonaFamilyNameMother.create("Doe")
        birth_date = PersonaBirthDateMother.create(date(1990, 1, 15))
        gender = PersonaGenderMother.create(PersonaGender.FEMALE)
        address = PersonaAddressMother.create()
        typology = None
        created_at = now_utc()

        event = PersonaCreatedEvent.create(
            id_=persona_id,
            type_=type_,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            typology=typology,
            created_at=created_at,
        )

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.personas.created"
        assert event.attributes["id"] == str(persona_id)
        assert event.attributes["type"] == "patient"
        assert event.attributes["given_name"] == "Jane"
        assert event.attributes["family_name"] == "Doe"
        assert event.attributes["birth_date"] == "1990-01-15"
        assert event.attributes["gender"] == "female"
        assert event.attributes["address"] == address.model_dump()
        assert event.attributes["typology"] is None
        assert event.attributes["created_at"] == created_at.isoformat()

    def test_create_event_with_practitioner_typology(self) -> None:
        persona_id = PersonaIdMother.random()
        type_ = PersonaTypeMother.create(PersonaType.PRACTITIONER)
        given_name = PersonaGivenNameMother.create("John")
        family_name = PersonaFamilyNameMother.create("Smith")
        birth_date = PersonaBirthDateMother.random()
        gender = PersonaGenderMother.random()
        address = PersonaAddressMother.random()
        typology = PractitionerTypologyMother.create(PractitionerTypology.DOCTOR)
        created_at = now_utc()

        event = PersonaCreatedEvent.create(
            id_=persona_id,
            type_=type_,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            typology=typology,
            created_at=created_at,
        )

        assert event.type == "pht.personas.created"
        assert event.attributes["typology"] == "doctor"


class TestPersonaUpdatedEvent:
    def test_create_event(self) -> None:
        persona_id = PersonaIdMother.random()
        type_ = PersonaTypeMother.create(PersonaType.PATIENT)
        given_name = PersonaGivenNameMother.create("Jane")
        family_name = PersonaFamilyNameMother.create("Doe")
        birth_date = PersonaBirthDateMother.random()
        gender = PersonaGenderMother.random()
        address = PersonaAddressMother.create()
        typology = None
        updated_at = now_utc()

        event = PersonaUpdatedEvent.create(
            id_=persona_id,
            type_=type_,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            typology=typology,
            external_id=None,
            updated_at=updated_at,
        )

        assert event.id is not None
        assert event.occurred_on is not None
        assert event.type == "pht.personas.updated"
        assert event.attributes["id"] == str(persona_id)
        assert event.attributes["type"] == "patient"
        assert event.attributes["given_name"] == "Jane"
        assert event.attributes["family_name"] == "Doe"
        assert event.attributes["updated_at"] == updated_at.isoformat()
