from datetime import datetime
from enum import IntEnum

from pydantic import BaseModel, Field

from pht_api.shared.timestamps import now_utc


class PatientDailyProfileActivityType(IntEnum):
    NONE = 0
    WALKING_LIGHT = 1
    WALKING_LONG = 2
    STRENGTH_TRAINING = 3
    CARDIO_MODERATE = 4
    CARDIO_INTENSE = 5
    SPORT_TEAM = 6
    ENDURANCE = 7
    OUTDOOR_WORK = 8
    SWIMMING = 9
    HOT_YOGA_SAUNA = 10
    OTHER = 11


class PatientDailyProfileDemandLevel(IntEnum):
    LOW = 0
    MEDIUM = 1
    HIGH = 2


class PatientDailyProfileEnergyLevel(IntEnum):
    LOW = 0
    MEDIUM = 1
    HIGH = 2


class PatientDailyProfile(BaseModel):
    id: str
    activity_type: PatientDailyProfileActivityType
    activity_level: PatientDailyProfileDemandLevel
    had_fever: bool
    had_digestive_symptoms: bool
    had_sweating: bool
    took_alcohol: bool
    consumed_caffeine: PatientDailyProfileDemandLevel
    dizziness: bool
    energy_level: PatientDailyProfileEnergyLevel
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    deleted_at: datetime | None = None


class PatientHistory(BaseModel):
    is_diabetic: bool
    has_heart_disease: bool
    takes_sglt2_inhibitors: bool
    takes_diuretics: bool
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    deleted_at: datetime | None = None
