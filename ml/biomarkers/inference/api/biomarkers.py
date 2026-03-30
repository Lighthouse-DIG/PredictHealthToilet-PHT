import requests

from api.key_vault import APICredentials
from api.exceptions.custom_exception import AlreadyDefinedException
from schemas.biomarkers import BiomarkerOutput


def register_biomarkers(biomarker_output: BiomarkerOutput, api_token: str) -> None:
    api_url = APICredentials().get_api_url()

    url = f"{api_url}/analytics/biomarkers"
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    response = requests.post(url, headers=headers, json=biomarker_output.model_dump())
    if response.status_code == 409:
        raise AlreadyDefinedException()
    response.raise_for_status()
