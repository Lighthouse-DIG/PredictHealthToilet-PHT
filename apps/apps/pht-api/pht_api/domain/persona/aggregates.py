from datetime import datetime
from typing import Self, cast

from pht_api.domain.persona.errors import (
    PersonaConsentRequiredError,
    PersonaExternalIdRequiredError,
    PersonaPractitionerTypologyNotAllowedError,
    PersonaPractitionerTypologyRequiredError,
    PractitionerAlreadyAssignedError,
    PractitionerNotAssignedError,
)
from pht_api.domain.persona.events import (
    PersonaConsentAcceptedEvent,
    PersonaCreatedEvent,
    PersonaDeletedEvent,
    PersonaUpdatedEvent,
    PractitionerAssignedToPatientEvent,
    PractitionerUnassignedFromPatientEvent,
)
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


class Persona(AggregateRoot, TimestampsAggregate):
    _id: PersonaId
    _type: PersonaType
    _given_name: PersonaGivenName
    _family_name: PersonaFamilyName
    _birth_date: PersonaBirthDate
    _gender: PersonaGender
    _address: PersonaAddress
    _patients_ids: set[PersonaId]
    _practitioners_ids: set[PersonaId]
    _practitioner_typology: PractitionerTypology | None
    _consent: bool | None
    _external_id: PersonaExternalId | None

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
    ) -> None:
        AggregateRoot.__init__(self)
        TimestampsAggregate.__init__(self, created_at, updated_at, deleted_at)
        self._id = id_
        self._type = type_
        self._given_name = given_name
        self._family_name = family_name
        self._birth_date = birth_date
        self._gender = gender
        self._address = address
        self._patients_ids = patients_ids
        self._practitioners_ids = practitioners_ids
        self._practitioner_typology = practitioner_typology
        self._consent = consent
        self._external_id = external_id

    @classmethod
    def create(
        cls,
        id_: PersonaId,
        type_: PersonaType,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        practitioner_typology: PractitionerTypology | None,
        consent: bool | None = None,
        external_id: PersonaExternalId | None = None,
    ) -> Self:
        now = now_utc()

        if type_ == PersonaType.PRACTITIONER and practitioner_typology is None:
            raise PersonaPractitionerTypologyRequiredError.create(id_)

        if type_ in {PersonaType.PATIENT, PersonaType.ADMINISTRATOR} and practitioner_typology is not None:
            raise PersonaPractitionerTypologyNotAllowedError.create(id_)

        if type_ is PersonaType.PATIENT and external_id is None:
            raise PersonaExternalIdRequiredError.create(id_)

        aggregate = cls(
            id_=id_,
            type_=type_,
            given_name=given_name,
            family_name=family_name,
            birth_date=birth_date,
            gender=gender,
            address=address,
            patients_ids=set(),
            practitioners_ids=set(),
            practitioner_typology=practitioner_typology,
            consent=False if type_ == PersonaType.PATIENT else consent,
            external_id=external_id,
            created_at=now,
            updated_at=now,
            deleted_at=None,
        )

        aggregate._record_event(PersonaCreatedEvent.create(id_, type_, given_name, family_name, birth_date, gender, address, practitioner_typology, now))

        return aggregate

    def update(
        self,
        given_name: PersonaGivenName,
        family_name: PersonaFamilyName,
        birth_date: PersonaBirthDate,
        gender: PersonaGender,
        address: PersonaAddress,
        practitioner_typology: PractitionerTypology | None,
        external_id: PersonaExternalId | None,
    ) -> None:
        self._given_name = given_name
        self._family_name = family_name
        self._birth_date = birth_date
        self._gender = gender
        self._address = address
        self._practitioner_typology = practitioner_typology
        self._external_id = external_id
        self._updated_at = now_utc()

        self._record_event(
            PersonaUpdatedEvent.create(
                self._id,
                self._type,
                self._given_name,
                self._family_name,
                self._birth_date,
                self._gender,
                self._address,
                self._practitioner_typology,
                self._external_id,
                self._updated_at,
            )
        )

    def accept_consent(self) -> None:
        if self._type in (PersonaType.PATIENT, PersonaType.PRACTITIONER) and not self._consent:
            self._consent = True
            self._updated_at = now_utc()

            self._record_event(PersonaConsentAcceptedEvent.create(self._id, self._type, self._updated_at))

    def has_patient(self, patient_id: PersonaId) -> bool:
        return patient_id in self._patients_ids

    def has_practitioner(self, practitioner_id: PersonaId) -> bool:
        return practitioner_id in self._practitioners_ids

    def assign_practitioner(self, practitioner_id: PersonaId) -> None:
        if self._type == PersonaType.PATIENT and not self._consent:
            raise PersonaConsentRequiredError.create(self._id)

        if practitioner_id in self._practitioners_ids:
            raise PractitionerAlreadyAssignedError.create(self._id, practitioner_id)

        self._practitioners_ids.add(practitioner_id)
        self._updated_at = now_utc()

        self._record_event(
            PractitionerAssignedToPatientEvent.create(
                patient_id=self._id,
                practitioner_id=practitioner_id,
                updated_at=self._updated_at,
            ),
        )

    def unassign_practitioner(self, practitioner_id: PersonaId) -> None:
        if self._type == PersonaType.PATIENT and not self._consent:
            raise PersonaConsentRequiredError.create(self._id)

        if practitioner_id not in self._practitioners_ids:
            raise PractitionerNotAssignedError.create(self._id, practitioner_id)

        self._practitioners_ids.discard(practitioner_id)
        self._updated_at = now_utc()

        self._record_event(
            PractitionerUnassignedFromPatientEvent.create(
                patient_id=self._id,
                practitioner_id=practitioner_id,
                updated_at=self._updated_at,
            ),
        )

    def assign_patient(self, patient_id: PersonaId) -> None:
        if patient_id in self._patients_ids:
            raise PractitionerAlreadyAssignedError.create(patient_id, self._id)

        self._patients_ids.add(patient_id)
        self._updated_at = now_utc()

    def unassign_patient(self, patient_id: PersonaId) -> None:
        if patient_id not in self._patients_ids:
            raise PractitionerNotAssignedError.create(patient_id, self._id)

        self._patients_ids.discard(patient_id)
        self._updated_at = now_utc()

    def mark_as_deleted(self) -> None:
        super()._mark_deleted()

        self._patients_ids.clear()
        self._practitioners_ids.clear()

        self._record_event(
            PersonaDeletedEvent.create(
                self._id,
                self._type,
                self._given_name,
                self._family_name,
                self._birth_date,
                self._gender,
                self._address,
                self._practitioner_typology,
                cast(datetime, self._deleted_at),
            )
        )

    @property
    def id(self) -> PersonaId:
        return self._id

    @property
    def type(self) -> PersonaType:
        return self._type

    @property
    def given_name(self) -> PersonaGivenName:
        return self._given_name

    @property
    def family_name(self) -> PersonaFamilyName:
        return self._family_name

    @property
    def birth_date(self) -> PersonaBirthDate:
        return self._birth_date

    @property
    def gender(self) -> PersonaGender:
        return self._gender

    @property
    def address(self) -> PersonaAddress:
        return self._address

    @property
    def patients_ids(self) -> set[PersonaId]:
        return self._patients_ids

    @property
    def practitioners_ids(self) -> set[PersonaId]:
        return self._practitioners_ids

    @property
    def practitioner_typology(self) -> PractitionerTypology | None:
        return self._practitioner_typology

    @property
    def consent(self) -> bool | None:
        return self._consent

    @property
    def external_id(self) -> PersonaExternalId | None:
        return self._external_id

    @property
    def is_active(self) -> bool:
        return self.deleted_at is None

    @property
    def is_patient(self) -> bool:
        return self._type == PersonaType.PATIENT

    @property
    def is_practitioner(self) -> bool:
        return self._type == PersonaType.PRACTITIONER

    @property
    def is_administrator(self) -> bool:
        return self._type == PersonaType.ADMINISTRATOR
