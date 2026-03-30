from datetime import date
from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Body, Depends, Path, Query, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from pht_api.application.patient_services import (
    PatientAlertThresholdsCreatorService,
    PatientAlertThresholdsDeleterService,
    PatientAlertThresholdsReaderService,
    PatientAlertThresholdsUpdaterService,
    PatientBiomarkersReaderService,
    PatientDailyProfileCompleterService,
    PatientDailyProfileUpdaterService,
    PatientDehydrationStatesReaderService,
    PatientDeleterService,
    PatientHistoryCompleterService,
    PatientHistoryUpdaterService,
    PatientListerService,
    PatientPopulationDehydrationReaderService,
    PatientPractitionerAssignService,
    PatientPractitionersListerService,
    PatientPractitionerUnassignService,
    PatientReaderService,
)
from pht_api.application.persona_services import PersonaGuardService
from pht_api.domain.patient.fields import (
    PatientDailyProfile,
    PatientDailyProfileActivityType,
    PatientDailyProfileDemandLevel,
    PatientDailyProfileEnergyLevel,
    PatientHistory,
)
from pht_api.domain.persona.fields import PersonaId, PersonaType
from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserScope
from pht_api.infrastructure.container import Container
from pht_api.ui.middleware.fhir_support import fhir_response_expected, persona_to_fhir_json, personas_to_fhir_json
from pht_api.ui.middleware.security import require_scopes
from pht_api.ui.schemas import RESP_401, RESP_403, RESP_404, RESP_409, RESP_422

router = APIRouter()


class ReadPatientAddressRequest(BaseModel):
    use: str
    country: str
    state: str
    city: str
    postal_code: str = Field(..., serialization_alias="postalCode")


class ReadPatientDailyProfileResponse(BaseModel):
    id: str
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


class ReadPatientHistoryResponse(BaseModel):
    is_diabetic: bool = Field(..., serialization_alias="isDiabetic")
    has_heart_disease: bool = Field(..., serialization_alias="hasHeartDisease")
    takes_sglt2_inhibitors: bool = Field(..., serialization_alias="takesSglt2Inhibitors")
    takes_diuretics: bool = Field(..., serialization_alias="takesDiuretics")
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")


class ReadPatientResponse(BaseModel):
    id: str
    type: str
    given_name: str = Field(..., serialization_alias="givenName")
    family_name: str = Field(..., serialization_alias="familyName")
    birth_date: date = Field(..., serialization_alias="birthDate")
    gender: str
    address: ReadPatientAddressRequest
    typology: str | None = Field(..., alias="practitioner_typology", serialization_alias="typology")
    external_id: str | None = Field(None, serialization_alias="externalId")
    practitioners_ids: list[str] = Field(..., serialization_alias="practitionersIds")
    consent: bool
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")
    daily_profile: ReadPatientDailyProfileResponse | None = Field(None, serialization_alias="dailyProfile")
    history: ReadPatientHistoryResponse | None = None


@router.get(
    path="",
    status_code=status.HTTP_200_OK,
    response_model=None,
    summary="List patients",
    description="List all patients. Use Accept: application/fhir+json for FHIR Bundle. **RBAC**: Bearer with role:super-admin, role:admin or role:practitioner only.",
    responses={200: {"description": "List of patients (or FHIR searchset Bundle if Accept: application/fhir+json)"}, 401: RESP_401, 422: RESP_422},
)
@inject
async def list_patients_route(
    actor: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN, UserScope.ROLE_PRACTITIONER}))],
    wants_fhir: Annotated[bool, Depends(fhir_response_expected)],
    service: Annotated[PatientListerService, Depends(Provide[Container.patient_lister_service])],
):
    patients = await service.execute(actor_id=PersonaId(str(actor.id)))
    if wants_fhir:
        return JSONResponse(
            content=personas_to_fhir_json([patient.model_dump() for patient in patients]),
            media_type="application/fhir+json",
        )
    return [ReadPatientResponse.model_validate(patient.model_dump()) for patient in patients]


