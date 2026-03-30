from enum import IntEnum
from datetime import datetime
from pydantic import BaseModel, AliasChoices, Field

from column_utils import URINE_ID
from schemas.explanations import DHSExplanation

class States(IntEnum):
    E0 = 0  # No dehydration
    E1 = 1  # Mild dehydration
    E2 = 2  # Moderate dehydration
    E3 = 3  # Severe dehydration
    E4 = 4  # Recovered from dehydration

class DehydrationStateOutput(BaseModel):
    id: str = Field(validation_alias=AliasChoices('id', URINE_ID))
    patientId: str
    state: States
    explanations: list[DHSExplanation]

class DehydrationStateInput(BaseModel):
    id: str = "No ID"
    state: States = States.E0
    createdAt: str = f"{datetime.now().isoformat(timespec='seconds')}Z"