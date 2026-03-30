from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Body, Depends, Path, status
from pydantic import BaseModel, Field, model_validator

from pht_api.application.user_services import (
    SendWelcomeEmailService,
    UserCreatorService,
    UserDeleterService,
    UserImpersonatorService,
    UserListerService,
    UserPasswordUpdaterService,
    UserReaderService,
    UserUpdaterService,
)
from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserEmail, UserId, UserLanguage, Username, UserPlainPassword, UserScope, UserScopes
from pht_api.infrastructure.container import Container
from pht_api.shared.actor import ActorType, actor_set_request_scoped
from pht_api.shared.correlation_id import correlation_id_get_request_scoped
from pht_api.ui.middleware.security import require_scopes
from pht_api.ui.schemas import RESP_400, RESP_401, RESP_403, RESP_404, RESP_409, RESP_422

router = APIRouter()


class ReadUserResponse(BaseModel):
    id: str
    username: str
    email: str
    scopes: list[str]
    preferred_language: str = Field(..., serialization_alias="preferredLanguage")


@router.get(
    path="",
    status_code=status.HTTP_200_OK,
    response_model=list[ReadUserResponse],
    summary="List users",
    description="List all users. **RBAC**: Bearer with role:super-admin or role:admin only.",
    responses={200: {"description": "List of users"}, 401: RESP_401, 422: RESP_422},
)
@inject
async def list_users_route(
    _: Annotated[User, Depends(require_scopes(UserScope.admin_scopes()))],
    service: Annotated[UserListerService, Depends(Provide[Container.user_lister_service])],
) -> list[ReadUserResponse]:
    users = await service.execute()
    return [ReadUserResponse.model_validate(user.model_dump()) for user in users]


class ImpersonateResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@router.post(
    path="/{userId}/impersonate",
    include_in_schema=False,
    status_code=status.HTTP_200_OK,
    response_model=ImpersonateResponse,
    summary="Impersonate a user",
    description="Generate a JWT for the target user by their ID. **RBAC**: Bearer with role:super-admin only.",
    responses={
        200: {"description": "Impersonation token issued"},
        401: RESP_401,
        403: RESP_403,
        404: RESP_404,
        422: RESP_422,
    },
)
@inject
async def post_impersonate_route(
    user_id: Annotated[str, Path(alias="userId")],
    current_user: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN}))],
    service: Annotated[UserImpersonatorService, Depends(Provide[Container.user_impersonator_service])],
) -> ImpersonateResponse:
    access_token = await service.execute(
        actor_user_id=current_user.id,
        target_user_id=UserId(user_id),
    )
    return ImpersonateResponse(access_token=access_token)


