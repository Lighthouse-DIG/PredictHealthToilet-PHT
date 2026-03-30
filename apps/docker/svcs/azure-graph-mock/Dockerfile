FROM docker.io/library/python:3.14-slim-trixie AS base

ARG BOOTSTRAP_UID=1000
ARG BOOTSTRAP_GID=1000

ENV PYTHONPATH=. \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DEBIAN_FRONTEND=noninteractive \
    VIRTUAL_ENV="/apps/azure-graph-mock/.venv" \
    UV_PROJECT_ENVIRONMENT="/apps/azure-graph-mock/.venv" \
    UV_NO_CACHE=1 \
    UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1 \
    PORT=8080 \
    HOSTNAME=0.0.0.0 \
    RELOAD=false \
    USE_COLORS=false

RUN --mount=target=/var/cache/apt,type=cache,sharing=locked --mount=target=/var/lib/apt,type=cache,sharing=locked \
    apt update \
    && apt --no-install-recommends -y install \
        bash \
        curl \
    # Create app group if it doesn't already exist
    && if ! getent group python >/dev/null 2>&1; then groupadd -g ${BOOTSTRAP_GID} python; fi \
    # Create app user if it doesn't already exist
    && if ! id -u python >/dev/null 2>&1; then useradd -u ${BOOTSTRAP_UID} -g ${BOOTSTRAP_GID} -m -s /bin/bash python; fi \
    # Ensure home and app directory exists and correct ownership
    && mkdir -p /home/python /apps/azure-graph-mock && chown -R python:python /home/python /apps/azure-graph-mock

USER python

WORKDIR /apps/azure-graph-mock

ENV PATH="${VIRTUAL_ENV}/bin:${PATH}"

COPY --from=ghcr.io/astral-sh/uv:python3.14-trixie /usr/local/bin/uv /usr/local/bin/uvx /bin/

COPY --chown=python:python docker/svcs/azure-graph-mock/rootfs-dev/apps/azure-graph-mock/pyproject.toml docker/svcs/azure-graph-mock/rootfs-dev/apps/azure-graph-mock/uv.lock docker/svcs/azure-graph-mock/rootfs-dev/apps/azure-graph-mock/README.md ./
  
RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv tool install uvtask \
    && uv sync --locked --no-install-project --no-install-workspace

COPY --chown=python:python docker/svcs/azure-graph-mock/rootfs-dev/apps/azure-graph-mock/azure_graph_mock ./azure_graph_mock  

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv sync --locked

EXPOSE ${PORT}

HEALTHCHECK --interval=5s --timeout=5s --retries=30 \
    CMD curl -f http://${HOSTNAME}:${PORT}/healthcheck || exit 1

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv build \
    && uv pip install dist/*.whl

CMD ["azure-graph-mock"]
