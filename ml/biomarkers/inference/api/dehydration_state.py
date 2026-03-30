import requests

from api.key_vault import APICredentials
from api.exceptions.custom_exception import AlreadyDefinedException
from schemas.dehydration_state import DehydrationStateOutput


def register_dehydration_state(dehydration_state_output: DehydrationStateOutput, api_token: str) -> None:
    api_url = APICredentials().get_api_url()
    
    url = f"{api_url}/analytics/dehydration-states"
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    response = requests.post(url, headers=headers, json=dehydration_state_output.model_dump())
    if response.status_code == 409:
        raise AlreadyDefinedException()
    response.raise_for_status()