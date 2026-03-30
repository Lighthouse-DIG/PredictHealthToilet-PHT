import requests

from api.key_vault import APICredentials
from schemas.population_dehydration import PopulationDehydrationOutput


def register_population_dehydration(population_dehydration_output: PopulationDehydrationOutput, api_token: str) -> None:
    api_url = APICredentials().get_api_url()
    url = f"{api_url}/analytics/population-dehydration"
    
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    response = requests.post(url, headers=headers, json=population_dehydration_output.model_dump())
    response.raise_for_status()