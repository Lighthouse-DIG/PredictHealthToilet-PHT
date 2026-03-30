from datetime import date
from enum import StrEnum
from typing import NewType

from pydantic import BaseModel, Field, field_validator

from pht_api.domain.user.fields import UserId
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState


class PersonaGender(StrEnum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    UNKNOWN = "unknown"


class PersonaAddressUse(StrEnum):
    HOME = "home"
    WORK = "work"
    TEMP = "temp"
    OLD = "old"
    BILLING = "billing"


class PersonaAddress(BaseModel):
    use: PersonaAddressUse
    country: AddressSpainCountry
    state: AddressSpainState
    city: AddressSpainCity
    postal_code: str


class PersonaType(StrEnum):
    PATIENT = "patient"
    PRACTITIONER = "practitioner"
    ADMINISTRATOR = "administrator"

    @staticmethod
    def all() -> set["PersonaType"]:
        return {PersonaType.PATIENT, PersonaType.PRACTITIONER, PersonaType.ADMINISTRATOR}


class PractitionerTypology(StrEnum):
    SOCIAL_ASSISTANT = "social_assistant"
    DOCTOR = "doctor"
    NURSE = "nurse"
    FAMILY_MEMBER = "family_member"


class PersonaId(UserId): ...


PersonaExternalId = NewType("PersonaExternalId", str)


class PersonaGivenName(BaseModel):
    value: str = Field(min_length=2, max_length=255)


class PersonaFamilyName(BaseModel):
    value: str = Field(min_length=2, max_length=255)


class PersonaBirthDate(BaseModel):
    value: date = Field(le=date.today())

    @field_validator("value")
    @classmethod
    def check_age_range(cls, value: date) -> date:
        today = date.today()
        if value > today:
            raise ValueError("Birth date cannot be in the future.")
        age = today.year - value.year - ((today.month, today.day) < (value.month, value.day))
        if age < 18 or age > 120:
            raise ValueError("Persona must be between 18 and 120 years old.")
        return value
