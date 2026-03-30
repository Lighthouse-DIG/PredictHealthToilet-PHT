from typing import Self

from pht_api.domain.persona.fields import PersonaId


class PersonaNotFoundError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' not found")


class PersonaAlreadyExistsError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' already exists")


class PersonaReadError(Exception):
    @classmethod
    def forbidden(cls, persona_id: PersonaId) -> Self:
        return cls(f"You are not allowed to read persona with id '{persona_id!s}'")


class PersonaPractitionerTypologyRequiredError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' practitioner typology is required")


class PersonaPractitionerTypologyNotAllowedError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' practitioner typology is not allowed")


class PersonaExternalIdRequiredError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' external id is required")


class PersonaCreationError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' creation failed")


class PersonaUpdateError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' update failed")

    @classmethod
    def forbidden(cls, persona_id: PersonaId) -> Self:
        return cls(f"You are not allowed to update persona with id '{persona_id!s}'")


class PersonaConsentRequiredError(Exception):
    @classmethod
    def create(cls, persona_id: PersonaId) -> Self:
        return cls(f"Persona with id '{persona_id!s}' consent is required")


class PractitionerAlreadyAssignedError(Exception):
    @classmethod
    def create(cls, patient_id: PersonaId, practitioner_id: PersonaId) -> Self:
        return cls(f"Practitioner '{practitioner_id!s}' is already assigned to patient '{patient_id!s}'")


class PractitionerNotAssignedError(Exception):
    @classmethod
    def create(cls, patient_id: PersonaId, practitioner_id: PersonaId) -> Self:
        return cls(f"Practitioner '{practitioner_id!s}' is not assigned to patient '{patient_id!s}'")
