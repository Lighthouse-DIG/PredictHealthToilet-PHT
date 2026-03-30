from api.user import get_patient_analytics
from schemas.biomarkers import BiomarkerInput
from schemas.user_profile import DailyProfile, HistoryProfile
from schemas.dehydration_state import DehydrationStateInput
from schemas.population_dehydration import PopulationDehydrationInput

class UserAnalyticsBBDDInfoFetcher:
    def __init__(self, user_id: str, api_token: str):
        self.external_user_id = user_id
        self.bbdd_data = get_patient_analytics(user_id, api_token)
        self.patient_id = self.bbdd_data.id if hasattr(self.bbdd_data, 'id') else "Anonymous"

    def get_patient_id(self):
        return self.patient_id

    def get_user_urine_info_from_wsc_api(self) -> list[BiomarkerInput]:
        return self.bbdd_data.biomarkers

    def get_user_profile_info_from_wsc_api(self) -> list[DailyProfile]:
        return self.bbdd_data.dailyProfiles

    def get_user_clinical_history_from_wsc_api(self) -> HistoryProfile:
        return self.bbdd_data.history if self.bbdd_data.history is not None else HistoryProfile()

    def get_last_hydration_state_from_wsc_api(self) -> DehydrationStateInput:
        return self.bbdd_data.dehydrationStates[-1] if self.bbdd_data.dehydrationStates else DehydrationStateInput()

    def get_weather_info_from_wsc_api(self) -> PopulationDehydrationInput:
        return self.bbdd_data.populationDehydration