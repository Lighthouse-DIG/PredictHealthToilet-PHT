from pht_api.shared.events import Event


class AggregateRoot:
    _domain_events: list[Event]

    def __init__(self) -> None:
        self._domain_events = []

    def _record_event(self, event: Event) -> None:
        self._domain_events.append(event)

    def pull_events(self) -> list[Event]:
        domain_events = self._domain_events
        self._domain_events = []
        return domain_events
