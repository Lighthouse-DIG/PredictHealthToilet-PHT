from json import dumps

from azure.storage.blob import ContentSettings
from azure.storage.blob.aio import BlobServiceClient

from pht_api.domain.measurement.aggregates import Measurement
from pht_api.domain.measurement.repositories import MeasurementRepository


class AzureBlobMeasurementRepository(MeasurementRepository):
    __slots__ = ("_client", "_container_name")

    def __init__(self, client: BlobServiceClient, container_name: str) -> None:
        self._client = client
        self._container_name = container_name

    async def _create_container(self) -> None:
        async with self._client.get_container_client(self._container_name) as client:
            if not await client.exists():
                await client.create_container()

    async def _create_blob(self, blob: str, data: bytes, metadata: dict[str, str]) -> None:
        async with self._client.get_blob_client(container=self._container_name, blob=blob) as client:
            await client.upload_blob(
                data=data,
                overwrite=True,
                metadata=metadata,
                content_settings=ContentSettings(content_type="application/json", content_encoding="utf-8"),
            )

    async def save(self, measurement: Measurement) -> None:
        await self._create_container()
        await self._create_blob(
            blob=f"{measurement.type}/{measurement.id}.json",
            data=dumps(measurement.data).encode(),
            metadata={
                "id": measurement.id,
                "type": measurement.type,
                "created_at": measurement.created_at.isoformat(),
            },
        )
