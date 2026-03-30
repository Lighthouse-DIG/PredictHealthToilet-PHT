from json import loads

from pht_api.infrastructure.env import Env
from pht_api.infrastructure.postgres_event_bus import PostgresEventBus
from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx, postgres_database_pool_ctx
from pht_api.shared.events import Event


class TestPostgresEventBus:
    async def test_publish_saves_events_to_database(self) -> None:
        async with postgres_database_pool_ctx(Env()) as pool:
            event_bus = PostgresEventBus(pool)
            event = Event(type="test", attributes={"test": "test"})

            await event_bus.publish(event)

            async with postgres_database_connection_ctx(pool) as conn:
                row = await conn.fetchrow("SELECT * FROM events WHERE id = $1", event.id)
                assert row is not None
                assert str(row["id"]) == event.id
                assert row["occurred_on"] == event.occurred_on
                assert row["type"] == event.type
                assert loads(row["attributes"]) == event.attributes

                await conn.execute("DELETE FROM events WHERE id = $1", event.id)
