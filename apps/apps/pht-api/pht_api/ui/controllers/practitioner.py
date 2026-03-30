from datetime import date
from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, Path, status
from pydantic import BaseModel, Field

from pht_api.application.practitioner_services import (
    PractitionerDeleterService,
    PractitionerListerService,
    PractitionerPatientsListerService,
    PractitionerReaderService,
)
from pht_api.domain.persona.fields import PersonaId
from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserScope
from pht_api.infrastructure.container import Container
from pht_api.ui.middleware.security import require_scopes
from pht_api.ui.schemas import RESP_401, RESP_403, RESP_404, RESP_422

router = APIRouter()


class ReadPractitionerAddressResponse(BaseModel):
    use: str
    country: str
    state: str
    city: str
    postal_code: str = Field(..., serialization_alias="postalCode")


class ReadPractitionerResponse(BaseModel):
    id: str
    type: str
    given_name: str = Field(..., serialization_alias="givenName")
    family_name: str = Field(..., serialization_alias="familyName")
    birth_date: date = Field(..., serialization_alias="birthDate")
    gender: str
    address: ReadPractitionerAddressResponse
    patients_ids: list[str] = Field(..., serialization_alias="patientsIds")
    practitioners_ids: list[str] = Field(..., serialization_alias="practitionersIds")
    typology: str | None = Field(..., alias="practitioner_typology", serialization_alias="typology")
    external_id: str | None = Field(None, serialization_alias="externalId")
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")


@router.get(
    path="",
    status_code=status.HTTP_200_OK,
    response_model=list[ReadPractitionerResponse],
    summary="List practitioners",
    description="List practitioners. **RBAC**: Bearer with any role. Patient: assigned only; practitioner: self; admin/super-admin: all.",
    responses={200: {"description": "List of practitioners"}, 401: RESP_401, 422: RESP_422},
)
@inject
async def list_practitioners_route(
    service: Annotated[PractitionerListerService, Depends(Provide[Container.practitioner_lister_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
) -> list[ReadPractitionerResponse]:
    practitioners = await service.execute(actor_id=PersonaId(str(current_user.id)))

    return [ReadPractitionerResponse.model_validate(practitioner.model_dump()) for practitioner in practitioners]


@router.get(
    path="/{practitionerId}",
    status_code=status.HTTP_200_OK,
    summary="Read practitioner",
    description="Get a practitioner by ID. **RBAC**: Bearer with any role. Patient: assigned only; practitioner: self; admin/super-admin: all. Returns 403/404 if not allowed or not found.",
    responses={200: {"description": "Practitioner"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_practitioner_route(
    practitioner_id: Annotated[str, Path(alias="practitionerId")],
    service: Annotated[PractitionerReaderService, Depends(Provide[Container.practitioner_reader_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
) -> ReadPractitionerResponse:
    practitioner = await service.execute(actor_id=PersonaId(str(current_user.id)), practitioner_id=PersonaId(practitioner_id))
    return ReadPractitionerResponse.model_validate(practitioner.model_dump())


class ReadPatientMinimalResponse(BaseModel):
    id: str
    given_name: str = Field(..., serialization_alias="givenName")
    family_name: str = Field(..., serialization_alias="familyName")


@router.get(
    path="/{practitionerId}/patients",
    status_code=status.HTTP_200_OK,
    response_model=list[ReadPatientMinimalResponse],
    summary="List practitioner's patients",
    description="List patients assigned to a practitioner (minimal: id, givenName, familyName). **RBAC**: Bearer with role:super-admin, role:admin or role:practitioner. Practitioners: own only. Returns 403/404 if not allowed or not found.",
    responses={200: {"description": "List of patients"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def list_practitioner_patients_route(
    practitioner_id: Annotated[str, Path(alias="practitionerId")],
    current_user: Annotated[User, Depends(require_scopes(UserScope.admin_and_practitioner_scopes()))],
    service: Annotated[PractitionerPatientsListerService, Depends(Provide[Container.practitioner_patients_lister_service])],
) -> list[ReadPatientMinimalResponse]:
    patients = await service.execute(actor_id=PersonaId(str(current_user.id)), practitioner_id=PersonaId(practitioner_id))

    return [ReadPatientMinimalResponse.model_validate(p.model_dump()) for p in patients]


@router.delete(
    path="/{practitionerId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete practitioner",
    description="Soft-delete a practitioner (sets deleted_at). **RBAC**: Bearer with role:super-admin or role:admin only. Returns 404 if not found.",
    responses={204: {"description": "Practitioner deleted"}, 401: RESP_401, 404: RESP_404, 422: RESP_422},
)
@inject
async def delete_practitioner_route(
    practitioner_id: Annotated[str, Path(alias="practitionerId")],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN}))],
    service: Annotated[PractitionerDeleterService, Depends(Provide[Container.practitioner_deleter_service])],
) -> None:
    await service.execute(practitioner_id=PersonaId(practitioner_id))
