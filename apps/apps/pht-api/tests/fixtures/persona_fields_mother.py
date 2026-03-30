from datetime import date, datetime

from faker import Faker

from pht_api.domain.persona.aggregates import Persona
from pht_api.domain.persona.fields import (
    PersonaAddress,
    PersonaAddressUse,
    PersonaBirthDate,
    PersonaExternalId,
    PersonaFamilyName,
    PersonaGender,
    PersonaGivenName,
    PersonaId,
    PersonaType,
    PractitionerTypology,
)
from pht_api.shared.address_state_city_codes import ADDRESS_STATE_CITY_CODES
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState
from pht_api.shared.timestamps import now_utc

_faker = Faker()


class PersonaIdMother:
    @staticmethod
    def random() -> PersonaId:
        return PersonaId(_faker.uuid4())

    @staticmethod
    def create(value: str) -> PersonaId:
        return PersonaId(value)


class PersonaExternalIdMother:
    @staticmethod
    def random() -> PersonaExternalId:
        return PersonaExternalId(_faker.uuid4())

    @staticmethod
    def create(value: str) -> PersonaExternalId:
        return PersonaExternalId(value)


class PersonaAddressMother:
    @staticmethod
    def random() -> PersonaAddress:
        state = _faker.random.choice(list(AddressSpainState))
        city_codes = ADDRESS_STATE_CITY_CODES["ES"][state.value]
        city_code = _faker.random.choice(city_codes)
        city = AddressSpainCity(value=city_code, state=state)
        return PersonaAddress(
            use=PersonaAddressUse.HOME,
            country=AddressSpainCountry("ES"),
            state=state,
            city=city,
            postal_code=_faker.postcode(),
        )

    @staticmethod
    def create(
        use: PersonaAddressUse = PersonaAddressUse.HOME,
        country: str = "ES",
        state: str = "08",
        city: str = "080",
        postal_code: str = "08001",
    ) -> PersonaAddress:
        state_enum = AddressSpainState(value=state)
        city_model = AddressSpainCity(value=city, state=state_enum)
        return PersonaAddress(
            use=use,
            country=country,
            state=state_enum,
            city=city_model,
            postal_code=postal_code,
        )


class PersonaGivenNameMother:
    @staticmethod
    def random() -> PersonaGivenName:
        return PersonaGivenName(value=_faker.first_name())

    @staticmethod
    def create(value: str) -> PersonaGivenName:
        return PersonaGivenName(value=value)


class PersonaFamilyNameMother:
    @staticmethod
    def random() -> PersonaFamilyName:
        return PersonaFamilyName(value=_faker.last_name())

    @staticmethod
    def create(value: str) -> PersonaFamilyName:
        return PersonaFamilyName(value=value)


class PersonaBirthDateMother:
    @staticmethod
    def random() -> PersonaBirthDate:
        return PersonaBirthDate(value=_faker.date_of_birth(minimum_age=18, maximum_age=120))

    @staticmethod
    def create(value: date) -> PersonaBirthDate:
        return PersonaBirthDate(value=value)


class PersonaGenderMother:
    @staticmethod
    def random() -> PersonaGender:
        return _faker.random.choice(list(PersonaGender))

    @staticmethod
    def create(value: PersonaGender) -> PersonaGender:
        return value


class PersonaTypeMother:
    @staticmethod
    def random() -> PersonaType:
        return _faker.random.choice(list(PersonaType))

    @staticmethod
    def create(value: PersonaType) -> PersonaType:
        return value


class PractitionerTypologyMother:
    @staticmethod
    def random() -> PractitionerTypology:
        return _faker.random.choice(list(PractitionerTypology))

    @staticmethod
    def create(value: PractitionerTypology) -> PractitionerTypology:
        return value


class PersonaMother:
    @staticmethod
    def random(
        id_: PersonaId | None = None,
        type_: PersonaType | None = None,
        given_name: PersonaGivenName | None = None,
        family_name: PersonaFamilyName | None = None,
        birth_date: PersonaBirthDate | None = None,
        gender: PersonaGender | None = None,
        address: PersonaAddress | None = None,
        patients_ids: set[PersonaId] | None = None,
        practitioners_ids: set[PersonaId] | None = None,
        practitioner_typology: PractitionerTypology | None = None,
        consent: bool | None = None,
        external_id: PersonaExternalId | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
        deleted_at: datetime | None = None,
    ) -> Persona:
        chosen_type = type_ or PersonaTypeMother.random()
        typology = practitioner_typology
        if chosen_type == PersonaType.PRACTITIONER and typology is None:
            typology = PractitionerTypologyMother.random()
        elif chosen_type in {PersonaType.PATIENT, PersonaType.ADMINISTRATOR}:
            typology = None
        return PersonaMother.create(
            id_=id_,
            type_=chosen_type,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            patients_ids=patients_ids,
            practitioners_ids=practitioners_ids,
            practitioner_typology=typology,
            consent=consent,
            external_id=external_id,
            created_at=created_at,
            updated_at=updated_at,
            deleted_at=deleted_at,
        )

    @staticmethod
    def create(
        id_: PersonaId | None = None,
        type_: PersonaType | None = None,
        given_name: PersonaGivenName | None = None,
        family_name: PersonaFamilyName | None = None,
        birth_date: PersonaBirthDate | None = None,
        gender: PersonaGender | None = None,
        address: PersonaAddress | None = None,
        patients_ids: set[PersonaId] | None = None,
        practitioners_ids: set[PersonaId] | None = None,
        practitioner_typology: PractitionerTypology | None = None,
        consent: bool | None = None,
        external_id: PersonaExternalId | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
        deleted_at: datetime | None = None,
    ) -> Persona:
        chosen_type = type_ or PersonaType.PATIENT
        typology = practitioner_typology
        if chosen_type == PersonaType.PRACTITIONER and typology is None:
            typology = PractitionerTypologyMother.random()
        elif chosen_type in {PersonaType.PATIENT, PersonaType.ADMINISTRATOR}:
            typology = None
        now = now_utc()
        return Persona(
            id_=id_ or PersonaIdMother.random(),
            type_=chosen_type,
            given_name=given_name or PersonaGivenNameMother.random(),
            family_name=family_name or PersonaFamilyNameMother.random(),
            birth_date=birth_date or PersonaBirthDateMother.random(),
            gender=gender or PersonaGenderMother.random(),
            address=address or PersonaAddressMother.random(),
            patients_ids=patients_ids or set(),
            practitioners_ids=practitioners_ids or set(),
            practitioner_typology=typology,
            consent=consent,
            external_id=external_id,
            created_at=created_at or now,
            updated_at=updated_at or now,
            deleted_at=deleted_at,
        )

    @staticmethod
    def practitioner_with_patient(patient_id: PersonaId, practitioner_id: PersonaId | None = None) -> Persona:
        now = now_utc()
        pid = practitioner_id or PersonaIdMother.random()
        return Persona(
            id_=pid,
            type_=PersonaType.PRACTITIONER,
            given_name=PersonaGivenNameMother.random(),
            family_name=PersonaFamilyNameMother.random(),
            birth_date=PersonaBirthDateMother.random(),
            gender=PersonaGenderMother.random(),
            address=PersonaAddressMother.random(),
            patients_ids={patient_id},
            practitioners_ids=set(),
            practitioner_typology=PractitionerTypologyMother.random(),
            consent=True,
            external_id=None,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )
