from logging import Logger

from pht_api.shared.events import Event, EventBus


class LoggerEventBus(EventBus):
    __slots__ = ("_logger",)

    def __init__(self, logger: Logger) -> None:
        self._logger = logger

    async def publish(self, *events: Event) -> None:
        for event in events:
            self._logger.info(event.model_dump_json())
