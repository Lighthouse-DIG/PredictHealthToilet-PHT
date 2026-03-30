from datetime import date
from typing import Annotated

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Body, Depends, Path, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from pht_api.application.persona_services import (
    PersonaConsentAcceptorService,
    PersonaCreatorService,
    PersonaDeleterService,
    PersonaGuardService,
    PersonaListerService,
    PersonaReaderService,
    PersonaUpdaterService,
)
from pht_api.domain.persona.fields import (
    PersonaAddress,
    PersonaAddressUse,
    PersonaBirthDate,
    PersonaExternalId,
    PersonaFamilyName,
    PersonaGender,
    PersonaGivenName,
    PersonaId,
    PersonaType,
    PractitionerTypology,
)
from pht_api.domain.user.aggregates import User
from pht_api.domain.user.fields import UserScope
from pht_api.infrastructure.container import Container
from pht_api.shared.fields import AddressSpainCity, AddressSpainCountry, AddressSpainState
from pht_api.ui.middleware.fhir_support import fhir_response_expected, persona_to_fhir_json, personas_to_fhir_json
from pht_api.ui.middleware.security import require_scopes
from pht_api.ui.schemas import RESP_400, RESP_401, RESP_403, RESP_404, RESP_409, RESP_422

router = APIRouter()


class CreatePersonaAddressRequest(BaseModel):
    use: str
    country: str
    state: str
    city: str
    postal_code: str = Field(..., alias="postalCode")


class CreatePersonaRequest(BaseModel):
    id: str
    type: str
    given_name: str = Field(..., alias="givenName")
    family_name: str = Field(..., alias="familyName")
    birth_date: date = Field(..., alias="birthDate")
    gender: str
    address: CreatePersonaAddressRequest
    typology: str | None = None
    external_id: str | None = Field(None, alias="externalId")


@router.post(
    path="",
    status_code=status.HTTP_201_CREATED,
    summary="Create persona",
    description="Create a new persona (patient, practitioner, or administrator). **RBAC**: Bearer with role:super-admin or role:admin. Practitioners require typology; patients/administrators must not. Birth date 18-120 years. Returns 400/409 on validation or duplicate.",
    responses={201: {"description": "Persona created"}, 400: RESP_400, 401: RESP_401, 409: RESP_409, 422: RESP_422},
)
@inject
async def post_persona_route(
    request: Annotated[
        CreatePersonaRequest,
        Body(
            openapi_examples={
                "super-admin": {
                    "value": {
                        "id": "c6c7d733-1dbd-4e92-8ad7-80dc5fdc6071",
                        "type": "administrator",
                        "givenName": "Super",
                        "familyName": "Admin",
                        "birthDate": "1994-05-03",
                        "gender": "male",
                        "address": {
                            "use": PersonaAddressUse.TEMP,
                            "country": AddressSpainCountry("ES"),
                            "state": AddressSpainState("08"),
                            "city": AddressSpainCity(value="279", state=AddressSpainState("08")).value,
                            "postalCode": "08001",
                        },
                        "typology": None,
                        "externalId": None,
                    }
                },
                "administrator": {
                    "value": {
                        "id": "41b970cf-6e61-4924-a200-0a220fe9434a",
                        "type": "administrator",
                        "givenName": "Mary",
                        "familyName": "Jones",
                        "birthDate": "1990-01-01",
                        "gender": "female",
                        "address": {
                            "use": PersonaAddressUse.BILLING,
                            "country": AddressSpainCountry("ES"),
                            "state": AddressSpainState("08"),
                            "city": AddressSpainCity(value="279", state=AddressSpainState("08")).value,
                            "postalCode": "08001",
                        },
                        "typology": None,
                        "externalId": None,
                    }
                },
                "practitioner": {
                    "value": {
                        "id": "21b8ea5c-17b6-429e-b945-d28fb47bb14a",
                        "type": "practitioner",
                        "givenName": "John",
                        "familyName": "Doe",
                        "birthDate": "1994-05-03",
                        "gender": "male",
                        "address": {
                            "use": PersonaAddressUse.WORK,
                            "country": AddressSpainCountry("ES"),
                            "state": AddressSpainState("08"),
                            "city": AddressSpainCity(value="279", state=AddressSpainState("08")).value,
                            "postalCode": "08001",
                        },
                        "typology": "doctor",
                        "externalId": None,
                    }
                },
                "patient": {
                    "value": {
                        "id": "d6e9f3f6-2d4f-4170-a084-00cc163f5eb0",
                        "type": "patient",
                        "givenName": "Jane",
                        "familyName": "Smith",
                        "birthDate": "2000-01-01",
                        "gender": "female",
                        "address": {
                            "use": PersonaAddressUse.HOME,
                            "country": AddressSpainCountry("ES"),
                            "state": AddressSpainState("08"),
                            "city": AddressSpainCity(value="279", state=AddressSpainState("08")).value,
                            "postalCode": "08001",
                        },
                        "typology": None,
                        "externalId": "L7465Zaps6QjbIAZgIcoRCEUxWi1",
                    }
                },
            }
        ),
    ],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN}))],
    service: Annotated[PersonaCreatorService, Depends(Provide[Container.persona_creator_service])],
) -> None:
    await service.execute(
        id_=PersonaId(request.id),
        type_=PersonaType(request.type),
        given_name=PersonaGivenName(value=request.given_name),
        family_name=PersonaFamilyName(value=request.family_name),
        birth_date=PersonaBirthDate(value=request.birth_date),
        gender=PersonaGender(value=request.gender),
        address=PersonaAddress(
            use=PersonaAddressUse(request.address.use),
            country=AddressSpainCountry(request.address.country),
            state=AddressSpainState(request.address.state),
            city=AddressSpainCity(value=request.address.city, state=AddressSpainState(request.address.state)),
            postal_code=request.address.postal_code,
        ),
        practitioner_typology=PractitionerTypology(request.typology) if request.typology else None,
        external_id=PersonaExternalId(request.external_id) if request.external_id else None,
    )


