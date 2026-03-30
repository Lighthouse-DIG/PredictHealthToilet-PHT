from datetime import datetime
from typing import Self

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
from pht_api.shared.events import Event


class PersonaCreatedEvent(Event):
    type: str = "pht.personas.created"

    @classmethod
    def create(
        cls,
        id_: PersonaId,
        type_: PersonaType,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        typology: PractitionerTypology | None,
        created_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "type": type_.value,
                "given_name": given_name.value,
                "family_name": family_name.value,
                "birth_date": birth_date.value.isoformat(),
                "gender": gender.value,
                "address": address.model_dump(),
                "typology": typology.value if typology else None,
                "created_at": created_at.isoformat(),
            },
        )


class PersonaUpdatedEvent(Event):
    type: str = "pht.personas.updated"

    @classmethod
    def create(
        cls,
        id_: PersonaId,
        type_: PersonaType,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        typology: PractitionerTypology | None,
        external_id: PersonaExternalId | None,
        updated_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "type": type_.value,
                "given_name": given_name.value,
                "family_name": family_name.value,
                "birth_date": birth_date.value.isoformat(),
                "gender": gender.value,
                "address": address.model_dump(),
                "typology": typology.value if typology else None,
                "external_id": str(external_id) if external_id is not None else None,
                "updated_at": updated_at.isoformat(),
            },
        )


class PersonaDeletedEvent(Event):
    type: str = "pht.personas.deleted"

    @classmethod
    def create(
        cls,
        id_: PersonaId,
        type_: PersonaType,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        typology: PractitionerTypology | None,
        deleted_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "type": type_.value,
                "given_name": given_name.value,
                "family_name": family_name.value,
                "birth_date": birth_date.value.isoformat(),
                "gender": gender.value,
                "address": address.model_dump(),
                "typology": typology.value if typology else None,
                "deleted_at": deleted_at.isoformat(),
            },
        )


class PractitionerAssignedToPatientEvent(Event):
    type: str = "pht.personas.practitioner_assigned"

    @classmethod
    def create(
        cls,
        patient_id: PersonaId,
        practitioner_id: PersonaId,
        updated_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "patient_id": str(patient_id),
                "practitioner_id": str(practitioner_id),
                "updated_at": updated_at.isoformat(),
            },
        )


class PractitionerUnassignedFromPatientEvent(Event):
    type: str = "pht.personas.practitioner_unassigned"

    @classmethod
    def create(
        cls,
        patient_id: PersonaId,
        practitioner_id: PersonaId,
        updated_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "patient_id": str(patient_id),
                "practitioner_id": str(practitioner_id),
                "updated_at": updated_at.isoformat(),
            },
        )


class PersonaConsentAcceptedEvent(Event):
    type: str = "pht.personas.consent_accepted"

    @classmethod
    def create(
        cls,
        id_: PersonaId,
        type_: PersonaType,
        updated_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "type": type_.value,
                "updated_at": updated_at.isoformat(),
            },
        )
