# PHT Webapp Documentation

High-level documentation for the **PHT (Predict Health Toilet)** web application.

## Overview

The PHT webapp is the main browser-based UI for the PHT platform. It provides role-based dashboards for:

- **Patients** – Daily profile, medical history, biomarkers, hydration state, population risk, weather, and climate shelters.
- **Practitioners** – Assigned patients, alerts, and patient detail views.
- **Administrators** – User management, personas (patients/practitioners), assignments, and biomarker configuration.

Authentication is role-based (patient / practitioner / admin). The app consumes the [PHT REST API](../api/README.md) for auth, patients, practitioners, and health probes; UI and flows were initially produced by AI, with **API integration implemented by engineers**.

## Origin and ownership

- **UI and application code** – Generated with AI-assisted tooling (e.g. Lovable). Layouts, components, forms, and client-side flows originate from that process.
- **API integration** – Developed by engineers: `src/lib/api/` (users, personas, patients, practitioners, probes), JWT handling, and wiring to the backend are maintained and owned by the engineering team.

## Stack and structure

- **Framework**: React 18 with Vite 7.
- **Routing**: React Router v6 (single entry at `/`; role determines dashboard).
- **UI**: Tailwind CSS, Radix UI–based components, Recharts.
- **i18n**: i18next; languages ES (default), CA, EN.
- **State**: React context (auth, alerts).

For project layout, scripts, environment variables, and how to run or build the app, see **[apps/pht-webapp/README.md](../../apps/pht-webapp/README.md)**.

## API integration status

| Area | Notes |
|------|--------|
| Health/probes | `GET /healthcheck` via `API_URL` |
| Auth | `POST /token`, JWT in `Authorization` header |
| Users | Create, read, update, password, welcome email |
| Personas | List, read, create, update |
| Patients | List, read, daily profile, history, biomarkers, dehydration states, population dehydration, alerts, practitioners |
| Practitioners | List, read, practitioner’s patients |

The app uses a single API base URL (see `src/lib/api/utils.ts`). In development with the Vite proxy, requests go to `/api`; in production they target the configured API host. See [apps/pht-webapp/README.md](../../apps/pht-webapp/README.md#environment-variables) for `VITE_PHT_API_URL` and proxy options.

## Related docs

- [PHT API](../api/README.md) – REST API, RBAC, endpoints.
- [Database](../database/README.md) – Schema and tables used by the API.