class ReadPersonaAddressRequest(BaseModel):
    use: str
    country: str
    state: str
    city: str
    postal_code: str = Field(..., serialization_alias="postalCode")


class ReadPersonaResponse(BaseModel):
    id: str
    type: str
    given_name: str = Field(..., serialization_alias="givenName")
    family_name: str = Field(..., serialization_alias="familyName")
    birth_date: date = Field(..., serialization_alias="birthDate")
    gender: str
    address: ReadPersonaAddressRequest
    patients_ids: list[str] = Field(..., serialization_alias="patientsIds")
    practitioners_ids: list[str] = Field(..., serialization_alias="practitionersIds")
    typology: str | None = Field(..., alias="practitioner_typology", serialization_alias="typology")
    consent: bool | None
    external_id: str | None = Field(None, serialization_alias="externalId")
    created_at: str = Field(..., serialization_alias="createdAt")
    updated_at: str = Field(..., serialization_alias="updatedAt")


@router.get(
    path="",
    status_code=status.HTTP_200_OK,
    response_model=None,
    summary="List personas",
    description="List all personas. Use Accept: application/fhir+json for FHIR Bundle. **RBAC**: Bearer with role:super-admin or role:admin only.",
    responses={200: {"description": "List of personas (or FHIR searchset Bundle if Accept: application/fhir+json)"}, 401: RESP_401, 422: RESP_422},
)
@inject
async def list_personas_route(
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN}))],
    wants_fhir: Annotated[bool, Depends(fhir_response_expected)],
    service: Annotated[PersonaListerService, Depends(Provide[Container.persona_lister_service])],
):
    personas = await service.execute()
    if wants_fhir:
        return JSONResponse(
            content=personas_to_fhir_json([persona.model_dump() for persona in personas]),
            media_type="application/fhir+json",
        )
    return [ReadPersonaResponse.model_validate(persona.model_dump()) for persona in personas]


