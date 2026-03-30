from datetime import datetime
from typing import Self, cast

from pht_api.domain.patient.errors import (
    PatientDailyProfileAlreadyCompletedError,
    PatientDailyProfileNotCompletedError,
    PatientHistoryAlreadyCompletedError,
    PatientHistoryNotCompletedError,
)
from pht_api.domain.patient.events import (
    PatientAlertThresholdsCreatedEvent,
    PatientAlertThresholdsDeletedEvent,
    PatientAlertThresholdsUpdatedEvent,
    PatientDailyProfileCompletedEvent,
    PatientDailyProfileUpdatedEvent,
    PatientHistoryCompletedEvent,
    PatientHistoryUpdatedEvent,
)
from pht_api.domain.patient.fields import PatientDailyProfile, PatientHistory
from pht_api.domain.persona.aggregates import Persona
from pht_api.domain.persona.errors import PersonaExternalIdRequiredError
from pht_api.domain.persona.fields import (
    PersonaAddress,
    PersonaBirthDate,
    PersonaExternalId,
    PersonaFamilyName,
    PersonaGender,
    PersonaGivenName,
    PersonaId,
    PersonaType,
    PractitionerTypology,
)
from pht_api.shared.aggregates import AggregateRoot
from pht_api.shared.timestamps import TimestampsAggregate, now_utc


class PatientAlertThresholds(AggregateRoot, TimestampsAggregate):
    _patient_id: PersonaId
    _hydration_alert_enabled: bool
    _biomarker_alert_enabled: bool
    _usg: list[float]
    _conductivity: list[float]
    _volume: list[float]
    _flowmetry: list[float]
    _hematuria: list[float]
    _ph: list[float]
    _colorimetry: list[int]
    _hydration_score: list[int]

    def __init__(
        self,
        patient_id: PersonaId,
        hydration_alert_enabled: bool,
        biomarker_alert_enabled: bool,
        usg: list[float],
        conductivity: list[float],
        volume: list[float],
        flowmetry: list[float],
        hematuria: list[float],
        ph: list[float],
        colorimetry: list[int],
        hydration_score: list[int],
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
    ) -> None:
        AggregateRoot.__init__(self)
        TimestampsAggregate.__init__(self, created_at, updated_at, deleted_at)
        self._patient_id = patient_id
        self._hydration_alert_enabled = hydration_alert_enabled
        self._biomarker_alert_enabled = biomarker_alert_enabled
        self._usg = usg
        self._conductivity = conductivity
        self._volume = volume
        self._flowmetry = flowmetry
        self._hematuria = hematuria
        self._ph = ph
        self._colorimetry = colorimetry
        self._hydration_score = hydration_score

    @classmethod
    def create(
        cls,
        patient_id: PersonaId,
        hydration_alert_enabled: bool,
        biomarker_alert_enabled: bool,
        usg: list[float],
        conductivity: list[float],
        volume: list[float],
        flowmetry: list[float],
        hematuria: list[float],
        ph: list[float],
        colorimetry: list[int],
        hydration_score: list[int],
    ) -> Self:
        now = now_utc()
        aggregate = cls(
            patient_id=patient_id,
            hydration_alert_enabled=hydration_alert_enabled,
            biomarker_alert_enabled=biomarker_alert_enabled,
            usg=usg,
            conductivity=conductivity,
            volume=volume,
            flowmetry=flowmetry,
            hematuria=hematuria,
            ph=ph,
            colorimetry=colorimetry,
            hydration_score=hydration_score,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )

        aggregate._record_event(
            PatientAlertThresholdsCreatedEvent.create(
                patient_id=patient_id,
                hydration_alert_enabled=hydration_alert_enabled,
                biomarker_alert_enabled=biomarker_alert_enabled,
                usg=usg,
                conductivity=conductivity,
                volume=volume,
                flowmetry=flowmetry,
                hematuria=hematuria,
                ph=ph,
                colorimetry=colorimetry,
                hydration_score=hydration_score,
                created_at=now,
            ),
        )

        return aggregate

    def update(
        self,
        hydration_alert_enabled: bool,
        biomarker_alert_enabled: bool,
        usg: list[float],
        conductivity: list[float],
        volume: list[float],
        flowmetry: list[float],
        hematuria: list[float],
        ph: list[float],
        colorimetry: list[int],
        hydration_score: list[int],
    ) -> None:
        self._hydration_alert_enabled = hydration_alert_enabled
        self._biomarker_alert_enabled = biomarker_alert_enabled
        self._usg = usg
        self._conductivity = conductivity
        self._volume = volume
        self._flowmetry = flowmetry
        self._hematuria = hematuria
        self._ph = ph
        self._colorimetry = colorimetry
        self._hydration_score = hydration_score
        self._updated_at = now_utc()

        self._record_event(
            PatientAlertThresholdsUpdatedEvent.create(
                patient_id=self._patient_id,
                hydration_alert_enabled=hydration_alert_enabled,
                biomarker_alert_enabled=biomarker_alert_enabled,
                usg=usg,
                conductivity=conductivity,
                volume=volume,
                flowmetry=flowmetry,
                hematuria=hematuria,
                ph=ph,
                colorimetry=colorimetry,
                hydration_score=hydration_score,
                updated_at=self._updated_at,
            ),
        )

    def mark_as_deleted(self) -> None:
        self._mark_deleted()

        self._record_event(
            PatientAlertThresholdsDeletedEvent.create(patient_id=self._patient_id, deleted_at=cast(datetime, self._deleted_at)),
        )

    @property
    def patient_id(self) -> PersonaId:
        return self._patient_id

    @property
    def hydration_alert_enabled(self) -> bool:
        return self._hydration_alert_enabled

    @property
    def biomarker_alert_enabled(self) -> bool:
        return self._biomarker_alert_enabled

    @property
    def usg(self) -> list[float]:
        return self._usg

    @property
    def conductivity(self) -> list[float]:
        return self._conductivity

    @property
    def volume(self) -> list[float]:
        return self._volume

    @property
    def flowmetry(self) -> list[float]:
        return self._flowmetry

    @property
    def hematuria(self) -> list[float]:
        return self._hematuria

    @property
    def ph(self) -> list[float]:
        return self._ph

    @property
    def colorimetry(self) -> list[int]:
        return self._colorimetry

    @property
    def hydration_score(self) -> list[int]:
        return self._hydration_score


