import json
import requests
import argparse
from pathlib import Path

from api.key_vault import APICredentials


def get_api_token() -> dict:
    credentials = APICredentials()
    username, password = credentials.get_api_credentials()

    api_url = credentials.get_api_url()
    url = f"{api_url}/token"
    payload = {
        "username": username,
        "password": password
    }
    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    response = requests.post(url, data=payload, headers=headers)
    response.raise_for_status()

    token = response.json()
    if not token.get("access_token"):
        raise ValueError("Failed to retrieve access token.")

    return token

def retrieve_access_token(token_response_path: str):
    token = None

    with open(token_response_path, "r") as f:
        token_response = json.load(f)
        token = token_response.get("access_token")

    if not token:
        raise ValueError("Failed to retrieve access token.")

    return token

def write_json_response(data: dict, output_path: Path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser("merge_data_with_bbdd")
    parser.add_argument("--wsc_api_token_response", type=str, required=True, help="Path to the generated WSC API token for this session.")
    args = parser.parse_args()

    token = get_api_token()
    write_json_response(token, args.wsc_api_token_response)