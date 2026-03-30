from pht_api.infrastructure.azure_blob_measurement_repository import AzureBlobMeasurementRepository
from pht_api.infrastructure.azure_blob_utils import azure_blob_service_client_ctx
from pht_api.infrastructure.env import Env
from tests.fixtures.measurement_fields_mother import MeasurementMother


class TestAzureBlobMeasurementRepository:
    async def test_save(self) -> None:
        env = Env()
        container_name = env.azure_storage_container_name
        async with azure_blob_service_client_ctx(env) as client:
            repository = AzureBlobMeasurementRepository(client, container_name)

            measurement = MeasurementMother.create()

            await repository.save(measurement)

            async with client.get_blob_client(container=container_name, blob=f"{measurement.type}/{measurement.id}.json") as blob_client:
                assert await blob_client.exists()
                await blob_client.delete_blob()
