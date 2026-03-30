from pydantic import Field
from pydantic_settings import BaseSettings


class Env(BaseSettings):
    # application
    version: str = Field(default="0.0.0", alias="VERSION")  # nosec: B104
    hostname: str = Field(default="0.0.0.0", alias="HOSTNAME")  # nosec: B104
    port: int = Field(default=8080, alias="PORT")  # nosec: B104
    reload: bool = Field(default=True, alias="RELOAD")
    use_colors: bool = Field(default=True, alias="USE_COLORS")

    # azure graph
    azure_graph_client_id: str = Field(default="test", alias="AZURE_GRAPH_CLIENT_ID")
    azure_graph_client_secret: str = Field(
        default="1234asdf", alias="AZURE_GRAPH_CLIENT_SECRET"
    )
    azure_graph_tenant_id: str = Field(default="test", alias="AZURE_GRAPH_TENANT_ID")
    azure_graph_from: str = Field(default="pht@example.com", alias="AZURE_GRAPH_FROM")
