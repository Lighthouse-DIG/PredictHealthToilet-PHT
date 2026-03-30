from datetime import datetime
from pydantic import BaseModel

from schemas.explanations import PopulationDehydrationExplanation

class PopulationDehydrationInput(BaseModel):
    isHeatWave: bool = False
    createdAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"

class PopulationDehydrationOutput(BaseModel):
    country: str
    state: str
    city: str
    hriPrediction: int
    riskPercentage: float
    isHeatWave: bool
    explanations: list[PopulationDehydrationExplanation]