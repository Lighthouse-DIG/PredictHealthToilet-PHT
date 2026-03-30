# pht-api

REST API for the **PHT (Predict Health Toilet)** platform.

## Overview

`pht-api` is a **FastAPI**-based REST API that provides user management and measurement data storage capabilities for the PHT platform. The application follows **Domain-Driven Design (DDD)** principles with a clean architecture that separates domain logic, application services, infrastructure implementations, and UI controllers.

> This API uses **OAuth2 password flow** with **JWT (JSON Web Tokens)** for authentication. All endpoints (except user creation and token generation) require a valid Bearer token in the `Authorization` header.

## Architecture

The application is organized into four main layers:

- **Domain Layer** (`pht_api/domain/`): Contains business logic, aggregates, events, and repository interfaces
  - `user/`, `persona/`, `patient/`, `practitioner/`, `analytics/`, `measurement/`

- **Application Layer** (`pht_api/application/`): Contains use case services that orchestrate domain operations, separated by domain

- **Infrastructure Layer** (`pht_api/infrastructure/`): Contains concrete implementations of gateways, repositories, and technical adapters

- **UI Layer** (`pht_api/ui/`): HTTP interface with FastAPI controllers, schemas, and middleware
  - `controllers/`:
    - `user_controller.py`, `persona_controller.py`, `practitioner_controller.py`, `patient_controller.py`, `analytics_controller.py`, `measurement_controller.py`, `audit_controller.py`: Route handlers for respective domains
  - `schemas.py`: Request/response schemas (Pydantic models), reusable OpenAPI response patterns
  - `middleware/`: 
    - Security/authorization (OAuth2 JWT)
    - Transactional middleware (route-scoped Postgres transactions for `/users`, `/analytics`, `/personas`, `/patients`)
    - Exception handlers

- **Shared Layer** (`pht_api/shared/`): Common interfaces, utility implementations, and abstractions

## API Endpoints

### Health and probes

No authentication required. Used for load balancers and monitoring.

- `GET /` - Alias for health check endpoint
- `GET /healthcheck` - Returns API health status
- `GET /startup` - Startup probe (app started successfully)
- `GET /liveness` - Liveness probe (app still responsive)
- `GET /readiness` - Readiness probe (DB and storage OK); returns 200 when ready, 503 when not

### Authentication

- `POST /token` - Generate JWT access token (OAuth2 password flow)
  - Requires: `username`, `password`, and optional `scopes` in form data
  - Returns: `access_token` and `token_type`

### Users

- `POST /users` - Create a new user
  - Requires: User details in request body (id, username, email, password, scopes, preferred_language)
  - Returns: `201 Created` on success

- `PATCH /users/{user_id}` - Update a user's username and/or email
  - Requires: Bearer token with a role scope (`role:super-admin`, `role:admin`, `role:practitioner`, or `role:patient`). Super-admin/admin can update any user; practitioner/patient can update only their own user.
  - Request body: `{ "username": "...", "email": "..." }` (at least one field required)
  - Returns: `204 No Content` on success; `403 Forbidden` if not allowed; `404 Not Found` if user does not exist; `409 Conflict` if username or email already exists.

- `PATCH /users/{user_id}/password` - Update a user's password
  - Requires: Bearer token with a role scope (`role:super-admin`, `role:admin`, `role:practitioner`, or `role:patient`). Super-admin can update any user; admin can update any except super-admin; practitioner/patient can update only their own password.
  - Request body: `{ "password": "1234asdf" }` (8–255 chars)
  - Returns: `204 No Content` on success; `403 Forbidden` or `404 Not Found` on failure

