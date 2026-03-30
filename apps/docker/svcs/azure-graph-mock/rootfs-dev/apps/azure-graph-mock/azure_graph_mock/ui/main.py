from fastapi import FastAPI
from uvicorn import run

from azure_graph_mock.infrastructure.env import Env
from azure_graph_mock.ui.controllers.auth import router as auth_router
from azure_graph_mock.ui.controllers.probes import router as probes_router
from azure_graph_mock.ui.controllers.user import router as user_router


env = Env()
app = FastAPI(
    title="Azure Graph Mock",
    description="Minimal Microsoft Graph API mock service.",
    version=env.version,
    docs_url="/docs",
    redoc_url=None,
)

app.include_router(auth_router, tags=["auth"])
app.include_router(probes_router, tags=["probes"])
app.include_router(user_router, tags=["users"])


def main() -> None:
    run(
        "azure_graph_mock.ui.main:app",
        host=env.hostname,  # nosec: B104
        port=env.port,
        reload=env.reload,
        use_colors=env.use_colors,
        server_header=False,
    )
