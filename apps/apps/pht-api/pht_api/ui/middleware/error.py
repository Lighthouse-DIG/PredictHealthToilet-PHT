from contextlib import suppress
from json import dumps
from typing import Self

from fastapi import HTTPException, Request, status
from fastapi.exceptions import RequestValidationError, ValidationException
from fastapi.responses import JSONResponse
from jwt import DecodeError, ExpiredSignatureError
from loguru import logger
from pydantic import ValidationError

from pht_api.domain.analytics.errors import (
    BiomarkerAlreadyExistsError,
    BiomarkerExplanationsIncompleteError,
    BiomarkerNotFoundError,
    DehydrationStateAlreadyExistsError,
    DehydrationStateExplanationsIncompleteError,
    PopulationDehydrationAlreadyExistsError,
    PopulationDehydrationExplanationsIncompleteError,
)
from pht_api.domain.patient.errors import (
    PatientAlertThresholdsAlreadyExistError,
    PatientAlertThresholdsNotFoundError,
    PatientDailyProfileAlreadyCompletedError,
    PatientDailyProfileNotCompletedError,
    PatientHistoryAlreadyCompletedError,
    PatientHistoryNotCompletedError,
    PatientNotFoundError,
)
from pht_api.domain.persona.errors import (
    PersonaAlreadyExistsError,
    PersonaConsentRequiredError,
    PersonaCreationError,
    PersonaExternalIdRequiredError,
    PersonaNotFoundError,
    PersonaPractitionerTypologyNotAllowedError,
    PersonaPractitionerTypologyRequiredError,
    PersonaReadError,
    PersonaUpdateError,
    PractitionerAlreadyAssignedError,
    PractitionerNotAssignedError,
)
from pht_api.domain.practitioner.errors import PractitionerNotFoundError
from pht_api.domain.user.errors import (
    SendWelcomeEmailError,
    UserAlreadyExistsError,
    UserAuthenticatorError,
    UserCreationError,
    UserImpersonationError,
    UserNotFoundError,
    UserPasswordUpdateError,
    UserReadError,
    UserUpdateError,
)
from pht_api.shared.events import Event

_STATUS_MAP: dict[type[Exception], int] = {
    RequestValidationError: status.HTTP_400_BAD_REQUEST,
    ValidationError: status.HTTP_400_BAD_REQUEST,
    ValueError: status.HTTP_400_BAD_REQUEST,
    UserCreationError: status.HTTP_400_BAD_REQUEST,
    UserPasswordUpdateError: status.HTTP_400_BAD_REQUEST,
    SendWelcomeEmailError: status.HTTP_400_BAD_REQUEST,
    PersonaCreationError: status.HTTP_400_BAD_REQUEST,
    PersonaUpdateError: status.HTTP_400_BAD_REQUEST,
    BiomarkerExplanationsIncompleteError: status.HTTP_400_BAD_REQUEST,
    DehydrationStateExplanationsIncompleteError: status.HTTP_400_BAD_REQUEST,
    PopulationDehydrationExplanationsIncompleteError: status.HTTP_400_BAD_REQUEST,
    PersonaExternalIdRequiredError: status.HTTP_400_BAD_REQUEST,
    PersonaPractitionerTypologyRequiredError: status.HTTP_400_BAD_REQUEST,
    PersonaPractitionerTypologyNotAllowedError: status.HTTP_400_BAD_REQUEST,
    UserAuthenticatorError: status.HTTP_401_UNAUTHORIZED,
    UserImpersonationError: status.HTTP_403_FORBIDDEN,
    UserReadError: status.HTTP_403_FORBIDDEN,
    UserUpdateError: status.HTTP_403_FORBIDDEN,
    PersonaReadError: status.HTTP_403_FORBIDDEN,
    UserNotFoundError: status.HTTP_404_NOT_FOUND,
    PersonaNotFoundError: status.HTTP_404_NOT_FOUND,
    PatientNotFoundError: status.HTTP_404_NOT_FOUND,
    PatientAlertThresholdsNotFoundError: status.HTTP_404_NOT_FOUND,
    BiomarkerNotFoundError: status.HTTP_404_NOT_FOUND,
    PractitionerNotFoundError: status.HTTP_404_NOT_FOUND,
    UserAlreadyExistsError: status.HTTP_409_CONFLICT,
    PersonaAlreadyExistsError: status.HTTP_409_CONFLICT,
    PatientDailyProfileAlreadyCompletedError: status.HTTP_409_CONFLICT,
    PatientHistoryAlreadyCompletedError: status.HTTP_409_CONFLICT,
    PatientDailyProfileNotCompletedError: status.HTTP_409_CONFLICT,
    PatientHistoryNotCompletedError: status.HTTP_409_CONFLICT,
    PatientAlertThresholdsAlreadyExistError: status.HTTP_409_CONFLICT,
    PractitionerAlreadyAssignedError: status.HTTP_409_CONFLICT,
    PractitionerNotAssignedError: status.HTTP_409_CONFLICT,
    BiomarkerAlreadyExistsError: status.HTTP_409_CONFLICT,
    DehydrationStateAlreadyExistsError: status.HTTP_409_CONFLICT,
    PopulationDehydrationAlreadyExistsError: status.HTTP_409_CONFLICT,
    PersonaConsentRequiredError: status.HTTP_409_CONFLICT,
}


def _resolve_auth_error(err: Exception) -> tuple[int, dict[str, str], dict[str, str]]:
    if isinstance(err, HTTPException):
        return err.status_code, {"detail": err.detail}, {"WWW-Authenticate": "Bearer"}
    return (
        status.HTTP_401_UNAUTHORIZED,
        {"detail": "Invalid or expired authentication token"},
        {"WWW-Authenticate": "Bearer"},
    )


class APIErrorEvent(Event):
    type: str = "pht.api.error"

    @classmethod
    def create(cls, method: str, path: str, query: dict[str, str], identifier: str, message: str, exception: str) -> Self:
        return cls(
            attributes={
                "method": method,
                "path": path,
                "query": query,
                "message": message,
                "identifier": identifier,
            },
            meta={"exception": exception},
        )


async def _publish_error_event(req: Request, err: Exception, message: str) -> None:
    event = APIErrorEvent.create(
        method=req.method,
        path=req.scope.get("path") or "",
        query=dict(req.query_params),
        identifier=req.state.correlation_id,
        message=message,
        exception=err.__class__.__name__,
    )
    event_bus = await req.state.container.event_bus()
    await event_bus.publish(event)


async def error_middleware(req: Request, err: Exception) -> JSONResponse:
    headers: dict[str, str] = {}

    if isinstance(err, (HTTPException, ExpiredSignatureError, DecodeError)):
        status_code, content, headers = _resolve_auth_error(err)
    else:
        status_code = _STATUS_MAP.get(type(err), status.HTTP_500_INTERNAL_SERVER_ERROR)
        content = {"detail": dumps(err.errors()) if isinstance(err, ValidationException) else str(err)}

    logger.log(
        "CRITICAL" if status_code >= 500 else "ERROR",
        ("Server error" if status_code >= 500 else "Client error") + f" [{req.state.correlation_id}] {status_code} ({err.__class__.__name__}): {content['detail']}",
    )

    response = JSONResponse(status_code=status_code, content=content, headers=headers)

    with suppress(Exception):
        await _publish_error_event(req, err, content["detail"])

    return response
