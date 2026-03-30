from datetime import datetime
from typing import Self

from pht_api.domain.analytics.events import (
    BiomarkerCreatedEvent,
    DehydrationStateCreatedEvent,
    PopulationDehydrationCreatedEvent,
)
from pht_api.domain.analytics.fields import (
    BiomarkerHydrationScoreExplanation,
    BiomarkerId,
    DehydrationStateExplanation,
    DehydrationStateId,
    PopulationDehydrationExplanation,
    PopulationDehydrationId,
)
from pht_api.domain.persona.fields import PersonaExternalId
from pht_api.shared.aggregates import AggregateRoot
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState
from pht_api.shared.timestamps import TimestampsAggregate, now_utc


class Biomarker(AggregateRoot, TimestampsAggregate):
    _id: BiomarkerId
    _patient_id: PersonaExternalId
    _usg: float
    _conductivity: float
    _volume: float
    _flowmetry: float
    _hematuria: float
    _ph: float
    _colorimetry: int
    _hydration_score: int
    _score_explanations: list[BiomarkerHydrationScoreExplanation]
    _occurred_at: datetime

    def __init__(
        self,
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
        score_explanations: list[BiomarkerHydrationScoreExplanation],
        occurred_at: datetime,
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
    ) -> None:
        AggregateRoot.__init__(self)
        TimestampsAggregate.__init__(self, created_at, updated_at, deleted_at)
        self._id = id_
        self._patient_id = patient_id
        self._usg = usg
        self._conductivity = conductivity
        self._volume = volume
        self._flowmetry = flowmetry
        self._hematuria = hematuria
        self._ph = ph
        self._colorimetry = colorimetry
        self._hydration_score = hydration_score
        self._score_explanations = score_explanations
        self._occurred_at = occurred_at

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
        score_explanations: list[BiomarkerHydrationScoreExplanation],
        occurred_at: datetime,
    ) -> Self:
        now = now_utc()
        aggregate = cls(
            id_=id_,
            patient_id=patient_id,
            usg=usg,
            conductivity=conductivity,
            volume=volume,
            flowmetry=flowmetry,
            hematuria=hematuria,
            ph=ph,
            colorimetry=colorimetry,
            hydration_score=hydration_score,
            score_explanations=score_explanations,
            occurred_at=occurred_at,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )

        aggregate._record_event(
            BiomarkerCreatedEvent.create(
                id_=id_,
                patient_id=patient_id,
                usg=usg,
                conductivity=conductivity,
                volume=volume,
                flowmetry=flowmetry,
                hematuria=hematuria,
                ph=ph,
                colorimetry=colorimetry,
                hydration_score=hydration_score,
                occurred_at=occurred_at,
                created_at=now,
            ),
        )

        return aggregate

    @property
    def id(self) -> BiomarkerId:
        return self._id

    @property
    def patient_id(self) -> PersonaExternalId:
        return self._patient_id

    @property
    def usg(self) -> float:
        return self._usg

    @property
    def conductivity(self) -> float:
        return self._conductivity

    @property
    def volume(self) -> float:
        return self._volume

    @property
    def flowmetry(self) -> float:
        return self._flowmetry

    @property
    def hematuria(self) -> float:
        return self._hematuria

    @property
    def ph(self) -> float:
        return self._ph

    @property
    def colorimetry(self) -> int:
        return self._colorimetry

    @property
    def hydration_score(self) -> int:
        return self._hydration_score

    @property
    def score_explanations(self) -> list[BiomarkerHydrationScoreExplanation]:
        return self._score_explanations

    @property
    def occurred_at(self) -> datetime:
        return self._occurred_at


class DehydrationState(AggregateRoot, TimestampsAggregate):
    _id: DehydrationStateId
    _patient_id: PersonaExternalId
    _state: int
    _explanations: list[DehydrationStateExplanation]

    def __init__(
        self,
        id_: DehydrationStateId,
        patient_id: PersonaExternalId,
        state: int,
        explanations: list[DehydrationStateExplanation],
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
    ) -> None:
        AggregateRoot.__init__(self)
        TimestampsAggregate.__init__(self, created_at, updated_at, deleted_at)
        self._id = id_
        self._patient_id = patient_id
        self._state = state
        self._explanations = explanations

    @classmethod
    def create(
        cls,
        id_: DehydrationStateId,
        patient_id: PersonaExternalId,
        state: int,
        explanations: list[DehydrationStateExplanation],
    ) -> Self:
        now = now_utc()
        aggregate = cls(
            id_=id_,
            patient_id=patient_id,
            state=state,
            explanations=explanations,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )
        aggregate._record_event(
            DehydrationStateCreatedEvent.create(
                id_=id_,
                patient_id=patient_id,
                state=state,
                created_at=now,
            ),
        )
        return aggregate

    @property
    def id(self) -> DehydrationStateId:
        return self._id

    @property
    def patient_id(self) -> PersonaExternalId:
        return self._patient_id

    @property
    def state(self) -> int:
        return self._state

    @property
    def explanations(self) -> list[DehydrationStateExplanation]:
        return self._explanations


class PopulationDehydration(AggregateRoot, TimestampsAggregate):
    _id: PopulationDehydrationId
    _country: AddressSpainCountry
    _state: AddressSpainState
    _city: AddressSpainCity
    _hri_prediction: int
    _risk_percentage: float
    _is_heat_wave: bool
    _explanations: list[PopulationDehydrationExplanation]

    def __init__(
        self,
        id_: PopulationDehydrationId,
        country: AddressSpainCountry,
        state: AddressSpainState,
        city: AddressSpainCity,
        hri_prediction: int,
        risk_percentage: float,
        is_heat_wave: bool,
        explanations: list[PopulationDehydrationExplanation],
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
    ) -> None:
        AggregateRoot.__init__(self)
        TimestampsAggregate.__init__(self, created_at, updated_at, deleted_at)
        self._id = id_
        self._country = country
        self._state = state
        self._city = city
        self._hri_prediction = hri_prediction
        self._risk_percentage = risk_percentage
        self._is_heat_wave = is_heat_wave
        self._explanations = explanations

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
        explanations: list[PopulationDehydrationExplanation],
    ) -> Self:
        now = now_utc()
        aggregate = cls(
            id_=id_,
            country=country,
            state=state,
            city=city,
            hri_prediction=hri_prediction,
            risk_percentage=risk_percentage,
            is_heat_wave=is_heat_wave,
            explanations=explanations,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )
        aggregate._record_event(
            PopulationDehydrationCreatedEvent.create(
                id_=id_,
                country=country,
                state=state,
                city=city,
                hri_prediction=hri_prediction,
                risk_percentage=risk_percentage,
                is_heat_wave=is_heat_wave,
                created_at=now,
            ),
        )
        return aggregate

    @property
    def id(self) -> PopulationDehydrationId:
        return self._id

    @property
    def country(self) -> AddressSpainCountry:
        return self._country

    @property
    def state(self) -> AddressSpainState:
        return self._state

    @property
    def city(self) -> AddressSpainCity:
        return self._city

    @property
    def hri_prediction(self) -> int:
        return self._hri_prediction

    @property
    def risk_percentage(self) -> float:
        return self._risk_percentage

    @property
    def is_heat_wave(self) -> bool:
        return self._is_heat_wave

    @property
    def explanations(self) -> list[PopulationDehydrationExplanation]:
        return self._explanations
