from abc import ABC, abstractmethod

from pht_api.domain.persona.aggregates import Persona
from pht_api.domain.persona.fields import PersonaId


class PersonaRepository(ABC):
    @abstractmethod
    async def exists(self, persona_id: PersonaId) -> bool: ...

    @abstractmethod
    async def list_all(self) -> list[Persona]: ...

    @abstractmethod
    async def search_by_id(self, persona_id: PersonaId) -> Persona | None: ...

    @abstractmethod
    async def save(self, persona: Persona) -> None: ...
