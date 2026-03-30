from lookslike import Like

from pht_api.domain.persona.fields import PersonaType
from pht_api.domain.user.fields import UserLanguage, UserScope
from pht_api.shared.timestamps import now_utc
from tests.fixtures.analytics_fields_mother import BiomarkerIdMother
from tests.fixtures.data import DEFAULT_PASSWORD, PATIENT_PERSONA
from tests.fixtures.persona_fields_mother import PersonaExternalIdMother, PersonaIdMother, PersonaMother
from tests.fixtures.user_fields_mother import UserEmailMother, UserIdMother, UserLanguageMother, UsernameMother, UserPasswordMother
from tests.functional.conftest import app_client


async def test_list_patients() -> None:
    async with app_client(as_user=UserScope.ROLE_PATIENT) as client:
        response = client.get("/patients")

    assert response.status_code == 403

    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.get("/patients")

    assert response.status_code == 200, response.json()
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1


async def test_get_patient() -> None:
    async with app_client(as_user=UserScope.ROLE_PATIENT) as client:
        response = client.get(f"/patients/{PATIENT_PERSONA.id!s}")

    assert response.status_code == 200, response.json()
    assert response.json() == {
        "id": str(PATIENT_PERSONA.id),
        "type": PATIENT_PERSONA.type.value,
        "givenName": PATIENT_PERSONA.given_name.value,
        "familyName": PATIENT_PERSONA.family_name.value,
        "birthDate": PATIENT_PERSONA.birth_date.value.isoformat(),
        "gender": PATIENT_PERSONA.gender,
        "address": {
            "use": PATIENT_PERSONA.address.use,
            "country": PATIENT_PERSONA.address.country,
            "state": PATIENT_PERSONA.address.state.value,
            "city": PATIENT_PERSONA.address.city.value,
            "postalCode": PATIENT_PERSONA.address.postal_code,
        },
        "typology": None,
        "externalId": PATIENT_PERSONA.external_id,
        "practitionersIds": [str(pid) for pid in PATIENT_PERSONA.practitioners_ids],
        "consent": Like(bool),
        "createdAt": Like(str),
        "updatedAt": Like(str),
        "dailyProfile": Like(
            lambda data: (
                data is None
                or data
                == {
                    "id": Like(str),
                    "activityType": Like(int),
                    "activityLevel": Like(int),
                    "hadFever": Like(bool),
                    "hadDigestiveSymptoms": Like(bool),
                    "hadSweating": Like(bool),
                    "tookAlcohol": Like(bool),
                    "consumedCaffeine": Like(int),
                    "dizziness": Like(bool),
                    "energyLevel": Like(int),
                    "createdAt": Like(str),
                    "updatedAt": Like(str),
                }
            )
        ),
        "history": Like(
            lambda data: (
                data is None
                or data
                == {
                    "isDiabetic": Like(bool),
                    "hasHeartDisease": Like(bool),
                    "takesSglt2Inhibitors": Like(bool),
                    "takesDiuretics": Like(bool),
                    "createdAt": Like(str),
                    "updatedAt": Like(str),
                }
            ),
        ),
    }


async def test_get_patient_dehydration_states() -> None:
    async with app_client(as_user=UserScope.ROLE_PATIENT) as client:
        response = client.get(f"/patients/{PATIENT_PERSONA.id!s}/dehydration-states", params={"hoursAgo": 168})

    assert response.status_code == 200, response.json()
    assert response.json() == Like(
        lambda data: (
            isinstance(data, list)
            and all(
                item
                == Like(
                    dict,
                    {
                        "id": Like(str),
                        "state": Like(int),
                        "createdAt": Like(str),
                    },
                )
                for item in data
            )
        ),
    )


async def test_get_patient_population_dehydration() -> None:
    async with app_client(as_user=UserScope.ROLE_PATIENT) as client:
        response = client.get(f"/patients/{PATIENT_PERSONA.id!s}/population-dehydration", params={"hoursAgo": 72})

    assert response.status_code == 200, response.json()
    assert response.json() == Like(
        lambda data: (
            data is None
            or data
            == {
                "id": Like(str),
                "country": Like(str),
                "state": Like(str),
                "city": Like(str),
                "hriPrediction": Like(int),
                "riskPercentage": Like(float),
                "isHeatWave": Like(bool),
                "createdAt": Like(str),
            }
        )
    )


async def test_get_patient_fhir() -> None:
    async with app_client(as_user=UserScope.ROLE_PATIENT) as client:
        response = client.get(f"/patients/{PATIENT_PERSONA.id!s}", headers={"Accept": "application/fhir+json"})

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
                "country": str(PATIENT_PERSONA.address.country),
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


