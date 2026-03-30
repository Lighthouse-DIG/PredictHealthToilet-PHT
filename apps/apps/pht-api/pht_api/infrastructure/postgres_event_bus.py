from json import dumps

from asyncpg import Pool

from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx
from pht_api.shared.events import Event, EventBus


class PostgresEventBus(EventBus):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def publish(self, *events: Event) -> None:
        query = """
            INSERT INTO events (id, occurred_on, type, attributes, meta)
            VALUES ($1, $2, $3, $4, $5)
        """
        async with postgres_database_connection_ctx(self._pool) as conn:
            for event in events:
                await conn.execute(
                    query,
                    event.id,
                    event.occurred_on,
                    event.type,
                    dumps(event.attributes),
                    dumps(event.meta),
                )