@router.get(
    path="/{patientId}",
    status_code=status.HTTP_200_OK,
    response_model=None,
    summary="Read patient",
    description="Get a patient profile (persona + optional daily profile and history). Use Accept: application/fhir+json for FHIR Patient. **RBAC**: Bearer with any role. Access: self, or (practitioner) assigned patients, or (admin) any. Returns 403 if not allowed, 404 if not found.",
    responses={200: {"description": "Patient (or FHIR Patient if Accept: application/fhir+json)"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_patient_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    wants_fhir: Annotated[bool, Depends(fhir_response_expected)],
    service: Annotated[PatientReaderService, Depends(Provide[Container.patient_reader_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
):
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    patient = await service.execute(id_=PersonaId(patient_id))
    if wants_fhir:
        return JSONResponse(
            content=persona_to_fhir_json(patient.model_dump()),
            media_type="application/fhir+json",
        )
    return ReadPatientResponse.model_validate(patient.model_dump())


@router.delete(
    path="/{patientId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete patient",
    description="Soft-delete a patient and related daily profile and history (sets deleted_at). **RBAC**: Bearer with role:super-admin or role:admin only. Returns 404 if not found.",
    responses={204: {"description": "Patient deleted"}, 401: RESP_401, 404: RESP_404, 422: RESP_422},
)
@inject
async def delete_patient_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN}))],
    service: Annotated[PatientDeleterService, Depends(Provide[Container.patient_deleter_service])],
) -> None:
    await service.execute(id_=PersonaId(patient_id))


class ReadPractitionerMinimalResponse(BaseModel):
    id: str
    given_name: str = Field(..., serialization_alias="givenName")
    family_name: str = Field(..., serialization_alias="familyName")
    typology: str | None = None


@router.get(
    path="/{patientId}/practitioners",
    status_code=status.HTTP_200_OK,
    response_model=list[ReadPractitionerMinimalResponse],
    summary="List patient's practitioners",
    description="List practitioners assigned to a patient (minimal: id, givenName, familyName, typology). **RBAC**: Bearer with any role. Patients: own only; others: any patient. Returns 403 if not allowed.",
    responses={200: {"description": "List of practitioners"}, 401: RESP_401, 403: RESP_403, 422: RESP_422},
)
@inject
async def list_patient_practitioners_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
    service: Annotated[PatientPractitionersListerService, Depends(Provide[Container.patient_practitioners_lister_service])],
) -> list[ReadPractitionerMinimalResponse]:
    practitioners = await service.execute(actor_id=PersonaId(str(current_user.id)), patient_id=PersonaId(patient_id))

    return [ReadPractitionerMinimalResponse.model_validate(p.model_dump()) for p in practitioners]


@router.put(
    path="/{patientId}/practitioners/{practitionerId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Assign practitioner to patient",
    description="Assign a practitioner to a patient. **RBAC**: Bearer with role:super-admin, role:admin or role:practitioner only. Returns 409 if already assigned.",
    responses={204: {"description": "Practitioner assigned"}, 401: RESP_401, 409: RESP_409, 422: RESP_422},
)
@inject
async def put_patient_practitioner_assign_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    practitioner_id: Annotated[str, Path(alias="practitionerId")],
    _: Annotated[User, Depends(require_scopes(UserScope.admin_and_practitioner_scopes()))],
    service: Annotated[PatientPractitionerAssignService, Depends(Provide[Container.patient_practitioner_assign_service])],
) -> None:
    await service.execute(patient_id=PersonaId(patient_id), practitioner_id=PersonaId(practitioner_id))


@router.delete(
    path="/{patientId}/practitioners/{practitionerId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Unassign practitioner from patient",
    description="Remove a practitioner from a patient. **RBAC**: Bearer with role:super-admin, role:admin or role:practitioner only. Returns 409 if not assigned.",
    responses={204: {"description": "Practitioner unassigned"}, 401: RESP_401, 409: RESP_409, 422: RESP_422},
)
@inject
async def delete_patient_practitioner_unassign_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    practitioner_id: Annotated[str, Path(alias="practitionerId")],
    _: Annotated[User, Depends(require_scopes(UserScope.admin_and_practitioner_scopes()))],
    service: Annotated[PatientPractitionerUnassignService, Depends(Provide[Container.patient_practitioner_unassign_service])],
) -> None:
    await service.execute(patient_id=PersonaId(patient_id), practitioner_id=PersonaId(practitioner_id))


