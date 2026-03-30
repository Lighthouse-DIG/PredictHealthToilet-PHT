from contextvars import ContextVar
from enum import StrEnum

from pydantic import BaseModel, Field


class ActorType(StrEnum):
    ANONYMOUS = "anonymous"
    USER = "user"
    SYSTEM = "system"


class Actor(BaseModel):
    type: ActorType = Field(default=ActorType.ANONYMOUS)
    id: str


_actor_request_scoped: ContextVar[Actor | None] = ContextVar(
    "actor_request_scoped_connection",
    default=None,
)


def actor_get_request_scoped() -> Actor | None:
    return _actor_request_scoped.get()


def actor_set_request_scoped(actor_type: ActorType, actor_id: str) -> None:
    _actor_request_scoped.set(Actor(type=actor_type, id=actor_id))
