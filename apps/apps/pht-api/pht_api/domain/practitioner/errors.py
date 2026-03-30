from typing import Self

from pht_api.domain.persona.fields import PersonaId


class PractitionerNotFoundError(Exception):
    @classmethod
    def create(cls, id_: PersonaId) -> Self:
        return cls(f"Practitioner with id '{id_!s}' not found")