class PatientDailyProfileRequest(BaseModel):
    id: str
    activity_type: int = Field(..., alias="activityType")
    activity_level: int = Field(..., alias="activityLevel")
    had_fever: bool = Field(..., alias="hadFever")
    had_digestive_symptoms: bool = Field(..., alias="hadDigestiveSymptoms")
    had_sweating: bool = Field(..., alias="hadSweating")
    took_alcohol: bool = Field(..., alias="tookAlcohol")
    consumed_caffeine: int = Field(..., alias="consumedCaffeine")
    dizziness: bool = Field(..., alias="dizziness")
    energy_level: int = Field(..., alias="energyLevel")

    @staticmethod
    def from_request(request: PatientDailyProfileRequest) -> PatientDailyProfile:
        return PatientDailyProfile(
            id=request.id,
            activity_type=PatientDailyProfileActivityType(request.activity_type),
            activity_level=PatientDailyProfileDemandLevel(request.activity_level),
            had_fever=request.had_fever,
            had_digestive_symptoms=request.had_digestive_symptoms,
            had_sweating=request.had_sweating,
            took_alcohol=request.took_alcohol,
            consumed_caffeine=PatientDailyProfileDemandLevel(request.consumed_caffeine),
            dizziness=request.dizziness,
            energy_level=PatientDailyProfileEnergyLevel(request.energy_level),
        )


