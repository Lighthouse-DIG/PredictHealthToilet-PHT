from pht_api.domain.user.fields import UserScope
from tests.fixtures.data import PATIENT_PERSONA
from tests.fixtures.measurement_fields_mother import MeasurementIdMother
from tests.functional.conftest import app_client


async def test_post_measurements() -> None:
    async with app_client(as_user=UserScope.ROLE_SUPER_ADMIN) as client:
        response = client.post(
            "/measurements",
            json=[
                {
                    "measureID": MeasurementIdMother.random(),
                    "pH": [],
                    "hematuria_score": [],
                    "F5": [0.0, 1951.0, 1921.0],
                    "F0": [139.0, 143.0, 144.0],
                    "cartridgeID": "3224",
                    "F6": [0.0, 2497.0, 2437.0],
                    "F7": [0.0, 1553.0, 1538.0],
                    "conductivity": [46.0, 46.0, 45.0],
                    "userID": str(PATIENT_PERSONA.external_id),
                    "lastUrine": "LxpBMq9ySQPiW3tXd4cj",
                    "unitID": "022",
                    "urineID": "LxpBMq9ySQPiW3tXd4cj",
                    "centerID": "CXTpb2RuooLBMY5EKn0P",
                    "deviceID": "022",
                    "postAssemblyCalibration": {
                        "conductivity": {
                            "manualScalarFactor": 1,
                            "dynamicMode": False,
                            "enable": False,
                            "currentCalibrationFactor": 1,
                        }
                    },
                    "wReferenceID": "b1GHgKbt9q0GnODvqmFa",
                    "screenID": "9625",
                    "water_reference_8b": {
                        "ref_8": [164.6885245902, 821.0327868852],
                        "ref_7": [164.6885245902, 821.0327868852],
                    },
                    "img": [-52.0, -51.0, -53.0],
                    "ID": "urine",
                    "F3": [964.0, 966.0, 965.0],
                    "measType": "urine",
                    "real": [14.0, 14.0, 14.0],
                    "condValue": 1895.0583333333,
                    "usg": 1024.8468017578,
                    "F4": [0.0, 1460.0, 1449.0],
                    "colorChart": 5,
                    "analysisDate": 1768899375118,
                    "lastMeasurement": "2MzF19OHKKAjeD7qXVMr",
                    "score": 45,
                    "F1": [546.0, 513.0, 502.0],
                    "organizationID": "BFOGhbdILxbTL8unosjR",
                    "F2": [739.0, 718.0, 712.0],
                    "clear": [0.0, 7443.0, 7324.0],
                    "devices": {
                        "displayID": "9625",
                        "kPodID": "3224",
                    },
                    "model": {
                        "measure_8b": [131.5073529412, 393.0294117647],
                        "input_8b": [0.977133027, 3.1993544909],
                        "reference_8b": [164.6885245902, 821.0327868852],
                    },
                    "Prediction_Precision": "Good",
                    "lastMeasurementID": "2MzF19OHKKAjeD7qXVMr",
                },
            ],
        )

    assert response.status_code == 201, response.json()
