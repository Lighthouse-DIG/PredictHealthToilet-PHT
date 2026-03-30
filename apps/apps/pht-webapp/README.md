# pht-webapp

Web application for the **PHT (Predict Health Toilet)** platform.

## Overview

`pht-webapp` is a **React** single-page application built with **Vite** that provides role-based dashboards for patients, practitioners, and administrators. The UI uses **Tailwind CSS**, **Radix UI** components (shadcn/ui-style primitives), **React Router** and **i18next** (ES, CA, EN).

> **Origin**: The application UI and most application code were generated using AI-assisted tooling (Lovable). **Only the API integration** (auth, users, personas, patients, practitioners, health probes) has been developed and is maintained by engineers. See [docs/webapp/README.md](../../docs/webapp/README.md) for details.

## Architecture

- **Routing**: React Router v6. Public routes: `/`, `/healthcheck`. The index `/` shows either `Login` or a role-specific dashboard (patient / practitioner / admin).
- **Auth**: `AuthContext` holds `user`, `role`, and `isAuthenticated`. Login uses the PHT API (`POST /token`); JWT is sent as `Authorization: Bearer <token>` on authenticated requests.
- **API**: Base URL is provided by `src/lib/api/utils.ts` (see [Environment variables](#environment-variables)). All backend calls go through `src/lib/api/` (users, personas, patients, practitioners, probes).

## Pages and routes

| Path | Description |
|------|-------------|
| `/` | Index: login or role-based dashboard (Patient / Practitioner / Admin) |
| `/healthcheck` | Healthcheck: displays JSON from `GET ${API_URL}/healthcheck` |
| `*` | 404 (NotFound) |

Role-specific dashboards (rendered at `/` when authenticated):

- **Patient**: `PatientDashboard` – daily profile, medical history, biomarkers, hydration, population risk, weather, climate shelters.
- **Practitioner**: `PractitionerDashboard` – assigned patients, alerts, patient detail view.
- **Admin**: `AdminDashboard` – user management, personas (patients/practitioners), assignments, biomarker config.

## Project structure

```
apps/pht-webapp/
├── public/                 # Static assets (favicon, placeholder)
├── src/
│   ├── components/        # Reusable UI and feature components
│   │   ├── admin/         # Admin (UserManagementCard, AssignmentCard, etc.)
│   │   ├── practitioner/  # Practitioner (AlertCard, PatientListCard, etc.)
│   │   ├── charts/        # Biomarker charts, hydration gauge
│   │   ├── layout/        # DashboardLayout, Header, LanguageSwitcher, AlertsModal
│   │   ├── patient/       # Patient (BiomarkerPanel, DailyProfileModal, etc.)
│   │   ├── settings/      # Profile settings modals
│   │   ├── ui/            # Base UI (Radix/shadcn: button, card, dialog, form, etc.)
│   │   └── NavLink.tsx
│   ├── config/            # Static config (activityTypes, biomarkers, countries)
│   ├── contexts/          # AuthContext, AlertsContext
│   ├── hooks/             # useLanguage, useToast, use-mobile
│   ├── i18n/              # i18next config
│   ├── lib/
│   │   ├── api/           # Engineer-maintained: users, personas, patients, practitioners, probes, utils
│   │   └── utils.ts       # cn() and other helpers
│   ├── locales/           # Translation JSON (en, es, ca)
│   ├── pages/             # Route-level components (Index, Login, *Dashboard, Healthcheck, NotFound)
│   ├── types/             # TypeScript types and enums
│   ├── App.tsx            # Root: AuthProvider, AlertsProvider, Router, Routes
│   ├── main.tsx           # Entry: i18n, React root
│   ├── App.css
│   └── index.css          # Global styles
├── index.html
├── vite.config.ts
├── tailwind.config.ts
├── tsconfig*.json
├── vitest.config.ts
└── package.json
```

## Environment variables

- **`VITE_PHT_API_URL`** (optional at build) – Base URL of the PHT API (e.g. `http://pht-api.localhost:8000`). If set at build time, the app uses it for all API requests. In Docker Compose this is set in `compose.yaml`. If unset, the app uses the default in `src/lib/api/utils.ts` (dev: `/api` with proxy, prod: configured API host).
  - **CORS in development**: To avoid cross-origin issues, run the dev server with **`VITE_PHT_API_URL=/api`**. The Vite dev server can proxy `/api` to the API; override the proxy target with **`VITE_PHT_API_PROXY_TARGET`** if the API runs elsewhere.
- **`VITE_PHT_API_PROXY_TARGET`** (optional) – When using `VITE_PHT_API_URL=/api`, the URL the dev server proxies to (default: `http://pht-api.localhost:8000`).
- **`HOSTNAME`** (optional) – Vite dev server host (default `0.0.0.0`).
- **`PORT`** (optional) – Vite dev server port (default `3000`).

## Development

```sh
npm run
```

The webapp container runs `npm run dev`; the app is available at **http://pht-webapp.localhost:3000** (see root [README.md](../../README.md#development-urls)). To run the dev server locally (without Docker) from `apps/pht-webapp`:

```sh
VITE_PHT_API_URL=http://pht-api.localhost:8000 npm run dev
```

## Connecting to the API

The PHT API is documented in [docs/api/README.md](../../docs/api/README.md) and [apps/pht-api/README.md](../pht-api/README.md). The webapp’s API layer lives in `src/lib/api/` (users, personas, patients, practitioners, probes) and is maintained by engineers.

## Testing

- **Unit / integration / functional**: Vitest; place tests under `tests/unit/`, `tests/integration/`, `tests/functional/` and run via `npm run test` or the suite-specific scripts above.
- **Coverage**: `npm run coverage`.

## Dependencies

### Core

- **React 18** – UI
- **Vite 7** – Build and dev server
- **React Router DOM** – Routing
- **Tailwind CSS** – Styling
- **Radix UI** – Accessible primitives (accordion, dialog, dropdown, tabs, etc.)
- **i18next**, **react-i18next**, **i18next-browser-languagedetector** – i18n (ES, CA, EN)
- **React Hook Form**, **@hookform/resolvers**, **Zod** – Forms and validation
- **Recharts** – Charts
- **date-fns** – Date formatting
- **lucide-react** – Icons

### Development

- **TypeScript**, **ESLint**, **Vitest**, **@testing-library/react**, **jsdom**
- **license-cop** – License checks

## Docker

The image is built from `docker/apps/pht-webapp/Dockerfile`. Stages: `local` (dev), `ci`, `builder` (production build), `release` (serve static `dist`), `prod`. Healthcheck hits `/healthcheck`. Set `VITE_PHT_API_URL` at **build** time when using a custom API base URL.
