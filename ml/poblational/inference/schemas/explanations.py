
from enum import Enum
from pydantic import BaseModel

class Language(str, Enum):
    ENGLISH = "en"
    SPANISH = "es"
    CATALAN = "ca"

class PopulationDehydrationExplanation(BaseModel):
    language: Language
    explanation: str