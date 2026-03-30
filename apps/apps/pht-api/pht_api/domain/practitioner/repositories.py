from abc import ABC, abstractmethod

from pht_api.domain.persona.fields import PersonaId
from pht_api.domain.practitioner.aggregates import Practitioner


class PractitionerRepository(ABC):
    @abstractmethod
    async def list_all(self) -> list[Practitioner]: ...

    @abstractmethod
    async def list_by_ids(self, ids: list[PersonaId]) -> list[Practitioner]: ...

    @abstractmethod
    async def search_by_id(self, id_: PersonaId) -> Practitioner | None: ...

    @abstractmethod
    async def save(self, practitioner: Practitioner) -> None: ...
