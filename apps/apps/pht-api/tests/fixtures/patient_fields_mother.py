from datetime import datetime

from faker import Faker

from pht_api.domain.patient.aggregates import Patient, PatientAlertThresholds
from pht_api.domain.patient.fields import (
    PatientDailyProfile,
    PatientDailyProfileActivityType,
    PatientDailyProfileDemandLevel,
    PatientDailyProfileEnergyLevel,
    PatientHistory,
)
from pht_api.domain.persona.fields import PersonaId, PersonaType
from tests.fixtures.persona_fields_mother import PersonaIdMother, PersonaMother

_faker = Faker()


class PatientDailyProfileMother:
    @staticmethod
    def random() -> PatientDailyProfile:
        return PatientDailyProfile(
            id=str(_faker.uuid4()),
            activity_type=_faker.random.choice(list(PatientDailyProfileActivityType)),
            activity_level=_faker.random.choice(list(PatientDailyProfileDemandLevel)),
            had_fever=_faker.boolean(),
            had_digestive_symptoms=_faker.boolean(),
            had_sweating=_faker.boolean(),
            took_alcohol=_faker.boolean(),
            consumed_caffeine=_faker.random.choice(list(PatientDailyProfileDemandLevel)),
            dizziness=_faker.boolean(),
            energy_level=_faker.random.choice(list(PatientDailyProfileEnergyLevel)),
        )

    @staticmethod
    def create(
        activity_type: PatientDailyProfileActivityType = PatientDailyProfileActivityType.NONE,
        activity_level: PatientDailyProfileDemandLevel = PatientDailyProfileDemandLevel.LOW,
        had_fever: bool = False,
        had_digestive_symptoms: bool = False,
        had_sweating: bool = False,
        took_alcohol: bool = False,
        consumed_caffeine: PatientDailyProfileDemandLevel = PatientDailyProfileDemandLevel.LOW,
        dizziness: bool = False,
        energy_level: PatientDailyProfileEnergyLevel = PatientDailyProfileEnergyLevel.MEDIUM,
        id: str | None = None,
    ) -> PatientDailyProfile:
        return PatientDailyProfile(
            id=id or str(_faker.uuid4()),
            activity_type=activity_type,
            activity_level=activity_level,
            had_fever=had_fever,
            had_digestive_symptoms=had_digestive_symptoms,
            had_sweating=had_sweating,
            took_alcohol=took_alcohol,
            consumed_caffeine=consumed_caffeine,
            dizziness=dizziness,
            energy_level=energy_level,
        )


class PatientHistoryMother:
    @staticmethod
    def random() -> PatientHistory:
        return PatientHistory(
            is_diabetic=_faker.boolean(),
            has_heart_disease=_faker.boolean(),
            takes_sglt2_inhibitors=_faker.boolean(),
            takes_diuretics=_faker.boolean(),
        )

    @staticmethod
    def create(
        is_diabetic: bool = False,
        has_heart_disease: bool = False,
        takes_sglt2_inhibitors: bool = False,
        takes_diuretics: bool = False,
    ) -> PatientHistory:
        return PatientHistory(
            is_diabetic=is_diabetic,
            has_heart_disease=has_heart_disease,
            takes_sglt2_inhibitors=takes_sglt2_inhibitors,
            takes_diuretics=takes_diuretics,
        )


class PatientMother:
    @staticmethod
    def create(
        id_: PersonaId | None = None,
        daily_profile: PatientDailyProfile | None = None,
        history: PatientHistory | None = None,
        consent: bool | None = None,
    ) -> Patient:
        base = PersonaMother.create(id_=id_, type_=PersonaType.PATIENT, consent=consent)
        return Patient(
            id_=base.id,
            type_=base.type,
            given_name=base.given_name,
            family_name=base.family_name,
            birth_date=base.birth_date,
            gender=base.gender,
            address=base.address,
            patients_ids=base.patients_ids,
            practitioners_ids=base.practitioners_ids,
            practitioner_typology=base.practitioner_typology,
            consent=base.consent,
            external_id=base.external_id,
            created_at=base.created_at,
            updated_at=base.updated_at,
            deleted_at=base.deleted_at,
            daily_profile=daily_profile,
            history=history,
        )

    @staticmethod
    def with_daily_profile(
        id_: PersonaId | None = None,
        daily_profile: PatientDailyProfile | None = None,
    ) -> Patient:
        return PatientMother.create(
            id_=id_,
            daily_profile=daily_profile or PatientDailyProfileMother.random(),
            history=None,
        )

    @staticmethod
    def with_history(
        id_: PersonaId | None = None,
        history: PatientHistory | None = None,
    ) -> Patient:
        return PatientMother.create(
            id_=id_,
            daily_profile=None,
            history=history or PatientHistoryMother.random(),
        )

    @staticmethod
    def with_profile_and_history(
        id_: PersonaId | None = None,
        daily_profile: PatientDailyProfile | None = None,
        history: PatientHistory | None = None,
    ) -> Patient:
        return PatientMother.create(
            id_=id_,
            daily_profile=daily_profile or PatientDailyProfileMother.random(),
            history=history or PatientHistoryMother.random(),
        )


def _random_list_float(min_val: float = 0.0, max_val: float = 1.0, size: int = 2) -> list[float]:
    return [_faker.random.uniform(min_val, max_val) for _ in range(size)]


def _random_list_int(min_val: int = 0, max_val: int = 1, size: int = 2) -> list[int]:
    return [_faker.random.randint(min_val, max_val) for _ in range(size)]


class PatientAlertThresholdsMother:
    @classmethod
    def random(cls) -> PatientAlertThresholds:
        created = _faker.date_time()
        return cls.create(
            patient_id=PersonaIdMother.random(),
            hydration_alert_enabled=_faker.boolean(),
            biomarker_alert_enabled=_faker.boolean(),
            usg=_random_list_float(),
            conductivity=_random_list_float(),
            volume=_random_list_float(),
            flowmetry=_random_list_float(),
            hematuria=_random_list_float(),
            ph=_random_list_float(),
            colorimetry=_random_list_int(),
            hydration_score=_random_list_int(),
            created_at=created,
            updated_at=created,
            deleted_at=None,
        )

    @staticmethod
    def create(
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
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
        deleted_at: datetime | None = None,
    ) -> PatientAlertThresholds:
        created = created_at or _faker.date_time()
        updated = updated_at or created
        return PatientAlertThresholds(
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
            created_at=created,
            updated_at=updated,
            deleted_at=deleted_at,
        )
