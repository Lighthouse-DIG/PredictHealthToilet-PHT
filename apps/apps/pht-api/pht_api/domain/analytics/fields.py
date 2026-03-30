from typing import NewType

from pydantic import UUID4, BaseModel

from pht_api.domain.user.fields import UserLanguage

BiomarkerId = NewType("BiomarkerId", str)
DehydrationStateId = NewType("DehydrationStateId", str)


class PopulationDehydrationId(UUID4): ...


class BiomarkerHydrationScoreExplanation(BaseModel):
    language: UserLanguage
    explanation: str


class DehydrationStateExplanation(BaseModel):
    language: UserLanguage
    explanation: str
    recommendation: str


class PopulationDehydrationExplanation(BaseModel):
    language: UserLanguage
    explanation: str
