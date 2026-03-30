from datetime import date

from pydantic import ValidationError
from pytest import raises

from pht_api.domain.persona.fields import (
    PersonaAddress,
    PersonaBirthDate,
    PersonaFamilyName,
    PersonaGender,
    PersonaGivenName,
    PersonaType,
    PractitionerTypology,
)
from tests.fixtures.persona_fields_mother import (
    PersonaAddressMother,
    PersonaBirthDateMother,
    PersonaFamilyNameMother,
    PersonaGivenNameMother,
)


class TestPersonaGender:
    def test_all_gender_values_exist(self) -> None:
        assert PersonaGender.MALE == "male"
        assert PersonaGender.FEMALE == "female"
        assert PersonaGender.OTHER == "other"
        assert PersonaGender.UNKNOWN == "unknown"

    def test_gender_values_are_strings(self) -> None:
        assert isinstance(PersonaGender.MALE, str)
        assert isinstance(PersonaGender.FEMALE, str)


class TestPersonaType:
    def test_all_type_values_exist(self) -> None:
        assert PersonaType.PATIENT == "patient"
        assert PersonaType.PRACTITIONER == "practitioner"
        assert PersonaType.ADMINISTRATOR == "administrator"


class TestPractitionerTypology:
    def test_all_typology_values_exist(self) -> None:
        assert PractitionerTypology.SOCIAL_ASSISTANT == "social_assistant"
        assert PractitionerTypology.DOCTOR == "doctor"
        assert PractitionerTypology.NURSE == "nurse"
        assert PractitionerTypology.FAMILY_MEMBER == "family_member"


class TestPersonaAddress:
    def test_create_address(self) -> None:
        address = PersonaAddressMother.create(country="ES", state="08", city="080", postal_code="08001")
        assert address.use == "home"
        assert str(address.country) == "ES"
        assert address.state.value == "08"
        assert address.city.value == "080"
        assert address.postal_code == "08001"

    def test_model_dump_roundtrip(self) -> None:
        address = PersonaAddressMother.random()
        dumped = address.model_dump()
        restored = PersonaAddress(**dumped)
        assert restored.use == address.use
        assert restored.country == address.country
        assert restored.state == address.state
        assert restored.city.value == address.city.value


class TestPersonaGivenName:
    def test_create_valid_name(self) -> None:
        given_name = PersonaGivenNameMother.create("Jane")
        assert given_name.value == "Jane"

    def test_min_length_validation(self) -> None:
        with raises(ValidationError):
            PersonaGivenName(value="A")

    def test_max_length_validation(self) -> None:
        with raises(ValidationError):
            PersonaGivenName(value="x" * 256)


class TestPersonaFamilyName:
    def test_create_valid_name(self) -> None:
        family_name = PersonaFamilyNameMother.create("Doe")
        assert family_name.value == "Doe"

    def test_min_length_validation(self) -> None:
        with raises(ValidationError):
            PersonaFamilyName(value="A")

    def test_max_length_validation(self) -> None:
        with raises(ValidationError):
            PersonaFamilyName(value="x" * 256)


class TestPersonaBirthDate:
    def test_create_valid_birth_date(self) -> None:
        birth_date = PersonaBirthDateMother.create(date(1990, 1, 15))
        assert birth_date.value == date(1990, 1, 15)

    def test_future_date_rejected(self) -> None:
        with raises(ValidationError):
            PersonaBirthDate(value=date.today().replace(year=date.today().year + 1))

    def test_under_18_rejected(self) -> None:
        ten_years_ago = date.today().replace(year=date.today().year - 10)
        with raises(ValidationError):
            PersonaBirthDate(value=ten_years_ago)

    def test_over_120_rejected(self) -> None:
        one_twenty_one_years_ago = date.today().replace(year=date.today().year + 121)
        with raises(ValidationError):
            PersonaBirthDate(value=one_twenty_one_years_ago)

    def test_exactly_18_years_old_allowed(self) -> None:
        eighteen_years_ago = date.today().replace(year=date.today().year - 18)
        birth_date = PersonaBirthDate(value=eighteen_years_ago)
        assert birth_date.value == eighteen_years_ago

    def test_exactly_120_years_old_allowed(self) -> None:
        one_twenty_years_ago = date.today().replace(year=date.today().year - 120)
        birth_date = PersonaBirthDate(value=one_twenty_years_ago)
        assert birth_date.value == one_twenty_years_ago
