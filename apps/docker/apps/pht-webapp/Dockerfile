FROM docker.io/library/node:24-trixie-slim AS base

ARG BOOTSTRAP_UID=1000
ARG BOOTSTRAP_GID=1000
ARG VERSION=0.0.0

ENV NODE_ENV=production \
    NPM_CONFIG_UPDATE_NOTIFIER=false \
    NEXT_TELEMETRY_DISABLED=1 \
    PORT=3000 \
    HOSTNAME=0.0.0.0 \
    VITE_VERSION=${VERSION}

RUN --mount=target=/var/cache/apt,type=cache,sharing=locked --mount=target=/var/lib/apt,type=cache,sharing=locked \
    apt update \
    && apt --no-install-recommends -y install \
        bash \
        curl \
    # Create app group if it doesn't already exist
    && if ! getent group node >/dev/null 2>&1; then groupadd -g ${BOOTSTRAP_GID} node; fi \
    # Create app user if it doesn't already exist
    && if ! id -u node >/dev/null 2>&1; then useradd -u ${BOOTSTRAP_UID} -g ${BOOTSTRAP_GID} -m -s /bin/sh node; fi \
    # Ensure home and app directory exists and correct ownership
    && mkdir -p /home/node /apps/pht-webapp && chown -R node:node /home/node /apps/pht-webapp

USER node

WORKDIR /apps/pht-webapp

EXPOSE ${PORT}

HEALTHCHECK --interval=5s --timeout=5s --retries=30 \
    CMD curl -f http://${HOSTNAME}:${PORT}/healthcheck || exit 1

FROM base AS local

COPY --chown=node:node apps/pht-webapp/package.json apps/pht-webapp/package-lock.json README.md ./

RUN --mount=target=/home/node/.npm,type=cache,sharing=locked,uid=1000,gid=1000 \
    npm install-clean --force

COPY --chown=node:node apps/pht-webapp/ .

ENV NODE_ENV=development

CMD ["npm", "run", "dev"]

FROM local AS ci

ENV NODE_ENV=development

RUN --mount=target=/home/node/.npm,type=cache,sharing=locked,uid=1000,gid=1000 \
    npm install --include=optional --force

FROM local AS builder

ENV NODE_ENV=production

RUN --mount=target=/home/node/.npm,type=cache,sharing=locked,uid=1000,gid=1000 \
    npm install --production=false --include=optional --force

RUN --mount=target=/home/node/.npm,type=cache,sharing=locked,uid=1000,gid=1000 \
    npm run build

FROM base AS release

USER root

RUN --mount=target=/home/node/.npm,type=cache,sharing=locked,uid=1000,gid=1000 \
    npm install -g serve

USER node

COPY --from=builder /apps/pht-webapp/dist ./dist

CMD ["serve", "-s", "dist"]

FROM release AS prod
