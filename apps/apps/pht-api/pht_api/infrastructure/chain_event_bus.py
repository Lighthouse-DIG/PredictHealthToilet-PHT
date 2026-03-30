from pydantic import BaseModel

from pht_api.shared.actor import ActorType, actor_get_request_scoped
from pht_api.shared.correlation_id import correlation_id_get_request_scoped
from pht_api.shared.events import Event, EventBus


class EventMeta(BaseModel):
    app_version: str
    correlation_id: str
    actor_id: str
    actor_type: str


class EventBusChain(EventBus):
    __slots__ = (
        "_app_version",
        "_event_buses",
    )

    def __init__(self, app_version: str, event_buses: list[EventBus]) -> None:
        self._app_version = app_version
        self._event_buses = event_buses

    async def publish(self, *events: Event) -> None:
        correlation_id = correlation_id_get_request_scoped().value
        actor = actor_get_request_scoped()
        meta = EventMeta(
            app_version=self._app_version,
            correlation_id=correlation_id_get_request_scoped().value,
            actor_id=actor.id if actor else correlation_id,
            actor_type=actor.type.value if actor else ActorType.ANONYMOUS.value,
        ).model_dump()

        for event_bus in self._event_buses:
            for event in events:
                event.meta |= meta
                await event_bus.publish(event)
