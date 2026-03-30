from lookslike import Like

from pht_api.domain.persona.fields import PersonaType
from pht_api.domain.user.fields import UserScope
from tests.fixtures.data import ADMIN_PERSONA, PATIENT_PERSONA, PRACTITIONER_PERSONA
from tests.fixtures.persona_fields_mother import PersonaExternalIdMother, PersonaIdMother, PersonaMother, PractitionerTypologyMother
from tests.fixtures.user_fields_mother import UserEmailMother, UserIdMother, UserLanguageMother, UsernameMother, UserPasswordMother
from tests.functional.conftest import app_client


async def test_list_personas() -> None:
    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.get("/personas")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


async def test_get_persona() -> None:
    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.get(f"/personas/{PRACTITIONER_PERSONA.id!s}")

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
        "consent": Like(bool),
        "externalId": str(PRACTITIONER_PERSONA.external_id) if PRACTITIONER_PERSONA.external_id else None,
        "createdAt": Like(str),
        "updatedAt": Like(str),
    }


async def test_get_persona_fhir() -> None:
    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.get(f"/personas/{PRACTITIONER_PERSONA.id!s}", headers={"Accept": "application/fhir+json"})

        assert response.status_code == 200, response.json()
        assert response.json() == {
            "resourceType": PRACTITIONER_PERSONA.type.value.capitalize(),
            "id": str(PRACTITIONER_PERSONA.id),
            "name": [
                {
                    "given": [PRACTITIONER_PERSONA.given_name.value],
                    "family": PRACTITIONER_PERSONA.family_name.value,
                }
            ],
            "birthDate": PRACTITIONER_PERSONA.birth_date.value.isoformat(),
            "gender": PRACTITIONER_PERSONA.gender,
            "address": [
                {
                    "use": PRACTITIONER_PERSONA.address.use.value,
                    "country": str(PRACTITIONER_PERSONA.address.country),
                    "state": PRACTITIONER_PERSONA.address.state.value,
                    "city": PRACTITIONER_PERSONA.address.city.value,
                    "postalCode": PRACTITIONER_PERSONA.address.postal_code,
                }
            ],
            "qualification": [
                {
                    "code": {
                        "text": PRACTITIONER_PERSONA.practitioner_typology.value if PRACTITIONER_PERSONA.practitioner_typology else None,
                    }
                }
            ],
        }

        response = client.get(f"/personas/{PATIENT_PERSONA.id!s}", headers={"Accept": "application/fhir+json"})

        assert response.status_code == 200, response.json()
        assert response.json() == {
            "resourceType": PATIENT_PERSONA.type.value.capitalize(),
            "id": str(PATIENT_PERSONA.id),
            "name": [
                {
                    "given": [PATIENT_PERSONA.given_name.value],
                    "family": PATIENT_PERSONA.family_name.value,
                }
            ],
            "birthDate": PATIENT_PERSONA.birth_date.value.isoformat(),
            "gender": PATIENT_PERSONA.gender,
            "address": [
                {
                    "use": PATIENT_PERSONA.address.use.value,
                    "country": str(PRACTITIONER_PERSONA.address.country),
                    "state": PATIENT_PERSONA.address.state.value,
                    "city": PATIENT_PERSONA.address.city.value,
                    "postalCode": PATIENT_PERSONA.address.postal_code,
                }
            ],
            "identifier": [
                {
                    "system": "urn:ietf:rfc:3986",
                    "value": str(PATIENT_PERSONA.external_id),
                }
            ],
        }

        response = client.get(f"/personas/{ADMIN_PERSONA.id!s}", headers={"Accept": "application/fhir+json"})

        assert response.status_code == 200, response.json()
        assert response.json() == {
            "resourceType": "Person",
            "id": str(ADMIN_PERSONA.id),
            "name": [
                {
                    "given": [ADMIN_PERSONA.given_name.value],
                    "family": ADMIN_PERSONA.family_name.value,
                }
            ],
            "birthDate": ADMIN_PERSONA.birth_date.value.isoformat(),
            "gender": ADMIN_PERSONA.gender,
            "address": [
                {
                    "use": ADMIN_PERSONA.address.use.value,
                    "country": str(PRACTITIONER_PERSONA.address.country),
                    "state": ADMIN_PERSONA.address.state.value,
                    "city": ADMIN_PERSONA.address.city.value,
                    "postalCode": ADMIN_PERSONA.address.postal_code,
                }
            ],
        }


async def test_create_and_update_and_delete_a_persona() -> None:
    user_id = UserIdMother.random()
    persona = PersonaMother.create(
        id_=PersonaIdMother.create(str(user_id)),
        external_id=PersonaExternalIdMother.random(),
        type_=PersonaType.PRACTITIONER,
        practitioner_typology=PractitionerTypologyMother.random(),
        consent=False,
    )
    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.post(
            "/users",
            json={
                "id": str(user_id),
                "username": UsernameMother.random().value,
                "email": UserEmailMother.random().value,
                "password": UserPasswordMother.random().value,
                "scopes": [UserScope.ROLE_PRACTITIONER.value],
                "preferredLanguage": UserLanguageMother.random().value,
            },
        )
        assert response.status_code == 201, response.json()

        data_to_create_or_update_persona = {
            "type": persona.type.value,
            "givenName": persona.given_name.value,
            "familyName": persona.family_name.value,
            "birthDate": persona.birth_date.value.isoformat(),
            "gender": persona.gender,
            "address": {
                "use": persona.address.use.value,
                "country": str(persona.address.country),
                "state": persona.address.state.value,
                "city": persona.address.city.value,
                "postalCode": persona.address.postal_code,
            },
            "patientsIds": [str(pid) for pid in persona.patients_ids],
            "practitionersIds": [str(pid) for pid in PRACTITIONER_PERSONA.practitioners_ids],
            "typology": PRACTITIONER_PERSONA.practitioner_typology.value if PRACTITIONER_PERSONA.practitioner_typology else None,
            "consent": PRACTITIONER_PERSONA.consent,
            "externalId": str(PRACTITIONER_PERSONA.external_id) if PRACTITIONER_PERSONA.external_id else None,
        }

        response = client.post(
            "/personas",
            json={
                "id": str(persona.id),
                **data_to_create_or_update_persona,
            },
        )
        assert response.status_code == 201, response.json()

        response = client.put(
            f"/personas/{persona.id}",
            json={
                **data_to_create_or_update_persona,
                "familyName": persona.family_name.value + " updated",
            },
        )
        assert response.status_code == 204, response.json()

        response = client.get(f"/personas/{persona.id}")
        assert response.status_code == 200, response.json()
        assert response.json() == Like(dict, lambda data: data.get("familyName") == persona.family_name.value + " updated" and not data.get("consent"))

        response = client.put(f"/personas/{persona.id}/consent")
        assert response.status_code == 204, response.json()

        response = client.get(f"/personas/{persona.id}")
        assert response.status_code == 200, response.json()
        assert response.json() == Like(dict, lambda data: data.get("consent") is True)

        response = client.delete(f"/personas/{persona.id}")
        assert response.status_code == 204, response.json()
