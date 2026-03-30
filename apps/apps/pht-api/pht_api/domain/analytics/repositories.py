from abc import ABC, abstractmethod
from datetime import datetime

from pht_api.domain.analytics.aggregates import Biomarker, DehydrationState, PopulationDehydration
from pht_api.domain.analytics.fields import (
    BiomarkerId,
    DehydrationStateId,
    PopulationDehydrationId,
)
from pht_api.domain.persona.fields import PersonaExternalId


class BiomarkerRepository(ABC):
    @abstractmethod
    async def save(self, biomarker: Biomarker) -> None: ...

    @abstractmethod
    async def search_by_id(self, id_: BiomarkerId) -> Biomarker | None: ...

    @abstractmethod
    async def exists_by_id(self, id_: BiomarkerId) -> bool: ...

    @abstractmethod
    async def list_by_patient_and_since(self, external_id: PersonaExternalId, since: datetime) -> list[Biomarker]: ...

    @abstractmethod
    async def find_latest_by_patient_external_id(self, external_id: PersonaExternalId) -> Biomarker | None: ...


class DehydrationStateRepository(ABC):
    @abstractmethod
    async def save(self, dehydration_state: DehydrationState) -> None: ...

    @abstractmethod
    async def exists_by_id(self, id_: DehydrationStateId) -> bool: ...

    @abstractmethod
    async def list_by_patient_and_since(self, external_id: PersonaExternalId, since: datetime) -> list[DehydrationState]: ...


class PopulationDehydrationRepository(ABC):
    @abstractmethod
    async def save(self, population_dehydration: PopulationDehydration) -> None: ...

    @abstractmethod
    async def exists_by_id(self, id_: PopulationDehydrationId) -> bool: ...

    @abstractmethod
    async def find_latest_by_location_and_since(self, country: str, state: str, city: str, since: datetime) -> PopulationDehydration | None: ...
