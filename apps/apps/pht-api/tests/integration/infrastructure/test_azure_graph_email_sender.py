from os import environ

from httpx import AsyncClient
from pytest import mark

from pht_api.infrastructure.azure_graph_email_sender import AzureGraphEmailSender
from pht_api.infrastructure.azure_graph_utils import azure_graph_service_client_ctx
from pht_api.infrastructure.env import Env
from tests.fixtures.user_fields_mother import (
    UserEmailMother,
    UsernameMother,
    UserPlainPasswordMother,
)


@mark.skipif(
    not environ.get("AZURE_GRAPH_BASE_URL"),
    reason="AZURE_GRAPH_BASE_URL not set",
)
class TestAzureGraphEmailSender:
    async def test_send_welcome(self) -> None:
        env = Env()
        to_email = UserEmailMother.random()
        username = UsernameMother.random()
        password = UserPlainPasswordMother.random()

        async with azure_graph_service_client_ctx(env) as client:
            sender = AzureGraphEmailSender(client=client, sender=env.azure_graph_from)
            await sender.send_welcome(
                to_email=to_email,
                username=username,
                password=password,
            )

        async with AsyncClient() as http:
            response = await http.get(env.azure_graph_base_url)
            response.raise_for_status()
            body = response.text

            assert to_email.value in body
            assert username.value in body
            assert "Welcome | Bienvenido | Benvingut" in body