@router.get(
    path="/{userId}",
    status_code=status.HTTP_200_OK,
    response_model=ReadUserResponse,
    summary="Read user",
    description="Get a user by ID. **RBAC**: Bearer with any role. Super-admin and admin: any user; others: self only. Returns 403 if not allowed, 404 if not found.",
    responses={200: {"description": "User"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_user_route(
    user_id: Annotated[str, Path(alias="userId")],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
    service: Annotated[UserReaderService, Depends(Provide[Container.user_reader_service])],
) -> ReadUserResponse:
    user_output = await service.execute(
        actor_user_id=current_user.id,
        target_user_id=UserId(user_id),
    )
    return ReadUserResponse.model_validate(user_output.model_dump())


class CreateUserRequest(BaseModel):
    id: str
    username: str
    email: str
    password: str
    scopes: set[str]
    preferred_language: str = Field(..., alias="preferredLanguage")


@router.post(
    path="",
    status_code=status.HTTP_201_CREATED,
    summary="Create user",
    description="Register a new user account. No authentication required. First user must have role:super-admin; only one super-admin; scopes must be valid. **RBAC**: None (public). Returns 400/409 on business rule violation.",
    responses={201: {"description": "User created"}, 400: RESP_400, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_user_route(
    request: Annotated[
        CreateUserRequest,
        Body(
            openapi_examples={
                "super-admin": {
                    "value": {
                        "id": "c6c7d733-1dbd-4e92-8ad7-80dc5fdc6071",
                        "username": "root",
                        "email": "super-admin@example.com",
                        "password": "1234asdf",  # nosec: B105
                        "scopes": [UserScope.ROLE_SUPER_ADMIN.value],
                        "preferredLanguage": UserLanguage.EN,
                    }
                },
                "admin": {
                    "value": {
                        "id": "41b970cf-6e61-4924-a200-0a220fe9434a",
                        "username": "admin",
                        "email": "admin@example.com",
                        "password": "1234asdf",  # nosec: B105
                        "scopes": [UserScope.ROLE_ADMIN.value],
                        "preferredLanguage": UserLanguage.EN,
                    }
                },
                "practitioner": {
                    "value": {
                        "id": "21b8ea5c-17b6-429e-b945-d28fb47bb14a",
                        "username": "practitioner",
                        "email": "practitioner@example.com",
                        "password": "1234asdf",  # nosec: B105
                        "scopes": [UserScope.ROLE_PRACTITIONER.value],
                        "preferredLanguage": UserLanguage.CA,
                    }
                },
                "patient": {
                    "value": {
                        "id": "d6e9f3f6-2d4f-4170-a084-00cc163f5eb0",
                        "username": "patient",
                        "email": "patient@example.com",
                        "password": "1234asdf",  # nosec: B105
                        "scopes": [UserScope.ROLE_PATIENT.value],
                        "preferredLanguage": UserLanguage.ES,
                    }
                },
            }
        ),
    ],
    service: Annotated[UserCreatorService, Depends(Provide[Container.user_creator_service])],
) -> None:
    actor_set_request_scoped(ActorType.ANONYMOUS, correlation_id_get_request_scoped().value)

    await service.execute(
        user_id=UserId(request.id),
        username=Username(value=request.username),
        email=UserEmail(value=request.email) if request.email else None,
        plain_password=UserPlainPassword(value=request.password),
        scopes=UserScopes.from_primitives(request.scopes),
        preferred_language=UserLanguage(request.preferred_language),
    )


class UpdatePasswordRequest(BaseModel):
    password: str = Field(min_length=8, max_length=255)


class UpdateUserRequest(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=255)
    email: str | None = Field(default=None)

    @model_validator(mode="after")
    def validate_has_any_field(self) -> "UpdateUserRequest":
        if self.username is None and self.email is None:
            raise ValueError("At least one field must be provided: username or email")
        return self


@router.patch(
    path="/{userId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Update user",
    description="Update a user's username and/or email. **RBAC**: Bearer with any role. Super-admin/admin: any user; others: self only. Returns 403 if not allowed, 404 if user not found, 409 if username/email already exists.",
    responses={204: {"description": "User updated"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 409: RESP_409, 422: RESP_422},
)
@inject
async def patch_user_route(
    user_id: Annotated[str, Path(alias="userId")],
    request: Annotated[
        UpdateUserRequest,
        Body(
            openapi_examples={
                "both": {"value": {"username": "updated-user", "email": "updated-user@example.com"}},
                "username-only": {"value": {"username": "updated-user"}},
                "email-only": {"value": {"email": "updated-user@example.com"}},
            }
        ),
    ],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
    service: Annotated[UserUpdaterService, Depends(Provide[Container.user_updater_service])],
) -> None:
    await service.execute(
        actor_user_id=current_user.id,
        target_user_id=UserId(user_id),
        username=Username(value=request.username) if request.username is not None else None,
        email=UserEmail(value=request.email) if request.email is not None else None,
    )


@router.patch(
    path="/{userId}/password",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Update user password",
    description="Change a user's password. **RBAC**: Bearer with any role. Super-admin: any user; admin: any except super-admin; practitioner/patient: self only. Returns 403 if not allowed, 404 if user not found.",
    responses={204: {"description": "Password updated"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def patch_user_password_route(
    user_id: Annotated[str, Path(alias="userId")],
    request: Annotated[
        UpdatePasswordRequest,
        Body(openapi_examples={"example": {"value": {"password": "1234asdf"}}}),  # nosec: B105
    ],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
    service: Annotated[UserPasswordUpdaterService, Depends(Provide[Container.user_password_updater_service])],
) -> None:
    await service.execute(
        actor_user_id=current_user.id,
        target_user_id=UserId(user_id),
        new_plain_password=UserPlainPassword(value=request.password),
    )


class SendWelcomeEmailRequest(BaseModel):
    password: str = Field(min_length=8, max_length=255)


@router.post(
    path="/{userId}/send-welcome-email",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Send welcome email",
    description="Send email to user with username, email, and the provided password. **RBAC**: Bearer with role:super-admin or role:admin only. Returns 404 if user not found.",
    responses={204: {"description": "Email sent"}, 401: RESP_401, 404: RESP_404, 422: RESP_422},
)
@inject
async def post_user_send_welcome_email_route(
    user_id: Annotated[str, Path(alias="userId")],
    request: Annotated[
        SendWelcomeEmailRequest,
        Body(openapi_examples={"example": {"value": {"password": "1234asdf"}}}),  # nosec: B105
    ],
    _: Annotated[User, Depends(require_scopes(UserScope.admin_scopes()))],
    service: Annotated[SendWelcomeEmailService, Depends(Provide[Container.send_welcome_email_service])],
) -> None:
    await service.execute(
        user_id=UserId(user_id),
        plain_password=UserPlainPassword(value=request.password),
    )


@router.delete(
    path="/{userId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete user",
    description="Soft-delete a user (sets deleted_at). **RBAC**: Bearer with role:super-admin or role:admin only. Returns 404 if user not found.",
    responses={204: {"description": "User deleted"}, 401: RESP_401, 404: RESP_404, 422: RESP_422},
)
@inject
async def delete_user_route(
    user_id: Annotated[str, Path(alias="userId")],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN}))],
    service: Annotated[UserDeleterService, Depends(Provide[Container.user_deleter_service])],
) -> None:
    await service.execute(user_id=UserId(user_id))
