from contextlib import asynccontextmanager
from contextvars import ContextVar
from typing import AsyncGenerator

from asyncpg import Connection, Pool, create_pool

from pht_api.infrastructure.env import Env

_postgres_request_scoped_connection: ContextVar[Connection | None] = ContextVar(
    "postgres_request_scoped_connection",
    default=None,
)


def postgres_get_request_connection() -> Connection | None:
    return _postgres_request_scoped_connection.get()


def postgres_set_request_connection(conn: Connection | None) -> None:
    _postgres_request_scoped_connection.set(conn)


@asynccontextmanager
async def postgres_database_connection_ctx(pool: Pool) -> AsyncGenerator[Connection, None]:
    """Yield a Postgres connection: request-scoped one if set, else from the pool."""
    conn = postgres_get_request_connection()
    if conn is not None:
        yield conn
        return
    async with pool.acquire() as acquired:
        yield acquired


@asynccontextmanager
async def postgres_database_pool_ctx(env: Env) -> AsyncGenerator[Pool, None]:
    pool = await create_pool(
        host=env.postgres_host,
        port=env.postgres_port,
        user=env.postgres_user,
        password=env.postgres_password,
        database=env.postgres_db,
    )
    yield pool
    await pool.close()


async def postgres_database_pool_is_ready(pool: Pool) -> bool:
    async with postgres_database_connection_ctx(pool) as conn:
        return (await conn.fetchval("SELECT 1")) is not None
