from uuid import uuid4

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

from pht_api.shared.correlation_id import correlation_id_get_request_scoped, correlation_id_set_request_scoped


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        correlation_id_set_request_scoped(request.headers.get("x-correlation-id", str(uuid4())))
        correlation_id = correlation_id_get_request_scoped()
        request.state.correlation_id = correlation_id.value
        response = await call_next(request)
        response.headers["x-correlation-id"] = correlation_id.value
        return response
