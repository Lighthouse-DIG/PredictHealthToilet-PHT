from typing import Any, Callable, cast

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from uvicorn import run

from pht_api.infrastructure.container import container_lifespan
from pht_api.infrastructure.env import Env
from pht_api.ui.controllers.analytics import router as analytics_router
from pht_api.ui.controllers.audit import router as audit_router
from pht_api.ui.controllers.auth import router as auth_router
from pht_api.ui.controllers.measurements import router as measurements_router
from pht_api.ui.controllers.patient import router as patient_router
from pht_api.ui.controllers.persona import router as persona_router
from pht_api.ui.controllers.practitioner import router as practitioner_router
from pht_api.ui.controllers.probes import router as probes_router
from pht_api.ui.controllers.user import router as user_router
from pht_api.ui.middleware.correlaton_id import CorrelationIdMiddleware
from pht_api.ui.middleware.error import error_middleware
from pht_api.ui.middleware.transactional import TransactionalMiddleware

env = Env()
app = FastAPI(
    title="PHT API",
    description="REST API for the **PHT (Predict Health Toilet)** platform.\n\n"
    "Uses OAuth2 password flow and JWT; most endpoints require a Bearer token.\n\n"
    "**RBAC**: Access is controlled by scopes "
    "(`role:super-admin`, `role:admin`, `role:practitioner`, `role:patient`, or `measurements:write` / `analytics:write`).\n\n"
    "Each endpoint description states the required scope and any role-based rules.",
    version=env.version,
    docs_url="/docs",
    redoc_url=None,
    lifespan=container_lifespan,
)


def _add_exception_handler(exc_classes: list[int | type[Exception]], handlers: list[Callable]) -> None:
    for exc_class_or_status_code in exc_classes:
        for handler in handlers:
            app.add_exception_handler(exc_class_or_status_code=exc_class_or_status_code, handler=handler)


_add_exception_handler(
    [500, Exception, HTTPException, RequestValidationError],
    [error_middleware],
)

app.add_middleware(
    cast(Any, TransactionalMiddleware),
    path_prefixes=("/users", "/analytics", "/personas", "/patients", "/practitioners"),
)

app.add_middleware(cast(Any, CorrelationIdMiddleware))

app.add_middleware(
    cast(Any, CORSMiddleware),
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, tags=["auth"])
app.include_router(probes_router, tags=["probes"])
app.include_router(audit_router, prefix="/audits", tags=["audits"])
app.include_router(user_router, prefix="/users", tags=["users"])
app.include_router(measurements_router, prefix="/measurements", tags=["measurements"])
app.include_router(analytics_router, prefix="/analytics", tags=["analytics"])
app.include_router(persona_router, prefix="/personas", tags=["personas"])
app.include_router(patient_router, prefix="/patients", tags=["patients"])
app.include_router(practitioner_router, prefix="/practitioners", tags=["practitioners"])


def main() -> None:
    run(
        "pht_api.ui.main:app",
        host=env.hostname,  # nosec: B104
        port=env.port,
        reload=env.reload,
        use_colors=env.use_colors,
        server_header=False,
    )
