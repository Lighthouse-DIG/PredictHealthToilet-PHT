import os

from azure.ai.ml import MLClient
from azure.identity import DefaultAzureCredential
from azure.ai.ml.identity import AzureMLOnBehalfOfCredential
from azure.keyvault.secrets import SecretClient

def ws_from_env():
    sub = os.getenv("AZUREML_ARM_SUBSCRIPTION")
    rg  = os.getenv("AZUREML_ARM_RESOURCEGROUP")
    ws  = os.getenv("AZUREML_ARM_WORKSPACE_NAME")
    if not (sub and rg and ws):
        raise RuntimeError("Faltan AZUREML_ARM_SUBSCRIPTION / AZUREML_ARM_RESOURCEGROUP / AZUREML_ARM_WORKSPACE_NAME")
    return sub, rg, ws

class APICredentials:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if not isinstance(cls._instance, cls):
            cls._instance = object.__new__(cls, *args, **kwargs)
        return cls._instance
    
    def _get_keyvault_client(self) -> SecretClient:
        try:
            credential = AzureMLOnBehalfOfCredential()
        except Exception:
            credential = DefaultAzureCredential()

        # 1️⃣ No subscription ID needed
        sub, rg, ws = ws_from_env()
        ml_client = MLClient(credential, sub, rg, ws)

        # 2️⃣ Get workspace
        ws = ml_client.workspaces.get(ml_client.workspace_name)

        # 3️⃣ Resolve Key Vault
        if ws is None:
            raise ValueError("Workspace not found.")
        if ws.key_vault is None:
            raise ValueError("Workspace does not have an associated Key Vault.")
        
        kv_name = ws.key_vault.split("/")[-1]
        kv_url = f"https://{kv_name}.vault.azure.net/"

        # 4️⃣ Read secrets
        return SecretClient(vault_url=kv_url, credential=credential)

    def __init__(self) -> None:
        self.keyvault_client = self._get_keyvault_client()
        self.api_url = self.keyvault_client.get_secret("wsc-url").value
        self.username = self.keyvault_client.get_secret("wsc-username").value
        self.password = self.keyvault_client.get_secret("wsc-password").value
        self.aemet_key = self.keyvault_client.get_secret("aemet-api-key").value

    def get_api_credentials(self):
        return self.username, self.password

    def get_api_url(self):
        return self.api_url
    
    def get_aemet_api_key(self):
        return self.aemet_key
