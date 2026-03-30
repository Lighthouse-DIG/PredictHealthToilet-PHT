from enum import StrEnum

from pydantic import BaseModel, Field, model_validator
from pydantic_core import core_schema
from pydantic_extra_types.country import CountryAlpha2

from pht_api.shared.address_state_city_codes import ADDRESS_STATE_CITY_CODES


class AddressSpainCountry(CountryAlpha2):
    @classmethod
    def _validate(cls, __input_value: str, _: core_schema.ValidationInfo) -> CountryAlpha2:
        if __input_value != "ES":
            raise ValueError(f"Only Spain is supported: {__input_value}")
        return cls(__input_value)


class AddressSpainState(StrEnum):
    """Spain states (provinces), formatted as INE (Instituto Nacional de Estadística) codes (CPRO). Only Catalonia is supported."""

    BARCELONA = "08"
    GIRONA = "17"
    LLEIDA = "25"
    TARRAGONA = "43"


class AddressSpainCity(BaseModel):
    """Spain cities (municipalities), formatted as INE (Instituto Nacional de Estadística) codes (CMUN). Only Catalonia is supported."""

    value: str
    state: AddressSpainState = Field(..., exclude=False)

    @model_validator(mode="after")
    def check_city_for_state(self) -> "AddressSpainCity":
        if self.value not in ADDRESS_STATE_CITY_CODES["ES"][self.state.value]:
            raise ValueError(f"City code '{self.value}' is not valid for state '{self.state.value}'")
        return self
