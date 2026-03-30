import uuid
from pydantic import BaseModel, Field, field_validator

from schemas.explanations import PopulationDehydrationExplanation

class PopulationDehydrationOutput(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    country: str
    state: str
    city: str
    hriPrediction: int
    riskPercentage: float
    isHeatWave: bool
    explanations: list[PopulationDehydrationExplanation] = Field(default_factory=list)

    @field_validator("state", "city", mode="before")
    @classmethod
    def cast_int_to_str(cls, v):
        if isinstance(v, int):
            return str(v)
        return v
    
    @field_validator("hriPrediction", mode="before")
    @classmethod
    def round_float_to_int(cls, v):
        if isinstance(v, float):
            return round(v)
        return v