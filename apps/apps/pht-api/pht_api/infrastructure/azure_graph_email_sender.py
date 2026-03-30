from msgraph import GraphServiceClient
from msgraph.generated.models.body_type import BodyType
from msgraph.generated.models.email_address import EmailAddress
from msgraph.generated.models.item_body import ItemBody
from msgraph.generated.models.message import Message
from msgraph.generated.models.recipient import Recipient
from msgraph.generated.users.item.send_mail.send_mail_post_request_body import SendMailPostRequestBody

from pht_api.domain.user.fields import UserEmail, Username, UserPlainPassword
from pht_api.domain.user.repositories import EmailSender


class AzureGraphEmailSender(EmailSender):
    __slots__ = ("_client", "_sender")

    def __init__(self, client: GraphServiceClient, sender: str) -> None:
        self._client = client
        self._sender = sender

    async def send_welcome(self, to_email: UserEmail, username: Username, password: UserPlainPassword) -> None:
        await self._client.users.by_user_id(self._sender).send_mail.post(
            SendMailPostRequestBody(
                message=Message(
                    subject="Welcome | Bienvenido | Benvingut",
                    body=ItemBody(
                        content_type=BodyType.Text,
                        content="Username: {username}\nEmail: {email}\nPassword: {password}\n\nURL: https://my-pht.we-sharecare.com\n".format(
                            username=username.value,
                            email=to_email.value,
                            password=password.value,
                        ),
                    ),
                    to_recipients=[Recipient(email_address=EmailAddress(address=to_email.value))],
                ),
                save_to_sent_items=True,
            )
        )
