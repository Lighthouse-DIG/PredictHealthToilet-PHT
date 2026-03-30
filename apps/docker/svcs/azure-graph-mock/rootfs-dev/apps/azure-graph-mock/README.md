# azure-graph-mock

Minimal **Microsoft Graph API** mock service for local and CI use.

## Overview

`azure-graph-mock` is a small **FastAPI** service that mimics a subset of the Microsoft Graph API (v1.0). It is used so that **pht-api** and other apps can call Graph-style endpoints (auth, user/me, send mail) without a real Azure tenant. It exposes the same paths and request/response shapes that the real Graph client expects.

## Endpoints

### Probes

- `GET /health`, `GET /healthcheck` – Health check
- `GET /startup`, `GET /liveness`, `GET /readiness` – Kubernetes-style probes

### Auth / User

- `GET /v1.0/me`, `GET /v1.0/users/me-token-to-replace` – Current user (returns mock user; mail/UPN from config)
- `POST /v1.0/users/{id}/sendMail` – Send mail (no-op; accepts same JSON as Graph API)

Interactive docs: `/docs` when the server is running.

## Environment Variables

- `VERSION` – App version (default: `0.0.0`)
- `HOSTNAME` – Bind host (default: `0.0.0.0`)
- `PORT` – Bind port (default: `8080`)
- `RELOAD` – Enable auto-reload (default: `true`)
- `USE_COLORS` – Colored logs (default: `true`)
- `AZURE_GRAPH_CLIENT_ID`, `AZURE_GRAPH_CLIENT_SECRET`, `AZURE_GRAPH_TENANT_ID` – Placeholders for compatibility
- `AZURE_GRAPH_FROM` – Used as mock user mail and From address (default: `pht@example.com`)

For development, these are set in the monorepo **compose** configuration.

## Running

From this app directory:

```sh
uv run azure-graph-mock
```

Or run the **azure-graph-mock** service via Docker Compose from the repo root.