class Patient(Persona):
    _daily_profile: PatientDailyProfile | None
    _history: PatientHistory | None

    def __init__(
        self,
        id_: PersonaId,
        type_: PersonaType,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        patients_ids: set[PersonaId],
        practitioners_ids: set[PersonaId],
        practitioner_typology: PractitionerTypology | None,
        consent: bool | None,
        external_id: PersonaExternalId | None,
        created_at: datetime,
        updated_at: datetime,
        deleted_at: datetime | None,
        daily_profile: PatientDailyProfile | None,
        history: PatientHistory | None,
    ) -> None:
        Persona.__init__(
            self,
            id_,
            type_,
            given_name,
            family_name,
            birth_date,
            gender,
            address,
            patients_ids,
            practitioners_ids,
            practitioner_typology,
            consent,
            external_id,
            created_at,
            updated_at,
            deleted_at,
        )
        self._daily_profile = daily_profile
        self._history = history

    @classmethod
    def from_persona(
        cls,
        persona: Persona,
        daily_profile: PatientDailyProfile | None,
        history: PatientHistory | None,
    ) -> Self:
        if persona.external_id is None:
            raise PersonaExternalIdRequiredError.create(persona.id)
        return cls(
            id_=persona.id,
            type_=persona.type,
            given_name=persona.given_name,
            family_name=persona.family_name,
            birth_date=persona.birth_date,
            gender=persona.gender,
            address=persona.address,
            patients_ids=persona.patients_ids,
            practitioners_ids=persona.practitioners_ids,
            practitioner_typology=persona.practitioner_typology,
            consent=persona.consent,
            external_id=persona.external_id,
            created_at=persona.created_at,
            updated_at=persona.updated_at,
            deleted_at=persona.deleted_at,
            daily_profile=daily_profile,
            history=history,
        )

    def complete_daily_profile(self, daily_profile: PatientDailyProfile) -> None:
        if self._daily_profile is not None:
            raise PatientDailyProfileAlreadyCompletedError.create(self._id)

        self._daily_profile = daily_profile

        self._record_event(PatientDailyProfileCompletedEvent.create(self._id, daily_profile))

    def complete_history(self, history: PatientHistory) -> None:
        if self._history is not None:
            raise PatientHistoryAlreadyCompletedError.create(self._id)

        self._history = history

        self._record_event(PatientHistoryCompletedEvent.create(self._id, history))

    def update_daily_profile(self, daily_profile: PatientDailyProfile) -> None:
        if self._daily_profile is None:
            raise PatientDailyProfileNotCompletedError.create(self._id)

        daily_profile.created_at = self._daily_profile.created_at
        self._daily_profile = daily_profile

        self._record_event(PatientDailyProfileUpdatedEvent.create(self._id, daily_profile))

    def update_history(self, history: PatientHistory) -> None:
        if self._history is None:
            raise PatientHistoryNotCompletedError.create(self._id)

        history.created_at = self._history.created_at
        self._history = history

        self._record_event(PatientHistoryUpdatedEvent.create(self._id, history))

    def mark_as_deleted(self) -> None:
        super().mark_as_deleted()
        if self._daily_profile is not None:
            self._daily_profile.deleted_at = self._deleted_at
        if self._history is not None:
            self._history.deleted_at = self._deleted_at

    @property
    def consent(self) -> bool:
        return cast(bool, self._consent)

    @property
    def daily_profile(self) -> PatientDailyProfile | None:
        return self._daily_profile

    @property
    def history(self) -> PatientHistory | None:
        return self._history

    @property
    def external_id(self) -> PersonaExternalId:
        return cast(PersonaExternalId, self._external_id)
