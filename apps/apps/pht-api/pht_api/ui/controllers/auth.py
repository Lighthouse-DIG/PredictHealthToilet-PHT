from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel

from pht_api.application.user_services import UserAuthenticatorService, UsernameOrEmail
from pht_api.domain.user.errors import UserAuthenticatorError
from pht_api.domain.user.fields import UserPlainPassword, UserScopes
from pht_api.infrastructure.container import Container
from pht_api.ui.schemas import RESP_422, ErrorDetail

router = APIRouter()


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@router.post(
    path="/token",
    status_code=status.HTTP_200_OK,
    response_model=TokenResponse,
    summary="Obtain access token",
    description="Authenticate with username and password (OAuth2 password flow). Returns a JWT. Optional `scope` form field restricts token to a subset of assigned scopes. No Bearer required. **RBAC**: None (public).",
    responses={
        200: {
            "description": "Token issued",
            "content": {
                "application/json": {
                    "example": {"access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...", "token_type": "bearer"},  # nosec: B105
                }
            },
        },
        401: {"description": "Invalid credentials or invalid/forbidden scopes", "model": ErrorDetail},
        422: RESP_422,
    },
)
@inject
async def post_token_route(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    service: Annotated[UserAuthenticatorService, Depends(Provide[Container.user_authenticator_service])],
) -> TokenResponse:
    try:
        access_token = await service.execute(
            username_or_email=UsernameOrEmail(value=form_data.username),
            plain_password=UserPlainPassword(value=form_data.password),
            scopes=UserScopes.from_primitives(form_data.scopes),
        )
        return TokenResponse(access_token=access_token)
    except UserAuthenticatorError as err:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(err), headers={"WWW-Authenticate": "Bearer"}) from err
