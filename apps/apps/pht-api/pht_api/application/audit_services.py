from datetime import datetime
from typing import Any

from pydantic import BaseModel, field_validator

from pht_api.shared.events import EventRepository


class EventsReaderOutput(BaseModel):
    id: str
    occurred_on: str
    type: str
    attributes: dict[str, Any]
    meta: dict[str, Any]

    @field_validator("occurred_on", mode="before")
    @staticmethod
    def transform_occurred_on(occurred_on: datetime) -> str:
        return occurred_on.isoformat()


class EventsReaderService:
    __slots__ = ("_repository",)

    def __init__(self, repository: EventRepository) -> None:
        self._repository = repository

    async def execute(self, hours_ago: int, types: set[str], limit: int) -> list[EventsReaderOutput]:
        events = await self._repository.find_all(hours_ago, types, limit)

        return [EventsReaderOutput.model_validate(event.model_dump()) for event in events]
