from pydantic import BaseModel


class ErrorDetail(BaseModel):
    """Error response body: single 'detail' message (used for 401, 403, 404, 409, 500)."""

    detail: str


# Reusable response declarations for route decorators (responses= parameter).
# Use these so OpenAPI/Swagger UI document error status codes consistently.
RESP_400 = {"description": "Bad request", "model": ErrorDetail}
RESP_401 = {"description": "Missing, invalid, or expired token", "model": ErrorDetail}
RESP_403 = {"description": "Forbidden", "model": ErrorDetail}
RESP_404 = {"description": "Not found", "model": ErrorDetail}
RESP_409 = {"description": "Conflict", "model": ErrorDetail}
RESP_422 = {"description": "Validation error"}
