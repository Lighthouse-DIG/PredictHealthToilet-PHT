from fastapi import APIRouter
from pydantic import BaseModel

from azure_graph_mock.infrastructure.env import Env

router = APIRouter()


class MeResponse(BaseModel):
    id: str
    mail: str
    userPrincipalName: str


@router.get("/v1.0/me")
@router.get("/v1.0/users/me-token-to-replace")
async def get_me_route() -> MeResponse:
    env = Env()
    return MeResponse(
        id="mock-user",
        mail=env.azure_graph_from,
        userPrincipalName=env.azure_graph_from,
    )
