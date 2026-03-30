from datetime import datetime
from typing import Self

from pht_api.domain.persona.aggregates import Persona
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


class Practitioner(Persona):
    def __init__(
        self,
        id_: PersonaId,
        type_: PersonaType,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        patients_ids: set[PersonaId],
        practitioners_ids: set[PersonaId],
        practitioner_typology: PractitionerTypology | None,
        consent: bool | None,
        external_id: PersonaExternalId | None,
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
    ) -> None:
        Persona.__init__(
            self,
            id_,
            type_,
            given_name,
            family_name,
            birth_date,
            gender,
            address,
            patients_ids,
            practitioners_ids,
            practitioner_typology,
            consent,
            external_id,
            created_at,
            updated_at,
            deleted_at,
        )

    @classmethod
    def from_persona(
        cls,
        persona: Persona,
    ) -> Self:
        return cls(
            id_=persona.id,
            type_=persona.type,
            given_name=persona.given_name,
            family_name=persona.family_name,
            birth_date=persona.birth_date,
            gender=persona.gender,
            address=persona.address,
            patients_ids=persona.patients_ids,
            practitioners_ids=persona.practitioners_ids,
            practitioner_typology=persona.practitioner_typology,
            consent=persona.consent,
            external_id=persona.external_id,
            created_at=persona.created_at,
            updated_at=persona.updated_at,
            deleted_at=persona.deleted_at,
        )
