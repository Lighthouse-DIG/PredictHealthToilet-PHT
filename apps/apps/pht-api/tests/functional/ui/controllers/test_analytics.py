from lookslike import Like

from pht_api.domain.user.fields import UserLanguage, UserScope
from pht_api.shared.timestamps import now_utc
from tests.fixtures.analytics_fields_mother import BiomarkerIdMother, DehydrationStateStateMother, PopulationDehydrationIdMother
from tests.fixtures.data import PATIENT_PERSONA
from tests.fixtures.persona_fields_mother import PersonaExternalIdMother
from tests.functional.conftest import app_client

_BIOMARKER_ID = str(BiomarkerIdMother.random())


async def test_post_biomarkers() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.post(
            "/analytics/biomarkers",
            json={
                "id": _BIOMARKER_ID,
                "patientId": str(PATIENT_PERSONA.external_id),
                "usg": 1.010,
                "conductivity": 15.0,
                "volume": 200.0,
                "flowmetry": 12.0,
                "hematuria": 0.0,
                "pH": 6.2,
                "colorimetry": 1,
                "hydrationScore": 80,
                "scoreExplanations": [
                    {"language": UserLanguage.EN, "explanation": "Well hydrated."},
                    {"language": UserLanguage.ES, "explanation": "Bien hidratado."},
                    {"language": UserLanguage.CA, "explanation": "Ben hidratat."},
                ],
                "occurredAt": now_utc().isoformat(),
            },
        )

    assert response.status_code == 201, response.json()


async def test_post_dehydration_states() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.post(
            "/analytics/dehydration-states",
            json={
                "id": _BIOMARKER_ID,
                "patientId": str(PATIENT_PERSONA.external_id),
                "state": DehydrationStateStateMother.random(),
                "explanations": [
                    {"language": UserLanguage.EN, "explanation": "Normal hydration.", "recommendation": "Maintain fluid intake."},
                    {"language": UserLanguage.ES, "explanation": "Hidratación normal.", "recommendation": "Mantener la ingesta de líquidos."},
                    {"language": UserLanguage.CA, "explanation": "Hidratació normal.", "recommendation": "Mantenir la ingestió de líquids."},
                ],
            },
        )

    assert response.status_code == 201, response.json()


async def test_post_population_dehydration() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.post(
            "/analytics/population-dehydration",
            json={
                "id": str(PopulationDehydrationIdMother.random()),
                "country": str(PATIENT_PERSONA.address.country),
                "state": str(PATIENT_PERSONA.address.state.value),
                "city": str(PATIENT_PERSONA.address.city.value),
                "hriPrediction": 2,
                "riskPercentage": 15.5,
                "isHeatWave": False,
                "explanations": [
                    {"language": UserLanguage.EN, "explanation": "Moderate heat risk for the area."},
                    {"language": UserLanguage.ES, "explanation": "Riesgo térmico moderado en la zona."},
                    {"language": UserLanguage.CA, "explanation": "Risc tèrmic moderat a la zona."},
                ],
            },
        )

    assert response.status_code == 201, response.json()


async def test_get_not_found_patient_analytics() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.get(f"/analytics/patients/{PersonaExternalIdMother.random()}")

    assert response.status_code == 404, response.json()


async def test_get_patient_analytics() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.get(f"/analytics/patients/{PATIENT_PERSONA.external_id!s}")

    assert response.status_code == 200, response.json()
    assert response.json() == {
        "id": str(PATIENT_PERSONA.external_id),
        "address": Like(
            dict,
            {
                "country": str(PATIENT_PERSONA.address.country),
                "state": str(PATIENT_PERSONA.address.state.value),
                "city": str(PATIENT_PERSONA.address.city.value),
            },
        ),
        "dailyProfiles": Like(
            list,
            lambda items: (
                isinstance(items, list)
                and all(
                    item
                    == Like(
                        dict,
                        {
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
                        },
                    )
                    for item in items
                )
            ),
        ),
        "history": {
            "isDiabetic": Like(bool),
            "hasHeartDisease": Like(bool),
            "takesSglt2Inhibitors": Like(bool),
            "takesDiuretics": Like(bool),
            "createdAt": Like(str),
            "updatedAt": Like(str),
        },
        "populationDehydration": {
            "isHeatWave": Like(bool),
            "createdAt": Like(str),
        },
        "biomarkers": Like(
            list,
            lambda items: (
                isinstance(items, list)
                and all(
                    item
                    == Like(
                        dict,
                        {
                            "id": Like(str),
                            "usg": Like(float),
                            "conductivity": Like(float),
                            "volume": Like(float),
                            "flowmetry": Like(float),
                            "hematuria": Like(float),
                            "pH": Like(float),
                            "colorimetry": Like(int),
                            "hydrationScore": Like(int),
                            "createdAt": Like(str),
                            "occurredAt": Like(str),
                        },
                    )
                    for item in items
                )
            ),
        ),
        "dehydrationStates": Like(
            list,
            lambda items: (
                isinstance(items, list)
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
                    for item in items
                )
            ),
        ),
        "createdAt": Like(str),
        "updatedAt": Like(str),
    }
