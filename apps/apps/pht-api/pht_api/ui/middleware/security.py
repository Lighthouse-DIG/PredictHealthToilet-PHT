from typing import Annotated, Awaitable, Callable

from dependency_injector.wiring import Provide, inject
from fastapi import Depends, HTTPException, Security, status
from fastapi.security import OAuth2PasswordBearer

from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserScope
from pht_api.domain.user.repositories import TokenGenerator
from pht_api.infrastructure.container import Container
from pht_api.shared.actor import ActorType, actor_set_request_scoped

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@inject
async def get_current_user(
    token: Annotated[str, Security(oauth2_scheme)],
    token_generator: Annotated[TokenGenerator, Depends(Provide[Container.token_generator])],
) -> User:
    user = await token_generator.decode_token(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from None

    actor_set_request_scoped(ActorType.USER, str(user.id))
    return user


def require_scopes(allowed_scopes: set[UserScope]) -> Callable[[User], Awaitable[User]]:
    async def check_user_scopes(
        user: Annotated[User, Depends(get_current_user)],
    ) -> User:
        if allowed_scopes:
            user_scopes = user.scopes.value
            if not user_scopes.intersection(allowed_scopes):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Insufficient permissions. Allowed scopes: {', '.join(scope.value for scope in allowed_scopes)}",
                )
        return user

    return check_user_scopes
