from contextlib import asynccontextmanager
from typing import AsyncGenerator

from azure.identity import ClientSecretCredential
from kiota_abstractions.authentication import AuthenticationProvider
from kiota_abstractions.request_information import RequestInformation
from msgraph import GraphServiceClient
from msgraph.graph_request_adapter import GraphRequestAdapter

from pht_api.infrastructure.env import Env


@asynccontextmanager
async def azure_graph_service_client_ctx(env: Env) -> AsyncGenerator[GraphServiceClient, None]:
    async def create_client() -> GraphServiceClient:
        class MockAuthenticationProvider(AuthenticationProvider):
            async def authenticate_request(self, request: RequestInformation, *args: object, **kwargs: object) -> None:
                if request.url.startswith("https://graph.microsoft.com"):
                    request.url = f"{env.azure_graph_base_url}{request.url[len('https://graph.microsoft.com') :]}"

        if env.azure_graph_base_url:
            return GraphServiceClient(request_adapter=GraphRequestAdapter(MockAuthenticationProvider()))

        return GraphServiceClient(
            credentials=ClientSecretCredential(
                tenant_id=env.azure_graph_tenant_id,
                client_id=env.azure_graph_client_id,
                client_secret=env.azure_graph_client_secret,
            )
        )

    client = await create_client()
    yield client


async def azure_graph_service_client_is_ready(client: GraphServiceClient) -> bool:
    return await client.me.get() is not None
