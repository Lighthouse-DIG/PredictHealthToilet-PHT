from pydantic import Field
from pydantic_settings import BaseSettings


class Env(BaseSettings):
    # application
    version: str = Field(default="0.0.0", alias="VERSION")  # nosec: B104
    hostname: str = Field(default="0.0.0.0", alias="HOSTNAME")  # nosec: B104
    port: int = Field(default=8000, alias="PORT")  # nosec: B104
    reload: bool = Field(default=True, alias="RELOAD")
    use_colors: bool = Field(default=True, alias="USE_COLORS")

    # postgres database
    postgres_host: str = Field(default="postgres", alias="POSTGRES_HOST")
    postgres_port: int = Field(default=5432, alias="POSTGRES_PORT")
    postgres_user: str = Field(default="pht", alias="POSTGRES_USER")
    postgres_password: str = Field(default="1234asdf", alias="POSTGRES_PASSWORD")
    postgres_db: str = Field(default="pht", alias="POSTGRES_DB")

    # jwt
    jwt_secret_key: str = Field(default="this-is-the-pht-api-secret-key-of-this-project", alias="JWT_SECRET_KEY")
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")

    # azure graph
    azure_graph_client_id: str = Field(default="test", alias="AZURE_GRAPH_CLIENT_ID")
    azure_graph_client_secret: str = Field(default="1234asdf", alias="AZURE_GRAPH_CLIENT_SECRET")
    azure_graph_tenant_id: str = Field(default="test", alias="AZURE_GRAPH_TENANT_ID")
    azure_graph_from: str = Field(default="noreply@pht.local", alias="AZURE_GRAPH_FROM")
    azure_graph_base_url: str = Field(default="", alias="AZURE_GRAPH_BASE_URL")

    # azure storage
    azure_storage_url: str = Field(default="http://azure-blob-storage:10000/pht", alias="AZURE_STORAGE_URL")
    azure_storage_account_name: str = Field(default="pht", alias="AZURE_STORAGE_ACCOUNT_NAME")
    azure_storage_account_key: str = Field(default="MTIzNGFzZGY==", alias="AZURE_STORAGE_ACCOUNT_KEY")
    azure_storage_container_name: str = Field(default="measurements", alias="AZURE_STORAGE_CONTAINER_NAME")
