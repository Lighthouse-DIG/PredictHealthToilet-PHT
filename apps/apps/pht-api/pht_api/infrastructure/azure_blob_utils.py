from contextlib import asynccontextmanager
from typing import AsyncGenerator

from azure.core.credentials import AzureNamedKeyCredential
from azure.storage.blob.aio import BlobServiceClient

from pht_api.infrastructure.env import Env


@asynccontextmanager
async def azure_blob_service_client_ctx(env: Env) -> AsyncGenerator[BlobServiceClient, None]:
    async def create_client() -> BlobServiceClient:
        return BlobServiceClient(
            account_url=env.azure_storage_url,
            credential=AzureNamedKeyCredential(
                env.azure_storage_account_name,
                env.azure_storage_account_key,
            ),
        )

    client = await create_client()
    yield client
    await client.close()


async def azure_blob_service_client_is_ready(client: BlobServiceClient) -> bool:
    return await client.get_service_properties() is not None
