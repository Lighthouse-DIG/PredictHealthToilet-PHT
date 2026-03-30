
from enum import Enum
from pydantic import BaseModel

class Language(str, Enum):
    ENGLISH = "en"
    SPANISH = "es"
    CATALAN = "ca"

class ScoreExplanation(BaseModel):
    language: Language
    explanation: str

class DHSExplanation(BaseModel):
    language: Language
    explanation: str
    recommendation: str

class PopulationDehydrationExplanation(BaseModel):
    language: Language
    explanation: str