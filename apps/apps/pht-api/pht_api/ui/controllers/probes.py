from typing import Annotated, Literal

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from pht_api.infrastructure.azure_blob_utils import azure_blob_service_client_is_ready
from pht_api.infrastructure.container import Container
from pht_api.infrastructure.postgres_utils import postgres_database_pool_is_ready

router = APIRouter()


class HealthcheckResponse(BaseModel):
    status: Literal["ok", "ko"]
    errors: list[str] = []

    @property
    def status_code(self) -> int:
        return status.HTTP_200_OK if self.status == "ok" else status.HTTP_503_SERVICE_UNAVAILABLE


@router.get("/", include_in_schema=False)
@router.get("/health", include_in_schema=False)
@router.get(
    "/healthcheck",
    summary="Health check",
    description="Returns API health status.",
    responses={200: {"description": "API is healthy"}},
)
@router.get(
    "/startup",
    summary="Startup probe",
    description="Returns 200 if the replica is ready to serve traffic.",
    responses={200: {"description": "Replica is ready to serve traffic"}},
)
@router.get(
    "/liveness",
    summary="Liveness probe",
    description="Returns 200 if the replica is still alive.",
    responses={200: {"description": "Replica is still alive"}},
)
def get_liveness_route() -> HealthcheckResponse:
    return HealthcheckResponse(status="ok")


@router.get(
    "/readiness",
    summary="Readiness probe",
    description="Returns 200 if the replica can serve traffic",
    response_model=HealthcheckResponse,
    responses={
        200: {"description": "Replica is ready to serve traffic"},
        503: {"description": "Not ready to serve traffic"},
    },
)
@inject
async def get_readiness_route(container: Annotated[Container, Depends(Provide[Container])]) -> JSONResponse:
    errors = []

    try:
        postgres_database_pool = await container.postgres_database_pool()
        if not await postgres_database_pool_is_ready(postgres_database_pool):
            errors.append("Database is not ready")
    except Exception as err:
        errors.append(f"Database readiness error: {err}")

    try:
        azure_blob_service_client = await container.azure_blob_service_client()  # type: ignore
        if not await azure_blob_service_client_is_ready(azure_blob_service_client):
            errors.append("Storage is not ready")
    except Exception as err:
        errors.append(f"Storage readiness error: {err}")

    response = HealthcheckResponse(status="ok" if not errors else "ko", errors=errors)

    return JSONResponse(status_code=response.status_code, content=response.model_dump())
