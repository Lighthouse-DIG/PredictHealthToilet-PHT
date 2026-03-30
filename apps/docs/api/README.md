# PHT API Documentation

REST API for the **PHT (Predict Health Toilet)** platform.
FastAPI-based; OAuth2 password flow and JWT for auth; access controlled by **RBAC** (scopes).

**Spec and docs**: [OpenAPI (live)](https://api.[YOUR_APPS_DOMAIN]/openapi.json) · [OpenAPI (snapshot)](./openapi.json) · [Swagger UI](https://api.[YOUR_APPS_DOMAIN]/docs).

> The **canonical** spec is the live one when the API is running; the snapshot in the repo can be refreshed by running the API and saving `GET /openapi.json` to `docs/api/openapi.json`.

---

## Role-Based Access Control (RBAC)

Access is enforced by **scopes**. Each user has one role scope or one permission scope (not both).
Endpoints require a Bearer token unless noted.

### Scopes and token expiry

| Scope | Meaning | Token expiry |
|-------|---------|--------------|
| `role:super-admin` | Full admin (only one in system; must be first user) | 8 h |
| `role:admin` | Admin (application manager) | 1 day |
| `role:practitioner` | Practitioner (healthcare provider) | 1 week |
| `role:patient` | Patient (own data only) | 3 days |
| `measurements:write` | Device/Service: create measurements | 2 weeks |
| `analytics:write` | Service: create/read analytics | 1 h |

**Rules**: one role per user; roles and permission scopes are mutually exclusive; token scopes requested at login must be a subset of assigned scopes.

### Auth flow

1. Register: `POST /users`.
2. Login: `POST /token` with `username` or `email` and `password`.
3. Call API with header: `Authorization: Bearer <token>`.

---

## Endpoints

Each section lists method, path, one-line purpose, required scope, and typical status codes (2xx success; 401 invalid/missing token; 403 forbidden; 404 not found; 409 conflict; 422 validation).

### Health and probes

No authentication required. Used for load balancers and monitoring.

| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| GET | `/` | Alias for health check | None | 200 |
| GET | `/healthcheck` | API health | None | 200 |
| GET | `/startup` | Startup probe (app started) | None | 200 |
| GET | `/liveness` | Liveness probe (app responsive) | None | 200 |
| GET | `/readiness` | Readiness probe (DB and storage OK) | None | 200, 503 |

### Users

User accounts and auth. Public: `POST /users`, `POST /token`. Rest require Bearer.

| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| GET | `/users` | List users | super-admin, admin | 200, 401, 422 |
| GET | `/users/{userId}` | Read user | Any role (admin/self) | 200, 401, 403, 404, 422 |
| POST | `/users` | Create user | None* | 201, 400, 409, 422 |
| POST | `/token` | Get JWT | None | 200, 401, 422 |
| PATCH | `/users/{userId}` | Update username/email | Any role (admin/self) | 204, 401, 403, 404, 409, 422 |
| PATCH | `/users/{userId}/password` | Update password | Any role (role-based target) | 204, 401, 403, 404, 422 |
| POST | `/users/{userId}/impersonate` | Get JWT as another user (hidden from OpenAPI) | super-admin | 200, 401, 403, 404, 422 |
| POST | `/users/{userId}/send-welcome-email` | Send welcome email | super-admin, admin | 204, 401, 404, 422 |
| DELETE | `/users/{userId}` | Soft-delete user | super-admin, admin | 204, 401, 404, 422 |

*  `POST /users` is public (no authentication required) **only** if no users exist in the system (to allow creation of the first *super-admin*). After the first user is created, this endpoint is protected and requires super-admin or admin authentication.

### Personas

Profiles (patient, practitioner, administrator). Typology is required for practitioners only; birth date must be 18–120 years.

Each persona can have an optional `external_id` set by an admin. This links a user's Measurements Customer ID to PHT system, so we can match their measurements with PHT analytics.


| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| POST | `/personas` | Create persona | super-admin, admin | 201, 400, 401, 409, 422 |
| GET | `/personas` | List personas | super-admin, admin | 200, 401, 422 |
| GET | `/personas/{personaId}` | Read persona | Any role (guard: self / assigned / admin) | 200, 401, 403, 404, 422 |
| PUT | `/personas/{personaId}` | Update persona | super-admin, admin, practitioner (practitioner: assigned only) | 204, 400, 401, 403, 404, 422 |
| PUT | `/personas/{personaId}/consent` | Accept patient consent | super-admin, admin, patient | 204, 401, 404, 422 |
| DELETE | `/personas/{personaId}` | Soft-delete persona | super-admin, admin | 204, 401, 404, 422 |

### Patients

Patient profiles (persona + optional daily profile and medical history). 
<u>Access</u>: self, assigned practitioners, or admin.

| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| GET | `/patients` | List patients | super-admin, admin, practitioner (assigned only) | 200, 401, 422 |
| GET | `/patients/{patientId}` | Read patient | Any role (guard) | 200, 401, 403, 404, 422 |
| DELETE | `/patients/{patientId}` | Soft-delete patient | super-admin, admin | 204, 401, 404, 422 |
| GET | `/patients/{patientId}/practitioners` | List patient's practitioners | Any role (patients: own only) | 200, 401, 403, 422 |
| PUT | `/patients/{patientId}/practitioners/{practitionerId}` | Assign practitioner | super-admin, admins | 204, 401, 409, 422 |
| DELETE | `/patients/{patientId}/practitioners/{practitionerId}` | Unassign practitioner | super-admin, admin | 204, 401, 409, 422 |
| POST | `/patients/{patientId}/daily-profile` | Complete daily profile once | Any role (guard) | 201, 401, 403, 409, 422 |
| PUT | `/patients/{patientId}/daily-profile` | Update daily profile | Any role (guard) | 204, 401, 403, 409, 422 |
| POST | `/patients/{patientId}/history` | Complete medical history once | Any role (guard) | 201, 401, 403, 409, 422 |
| PUT | `/patients/{patientId}/history` | Update medical history | Any role (guard) | 204, 401, 403, 409, 422 |
| GET | `/patients/{patientId}/biomarkers` | Read patient's biomarkers | Any role (guard) | 200, 401, 403, 404, 422 |
| GET | `/patients/{patientId}/dehydration-states` | List patient dehydration states by hours (analytics-like) | Any role (guard) | 200, 401, 403, 404, 422 |
| GET | `/patients/{patientId}/population-dehydration` | Get population dehydration for patient's location (analytics-like) | Any role (guard) | 200, 401, 403, 404, 422 |
| GET | `/patients/{patientId}/alerts` | Read alert thresholds | Any role (guard) | 200, 401, 403, 404, 422 |
| POST | `/patients/{patientId}/alerts` | Create alert thresholds | super-admin, admin, practitioner (assigned only) | 201, 401, 403, 409, 422 |
| PUT | `/patients/{patientId}/alerts` | Update alert thresholds | super-admin, admin, practitioner (assigned only) | 204, 401, 403, 404, 422 |
| DELETE | `/patients/{patientId}/alerts` | Delete alert thresholds | super-admin, admin, practitioner (assigned only) | 204, 401, 403, 404, 422 |

### Practitioners

Practitioner profiles. Patients see assigned only; practitioner sees self; admin/super-admin see all.

| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| GET | `/practitioners` | List practitioners | Any role (guard) | 200, 401, 422 |
| GET | `/practitioners/{practitionerId}` | Read practitioner | Any role (guard) | 200, 401, 403, 404, 422 |
| GET | `/practitioners/{practitionerId}/patients` | List practitioner's patients | super-admin, admin, practitioner (own only) | 200, 401, 403, 404, 422 |
| DELETE | `/practitioners/{practitionerId}` | Soft-delete practitioner | super-admin, admin | 204, 401, 404, 422 |

### Measurements

Sensor/measurement data (e.g. toilet devices). Stored in Azure Blob Storage.

| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| POST | `/measurements` | Create measurement(s) (body: array) | super-admin, measurements:write | 201, 400, 401, 422 |

### Analytics

Create and read analytics (biomarkers, dehydration state, population dehydration).
Patient is identified by persona external ID (Measurements Customer User ID).

| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| POST | `/analytics/biomarkers` | Create biomarker analytic | super-admin, analytics:write | 201, 400, 401, 409, 422 |
| POST | `/analytics/dehydration-states` | Create dehydration state | super-admin, analytics:write | 201, 400, 401, 409, 422 |
| POST | `/analytics/population-dehydration` | Create population dehydration | super-admin, analytics:write | 201, 400, 401, 409, 422 |
| GET | `/analytics/patients/{patientId}` | Read patient analytics | super-admin, analytics:write | 200, 401, 404, 422 |

### Audits

Read persisted domain events (time window + optional type filter).

| Method | Path | What | Scope | Status codes |
|--------|------|------|-------|--------------|
| GET | `/audits/events` | List events (`hoursAgo`, `types`, `limit`) | super-admin | 200, 401, 422 |

---

## Examples

**Get token**

```http
POST /token
Content-Type: application/x-www-form-urlencoded

username=patient&password=1234asdf
```

Response `200`: `{"access_token":"eyJ...","token_type":"bearer"}`. Use the token: `Authorization: Bearer <access_token>`.

**Read patient (protected)**

```http
GET /patients/{patientId}
Authorization: Bearer <token>
```

Response `200`: patient JSON (persona + optional dailyProfile, history). `403` if the actor has no access; `404` if not found.

**Impersonate a user (super-admin only)**

```http
POST /users/{userId}/impersonate
Authorization: Bearer <super-admin-token>
```

Response `200`: `{"access_token":"eyJ...","token_type":"bearer"}`. The returned token belongs to the target user and can be used as if logged in as them. `403` if the caller is not super-admin; `404` if the target user is not found. The target user must be active (not soft-deleted). Emits a `pht.users.impersonated` audit event. This endpoint is hidden from the OpenAPI schema (`include_in_schema=False`).

More examples and schemas: [Swagger UI](https://api.[YOUR_APPS_DOMAIN]/docs) and [openapi.json](https://api.[YOUR_APPS_DOMAIN]/openapi.json).

---

## Other details

- **Errors**: 4xx/5xx responses use a body `{"detail": "message"}`. Validation errors (422) use FastAPI’s detail array.
- **Events**: Domain operations emit events (e.g. `pht.users.created`, `pht.measurements.created`); stored in Postgres and queryable via `GET /audits/events`.
- **Transactions**: Paths under `/users`, `/analytics`, `/personas`, `/patients`, `/practitioners` run in a single Postgres transaction per request.
- **Storage**: Users, personas, patients, analytics, events → PostgreSQL; measurements → Azure Blob Storage.

---

## Links

- [pht-api README](../../apps/pht-api/README.md) — setup and development
- [Database schema](../database/README.md)
- [Migrations](../../apps/pht-migrate/README.md)
