#!/usr/bin/env python3
"""
One-off script: read all JSON files from Azure Blob "urine/" directory,
and for each distinct user_id in the content, ensure a user and patient persona
exist with that external_id (creating them with random data if missing).
"""

from __future__ import annotations

from asyncio import run
from datetime import date, datetime, timezone
from json import JSONDecodeError, loads
from logging import INFO, basicConfig, getLogger
from os import environ
from uuid import uuid4

from asyncpg import Pool, create_pool
from azure.core.credentials import AzureNamedKeyCredential
from azure.storage.blob import BlobServiceClient
from pwdlib import PasswordHash

basicConfig(level=INFO, format="%(levelname)s %(message)s")
logger = getLogger(__name__)

# Default env (override with POSTGRES_*, AZURE_STORAGE_*)
POSTGRES_HOST = environ.get("POSTGRES_HOST", "postgres")
POSTGRES_PORT = int(environ.get("POSTGRES_PORT", "5432"))
POSTGRES_USER = environ.get("POSTGRES_USER", "pht")
POSTGRES_PASSWORD = environ.get("POSTGRES_PASSWORD", "1234asdf")
POSTGRES_DB = environ.get("POSTGRES_DB", "pht")
AZURE_STORAGE_URL = environ.get("AZURE_STORAGE_URL", "http://azure-blob-storage:10000/pht")
AZURE_STORAGE_ACCOUNT_NAME = environ.get("AZURE_STORAGE_ACCOUNT_NAME", "pht")
AZURE_STORAGE_ACCOUNT_KEY = environ.get("AZURE_STORAGE_ACCOUNT_KEY", "MTIzNGFzZGY==")
AZURE_STORAGE_CONTAINER_NAME = environ.get("AZURE_STORAGE_CONTAINER_NAME", "measurements")

PASSWORD_HASHER = PasswordHash.recommended()


def collect_user_ids_from_urine_blobs(container_name: str) -> set[str]:
    """List blobs under urine/ and extract user_id (or userID) from each JSON. Returns distinct set."""
    client = BlobServiceClient(
        account_url=AZURE_STORAGE_URL,
        credential=AzureNamedKeyCredential(AZURE_STORAGE_ACCOUNT_NAME, AZURE_STORAGE_ACCOUNT_KEY),
    )
    container = client.get_container_client(container_name)
    user_ids: set[str] = set()
    for blob in container.list_blobs(name_starts_with="urine/"):
        if not blob.name.endswith(".json"):
            continue
        try:
            bc = container.get_blob_client(blob.name)
            raw = bc.download_blob().readall()
            data = raw.decode() if isinstance(raw, bytes) else raw
            obj = loads(data)
            uid = obj.get("user_id") or obj.get("userID")
            if uid is not None and str(uid).strip():
                user_ids.add(str(uid).strip())
        except (JSONDecodeError, KeyError, Exception) as e:
            logger.warning("Skip blob %s: %s", blob.name, e)
    return user_ids


async def ensure_user_and_patient_for_external_id(
    pool: Pool,
    external_id: str,
) -> None:
    """If no persona has this external_id, create a user and patient persona (random data, external_id fixed)."""
    async with pool.acquire() as conn:
        exists = await conn.fetchval(
            "SELECT 1 FROM personas WHERE external_id = $1 AND deleted_at IS NULL",
            external_id,
        )
        if exists:
            logger.info("Persona already exists for external_id=%s", external_id)
            return

    user_id = str(uuid4())
    now = datetime.now(timezone.utc)

    async with pool.acquire() as conn:
        async with conn.transaction():
            await conn.execute(
                """
                INSERT INTO users (id, username, email, password, scopes, preferred_language, created_at, updated_at, deleted_at)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9)
                """,
                user_id,
                f"pht_urine_{external_id}",
                None,
                PASSWORD_HASHER.hash("1234asdf"),
                ["role:patient"],
                "es",
                now,
                now,
                None,
            )
            await conn.execute(
                """
                INSERT INTO personas (
                    id, type, given_name, family_name, birth_date, gender,
                    address, patients_ids, practitioners_ids, typology, consent, external_id,
                    created_at, updated_at, deleted_at
                )
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13, $14, $15)
                """,
                user_id,
                "patient",
                "Unknown Given Name",
                "Unknown Family Name",
                date(2000, 1, 1),
                "unknown",
                {
                    "use": "home",
                    "country": "ES",
                    "state": "08",  # Barcelona
                    "city": "279",  # Barcelona
                    "postal_code": "08001",  # Barcelona
                },
                [],
                [],
                None,
                None,
                external_id,
                now,
                now,
                None,
            )
    logger.info("Created user %s and patient persona with external_id=%s", user_id, external_id)


async def main() -> None:
    container_name = AZURE_STORAGE_CONTAINER_NAME
    logger.info("Listing urine blobs in container=%s", container_name)
    user_ids = collect_user_ids_from_urine_blobs(container_name)
    logger.info("Found %d distinct user_id(s) in urine JSON files", len(user_ids))

    if not user_ids:
        logger.info("Nothing to sync.")
        return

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
        for external_id in sorted(user_ids):
            try:
                await ensure_user_and_patient_for_external_id(pool, external_id)
            except Exception as e:
                logger.exception("Failed to ensure user/persona for external_id=%s: %s", external_id, e)
    finally:
        await pool.close()


if __name__ == "__main__":
    run(main())