async def test_create_and_update_and_delete_patient() -> None:
    user_id = UserIdMother.random()
    username = UsernameMother.random().value
    persona = PersonaMother.create(
        id_=PersonaIdMother.create(str(user_id)),
        external_id=PersonaExternalIdMother.random(),
        type_=PersonaType.PATIENT,
        practitioner_typology=None,
        consent=None,
    )

    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.post(
            "/users",
            json={
                "id": str(user_id),
                "username": username,
                "email": UserEmailMother.random().value,
                "password": UserPasswordMother.create(DEFAULT_PASSWORD).value,
                "scopes": [UserScope.ROLE_PATIENT.value],
                "preferredLanguage": UserLanguageMother.random().value,
            },
        )
        assert response.status_code == 201, response.json()

        response = client.post(
            "/personas",
            json={
                "id": str(persona.id),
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
                "typology": None,
                "externalId": str(persona.external_id) if persona.external_id else None,
            },
        )
        assert response.status_code == 201, response.json()

    async with app_client(as_user=username) as client:
        daily_profile = {
            "id": str(user_id),
            "activityType": 1,
            "activityLevel": 2,
            "hadFever": False,
            "hadDigestiveSymptoms": False,
            "hadSweating": True,
            "tookAlcohol": False,
            "consumedCaffeine": 1,
            "dizziness": False,
            "energyLevel": 2,
        }
        response = client.post(
            f"/patients/{persona.id}/daily-profile",
            json=daily_profile,
        )
        assert response.status_code == 201, response.json()

        history = {
            "isDiabetic": False,
            "hasHeartDisease": False,
            "takesSglt2Inhibitors": False,
            "takesDiuretics": False,
        }
        response = client.post(f"/patients/{persona.id}/history", json=history)
        assert response.status_code == 201, response.json()

        response = client.get(f"/patients/{persona.id}")
        assert response.status_code == 200, response.json()
        patient_read = response.json()
        assert patient_read["dailyProfile"] == {
            **daily_profile,
            "createdAt": Like(str),
            "updatedAt": Like(str),
        }
        assert patient_read["history"] == {
            **history,
            "createdAt": Like(str),
            "updatedAt": Like(str),
        }

    biomarker_id = str(BiomarkerIdMother.random())
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.post(
            "/analytics/biomarkers",
            json={
                "id": biomarker_id,
                "patientId": str(persona.external_id),
                "usg": 1.015,
                "conductivity": 18.0,
                "volume": 200.0,
                "flowmetry": 12.0,
                "hematuria": 0.0,
                "pH": 6.2,
                "colorimetry": 1,
                "hydrationScore": 75,
                "scoreExplanations": [
                    {"language": UserLanguage.EN.value, "explanation": "Well hydrated."},
                    {"language": UserLanguage.ES.value, "explanation": "Bien hidratado."},
                    {"language": UserLanguage.CA.value, "explanation": "Ben hidratat."},
                ],
                "occurredAt": now_utc().isoformat(),
            },
        )
        assert response.status_code == 201, response.json()

    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        alerts = {
            "hydrationAlertEnabled": True,
            "biomarkerAlertEnabled": True,
            "usg": [0, 1],
            "conductivity": [2, 3],
            "volume": [4, 5],
            "flowmetry": [6, 7],
            "hematuria": [8, 9],
            "pH": [10, 11],
            "colorimetry": [12, 13],
            "hydrationScore": [14, 15],
        }
        response = client.post(f"/patients/{persona.id}/alerts", json=alerts)
        assert response.status_code == 201, response.json()

        response = client.put(
            f"/patients/{persona.id}/alerts",
            json={
                **alerts,
                "hydrationAlertEnabled": False,
            },
        )
        assert response.status_code == 204, response.json()

    async with app_client(as_user=username) as client:
        response = client.get(f"/patients/{persona.id}/dehydration-states", params={"hoursAgo": 168})
        assert response.status_code == 200, response.json()
        assert isinstance(response.json(), list)

        response = client.get(f"/patients/{persona.id}/biomarkers", params={"hoursAgo": 168})
        assert response.status_code == 200, response.json()
        assert response.json() == Like(
            list,
            lambda items: (
                isinstance(items, list)
                and all(
                    item
                    == Like(
                        dict,
                        {
                            "id": biomarker_id,
                            "usg": 1.015,
                            "conductivity": 18.0,
                            "volume": 200.0,
                            "flowmetry": 12.0,
                            "hematuria": 0.0,
                            "pH": 6.2,
                            "colorimetry": 1,
                            "hydrationScore": 75,
                            "createdAt": Like(str),
                            "occurredAt": Like(str),
                        },
                    )
                    for item in items
                )
            ),
        )

        response = client.get(f"/patients/{persona.id}/alerts")
        assert response.status_code == 200, response.json()
        assert response.json() == {
            **alerts,
            "hydrationAlertEnabled": False,
            "patientId": str(persona.id),
            "createdAt": Like(str),
            "updatedAt": Like(str),
        }

    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.delete(f"/patients/{persona.id}/alerts")
        assert response.status_code == 204, response.json()

        response = client.get(f"/patients/{persona.id}/alerts")
        assert response.status_code == 404, response.json()

    async with app_client(as_user=UserScope.ROLE_ADMIN) as client:
        response = client.delete(f"/patients/{persona.id}")
        assert response.status_code == 204, response.json()
