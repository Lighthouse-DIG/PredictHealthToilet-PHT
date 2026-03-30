from typing import Annotated, Any

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, Query, status
from pydantic import BaseModel, Field

from pht_api.application.audit_services import EventsReaderService
from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserScope
from pht_api.infrastructure.container import Container
from pht_api.ui.middleware.security import require_scopes
from pht_api.ui.schemas import RESP_401, RESP_422

router = APIRouter()


class EventResponse(BaseModel):
    id: str
    occurred_on: str = Field(..., serialization_alias="occurredOn")
    type: str
    attributes: dict[str, Any]
    meta: dict[str, Any]


@router.get(
    path="/events",
    status_code=status.HTTP_200_OK,
    response_model=list[EventResponse],
    summary="List audit events",
    description="List persisted domain events within a time window, optionally filtered by type. **RBAC**: Bearer with role:super-admin only.",
    responses={
        200: {
            "description": "List of events",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "id": "evt-1",
                            "occurredOn": "2025-02-04T12:00:00Z",
                            "type": "pht.users.authenticated",
                            "attributes": {"userId": "uuid"},
                            "meta": {},
                        }
                    ]
                }
            },
        },
        401: RESP_401,
        422: RESP_422,
    },
)
@inject
async def get_events_route(
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN}))],
    service: Annotated[EventsReaderService, Depends(Provide[Container.events_reader_service])],
    hours_ago: int = Query(default=24, ge=0, le=8766, alias="hoursAgo"),
    types: set[str] = Query(default=set[str]()),
    limit: int = Query(default=1000, ge=1, le=100_000),
) -> list[EventResponse]:
    events = await service.execute(hours_ago, types, limit)
    return [EventResponse.model_validate(event.model_dump()) for event in events]
