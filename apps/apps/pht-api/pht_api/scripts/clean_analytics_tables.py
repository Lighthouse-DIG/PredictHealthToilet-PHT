#!/usr/bin/env python3
"""
One-off script: truncate analytics-related tables (biomarkers, dehydration states, etc.)
in order to reset analytics data.
"""

from __future__ import annotations

from asyncio import run
from logging import INFO, basicConfig, getLogger
from os import environ

from asyncpg import create_pool

basicConfig(level=INFO, format="%(levelname)s %(message)s")
logger = getLogger(__name__)


# Default env (override with POSTGRES_*)
POSTGRES_HOST = environ.get("POSTGRES_HOST", "postgres")
POSTGRES_PORT = int(environ.get("POSTGRES_PORT", "5432"))
POSTGRES_USER = environ.get("POSTGRES_USER", "pht")
POSTGRES_PASSWORD = environ.get("POSTGRES_PASSWORD", "1234asdf")
POSTGRES_DB = environ.get("POSTGRES_DB", "pht")

TRUNCATE_TABLES: list[str] = [
    "biomarkers",
    "biomarker_hydration_score_explanations",
    "dehydration_states",
    "dehydration_state_explanations",
]


async def main() -> None:
    logger.info("Truncating %d analytics table(s)", len(TRUNCATE_TABLES))

    pool = await create_pool(
        host=POSTGRES_HOST,
        port=POSTGRES_PORT,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD,
        database=POSTGRES_DB,
        min_size=1,
        max_size=4,
    )
    try:
        async with pool.acquire() as conn:
            for table in TRUNCATE_TABLES:
                try:
                    logger.info("Truncating table %s...", table)
                    await conn.execute(f"TRUNCATE TABLE {table} CASCADE")
                except Exception as e:
                    logger.exception("Failed to truncate table %s: %s", table, e)
    finally:
        await pool.close()

    logger.info("Done.")


if __name__ == "__main__":
    run(main())