@router.get(
    path="/{personaId}",
    status_code=status.HTTP_200_OK,
    response_model=None,
    summary="Read persona",
    description="Get a persona by ID. Use Accept: application/fhir+json for FHIR Patient/Practitioner. **RBAC**: Bearer with any role. Access: self, or (practitioner) assigned patients, or (admin) any. Returns 403 if not allowed, 404 if not found.",
    responses={200: {"description": "Persona (or FHIR Patient/Practitioner if Accept: application/fhir+json)"}, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def get_persona_route(
    persona_id: Annotated[str, Path(alias="personaId")],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    wants_fhir: Annotated[bool, Depends(fhir_response_expected)],
    service: Annotated[PersonaReaderService, Depends(Provide[Container.persona_reader_service])],
    current_user: Annotated[User, Depends(require_scopes(UserScope.roles()))],
):
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(persona_id), types=PersonaType.all())

    persona = await service.execute(id_=PersonaId(persona_id))
    if wants_fhir:
        return JSONResponse(
            content=persona_to_fhir_json(persona.model_dump()),
            media_type="application/fhir+json",
        )
    return ReadPersonaResponse.model_validate(persona.model_dump())


class UpdatePersonaAddressRequest(BaseModel):
    use: str
    country: str
    state: str
    city: str
    postal_code: str = Field(..., alias="postalCode")


class UpdatePersonaRequest(BaseModel):
    given_name: str = Field(..., alias="givenName")
    family_name: str = Field(..., alias="familyName")
    birth_date: date = Field(..., alias="birthDate")
    gender: str
    address: UpdatePersonaAddressRequest
    typology: str | None = None
    external_id: str | None = Field(None, alias="externalId")


@router.put(
    path="/{personaId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Update persona",
    description="Update a persona's profile (name, birth date, gender, address, typology, externalId). **RBAC**: Bearer with role:super-admin, role:admin, or role:practitioner. Super-admin/admin: any; practitioner: assigned patients only. Returns 400/403/404.",
    responses={204: {"description": "Persona updated"}, 400: RESP_400, 401: RESP_401, 403: RESP_403, 404: RESP_404, 422: RESP_422},
)
@inject
async def put_persona_route(
    persona_id: Annotated[str, Path(alias="personaId")],
    request: Annotated[
        UpdatePersonaRequest,
        Body(
            openapi_examples={
                "doctor": {
                    "value": {
                        "givenName": "John",
                        "familyName": "Doe",
                        "birthDate": "1994-05-03",
                        "gender": "male",
                        "address": {
                            "use": PersonaAddressUse.WORK,
                            "country": AddressSpainCountry("ES"),
                            "state": AddressSpainState("08"),
                            "city": AddressSpainCity(value="279", state=AddressSpainState("08")).value,
                            "postalCode": "08001",
                        },
                        "typology": "doctor",
                        "externalId": None,
                    }
                },
                "patient": {
                    "value": {
                        "givenName": "Jane",
                        "familyName": "Smith",
                        "birthDate": "2000-01-01",
                        "gender": "female",
                        "address": {
                            "use": PersonaAddressUse.HOME,
                            "country": AddressSpainCountry("ES"),
                            "state": AddressSpainState("08"),
                            "city": AddressSpainCity(value="279", state=AddressSpainState("08")).value,
                            "postalCode": "08001",
                        },
                        "typology": None,
                        "externalId": "L7465Zaps6QjbIAZgIcoRCEUxWi1",
                    }
                },
            }
        ),
    ],
    current_user: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN, UserScope.ROLE_PRACTITIONER}))],
    guard: Annotated[PersonaGuardService, Depends(Provide[Container.persona_guard_service])],
    service: Annotated[PersonaUpdaterService, Depends(Provide[Container.persona_updater_service])],
) -> None:
    await guard.execute(actor_id=PersonaId(str(current_user.id)), id_=PersonaId(persona_id), types={PersonaType.ADMINISTRATOR, PersonaType.PRACTITIONER})

    await service.execute(
        id_=PersonaId(persona_id),
        given_name=PersonaGivenName(value=request.given_name),
        family_name=PersonaFamilyName(value=request.family_name),
        birth_date=PersonaBirthDate(value=request.birth_date),
        gender=PersonaGender(value=request.gender),
        address=PersonaAddress(
            use=PersonaAddressUse(request.address.use),
            country=AddressSpainCountry(request.address.country),
            state=AddressSpainState(request.address.state),
            city=AddressSpainCity(value=request.address.city, state=AddressSpainState(request.address.state)),
            postal_code=request.address.postal_code,
        ),
        practitioner_typology=PractitionerTypology(request.typology) if request.typology else None,
        external_id=PersonaExternalId(request.external_id) if request.external_id else None,
    )


@router.put(
    path="/{personaId}/consent",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Accept patient consent",
    description="Accept consent for a patient. Only applies to patient personas. **RBAC**: Bearer with role:super-admin, role:admin, or role:patient. Super-admin/admin: any; patient: only self. Returns 404 if not found.",
    responses={204: {"description": "Consent accepted"}, 401: RESP_401, 404: RESP_404, 422: RESP_422},
)
@inject
async def put_persona_consent_route(
    persona_id: Annotated[str, Path(alias="personaId")],
    current_user: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN, UserScope.ROLE_PATIENT}))],
    service: Annotated[PersonaConsentAcceptorService, Depends(Provide[Container.persona_consent_acceptor_service])],
) -> None:
    await service.execute(actor_id=PersonaId(str(current_user.id)), persona_id=PersonaId(persona_id))


@router.delete(
    path="/{personaId}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete persona",
    description="Soft-delete a persona (sets deleted_at). **RBAC**: Bearer with role:super-admin or role:admin only. Returns 404 if not found.",
    responses={204: {"description": "Persona deleted"}, 401: RESP_401, 404: RESP_404, 422: RESP_422},
)
@inject
async def delete_persona_route(
    persona_id: Annotated[str, Path(alias="personaId")],
    _: Annotated[User, Depends(require_scopes({UserScope.ROLE_SUPER_ADMIN, UserScope.ROLE_ADMIN}))],
    service: Annotated[PersonaDeleterService, Depends(Provide[Container.persona_deleter_service])],
) -> None:
    await service.execute(id_=PersonaId(persona_id))
