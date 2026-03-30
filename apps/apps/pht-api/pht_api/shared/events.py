from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field

from pht_api.shared.timestamps import now_utc


class Event(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    occurred_on: datetime = Field(default_factory=now_utc)
    type: str
    attributes: dict[str, Any] = Field(default_factory=dict)
    meta: dict[str, Any] = Field(default_factory=dict)


class EventRepository(ABC):
    @abstractmethod
    async def find_all(self, hours_ago: int, types: set[str], limit: int) -> list[Event]: ...


class EventBus(ABC):
    @abstractmethod
    async def publish(self, *events: Event) -> None: ...
