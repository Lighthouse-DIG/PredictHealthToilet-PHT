from datetime import datetime
from pydantic import AliasChoices, BaseModel, Field

from schemas.explanations import ScoreExplanation
from column_utils import URINE_ID


class BiomarkerInput(BaseModel):
    id: str
    usg: float
    conductivity: float
    volume: float
    flowmetry: float
    hematuria: float
    pH: float
    colorimetry: int
    hydrationScore: int
    createdAt: str

class BiomarkerOutput(BaseModel):
    id: str = Field(validation_alias=AliasChoices('id', URINE_ID))
    patientId: str
    usg: float
    conductivity: float
    volume: float
    flowmetry: float
    hematuria: float
    pH: float
    colorimetry: int
    hydrationScore: int = Field(validation_alias=AliasChoices('hydrationScore', 'hydration_score'))
    scoreExplanations: list[ScoreExplanation] = []
    occurredAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"