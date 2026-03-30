from lookslike import Like

from pht_api.domain.user.fields import UserScope
from tests.fixtures.data import PRACTITIONER_PERSONA
from tests.functional.conftest import app_client


async def test_list_practitioners() -> None:
    async with app_client(as_user=UserScope.ROLE_PRACTITIONER) as client:
        response = client.get("/practitioners")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1


async def test_get_practitioner() -> None:
    async with app_client(as_user=UserScope.ROLE_PRACTITIONER) as client:
        response = client.get(f"/practitioners/{PRACTITIONER_PERSONA.id!s}")

    assert response.status_code == 200, response.json()
    assert response.json() == {
        "id": str(PRACTITIONER_PERSONA.id),
        "type": PRACTITIONER_PERSONA.type.value,
        "givenName": PRACTITIONER_PERSONA.given_name.value,
        "familyName": PRACTITIONER_PERSONA.family_name.value,
        "birthDate": PRACTITIONER_PERSONA.birth_date.value.isoformat(),
        "gender": PRACTITIONER_PERSONA.gender,
        "address": {
            "use": PRACTITIONER_PERSONA.address.use.value,
            "country": str(PRACTITIONER_PERSONA.address.country),
            "state": PRACTITIONER_PERSONA.address.state.value,
            "city": PRACTITIONER_PERSONA.address.city.value,
            "postalCode": PRACTITIONER_PERSONA.address.postal_code,
        },
        "patientsIds": [str(pid) for pid in PRACTITIONER_PERSONA.patients_ids],
        "practitionersIds": [str(pid) for pid in PRACTITIONER_PERSONA.practitioners_ids],
        "typology": PRACTITIONER_PERSONA.practitioner_typology.value if PRACTITIONER_PERSONA.practitioner_typology else None,
        "externalId": str(PRACTITIONER_PERSONA.external_id) if PRACTITIONER_PERSONA.external_id else None,
        "createdAt": Like(str),
        "updatedAt": Like(str),
    }


async def test_list_practitioner_patients() -> None:
    async with app_client(as_user=UserScope.ROLE_PRACTITIONER) as client:
        response = client.get(
            f"/practitioners/{PRACTITIONER_PERSONA.id!s}/patients",
        )

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1
