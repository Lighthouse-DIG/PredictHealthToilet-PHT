from pydantic import BaseModel

from schemas.dehydration_state import States
from schemas.user_profile import ActivityLevel, CaffeineLevel

class RecommendationVariables(BaseModel):
    actual_hydration_state: States = States.E0
    profile_activity_level_24h: ActivityLevel
    profile_caffeine_level_24h: CaffeineLevel
    profile_heavy_sweating_24h: bool
    profile_alcohol_24h: bool
    profile_vomit_diarrhea_48h: bool
    profile_fever_48h: bool
    clinical_history_diabetes: bool
    clinical_history_heart_disease: bool
    clinical_history_diuretics: bool
    clinical_history_sglt2_inhibitor: bool
    weather_is_heat_wave: bool

    patientId: str = "Anonymous"
    urineId: str = "No urine ID"


class ProfileRecommendationVars(BaseModel):
    profile_activity_level_24h: ActivityLevel = ActivityLevel.ACTIVITY_LOW
    profile_caffeine_level_24h: CaffeineLevel = CaffeineLevel.CAFFEINE_LOW
    profile_heavy_sweating_24h: bool = False
    profile_alcohol_24h: bool = False
    profile_vomit_diarrhea_48h: bool = False
    profile_fever_48h: bool = False


class ClinicalHistoryRecommendationVars(BaseModel):
    clinical_history_diabetes: bool = False
    clinical_history_heart_disease: bool = False
    clinical_history_diuretics: bool = False
    clinical_history_sglt2_inhibitor: bool = False

class WeatherRecommendationVars(BaseModel):
    weather_is_heat_wave: bool = False