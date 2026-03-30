from datetime import datetime
from pydantic import BaseModel
from schemas.user_profile import DailyProfile, HistoryProfile
from schemas.dehydration_state import DehydrationStateInput
from schemas.population_dehydration import PopulationDehydrationInput
from schemas.biomarkers import BiomarkerInput

class Address(BaseModel):
    country: str
    state: str
    city: str

class UserAnalytics(BaseModel):
    id: str = ""  # = externalId
    address: Address = Address(country="Unknown", state="Unknown", city="Unknown")
    dailyProfiles: list[DailyProfile] = []
    history: HistoryProfile | None = None
    populationDehydration: PopulationDehydrationInput = PopulationDehydrationInput()
    biomarkers: list[BiomarkerInput] = []
    dehydrationStates: list[DehydrationStateInput] = []
    createdAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"
    updatedAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"