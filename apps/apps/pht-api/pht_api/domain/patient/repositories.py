from abc import ABC, abstractmethod
from datetime import datetime

from pht_api.domain.patient.aggregates import Patient, PatientAlertThresholds
from pht_api.domain.patient.fields import PatientDailyProfile
from pht_api.domain.persona.fields import PersonaExternalId, PersonaId


class PatientAlertThresholdsRepository(ABC):
    @abstractmethod
    async def find_by_patient_id(self, patient_id: PersonaId) -> PatientAlertThresholds | None: ...

    @abstractmethod
    async def exists_by_patient_id(self, patient_id: PersonaId) -> bool: ...

    @abstractmethod
    async def save(self, thresholds: PatientAlertThresholds) -> None: ...


class PatientRepository(ABC):
    @abstractmethod
    async def list_all(self) -> list[Patient]: ...

    @abstractmethod
    async def list_by_ids(self, ids: list[PersonaId]) -> list[Patient]: ...

    @abstractmethod
    async def search_by_id(self, id_: PersonaId) -> Patient | None: ...

    @abstractmethod
    async def find_by_id_for_analytics(self, id_: PersonaId) -> Patient | None: ...

    @abstractmethod
    async def find_by_external_id_for_analytics(self, external_id: PersonaExternalId) -> Patient | None: ...

    @abstractmethod
    async def list_daily_profiles_by_patient_and_since(self, external_id: PersonaExternalId, since: datetime) -> list[PatientDailyProfile]: ...

    @abstractmethod
    async def save(self, patient: Patient) -> None: ...
