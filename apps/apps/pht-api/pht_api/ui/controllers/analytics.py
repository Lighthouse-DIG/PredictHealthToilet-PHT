from datetime import datetime
from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Body, Depends, Path, Query, status
from pydantic import BaseModel, Field

from pht_api.application.analytics_services import (
    BiomarkerCreatorService,
    DehydrationStateCreatorService,
    PatientAnalyticsReaderService,
    PopulationDehydrationCreatorService,
)
from pht_api.domain.analytics.fields import (
    BiomarkerHydrationScoreExplanation,
    BiomarkerId,
    DehydrationStateExplanation,
    DehydrationStateId,
    PopulationDehydrationExplanation,
    PopulationDehydrationId,
)
from pht_api.domain.persona.fields import PersonaExternalId
from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserLanguage, UserScope
from pht_api.infrastructure.container import Container
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState
from pht_api.shared.timestamps import now_utc
from pht_api.ui.middleware.security import require_scopes
from pht_api.ui.schemas import RESP_400, RESP_401, RESP_404, RESP_409, RESP_422

router = APIRouter()


class CreateBiomarkerAnalyticsScoreExplanationRequest(BaseModel):
    language: UserLanguage
    explanation: str


class CreateBiomarkerAnalyticsRequest(BaseModel):
    id: str
    patient_id: str = Field(..., alias="patientId", description="External ID")
    usg: float
    conductivity: float
    volume: float
    flowmetry: float
    hematuria: float
    ph: float = Field(..., alias="pH")
    colorimetry: int
    hydration_score: int = Field(..., alias="hydrationScore")
    score_explanations: list[CreateBiomarkerAnalyticsScoreExplanationRequest] = Field(..., alias="scoreExplanations", default_factory=list)
    occurred_at: str | None = Field(None, alias="occurredAt", description="ISO 8601 timestamp")


@router.post(
    path="/biomarkers",
    status_code=status.HTTP_201_CREATED,
    summary="Create biomarker analytic",
    description="Create a biomarker analytic (sensor readings, hydration score, explanations). **RBAC**: Bearer with role:super-admin or analytics:write. Returns 400/409 on invalid data or duplicate.",
    responses={201: {"description": "Biomarker analytic created"}, 400: RESP_400, 401: RESP_401, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_biomarker_analytics_route(
    request: Annotated[
        CreateBiomarkerAnalyticsRequest,
        Body(
            openapi_examples={
                "patient-biomarker": {
                    "value": {
                        "id": "4uBqIDdQLw8L9g8Kf2Zj",
                        "patientId": "L7465Zaps6QjbIAZgIcoRCEUxWi1",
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
                        "occurredAt": "2026-01-01T00:00:00Z",
                    }
                },
            }
        ),
    ],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ANALYTICS_WRITE}))],
    service: Annotated[BiomarkerCreatorService, Depends(Provide[Container.biomarker_creator_service])],
) -> None:
    await service.execute(
        id_=BiomarkerId(request.id),
        patient_id=PersonaExternalId(request.patient_id),
        usg=request.usg,
        conductivity=request.conductivity,
        volume=request.volume,
        flowmetry=request.flowmetry,
        hematuria=request.hematuria,
        ph=request.ph,
        colorimetry=request.colorimetry,
        hydration_score=request.hydration_score,
        score_explanations=[BiomarkerHydrationScoreExplanation(language=explanation.language, explanation=explanation.explanation) for explanation in request.score_explanations],
        occurred_at=datetime.fromisoformat(request.occurred_at) if request.occurred_at else now_utc(),
    )


class CreateDehydrationStateAnalyticsExplanationRequest(BaseModel):
    language: UserLanguage
    explanation: str
    recommendation: str


class CreateDehydrationStateAnalyticsRequest(BaseModel):
    id: str
    patient_id: str = Field(..., alias="patientId", description="External ID")
    state: int
    explanations: list[CreateDehydrationStateAnalyticsExplanationRequest]


@router.post(
    path="/dehydration-states",
    status_code=status.HTTP_201_CREATED,
    summary="Create dehydration state analytic",
    description="Create a dehydration state assessment with explanations and recommendations. Id must match an existing biomarker id (1:1). **RBAC**: Bearer with role:super-admin or analytics:write. Returns 400/409 on invalid data or duplicate.",
    responses={201: {"description": "Dehydration state analytic created"}, 400: RESP_400, 401: RESP_401, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_dehydration_state_analytics_route(
    request: Annotated[
        CreateDehydrationStateAnalyticsRequest,
        Body(
            openapi_examples={
                "patient-dehydration-state": {
                    "value": {
                        "id": "4uBqIDdQLw8L9g8Kf2Zj",
                        "patientId": "L7465Zaps6QjbIAZgIcoRCEUxWi1",
                        "state": 0,
                        "explanations": [
                            {"language": UserLanguage.EN, "explanation": "Normal hydration.", "recommendation": "Maintain fluid intake."},
                            {"language": UserLanguage.ES, "explanation": "Hidratación normal.", "recommendation": "Mantener la ingesta de líquidos."},
                            {"language": UserLanguage.CA, "explanation": "Hidratació normal.", "recommendation": "Mantenir la ingestió de líquids."},
                        ],
                    }
                },
            }
        ),
    ],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ANALYTICS_WRITE}))],
    service: Annotated[DehydrationStateCreatorService, Depends(Provide[Container.dehydration_state_creator_service])],
) -> None:
    await service.execute(
        id_=DehydrationStateId(request.id),
        patient_id=PersonaExternalId(request.patient_id),
        state=request.state,
        explanations=[DehydrationStateExplanation(language=e.language, explanation=e.explanation, recommendation=e.recommendation) for e in request.explanations],
    )


