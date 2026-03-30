from typing import cast

from pht_api.domain.user.fields import UserEmail, UserScope
from tests.fixtures.data import USER_ADMIN, USER_PATIENT, USER_PRACTITIONER, USER_SUPER_ADMIN
from tests.fixtures.user_fields_mother import (
    UserEmailMother,
    UserIdMother,
    UserLanguageMother,
    UsernameMother,
    UsernameOrEmailMother,
    UserPasswordMother,
)
from tests.functional.conftest import app_client


async def test_authentication_fails() -> None:
    async with app_client() as client:
        response = client.post(
            "/token",
            data={"username": UsernameOrEmailMother.random().value, "password": UserPasswordMother.random().value},
        )

    assert response.status_code == 401, response.json()


async def test_list_users() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.get("/users")

    assert response.status_code == 200, response.json()

    users = response.json()
    assert isinstance(users, list)
    assert len(users) >= 4

    assert cast(UserEmail, USER_SUPER_ADMIN.email).value in [user["email"] for user in users]
    assert cast(UserEmail, USER_ADMIN.email).value in [user["email"] for user in users]
    assert cast(UserEmail, USER_PRACTITIONER.email).value in [user["email"] for user in users]
    assert cast(UserEmail, USER_PATIENT.email).value in [user["email"] for user in users]


async def test_create_user_and_delete_it() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        user_id = UserIdMother.random()
        response = client.post(
            "/users",
            json={
                "id": str(user_id),
                "username": UsernameMother.random().value,
                "email": UserEmailMother.random().value,
                "password": UserPasswordMother.random().value,
                "scopes": [UserScope.ROLE_ADMIN.value],
                "preferredLanguage": UserLanguageMother.random().value,
            },
        )
        assert response.status_code == 201, response.json()

        response = client.delete(f"/users/{user_id}")
        assert response.status_code == 204, response.json()

        response = client.get(f"/users/{user_id}")
        assert response.status_code == 404, response.json()


async def test_update_user_as_admin() -> None:
    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        target_user_id = str(USER_PATIENT.id)
        response = client.patch(
            f"/users/{target_user_id}",
            json={"username": "patient-updated", "email": "patient-updated@example.com"},
        )
        assert response.status_code == 204, response.json()

        response = client.get(f"/users/{target_user_id}")
        assert response.status_code == 200, response.json()
        body = response.json()
        assert body["username"] == "patient-updated"
        assert body["email"] == "patient-updated@example.com"


async def test_update_user_conflict_when_username_exists() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.patch(
            f"/users/{USER_PATIENT.id!s}",
            json={"username": USER_ADMIN.username.value},
        )

    assert response.status_code == 409, response.json()
