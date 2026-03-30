from abc import ABC, abstractmethod

from pht_api.domain.measurement.aggregates import Measurement


class MeasurementRepository(ABC):
    @abstractmethod
    async def save(self, measurement: Measurement) -> None: ...


class MeasurementPatientRepository(ABC):
    @abstractmethod
    async def exists(self, user_id: str) -> bool: ...

    @abstractmethod
    async def save(self, user_id: str) -> None: ...
