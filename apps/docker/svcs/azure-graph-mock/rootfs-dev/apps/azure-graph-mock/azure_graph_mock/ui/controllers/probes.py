from typing import Literal

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

router = APIRouter()


class HealthcheckResponse(BaseModel):
    status: Literal["ok", "ko"]
    errors: list[str] = []

    @property
    def status_code(self) -> int:
        return (
            status.HTTP_200_OK
            if self.status == "ok"
            else status.HTTP_503_SERVICE_UNAVAILABLE
        )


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
async def get_readiness_route() -> JSONResponse:
    return JSONResponse(
        status_code=200, content=HealthcheckResponse(status="ok").model_dump()
    )
