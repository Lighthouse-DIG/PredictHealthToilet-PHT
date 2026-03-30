from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock

from pht_api.application.audit_services import EventsReaderOutput, EventsReaderService
from pht_api.shared.events import Event, EventRepository


class TestEventsReaderService:
    def setup_method(self) -> None:
        self._repository = MagicMock(spec=EventRepository)
        self._service = EventsReaderService(repository=self._repository)

    async def test_execute_calls_repository_with_params(self) -> None:
        hours_ago = 24
        types: set[str] = {"pht.users.created", "pht.users.authenticated"}
        limit = 100

        self._repository.find_all = AsyncMock(return_value=[])

        await self._service.execute(hours_ago=hours_ago, types=types, limit=limit)

        self._repository.find_all.assert_called_once_with(hours_ago, types, limit)

    async def test_execute_returns_empty_list_when_no_events(self) -> None:
        self._repository.find_all = AsyncMock(return_value=[])

        result = await self._service.execute(hours_ago=72, types=set(), limit=10)

        assert result == []

    async def test_execute_returns_events_as_reader_output(self) -> None:
        occurred_on = datetime(2025, 1, 30, 12, 0, 0, tzinfo=timezone.utc)
        events = [
            Event(id="evt-1", occurred_on=occurred_on, type="pht.users.created", attributes={"user_id": "u1"}),
            Event(id="evt-2", occurred_on=occurred_on, type="pht.users.authenticated", attributes={"user_id": "u2"}),
        ]
        self._repository.find_all = AsyncMock(return_value=events)

        result = await self._service.execute(hours_ago=24, types={"pht.users.created"}, limit=10)

        assert len(result) == 2
        assert all(isinstance(item, EventsReaderOutput) for item in result)
        assert result[0].id == "evt-1"
        assert result[0].type == "pht.users.created"
        assert result[0].occurred_on == "2025-01-30T12:00:00+00:00"
        assert result[0].attributes == {"user_id": "u1"}
        assert result[1].id == "evt-2"
        assert result[1].type == "pht.users.authenticated"
        assert result[1].occurred_on == "2025-01-30T12:00:00+00:00"
        assert result[1].attributes == {"user_id": "u2"}

    async def test_execute_transforms_occurred_on_to_iso_string(self) -> None:
        occurred_on = datetime(2025, 6, 15, 8, 30, 45, tzinfo=timezone.utc)
        event = Event(id="evt-iso", occurred_on=occurred_on, type="pht.measurements.created", attributes={})
        self._repository.find_all = AsyncMock(return_value=[event])

        result = await self._service.execute(hours_ago=1, types=set(), limit=1)

        assert len(result) == 1
        assert result[0].occurred_on == "2025-06-15T08:30:45+00:00"
        assert isinstance(result[0].occurred_on, str)