@router.post(
    path="/{patientId}/daily-profile",
    status_code=status.HTTP_201_CREATED,
    summary="Complete daily profile",
    description="Set the patient's daily profile once (activity, symptoms, consumption). **RBAC**: Bearer with any role; access same as read patient. Returns 409 if already completed.",
    responses={201: {"description": "Daily profile created"}, 401: RESP_401, 403: RESP_403, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_patient_daily_profile_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    request: Annotated[
        PatientDailyProfileRequest,
        Body(
            openapi_examples={
                "example": {
                    "value": {
                        "id": "d6e9f3f6-2d4f-4170-a084-00cc163f5eb0",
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
                },
            }
        ),
    ],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientDailyProfileCompleterService, Depends(Provide[Container.patient_daily_profile_completer_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
) -> None:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    await service.execute(id_=PersonaId(patient_id), patient_daily_profile=PatientDailyProfileRequest.from_request(request))


@router.put(
    path="/{patientId}/daily-profile",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Update daily profile",
    description="Update the patient's daily profile. **RBAC**: Bearer with any role; access same as read patient. Returns 409 if daily profile does not exist.",
    responses={204: {"description": "Daily profile updated"}, 401: RESP_401, 403: RESP_403, 409: RESP_409, 422: RESP_422},
)
@inject
async def put_patient_daily_profile_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    request: Annotated[
        PatientDailyProfileRequest,
        Body(
            openapi_examples={
                "example": {
                    "value": {
                        "id": "d6e9f3f6-2d4f-4170-a084-00cc163f5eb0",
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
                },
            }
        ),
    ],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientDailyProfileUpdaterService, Depends(Provide[Container.patient_daily_profile_updater_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
) -> None:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    await service.execute(id_=PersonaId(patient_id), patient_daily_profile=PatientDailyProfileRequest.from_request(request))


class PatientHistoryRequest(BaseModel):
    is_diabetic: bool = Field(..., alias="isDiabetic")
    has_heart_disease: bool = Field(..., alias="hasHeartDisease")
    takes_sglt2_inhibitors: bool = Field(..., alias="takesSglt2Inhibitors")
    takes_diuretics: bool = Field(..., alias="takesDiuretics")

    @staticmethod
    def from_request(request: PatientHistoryRequest) -> PatientHistory:
        return PatientHistory(
            is_diabetic=request.is_diabetic,
            has_heart_disease=request.has_heart_disease,
            takes_sglt2_inhibitors=request.takes_sglt2_inhibitors,
            takes_diuretics=request.takes_diuretics,
        )


@router.post(
    path="/{patientId}/history",
    status_code=status.HTTP_201_CREATED,
    summary="Complete medical history",
    description="Set the patient's medical history once (diabetes, heart disease, medications). **RBAC**: Bearer with any role; access same as read patient. Returns 409 if already completed.",
    responses={201: {"description": "History created"}, 401: RESP_401, 403: RESP_403, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_patient_history_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    request: Annotated[
        PatientHistoryRequest,
        Body(
            openapi_examples={
                "example": {
                    "value": {
                        "isDiabetic": False,
                        "hasHeartDisease": False,
                        "takesSglt2Inhibitors": False,
                        "takesDiuretics": False,
                    }
                },
            }
        ),
    ],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientHistoryCompleterService, Depends(Provide[Container.patient_history_completer_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
) -> None:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    await service.execute(id_=PersonaId(patient_id), patient_history=PatientHistoryRequest.from_request(request))


@router.put(
    path="/{patientId}/history",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Update medical history",
    description="Update the patient's medical history. **RBAC**: Bearer with any role; access same as read patient. Returns 409 if history does not exist.",
    responses={204: {"description": "History updated"}, 401: RESP_401, 403: RESP_403, 409: RESP_409, 422: RESP_422},
)
@inject
async def put_patient_history_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    request: Annotated[
        PatientHistoryRequest,
        Body(
            openapi_examples={
                "example": {
                    "value": {
                        "isDiabetic": False,
                        "hasHeartDisease": False,
                        "takesSglt2Inhibitors": False,
                        "takesDiuretics": False,
                    }
                },
            }
        ),
    ],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientHistoryUpdaterService, Depends(Provide[Container.patient_history_updater_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
) -> None:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    await service.execute(id_=PersonaId(patient_id), patient_history=PatientHistoryRequest.from_request(request))


class ReadPatientAlertsResponse(BaseModel):
    patient_id: str = Field(..., serialization_alias="patientId")
    hydration_alert_enabled: bool = Field(..., serialization_alias="hydrationAlertEnabled")
    biomarker_alert_enabled: bool = Field(..., serialization_alias="biomarkerAlertEnabled")
    usg: list[float]
    conductivity: list[float]
    volume: list[float]
    flowmetry: list[float]
    hematuria: list[float]
    ph: list[float] = Field(..., serialization_alias="pH")
    colorimetry: list[int]
    hydration_score: list[int] = Field(..., serialization_alias="hydrationScore")
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")


class PatientAlertsRequest(BaseModel):
    hydration_alert_enabled: bool = Field(..., alias="hydrationAlertEnabled")
    biomarker_alert_enabled: bool = Field(..., alias="biomarkerAlertEnabled")
    usg: list[float]
    conductivity: list[float]
    volume: list[float]
    flowmetry: list[float]
    hematuria: list[float]
    ph: list[float] = Field(..., alias="pH")
    colorimetry: list[int]
    hydration_score: list[int] = Field(..., alias="hydrationScore")


class ReadPatientBiomarkerResponse(BaseModel):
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


@router.get(
    path="/{patientId}/biomarkers",
    status_code=status.HTTP_200_OK,
    response_model=list[ReadPatientBiomarkerResponse],
    summary="List patient biomarkers since hours",
    description="Get all biomarkers for a patient since the given time window (hours). **RBAC**: Bearer with any role. Patients: own only; practitioners: assigned; admin/super-admin: any. hoursAgo: default 168, max 8766. Returns 403/404 if not allowed or not found.",
    responses={200: {"description": "List of biomarkers"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_patient_biomarkers_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientBiomarkersReaderService, Depends(Provide[Container.patient_biomarkers_reader_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
    hours_ago: int = Query(default=168, ge=168, le=8766, alias="hoursAgo", description="How many hours back to retrieve. Max 1 year."),
) -> list[ReadPatientBiomarkerResponse]:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    biomarkers = await service.execute(PersonaId(patient_id), hours_ago)

    return [
        ReadPatientBiomarkerResponse(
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
        for biomarker in biomarkers
    ]


class ReadPatientDehydrationStateResponse(BaseModel):
    id: str
    state: int
    created_at: str = Field(..., serialization_alias="createdAt")


@router.get(
    path="/{patientId}/dehydration-states",
    status_code=status.HTTP_200_OK,
    response_model=list[ReadPatientDehydrationStateResponse],
    summary="List patient dehydration states by hours",
    description="Get dehydration states for a patient since the given time window (hours). Like analytics; only the patient itself, its practitioners, or any admin can access."
    "**RBAC**: Bearer with any role. Patients: own only; practitioners: assigned; admin/super-admin: any. hoursAgo: default 168, max 8766. Returns 403/404 if not allowed or not found.",
    responses={200: {"description": "List of dehydration states"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_patient_dehydration_states_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientDehydrationStatesReaderService, Depends(Provide[Container.patient_dehydration_states_reader_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
    hours_ago: int = Query(default=168, ge=168, le=8766, alias="hoursAgo", description="How many hours back to retrieve. Max 1 year."),
) -> list[ReadPatientDehydrationStateResponse]:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    states = await service.execute(PersonaId(patient_id), hours_ago)

    return [
        ReadPatientDehydrationStateResponse(
            id=s.id,
            state=s.state,
            created_at=s.created_at,
        )
        for s in states
    ]


class ReadPatientPopulationDehydrationResponse(BaseModel):
    id: str
    country: str
    state: str
    city: str
    hri_prediction: int = Field(..., serialization_alias="hriPrediction")
    risk_percentage: float = Field(..., serialization_alias="riskPercentage")
    is_heat_wave: bool = Field(..., serialization_alias="isHeatWave")
    created_at: str = Field(..., serialization_alias="createdAt")


@router.get(
    path="/{patientId}/population-dehydration",
    status_code=status.HTTP_200_OK,
    response_model=ReadPatientPopulationDehydrationResponse | None,
    summary="Get population dehydration for patient's location",
    description="Get population-level dehydration (heat risk, etc.) for the patient's address since the given time window. Like analytics; only the patient itself, its practitioners, or any admin can access."
    "**RBAC**: Bearer with any role. Patients: own only; practitioners: assigned; admin/super-admin: any. hoursAgo: default 72, max 8766. Returns 200 with null if no address or no data.",
    responses={200: {"description": "Population dehydration for patient's location or null"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_patient_population_dehydration_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientPopulationDehydrationReaderService, Depends(Provide[Container.patient_population_dehydration_reader_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
    hours_ago: int = Query(default=72, ge=72, le=8766, alias="hoursAgo", description="How many hours back to retrieve. Max 1 year."),
) -> ReadPatientPopulationDehydrationResponse | None:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    out = await service.execute(PersonaId(patient_id), hours_ago)
    if out is None:
        return None
    return ReadPatientPopulationDehydrationResponse(
        id=out.id,
        country=out.country,
        state=out.state,
        city=out.city,
        hri_prediction=out.hri_prediction,
        risk_percentage=out.risk_percentage,
        is_heat_wave=out.is_heat_wave,
        created_at=out.created_at,
    )


@router.get(
    path="/{patientId}/alerts",
    status_code=status.HTTP_200_OK,
    response_model=ReadPatientAlertsResponse,
    summary="Read patient alert thresholds",
    description="Get alert thresholds for a patient (hydration/biomarker flags and threshold values). **RBAC**: Bearer with any role. Patients: own only; practitioners: assigned; admin/super-admin: any. Returns 403/404 if not allowed or not found.",
    responses={200: {"description": "Alert thresholds"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_patient_alerts_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientAlertThresholdsReaderService, Depends(Provide[Container.patient_alert_thresholds_reader_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
) -> ReadPatientAlertsResponse:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(patient_id), types=PersonaType.all())

    out = await service.execute(PersonaId(patient_id))

    return ReadPatientAlertsResponse(
        patient_id=out.patient_id,
        hydration_alert_enabled=out.hydration_alert_enabled,
        biomarker_alert_enabled=out.biomarker_alert_enabled,
        usg=out.usg,
        conductivity=out.conductivity,
        volume=out.volume,
        flowmetry=out.flowmetry,
        hematuria=out.hematuria,
        ph=out.ph,
        colorimetry=out.colorimetry,
        hydration_score=out.hydration_score,
        created_at=out.created_at,
        updated_at=out.updated_at,
    )


@router.post(
    path="/{patientId}/alerts",
    status_code=status.HTTP_201_CREATED,
    summary="Create patient alert thresholds",
    description="Create alert thresholds for a patient. **RBAC**: Bearer with role:super-admin, role:admin or role:practitioner; practitioners only for assigned patients. Returns 403/409 if not allowed or already exist.",
    responses={201: {"description": "Alert thresholds created"}, 401: RESP_401, 403: RESP_403, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_patient_alerts_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    request: Annotated[
        PatientAlertsRequest,
        Body(
            openapi_examples={
                "example": {
                    "value": {
                        "hydrationAlertEnabled": True,
                        "biomarkerAlertEnabled": True,
                        "usg": [1.015, 1.016],
                        "conductivity": [18.0, 18.1],
                        "volume": [200.0, 201.0],
                        "flowmetry": [12.0, 12.1],
                        "hematuria": [0.0, 0.1],
                        "pH": [6.2, 6.3],
                        "colorimetry": [1, 2],
                        "hydrationScore": [75, 76],
                    }
                },
            }
        ),
    ],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientAlertThresholdsCreatorService, Depends(Provide[Container.patient_alert_thresholds_creator_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.admin_and_practitioner_scopes()))],
) -> None:
    await guard.execute(
        actor_id=PersonaId(str(current_user.id)),
        id_=PersonaId(patient_id),
        types={PersonaType.PRACTITIONER, PersonaType.ADMINISTRATOR},
    )
    await service.execute(
        PersonaId(patient_id),
        hydration_alert_enabled=request.hydration_alert_enabled,
        biomarker_alert_enabled=request.biomarker_alert_enabled,
        usg=request.usg,
        conductivity=request.conductivity,
        volume=request.volume,
        flowmetry=request.flowmetry,
        hematuria=request.hematuria,
        ph=request.ph,
        colorimetry=request.colorimetry,
        hydration_score=request.hydration_score,
    )


@router.delete(
    path="/{patientId}/alerts",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete patient alert thresholds",
    description="Delete (soft-delete) alert thresholds for a patient. **RBAC**: Bearer with role:super-admin, role:admin or role:practitioner; practitioners only for assigned patients. Returns 403/404 if not allowed or not found.",
    responses={204: {"description": "Alert thresholds deleted"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def delete_patient_alerts_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    service: Annotated[PatientAlertThresholdsDeleterService, Depends(Provide[Container.patient_alert_thresholds_deleter_service])],
    _: Annotated[User, Depends(require_scopes(UserScope.admin_scopes()))],
) -> None:
    await service.execute(PersonaId(patient_id))


@router.put(
    path="/{patientId}/alerts",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Update patient alert thresholds",
    description="Update alert thresholds for a patient. **RBAC**: Bearer with role:super-admin, role:admin or role:practitioner; practitioners only for assigned patients. Returns 403/404 if not allowed or not found.",
    responses={204: {"description": "Alert thresholds updated"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def put_patient_alerts_route(
    patient_id: Annotated[str, Path(alias="patientId")],
    request: Annotated[
        PatientAlertsRequest,
        Body(
            openapi_examples={
                "example": {
                    "value": {
                        "hydrationAlertEnabled": True,
                        "biomarkerAlertEnabled": True,
                        "usg": [1.015, 1.016],
                        "conductivity": [18.0, 18.1],
                        "volume": [200.0, 201.0],
                        "flowmetry": [12.0, 12.1],
                        "hematuria": [0.0, 0.1],
                        "pH": [6.2, 6.3],
                        "colorimetry": [1, 2],
                        "hydrationScore": [75, 76],
                    }
                },
            }
        ),
    ],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PatientAlertThresholdsUpdaterService, Depends(Provide[Container.patient_alert_thresholds_updater_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.admin_and_practitioner_scopes()))],
) -> None:
    await guard.execute(
        actor_id=PersonaId(str(current_user.id)),
        id_=PersonaId(patient_id),
        types={PersonaType.PRACTITIONER, PersonaType.ADMINISTRATOR},
    )
    await service.execute(
        PersonaId(patient_id),
        hydration_alert_enabled=request.hydration_alert_enabled,
        biomarker_alert_enabled=request.biomarker_alert_enabled,
        usg=request.usg,
        conductivity=request.conductivity,
        volume=request.volume,
        flowmetry=request.flowmetry,
        hematuria=request.hematuria,
        ph=request.ph,
        colorimetry=request.colorimetry,
        hydration_score=request.hydration_score,
    )
