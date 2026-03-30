from contextlib import asynccontextmanager
from functools import lru_cache
from os import environ
from typing import AsyncGenerator, cast

from fastapi.testclient import TestClient

from pht_api.domain.user.fields import UserScope
from pht_api.ui.main import app
from tests.fixtures.data import DEFAULT_PASSWORD, USER_ADMIN, USER_PATIENT, USER_PRACTITIONER, USER_SUPER_ADMIN

environ["POSTGRES_DB"] = environ.get("POSTGRES_DB_FOR_FUNCTIONAL_TESTS", "pht__functional_tests")


@asynccontextmanager
async def app_client(as_user: UserScope | str | None = None) -> AsyncGenerator[TestClient, None]:
    with TestClient(app) as client:
        if isinstance(as_user, UserScope):
            client.headers["Authorization"] = f"Bearer {_get_user_token(client, user_scope=as_user)}"
        elif isinstance(as_user, str):
            client.headers["Authorization"] = f"Bearer {_get_user_token(client, username=as_user)}"
        yield client


@lru_cache
def _get_user_token(client: TestClient, *, user_scope: UserScope | None = None, username: str | None = None) -> str:
    username = {
        UserScope.ROLE_SUPER_ADMIN: USER_SUPER_ADMIN.username.value,
        UserScope.ROLE_ADMIN: USER_ADMIN.username.value,
        UserScope.ROLE_PRACTITIONER: USER_PRACTITIONER.username.value,
        UserScope.ROLE_PATIENT: USER_PATIENT.username.value,
        None: username or "unknown",
    }.get(user_scope, username)
    response = client.post(
        "/token",
        data={
            "username": cast(str, username),
            "password": DEFAULT_PASSWORD,
        },
    )
    assert response.status_code == 200, f"Failed to get user token for username {username}: {response.status_code} {response.text}"
    return response.json()["access_token"]
