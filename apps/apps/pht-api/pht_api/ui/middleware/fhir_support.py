from json import loads
from typing import Any

from fastapi import Request
from fhir.resources.address import Address
from fhir.resources.bundle import Bundle, BundleEntry
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.humanname import HumanName
from fhir.resources.identifier import Identifier
from fhir.resources.patient import Patient
from fhir.resources.person import Person
from fhir.resources.practitioner import Practitioner, PractitionerQualification

from pht_api.domain.persona.fields import PersonaType


def fhir_response_expected(request: Request) -> bool:
    return "application/fhir+json" in request.headers.get("accept", "")


def persona_to_fhir(data: dict[str, Any]) -> Person | Patient | Practitioner:
    persona_type = Person
    extras: dict[str, Any] = {}
    if data["type"].lower() == PersonaType.PRACTITIONER.value.lower():
        persona_type = Practitioner
        extras = {
            "qualification": [PractitionerQualification(code=CodeableConcept(text=data["practitioner_typology"]))] if data.get("practitioner_typology") else None,
        }
    elif data["type"].lower() == PersonaType.PATIENT.value.lower():
        persona_type = Patient

    return persona_type(
        id=data["id"],
        name=[HumanName(given=[data["given_name"]], family=data["family_name"])],
        birthDate=data["birth_date"],
        gender=data["gender"],
        address=[
            Address(
                use=data["address"]["use"],
                country=data["address"]["country"],
                state=data["address"]["state"],
                city=data["address"]["city"],
                postalCode=data["address"]["postal_code"],
            )
        ],
        identifier=[Identifier(system="urn:ietf:rfc:3986", value=data["external_id"])] if data.get("external_id") else None,
        **extras,
    )


def personas_to_fhir_bundle(items: list[dict[str, Any]]) -> Bundle:
    resources = [persona_to_fhir(item) for item in items]
    entries = [BundleEntry(resource=resource) for resource in resources]
    return Bundle(type="searchset", total=len(entries), entry=entries)


def persona_to_fhir_json(item: dict[str, Any]) -> Any:
    return loads(persona_to_fhir(item).model_dump_json())


def personas_to_fhir_json(items: list[dict[str, Any]]) -> list[Any]:
    return loads(personas_to_fhir_bundle(items).model_dump_json())
