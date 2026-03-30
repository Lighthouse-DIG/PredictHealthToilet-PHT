from dataclasses import dataclass
from typing import Any

from fastapi import APIRouter
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel, Field

router = APIRouter()


class SendMailMessageToRecipientEmailAddressRequest(BaseModel):
    address: str


class SendMailMessageToRecipientRequest(BaseModel):
    email_address: SendMailMessageToRecipientEmailAddressRequest = Field(
        ..., alias="emailAddress"
    )


class SendMailMessageBodyContentRequest(BaseModel):
    content: str
    content_type: str = Field("text", alias="contentType")


class SendMailMessageRequest(BaseModel):
    odata_type: str = Field("#microsoft.graph.message", alias="@odata.type")
    body: SendMailMessageBodyContentRequest
    subject: str
    to_recipients: list[SendMailMessageToRecipientRequest] = Field(
        ..., alias="toRecipients"
    )
    save_to_sent_items: bool = Field(True, alias="SaveToSentItems")


class SendMailRequest(BaseModel):
    message: SendMailMessageRequest = Field(..., alias="Message")

    def subject(self) -> str:
        return self.message.subject

    def to_addresses(self) -> list[str]:
        return [
            to_recipient.email_address.address
            for to_recipient in self.message.to_recipients
        ]

    def body_preview(self) -> str:
        return (
            (self.message.body.content[:200] + "…")
            if len(self.message.body.content) > 200
            else self.message.body.content
        )


@dataclass
class SentMessage:
    subject: str
    to: list[str]
    body_preview: str
    raw: dict[str, Any]


_messages: list[SentMessage] = []


@router.post("/v1.0/users/{user_id}/sendMail")
@router.post("/v1.0//users/{user_id}/sendMail")
async def send_mail(user_id: str, request: SendMailRequest) -> Response:
    _messages.append(
        SentMessage(
            subject=request.subject(),
            to=request.to_addresses(),
            body_preview=request.body_preview(),
            raw=request.model_dump(),
        )
    )

    return Response(status_code=204)


@router.get("/", response_class=HTMLResponse)
def ui() -> HTMLResponse:
    """Simple UI listing last sent messages (Mailpit-style)."""
    rows = []
    for i, m in enumerate(reversed(_messages)):
        to_str = ", ".join(m.to)
        rows.append(
            f"<tr><td>{len(_messages) - i}</td><td>{m.subject}</td>"
            f"<td>{to_str}</td><td><pre>{m.body_preview!s}</pre></td></tr>"
        )
    table_body = (
        "\n".join(rows) if rows else "<tr><td colspan='4'>No messages yet.</td></tr>"
    )
    html = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Azure Graph Mock - Sent mail</title></head>
<body>
<h1>Azure Graph Mock - Sent mail</h1>
<p>Last {len(_messages)} messages sent via POST /v1.0/users/.../sendMail</p>
<table border="1" cellpadding="8">
<thead><tr><th>#</th><th>Subject</th><th>To</th><th>Body</th></tr></thead>
<tbody>
{table_body}
</tbody>
</table>
</body>
</html>"""
    return HTMLResponse(html)
