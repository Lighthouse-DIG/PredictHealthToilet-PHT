from pht_api.domain.user.fields import UserScope
from tests.functional.conftest import app_client


async def test_get_audits_events_requires_auth() -> None:
    async with app_client() as client:
        response = client.get("/audits/events")

    assert response.status_code == 401, response.json()


async def test_get_audits_events_as_super_admin() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.get(
            "/audits/events",
            params={"hoursAgo": 24, "limit": 10},
        )

    assert response.status_code == 200, response.json()
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1
