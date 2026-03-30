from json import loads

from asyncpg import Pool, Record

from pht_api.infrastructure.postgres_utils import postgres_database_connection_ctx
from pht_api.shared.events import Event, EventRepository


class PostgresEventRepository(EventRepository):
    __slots__ = ("_pool",)

    def __init__(self, pool: Pool) -> None:
        self._pool = pool

    async def find_all(self, hours_ago: int, types: set[str], limit: int) -> list[Event]:
        if types:
            query = "SELECT * FROM events WHERE occurred_on > (NOW() - $1 * INTERVAL '1 hour') AND type = ANY($2) ORDER BY occurred_on DESC LIMIT $3"
            params = (hours_ago, list(types), limit)
        else:
            query = "SELECT * FROM events WHERE occurred_on > (NOW() - $1 * INTERVAL '1 hour') ORDER BY occurred_on DESC LIMIT $2"
            params = (hours_ago, limit)

        async with postgres_database_connection_ctx(self._pool) as conn:
            rows = await conn.fetch(query, *params)
            return [self._row_to_event(row) for row in rows]

    @staticmethod
    def _row_to_event(row: Record) -> Event:
        return Event(
            id=str(row["id"]),
            occurred_on=row["occurred_on"],
            type=row["type"],
            attributes=loads(row["attributes"]),
            meta=loads(row["meta"]),
        )
