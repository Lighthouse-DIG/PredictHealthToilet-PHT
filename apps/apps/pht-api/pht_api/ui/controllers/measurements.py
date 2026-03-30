from typing import Annotated, Any

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Body, Depends, status
from pydantic import BaseModel, Field

from pht_api.application.measurement_services import CreateMeasurementInput, MeasurementCreatorService
from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserScope
from pht_api.infrastructure.container import Container
from pht_api.ui.middleware.security import require_scopes
from pht_api.ui.schemas import RESP_400, RESP_401, RESP_422

router = APIRouter()


class CreateMeasurementRequest(BaseModel):
    measure_id: str = Field(..., alias="measureID", min_length=1)
    ph: list[float] = Field(default_factory=list, alias="pH")
    hematuria_score: list[float] = Field(default_factory=list, alias="hematuria_score")
    f0: list[float] = Field(default_factory=list, alias="F0")
    f1: list[float] = Field(default_factory=list, alias="F1")
    f2: list[float] = Field(default_factory=list, alias="F2")
    f3: list[float] = Field(default_factory=list, alias="F3")
    f4: list[float] = Field(default_factory=list, alias="F4")
    f5: list[float] = Field(default_factory=list, alias="F5")
    f6: list[float] = Field(default_factory=list, alias="F6")
    f7: list[float] = Field(default_factory=list, alias="F7")
    cartridge_id: str | None = Field(None, alias="cartridgeID")
    conductivity: list[float] = Field(default_factory=list)
    user_id: str = Field(..., alias="userID", min_length=1)
    last_urine: str | None = Field(None, alias="lastUrine")
    unit_id: str | None = Field(None, alias="unitID")
    urine_id: str | None = Field(None, alias="urineID")
    center_id: str | None = Field(None, alias="centerID")
    device_id: str | None = Field(None, alias="deviceID")
    post_assembly_calibration: dict[str, Any] | None = Field(None, alias="postAssemblyCalibration")
    w_reference_id: str | None = Field(None, alias="wReferenceID")
    screen_id: str | None = Field(None, alias="screenID")
    water_reference_8b: dict[str, list[float]] | None = Field(None)
    img: list[float] = Field(default_factory=list)
    id: str | None = Field(None, alias="ID")
    meas_type: str = Field(..., pattern="^(urine|waterflush)$", alias="measType")
    real: list[float] = Field(default_factory=list)
    cond_value: float | None = Field(None, alias="condValue")
    usg: float | None = Field(None)
    color_chart: int | None = Field(None, alias="colorChart")
    analysis_date: int | None = Field(None, alias="analysisDate")
    last_measurement: str | None = Field(None, alias="lastMeasurement")
    score: int | None = Field(None)
    organization_id: str | None = Field(None, alias="organizationID")
    clear: list[float] = Field(default_factory=list)
    devices: dict[str, str] | None = Field(None)
    model: dict[str, list[float]] | None = Field(None)
    prediction_precision: str | None = Field(None, alias="Prediction_Precision")
    last_measurement_id: str | None = Field(None, alias="lastMeasurementID")


@router.post(
    path="",
    status_code=status.HTTP_201_CREATED,
    summary="Create measurement(s)",
    description="Create one or more measurement records (e.g. from toilet sensors). **RBAC**: Bearer with role:super-admin or measurements:write. Accepts an array.",
    responses={201: {"description": "Measurements created"}, 400: RESP_400, 401: RESP_401, 422: RESP_422},
)
@inject
async def post_measurement_route(
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.MEASUREMENTS_WRITE}))],
    request: Annotated[
        list[CreateMeasurementRequest],
        Body(
            openapi_examples={
                "urine": {
                    "value": [
                        {
                            "measureID": "4uBqIDdQLw8L9g8Kf2Zj",
                            "pH": [],
                            "hematuria_score": [],
                            "F5": [0.0, 1951.0, 1921.0],
                            "F0": [139.0, 143.0, 144.0],
                            "cartridgeID": "3224",
                            "F6": [0.0, 2497.0, 2437.0],
                            "F7": [0.0, 1553.0, 1538.0],
                            "conductivity": [46.0, 46.0, 45.0],
                            "userID": "guest",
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
                        }
                    ]
                },
            },
        ),
    ],
    service: Annotated[MeasurementCreatorService, Depends(Provide[Container.measurement_creator_service])],
) -> None:
    for request_item in request:
        await service.execute(CreateMeasurementInput.model_validate(request_item.model_dump()))