- `POST /users/{user_id}/send-welcome-email` - Send welcome email with username, email and password
  - Requires: Bearer token with `role:super-admin` or `role:admin` scope.
  - Request body: `{ "password": "..." }` (8–255 chars; must match the user's current password).
  - Returns: `204 No Content` on success; `404 Not Found` if user does not exist; `400 Bad Request` if password does not match.

### Personas

- `GET /personas` - List all personas (admin only). Send **`Accept: application/fhir+json`** to get a FHIR searchset Bundle (Patient/Practitioner/Person resources).
- `GET /personas/{persona_id}` - Read a persona by ID. Send **`Accept: application/fhir+json`** to get a FHIR resource (Patient, Practitioner, or Person).
- `POST /personas` - Create a new persona
  - Requires: Bearer token with `role:super-admin` or `role:admin` scope.
  - Request body: `id`, `type` (patient | practitioner | administrator), `givenName`, `familyName`, `birthDate` (ISO date, age 18–120), `gender`, `address` (use, country, state, city, postalCode), `typology` (required for practitioner: social_assistant | doctor | nurse | family_member; null for patient/administrator).
  - Returns: `201 Created` on success; `409 Conflict` if persona id already exists; `400 Bad Request` on validation or business rule errors.

- `PUT /personas/{persona_id}` - Update a persona
  - Requires: Bearer token with `role:super-admin`, `role:admin`, or `role:practitioner` scope. Super-admin and admin can update any persona; practitioner can update only personas that are their assigned patients.
  - Request body: `givenName`, `familyName`, `birthDate`, `gender`, `address`, `typology` (same rules as create).
  - Returns: `204 No Content` on success; `404 Not Found` if actor or persona not found; `400 Bad Request` if practitioner tries to update a persona that is not their patient.

### Patients

- `GET /patients` - List all patients (admin or practitioner for assigned only). Send **`Accept: application/fhir+json`** to get a FHIR searchset Bundle of Patient resources.
- `GET /patients/{patient_id}` - Read a patient profile
  - Requires: Bearer token with any role. Access: self, or (practitioner) assigned patients, or (admin) any. Otherwise 403.
  - Returns: `200 OK` with patient (persona + optional daily profile and history). Send **`Accept: application/fhir+json`** to get a FHIR Patient resource.

- `POST /patients/{patient_id}/daily-profile` - Complete daily profile
  - Requires: Bearer token with any role; access same as read patient.
  - Request body: `activityType`, `activityLevel`, `hadFever`, `hadDigestiveSymptoms`, `hadSweating`, `tookAlcohol`, `consumedCaffeine`, `dizziness`.
  - Returns: `201 Created` on success; `409 Conflict` if daily profile already completed.

- `PUT /patients/{patient_id}/daily-profile` - Update daily profile
  - Requires: Bearer token with any role; access same as read patient. Daily profile must exist first.
  - Request body: same as POST.
  - Returns: `204 No Content` on success; `409 Conflict` if daily profile not yet completed.

- `POST /patients/{patient_id}/history` - Complete medical history
  - Requires: Bearer token with any role; access same as read patient.
  - Request body: `isDiabetic`, `hasHeartDisease`, `takesSglt2Inhibitors`, `takesDiuretics`.
  - Returns: `201 Created` on success; `409 Conflict` if history already completed.

- `PUT /patients/{patient_id}/history` - Update medical history
  - Requires: Bearer token with any role; access same as read patient. History must exist first.
  - Request body: same as POST.
  - Returns: `204 No Content` on success; `409 Conflict` if history not yet completed.

- `GET /patients/{patient_id}/biomarkers` - List patient biomarkers from the past hours
  - Requires: Bearer token with any role. Access: self, (practitioner) assigned patients, (admin) any. Otherwise 403 or 404.
  - Query Parameters: `hoursAgo` (optional, default 168, max 8766) — how many hours back to retrieve biomarkers.
  - Returns: `200 OK` with a list of biomarker records for the patient in the requested window.

- `GET /patients/{patient_id}/dehydration-states` - List patient dehydration states by hours (analytics-like)
  - Requires: Bearer token with any role. Access: self, (practitioner) assigned patients, (admin) any. Otherwise 403 or 404.
  - Query Parameters: `hoursAgo` (optional, default 168, max 8766) — how many hours back to retrieve dehydration states.
  - Returns: `200 OK` with a list of dehydration state records (id, state, createdAt) for the patient in the requested window.

- `GET /patients/{patient_id}/population-dehydration` - Get population dehydration for the patient's location (analytics-like)
  - Requires: Bearer token with any role. Access: self, (practitioner) assigned patients, (admin) any. Otherwise 403 or 404.
  - Query Parameters: `hoursAgo` (optional, default 72, max 8766) — how many hours back to look up population-level data for the patient's address.
  - Returns: `200 OK` with a single population dehydration record (id, country, state, city, hriPrediction, riskPercentage, isHeatWave, createdAt) for the patient's location, or `null` if the patient has no address or no data in the window.

### Audit

- `GET /audits/events` - List domain events for auditing
  - Requires: Bearer token with `role:super-admin` scope
  - Query Parameters: `hoursAgo` (optional, default: 24, range: 0–8766), `types` (optional, set of event type strings), `limit` (optional, default: 100, range: 1–1000)
  - Returns: `200 OK` with list of events (id, occurredOn, type, attributes)

### Measurements

- `POST /measurements` - Create measurement(s)
  - Requires: Bearer token with `role:super-admin` or `measurements:write` scope
  - Accepts: Array of measurement objects
  - Returns: `201 Created` on success

### Analytics

- `POST /analytics/biomarkers` - Create biomarker analytic
  - Requires: Bearer token with `role:super-admin` or `analytics:write` scope
  - Accepts: Biomarker analytic data (id, patientId, sensor readings, hydrationScore, scoreExplanations)
  - Returns: `201 Created` on success

- `POST /analytics/dehydration-states` - Create dehydration state analytic
  - Requires: Bearer token with `role:super-admin` or `analytics:write` scope
  - Accepts: Dehydration state data (id, patientId, state, explanations with recommendations)
  - Returns: `201 Created` on success

- `POST /analytics/population-dehydration` - Create population dehydration analytic
  - Requires: Bearer token with `role:super-admin` or `analytics:write` scope
  - Accepts: Population dehydration data (id, country, state, city, hriPrediction, riskPercentage, isHeatWave, explanations)
  - Returns: `201 Created` on success

- `GET /analytics/patients/{patient_id}` - Read patient analytics
  - Requires: Bearer token with `role:super-admin` or `analytics:write` scope
  - Query Parameters: `hoursAgo` (optional, default: 72, max: 8766 hours / 1 year)
  - Returns: `200 OK` with comprehensive patient analytics data including:
    - Patient address information
    - Daily profiles (activity, symptoms, consumption)
    - Medical history
    - Population dehydration context
    - Biomarker measurements
    - Dehydration state assessments

> **Note**: See the interactive API documentation at `/docs` (Swagger UI) when the server is running.

## Environment Variables

The API requires the following environment variables:

### Application

- `VERSION` - Application version
- `HOSTNAME` - Server hostname
- `PORT` - Server port
- `RELOAD` - Enable auto-reload for development
- `USE_COLORS` - Enable colored log output

### Database

- `POSTGRES_HOST` - PostgreSQL host
- `POSTGRES_PORT` - PostgreSQL port
- `POSTGRES_USER` - Database username
- `POSTGRES_PASSWORD` - Database password
- `POSTGRES_DB` - Database name

### JWT

- `JWT_SECRET_KEY` - Secret key for JWT token signing
- `JWT_ALGORITHM` - JWT signing algorithm

### Azure Graph

- `AZURE_GRAPH_CLIENT_ID` - Azure Graph client ID
- `AZURE_GRAPH_CLIENT_SECRET` - Azure Graph client secret
- `AZURE_GRAPH_TENANT_ID` - Azure Graph tenant (directory) ID
- `AZURE_GRAPH_FROM` - From address for outgoing emails

### Azure Storage

- `AZURE_STORAGE_URL` - Azure Storage account URL
- `AZURE_STORAGE_ACCOUNT_NAME` - Storage account name
- `AZURE_STORAGE_ACCOUNT_KEY` - Storage account key
- `AZURE_STORAGE_CONTAINER_NAME` - Blob container name for measurements

For development, these values are configured in [`compose.yaml`](../../compose.yaml).

## Development

```sh
uvx uvtask help
```

### Running the API

Start the development server:

```sh
uv run pht-api
```

The API will be available at `http://pht-api.localhost:8000` (or the configured hostname and port).

### Development Scripts

The project includes several development scripts defined in `pyproject.toml`:

- `uvx uvtask code-formatter` - Format code
- `uvx uvtask static-analysis` - Run linter and type checks
- `uvx uvtask security-analysis` - Check licenses and scan for vulnerabilities
- `uvx uvtask complexity` - Analyze code complexity metrics
- `uvx uvtask test` - Run all tests (unit, integration, functional)
- `uvx uvtask coverage` - Generate test coverage report

### Project Structure

```
pht_api/
├── application/          # Application services (use cases)
├── domain/               # Domain layer (business logic)
├── infrastructure/       # Infrastructure implementations
├── shared/               # Shared utilities
└── ui/                   # UI layer (FastAPI)
    ├── controllers/
    ├── middleware/
    ├── __main__.py
    └── main.py
```

## Testing

The project includes comprehensive test suites organized by test type:

- **Unit Tests** (`tests/unit/`): Test domain logic and application services in isolation
- **Integration Tests** (`tests/integration/`): Test infrastructure implementations with real dependencies
- **Functional Tests** (`tests/functional/`): Test complete API endpoints end-to-end

Run tests with:

```sh
# All tests
uvx uvtask test

# Specific test suite
uvx uvtask unit-tests
uvx uvtask integration-tests
uvx uvtask functional-tests

# With coverage
uvx uvtask coverage
```

Test coverage is configured to require a minimum of **85%** coverage.

## Dependencies

### Core Dependencies

- **FastAPI** - Modern, fast web framework for building APIs
- **asyncpg** - Async PostgreSQL driver
- **azure-storage-blob[aio]** - Async Azure Blob Storage client
- **msgraph-sdk** - Microsoft Graph Python SDK for sending emails and interacting with Microsoft Graph services
- **dependency-injector** - Dependency injection framework
- **pydantic** - Data validation using Python type annotations
- **pyjwt** - JWT token generation and validation
- **pwdlib[argon2]** - Password hashing with Argon2
- **loguru** - Structured logging
- **fhir-resources** - HL7 FHIR resource models (optional FHIR responses for personas/patients)
- **uvicorn** - ASGI server

### Development Dependencies

- **pytest** - Testing framework
- **ruff** - Fast Python linter and formatter
- **ty** - Static type checker
- **bandit** - Security vulnerability scanner
- **radon** - Code complexity metrics
- **xenon** - Complexity enforcement

## Event-Driven Architecture

The application uses an event-driven architecture where domain aggregates publish events that are handled by an event bus. The event bus implementation chains multiple handlers:

1. **PostgresEventBus**: Persists events to the database
2. **LoggerEventBus**: Logs events for debugging and monitoring

Domain events are automatically published when aggregates perform state-changing operations.

## Request-scoped transactions

For selected path prefixes the **TransactionalMiddleware** runs each request inside a single Postgres transaction. Path prefixes: `/users`, `/analytics`, `/personas`, `/patients`. A connection is acquired at the start of the request and set as the request-scoped connection; all Postgres repositories and the event bus use it for the duration of the request. The transaction is committed on success and rolled back on exception, then the connection is released. Other paths (e.g. `/measurements`, `/audits`) continue to use the connection pool per call.

## Security

- **Authentication**: OAuth2 password flow with JWT tokens
- **Authorization**: Scope-based access control (RBAC)
- **Password Hashing**: Argon2 (via pwdlib)
- **Input Validation**: Pydantic models for request/response validation
- **Security Headers**: FastAPI security middleware

## API Documentation

When the server is running, interactive API documentation is available at:

- **Swagger UI**: `http://localhost:8000/docs` - Interactive API documentation where you can explore endpoints, view request/response schemas, and test API calls directly from your browser
- **OpenAPI JSON**: `http://localhost:8000/openapi.json` - Download the complete OpenAPI specification in JSON format for use with API clients, code generators, or other tools

> **Note**: The interactive documentation provides full details about all endpoints, request/response models, authentication requirements, and allows you to test the API directly from the browser interface.