class CreatePopulationDehydrationAnalyticsExplanationRequest(BaseModel):
    language: UserLanguage
    explanation: str


class CreatePopulationDehydrationAnalyticsRequest(BaseModel):
    id: str
    country: AddressSpainCountry
    state: AddressSpainState
    city: str
    hri_prediction: int = Field(..., alias="hriPrediction")
    risk_percentage: float = Field(..., alias="riskPercentage")
    is_heat_wave: bool = Field(..., alias="isHeatWave")
    explanations: list[CreatePopulationDehydrationAnalyticsExplanationRequest]


@router.post(
    path="/population-dehydration",
    status_code=status.HTTP_201_CREATED,
    summary="Create population dehydration analytic",
    description="Create a population-level dehydration risk (location, heat risk, heat wave, explanations). **RBAC**: Bearer with role:super-admin or analytics:write. Returns 400/409 on invalid data or duplicate.",
    responses={201: {"description": "Population dehydration analytic created"}, 400: RESP_400, 401: RESP_401, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_population_dehydration_analytics_route(
    request: Annotated[
        CreatePopulationDehydrationAnalyticsRequest,
        Body(
            openapi_examples={
                "barcelona-heat-risk": {
                    "value": {
                        "id": "a1b2c3d4-e5f6-4789-a012-3456789abcde",
                        "country": "ES",
                        "state": "08",
                        "city": "079",
                        "hriPrediction": 2,
                        "riskPercentage": 15.5,
                        "isHeatWave": False,
                        "explanations": [
                            {"language": UserLanguage.EN, "explanation": "Moderate heat risk for the area."},
                            {"language": UserLanguage.ES, "explanation": "Riesgo térmico moderado en la zona."},
                            {"language": UserLanguage.CA, "explanation": "Risc tèrmic moderat a la zona."},
                        ],
                    }
                },
            }
        ),
    ],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ANALYTICS_WRITE}))],
    service: Annotated[PopulationDehydrationCreatorService, Depends(Provide[Container.population_dehydration_creator_service])],
) -> None:
    await service.execute(
        id_=PopulationDehydrationId(request.id),
        country=request.country,
        state=request.state,
        city=AddressSpainCity(value=request.city, state=request.state),
        hri_prediction=request.hri_prediction,
        risk_percentage=request.risk_percentage,
        is_heat_wave=request.is_heat_wave,
        explanations=[PopulationDehydrationExplanation(language=explanation.language, explanation=explanation.explanation) for explanation in request.explanations],
    )


class ReadPatientAddressAnalyticsRequest(BaseModel):
    country: str
    state: str
    city: str


class ReadPatientDailyProfileAnalyticsResponse(BaseModel):
    activity_type: int = Field(..., serialization_alias="activityType")
    activity_level: int = Field(..., serialization_alias="activityLevel")
    had_fever: bool = Field(..., serialization_alias="hadFever")
    had_digestive_symptoms: bool = Field(..., serialization_alias="hadDigestiveSymptoms")
    had_sweating: bool = Field(..., serialization_alias="hadSweating")
    took_alcohol: bool = Field(..., serialization_alias="tookAlcohol")
    consumed_caffeine: int = Field(..., serialization_alias="consumedCaffeine")
    dizziness: bool
    energy_level: int = Field(..., serialization_alias="energyLevel")
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")


class ReadPatientHistoryAnalyticsResponse(BaseModel):
    is_diabetic: bool = Field(..., serialization_alias="isDiabetic")
    has_heart_disease: bool = Field(..., serialization_alias="hasHeartDisease")
    takes_sglt2_inhibitors: bool = Field(..., serialization_alias="takesSglt2Inhibitors")
    takes_diuretics: bool = Field(..., serialization_alias="takesDiuretics")
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")


class ReadPatientPopulationDehydrationAnalyticsResponse(BaseModel):
    is_heat_wave: bool = Field(..., serialization_alias="isHeatWave")
    created_at: str = Field(..., serialization_alias="createdAt")


