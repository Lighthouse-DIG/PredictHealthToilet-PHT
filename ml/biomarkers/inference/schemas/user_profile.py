from datetime import datetime
from enum import IntEnum
from pydantic import BaseModel

class ActivityLevel(IntEnum):
    ACTIVITY_LOW = 0
    ACTIVITY_MED = 1
    ACTIVITY_HIGH = 2

class CaffeineLevel(IntEnum):
    CAFFEINE_LOW = 0
    CAFFEINE_MED = 1
    CAFFEINE_HIGH = 2

class EnergyLevel(IntEnum):
    ENERGY_LOW = 0
    ENERGY_MED = 1
    ENERGY_HIGH = 2

class DailyProfile(BaseModel):
    activityType: int
    activityLevel: ActivityLevel
    energyLevel: EnergyLevel
    hadFever: bool
    hadDigestiveSymptoms: bool
    hadSweating: bool
    tookAlcohol: bool
    consumedCaffeine: CaffeineLevel
    dizziness: bool
    createdAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"
    updatedAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"

class HistoryProfile(BaseModel):
    isDiabetic: bool = False
    hasHeartDisease: bool = False
    takesSglt2Inhibitors: bool = False
    takesDiuretics: bool = False
    createdAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"
    updatedAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"