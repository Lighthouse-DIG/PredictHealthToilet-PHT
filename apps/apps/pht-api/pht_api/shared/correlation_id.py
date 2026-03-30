from contextvars import ContextVar
from uuid import uuid4

from pydantic import BaseModel, Field


class CorrelationId(BaseModel):
    value: str = Field(default_factory=lambda: str(uuid4()))


_correlation_id_request_scoped: ContextVar[CorrelationId] = ContextVar(
    "correlation_id_request_scoped_connection",
    default=CorrelationId(),
)


def correlation_id_get_request_scoped() -> CorrelationId:
    return _correlation_id_request_scoped.get()


def correlation_id_set_request_scoped(correlation_id: str) -> None:
    _correlation_id_request_scoped.set(CorrelationId(value=correlation_id))
