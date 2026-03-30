FROM docker.io/library/python:3.14-slim-trixie AS base

ARG BOOTSTRAP_UID=1000
ARG BOOTSTRAP_GID=1000

ENV PYTHONPATH=. \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DEBIAN_FRONTEND=noninteractive \
    VIRTUAL_ENV="/apps/pht-migrate/.venv" \
    UV_PROJECT_ENVIRONMENT="/apps/pht-migrate/.venv" \
    UV_NO_CACHE=1 \
    UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1

RUN --mount=target=/var/cache/apt,type=cache,sharing=locked --mount=target=/var/lib/apt,type=cache,sharing=locked \
    apt update \
    && apt --no-install-recommends -y install \
        bash \
        curl \
        gcc \
        gnupg \
        libc6-dev \
        libpq-dev \
    && update-ca-certificates \
    # Create app group if it doesn't already exist
    && if ! getent group python >/dev/null 2>&1; then groupadd -g ${BOOTSTRAP_GID} python; fi \
    # Create app user if it doesn't already exist
    && if ! id -u python >/dev/null 2>&1; then useradd -u ${BOOTSTRAP_UID} -g ${BOOTSTRAP_GID} -m -s /bin/bash python; fi \
    # Ensure home and app directory exists and correct ownership
    && mkdir -p /home/python /apps/pht-migrate && chown -R python:python /home/python /apps/pht-migrate

USER python

WORKDIR /apps/pht-migrate

ENV PATH="${VIRTUAL_ENV}/bin:${PATH}"

COPY --from=ghcr.io/astral-sh/uv:python3.14-trixie /usr/local/bin/uv /usr/local/bin/uvx /bin/

COPY --chown=python:python apps/pht-migrate/pyproject.toml apps/pht-migrate/uv.lock apps/pht-migrate/README.md ./

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv tool install uvtask \
    && uv sync --locked --no-install-project --no-install-workspace

COPY --chown=python:python apps/pht-migrate/pht_migrate ./pht_migrate

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv sync --locked

CMD ["pht-migrate", "migrate"]

FROM base AS ci

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv sync --locked --dev --all-extras

COPY --chown=python:python apps/pht-migrate/tests ./tests

CMD ["uvx", "uvtask", "dev-migrate"]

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

CMD ["uvx", "uvtask", "dev-migrate"]

FROM base AS prod

RUN --mount=type=cache,target=/home/python/.cache/uv,sharing=locked,uid=1000,gid=1000 \
    uv build \
    && uv pip install dist/*.whl

FROM prod AS release
