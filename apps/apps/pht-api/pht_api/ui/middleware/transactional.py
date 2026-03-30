from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response
from starlette.types import ASGIApp

from pht_api.infrastructure.container import Container
from pht_api.infrastructure.postgres_utils import postgres_set_request_connection
from pht_api.ui.middleware.error import error_middleware


class TransactionalMiddleware(BaseHTTPMiddleware):
    """Wrap selected requests in a Postgres transaction."""

    def __init__(self, app: ASGIApp, path_prefixes: tuple[str, ...]) -> None:
        super().__init__(app)
        self._path_prefixes = path_prefixes

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        path = request.scope.get("path") or ""
        if not any(path.startswith(prefix) for prefix in self._path_prefixes):
            return await call_next(request)

        container: Container | None = getattr(request.app.state, "container", None)
        if container is None:
            return await call_next(request)

        pool = await container.postgres_database_pool()
        conn = await pool.acquire()
        try:
            tr = conn.transaction()
            await tr.start()
            postgres_set_request_connection(conn)
            try:
                response = await call_next(request)
                await tr.commit()
                return response
            except Exception as err:
                await tr.rollback()
                return await error_middleware(request, err)
        finally:
            postgres_set_request_connection(None)
            await pool.release(conn)