class ReadPatientBiomarkerAnalyticsResponse(BaseModel):
    id: str
    usg: float
    conductivity: float
    volume: float
    flowmetry: float
    hematuria: float
    ph: float = Field(..., serialization_alias="pH")
    colorimetry: int
    hydration_score: int = Field(..., serialization_alias="hydrationScore")
    created_at: str = Field(..., serialization_alias="createdAt")
    occurred_at: str = Field(..., serialization_alias="occurredAt")


class ReadPatientDehydrationStateAnalyticsResponse(BaseModel):
    id: str
    state: int
    created_at: str = Field(..., serialization_alias="createdAt")


class ReadPatientAnalyticsResponse(BaseModel):
    id: str
    address: ReadPatientAddressAnalyticsRequest | None
    daily_profiles: list[ReadPatientDailyProfileAnalyticsResponse] = Field(..., serialization_alias="dailyProfiles")
    history: ReadPatientHistoryAnalyticsResponse | None
    population_dehydration: ReadPatientPopulationDehydrationAnalyticsResponse | None = Field(..., serialization_alias="populationDehydration")
    biomarkers: list[ReadPatientBiomarkerAnalyticsResponse]
    dehydration_states: list[ReadPatientDehydrationStateAnalyticsResponse] = Field(..., serialization_alias="dehydrationStates")
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")


@router.get(
    path="/patients/{patientId}",
    status_code=status.HTTP_200_OK,
    summary="Read patient analytics",
    description="Get comprehensive analytics for a patient (address, profiles, history, biomarkers, dehydration). Patient by external id. **RBAC**: Bearer with role:super-admin or analytics:write. hoursAgo: default 72, max 8766. Returns 404 if patient not found.",
    responses={200: {"description": "Patient analytics"}, 401: RESP_401, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_patient_analytics_route(
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ANALYTICS_WRITE}))],
    patient_id: Annotated[str, Path(alias="patientId")],
    service: Annotated[PatientAnalyticsReaderService, Depends(Provide[Container.patient_analytics_reader_service])],
    hours_ago: int = Query(default=72, ge=72, le=8766, alias="hoursAgo", description="How many hours back to retrieve. Max 1 year."),
) -> ReadPatientAnalyticsResponse:
    out = await service.execute(PersonaExternalId(patient_id), hours_ago)

    return ReadPatientAnalyticsResponse(
        id=out.id,
        address=ReadPatientAddressAnalyticsRequest(
            country=str(out.address.country),
            state=str(out.address.state),
            city=out.address.city.value,
        )
        if out.address
        else None,
        daily_profiles=[
            ReadPatientDailyProfileAnalyticsResponse(
                activity_type=daily_profile.activity_type,
                activity_level=daily_profile.activity_level,
                had_fever=daily_profile.had_fever,
                had_digestive_symptoms=daily_profile.had_digestive_symptoms,
                had_sweating=daily_profile.had_sweating,
                took_alcohol=daily_profile.took_alcohol,
                consumed_caffeine=daily_profile.consumed_caffeine,
                dizziness=daily_profile.dizziness,
                energy_level=daily_profile.energy_level,
                created_at=daily_profile.created_at,
                updated_at=daily_profile.updated_at,
            )
            for daily_profile in out.daily_profiles
        ],
        history=ReadPatientHistoryAnalyticsResponse(
            is_diabetic=out.history.is_diabetic,
            has_heart_disease=out.history.has_heart_disease,
            takes_sglt2_inhibitors=out.history.takes_sglt2_inhibitors,
            takes_diuretics=out.history.takes_diuretics,
            created_at=out.history.created_at,
            updated_at=out.history.updated_at,
        )
        if out.history
        else None,
        population_dehydration=ReadPatientPopulationDehydrationAnalyticsResponse(
            is_heat_wave=out.population_dehydration.is_heat_wave,
            created_at=out.population_dehydration.created_at,
        )
        if out.population_dehydration
        else ReadPatientPopulationDehydrationAnalyticsResponse(
            is_heat_wave=False,
            created_at=out.created_at,
        ),
        biomarkers=[
            ReadPatientBiomarkerAnalyticsResponse(
                id=biomarker.id,
                usg=biomarker.usg,
                conductivity=biomarker.conductivity,
                volume=biomarker.volume,
                flowmetry=biomarker.flowmetry,
                hematuria=biomarker.hematuria,
                ph=biomarker.ph,
                colorimetry=biomarker.colorimetry,
                hydration_score=biomarker.hydration_score,
                created_at=biomarker.created_at,
                occurred_at=biomarker.occurred_at,
            )
            for biomarker in out.biomarkers
        ],
        dehydration_states=[
            ReadPatientDehydrationStateAnalyticsResponse(
                id=dehydration_state.id,
                state=dehydration_state.state,
                created_at=dehydration_state.created_at,
            )
            for dehydration_state in out.dehydration_states
        ],
        created_at=out.created_at,
        updated_at=out.updated_at,
    )
