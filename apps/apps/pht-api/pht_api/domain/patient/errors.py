from typing import Self

from pht_api.domain.persona.fields import PersonaExternalId, PersonaId


class PatientNotFoundError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Patient with id '{id_!s}' not found")

    @classmethod
    def by_external_id(cls, external_id: PersonaExternalId) -> Self:
        return cls(f"Patient with external id '{external_id}' not found")


class PatientDailyProfileAlreadyCompletedError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Patient with id '{id_!s}' daily profile already completed")


class PatientHistoryAlreadyCompletedError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Patient with id '{id_!s}' history already completed")


class PatientDailyProfileNotCompletedError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Patient with id '{id_!s}' daily profile not completed")


class PatientHistoryNotCompletedError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Patient with id '{id_!s}' history not completed")


class PatientAlertThresholdsNotFoundError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Patient alert thresholds for patient id '{id_!s}' not found")


class PatientAlertThresholdsAlreadyExistError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Patient alert thresholds for patient id '{id_!s}' already exist")
