import requests

from api.key_vault import APICredentials
from schemas.user import UserAnalytics


def get_patient_analytics(user_id: str, api_token: str) -> UserAnalytics:
    api_url = APICredentials().get_api_url()

    url = f"{api_url}/analytics/patients/{user_id}"
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 404:
        print(f"No analytics found for user with ID {user_id}. Returning empty UserAnalytics.")
        try:
            return UserAnalytics(id=user_id)  # Return an empty UserAnalytics with the user ID
        except Exception as e:
            print(f"Error creating empty UserAnalytics for user ID {user_id}: {e}")
            return UserAnalytics()  # Return an empty UserAnalytics without the user ID if there's an error
    
    response.raise_for_status()
    return UserAnalytics.model_validate(response.json())
