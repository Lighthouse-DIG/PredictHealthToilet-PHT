from datetime import datetime
from typing import Self

from pht_api.domain.analytics.fields import (
    BiomarkerId,
    DehydrationStateId,
    PopulationDehydrationId,
)
from pht_api.domain.persona.fields import PersonaExternalId
from pht_api.shared.events import Event
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState


class BiomarkerCreatedEvent(Event):
    type: str = "pht.analytics.biomarker_created"

    @classmethod
    def create(
        cls,
        id_: BiomarkerId,
        patient_id: PersonaExternalId,
        usg: float,
        conductivity: float,
        volume: float,
        flowmetry: float,
        hematuria: float,
        ph: float,
        colorimetry: int,
        hydration_score: int,
        occurred_at: datetime,
        created_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "patient_id": patient_id,
                "usg": usg,
                "conductivity": conductivity,
                "volume": volume,
                "flowmetry": flowmetry,
                "hematuria": hematuria,
                "ph": ph,
                "colorimetry": colorimetry,
                "hydration_score": hydration_score,
                "occurred_at": occurred_at.isoformat(),
                "created_at": created_at.isoformat(),
            },
        )


class DehydrationStateCreatedEvent(Event):
    type: str = "pht.analytics.dehydration_state_created"

    @classmethod
    def create(
        cls,
        id_: DehydrationStateId,
        patient_id: PersonaExternalId,
        state: int,
        created_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "patient_id": patient_id,
                "state": state,
                "created_at": created_at.isoformat(),
            },
        )


class PopulationDehydrationCreatedEvent(Event):
    type: str = "pht.analytics.population_dehydration_created"

    @classmethod
    def create(
        cls,
        id_: PopulationDehydrationId,
        country: AddressSpainCountry,
        state: AddressSpainState,
        city: AddressSpainCity,
        hri_prediction: int,
        risk_percentage: float,
        is_heat_wave: bool,
        created_at: datetime,
    ) -> Self:
        return cls(
            attributes={
                "id": str(id_),
                "country": str(country),
                "state": state.value,
                "city": city.value,
                "hri_prediction": hri_prediction,
                "risk_percentage": risk_percentage,
                "is_heat_wave": is_heat_wave,
                "created_at": created_at.isoformat(),
            },
        )
