# 📃 PHT (Predict Health Toilet) apps monorepo

Monorepo for the **PHT (Predict Health Toilet)** platform, containing the REST API, web application, database migrations, and shared Docker configuration.

---

## 📖 Overview

PHT is a health platform that provides user management, measurement data storage from toilet sensors, and dehydration analysis. This repository follows **Domain-Driven Design (DDD)** with a clean architecture: the backend is a **FastAPI** REST API with **PostgreSQL** (database), **Azure Blob Storage**, and **Azure Graph** (email), the frontend is a **React (Vite)** web app, and migrations are managed with **Alembic** (SQL-based). Authentication uses **OAuth2 password flow** with **JWT** and **scope-based RBAC**.

### For Non-Developers

If you're looking to **use** this platform:

- Access the application through your web browser or API
- The platform handles user authentication via OAuth2 JWT (Bearer Token)
- All data is stored securely in a database
- For access or support, contact your system administrator

### For Developers

If you're looking to **develop** or **contribute** to this platform:

- See the [🚀 Quick Start](#-quick-start) section below
- Review the [👨‍💻 Development Guide](#-development-guide) for detailed setup
- Check the [🏗️ Architecture](#️-architecture) section for system design

---

## 🚀 Quick Start

### Initial Setup

```sh
# 1. Build the application and install dependencies
docker compose build

docker compose run --rm --entrypoint="uvx uvtask dev-install" migrate
docker compose run --rm --entrypoint="uvx uvtask dev-install" api
docker compose run --rm --entrypoint="npm install --force" webapp

# 2. Start the development server
docker compose up -d

# See all available commands
docker compose run --rm --entrypoint="uvx uvtask help" migrate
docker compose run --rm --entrypoint="uvx uvtask help" api
docker compose run --rm --entrypoint="uvx uvtask help" webapp
```

### Development URLs

#### Applications

- **PHT API**: http://pht-api.localhost:8000
- **PHT WebApp**: http://pht-webapp.localhost:3000

Database migrations are managed by the [`pht-migrate`](./apps/pht-migrate/README.md) application. See the [database documentation](./docs/database/README.md) for schema details and relationships.

#### Services

- **Azure Blob Storage**: `http://localhost:10000/pht`, credentials: `pht` / `MTIzNGFzZGY==`
- **PostgreSQL**: `jdbc:postgresql://localhost:5432/pht`, credentials: `pht` / `1234asdf`
- **Azure Graph**: `http://localhost:8080`, credentials: `test` / `1234asdf`


---

## 👨‍💻 Development Guide

### Project Structure

- **Frontend**: `apps/pht-webapp`
- **Backend**: `apps/pht-api`, `apps/pht-migrate`

### Development Scripts

All development tasks are managed through `uv` / `uvx` for Python projects (driven by `pyproject.toml`), and `npm` for Node.js tasks (driven by `package.json`).


---

## 🏗️ Architecture

### Application Architecture

```mermaid
graph LR
    subgraph system [Application Architecture]
        subgraph app [PHT app]
            fe[Frontend - React / Vite UI]
            be[Backend - Python / FastAPI API]
        end

        db[PostgreSQL - Database]
        storage[Azure - Blob Storage]
        email[Azure - Graph Email]
    end

    user[User - Browser: patients, practitioners, administrators]
    company[AnalyticsCompany: analytics]
    customer[MeasurementsCustomer: measurements]
    user --> fe
    fe --> be
    be --> db
    be --> storage
    be --> email
    company --> be
    customer --> be
```

### Infrastructure Architecture

- **Development**: Docker Compose runs the API, webapp, and migrate images locally, with **PostgreSQL** (pg18) as the database, **Azurite** as the Azure Blob Storage emulator, and **Azure Graph Mock** as the Azure Graph (email) service emulator for development. See [docs/infrastructure/README.md](docs/infrastructure/README.md) for details.
- **Production**: Deployed to **Azure Container Apps**—the API and webapp run as Container App services; database migrations run as a **Container App Job** (triggered on deploy). Images are published to **Azure Container Registry**; app configuration is loaded from a `.env` file stored in **Azure Blob Storage**. **Azure Graph** is the email service (configure `AZURE_GRAPH_*` env vars for the API). The Container Apps and Container App Job (and custom domains) were created manually; the CD pipeline only updates image, resources, and env vars.

---

## 📚 Documentation

### Documentation Philosophy

> "The code _is_ the documentation."

- Keep it **modular**
- Keep it **clean**
- Keep it **self-explanatory**

### Additional Documentation

- **[Database Schema](./docs/database/README.md)**: Complete database schema documentation with table structures, relationships, and indexes
- **[API Documentation](./docs/api/README.md)**: API endpoint sections, RBAC system, user scopes, and authentication documentation
- **[API Development](./apps/pht-api/README.md)**: Application setup, development guide, and architecture documentation for the PHT API
- **[Migration Tool](./apps/pht-migrate/README.md)**: Documentation for the `pht-migrate` application used for database migrations
- **[Infrastructure](./docs/infrastructure/README.md)**: Infrastructure architecture, setup for local development with Docker Compose, production deployment in Azure, and service configuration
