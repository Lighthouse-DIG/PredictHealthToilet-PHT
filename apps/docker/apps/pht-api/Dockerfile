FROM docker.io/library/python:3.14-slim-trixie AS base

ARG BOOTSTRAP_UID=1000
ARG BOOTSTRAP_GID=1000

ENV PYTHONPATH=. \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DEBIAN_FRONTEND=noninteractive \
    VIRTUAL_ENV="/apps/pht-api/.venv" \
    UV_PROJECT_ENVIRONMENT="/apps/pht-api/.venv" \
    UV_NO_CACHE=1 \
    UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1 \
    PORT=8000 \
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
    && mkdir -p /home/python /apps/pht-api && chown -R python:python /home/python /apps/pht-api

USER python

WORKDIR /apps/pht-api

ENV PATH="${VIRTUAL_ENV}/bin:${PATH}"

COPY --from=ghcr.io/astral-sh/uv:python3.14-trixie /usr/local/bin/uv /usr/local/bin/uvx /bin/

COPY --chown=python:python apps/pht-api/pyproject.toml apps/pht-api/uv.lock apps/pht-api/README.md ./
  
RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv tool install uvtask \
    && uv sync --locked --no-install-project --no-install-workspace

COPY --chown=python:python apps/pht-api/pht_api ./pht_api  

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv sync --locked

EXPOSE ${PORT}

HEALTHCHECK --interval=5s --timeout=5s --retries=30 \
    CMD curl -f http://${HOSTNAME}:${PORT}/healthcheck || exit 1

CMD ["pht-api"]

FROM base AS ci

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv sync --locked --dev --all-extras

COPY --chown=python:python apps/pht-api/tests ./tests

FROM base AS local

ENV RELOAD=true \
    USE_COLORS=true \
    UV_COMPILE_BYTECODE=0

USER root

RUN --mount=target=/var/cache/apt,type=cache,sharing=locked --mount=target=/var/lib/apt,type=cache,sharing=locked \
    apt update \
    && apt --no-install-recommends -y install \
      apt-utils \
      procps \
      silversearcher-ag \
      sudo \
      vim

USER python

CMD ["uv", "run", "pht-api"]

FROM base AS prod

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv build \
    && uv pip install dist/*.whl

FROM prod AS release
