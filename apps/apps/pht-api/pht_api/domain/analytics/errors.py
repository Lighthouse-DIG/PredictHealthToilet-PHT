from typing import Self

from pht_api.domain.analytics.fields import (
    BiomarkerId,
    DehydrationStateId,
    PopulationDehydrationId,
)
from pht_api.domain.persona.fields import PersonaId
from pht_api.domain.user.fields import UserLanguage


class BiomarkerNotFoundError(Exception):
    @classmethod
    def create(cls, id_: BiomarkerId) -> Self:
        return cls(f"Biomarker with id '{id_!s}' not found")

    @classmethod
    def for_patient(cls, patient_id: PersonaId) -> Self:
        return cls(f"No biomarker found for patient id '{patient_id!s}'")


class BiomarkerAlreadyExistsError(Exception):
    @classmethod
    def create(cls, id_: BiomarkerId) -> Self:
        return cls(f"Biomarker with id '{id_!s}' already exists")


class BiomarkerExplanationsIncompleteError(Exception):
    """Raised when score_explanations do not cover all required UserLanguage values exactly once."""

    @classmethod
    def create(cls, missing_languages: set[UserLanguage]) -> Self:
        missing = sorted(lang.value for lang in missing_languages)
        return cls(f"Score explanations must be provided for all languages. Missing: {missing}")

    @classmethod
    def create_wrong_count(cls, expected: int, got: int) -> Self:
        return cls(f"Score explanations must contain exactly one entry per language. Expected {expected}, got {got}")


class DehydrationStateAlreadyExistsError(Exception):
    @classmethod
    def create(cls, id_: DehydrationStateId) -> Self:
        return cls(f"Dehydration state with id '{id_!s}' already exists")


class DehydrationStateExplanationsIncompleteError(Exception):
    @classmethod
    def create(cls, missing_languages: set[UserLanguage]) -> Self:
        missing = sorted(lang.value for lang in missing_languages)
        return cls(f"Explanations must be provided for all languages. Missing: {missing}")

    @classmethod
    def create_wrong_count(cls, expected: int, got: int) -> Self:
        return cls(f"Explanations must contain exactly one entry per language. Expected {expected}, got {got}")


class PopulationDehydrationAlreadyExistsError(Exception):
    @classmethod
    def create(cls, id_: PopulationDehydrationId) -> Self:
        return cls(f"Population dehydration with id '{id_!s}' already exists")


class PopulationDehydrationExplanationsIncompleteError(Exception):
    @classmethod
    def create(cls, missing_languages: set[UserLanguage]) -> Self:
        missing = sorted(lang.value for lang in missing_languages)
        return cls(f"Explanations must be provided for all languages. Missing: {missing}")

    @classmethod
    def create_wrong_count(cls, expected: int, got: int) -> Self:
        return cls(f"Explanations must contain exactly one entry per language. Expected {expected}, got {got}")
