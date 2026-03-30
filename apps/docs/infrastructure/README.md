# Infrastructure

What runs the **PHT (Predict Health Toilet)** platform.

---

## Overview


| Environment     | Runtime              | Apps                        | Backing services                                               |
| --------------- | -------------------- | --------------------------- | -------------------------------------------------------------- |
| **Development** | Docker Compose       | API, WebApp, Migrate        | PostgreSQL, Azurite (Blob), Azure Graph mock                   |
| **Production**  | Azure Container Apps | API, WebApp + Migrate (job) | Azure Database for PostgreSQL, Azure Blob Storage, Azure Graph |


The API depends on database, storage, and email; the webapp talks to the API; migrations run against PostgreSQL only.

```mermaid
flowchart LR
    subgraph users [Users & systems]
        U[Browser / Clients]
        MC[Measurements Customer]
    end
    subgraph apps [PHT apps]
        W[WebApp]
        A[API]
        M[Migrate Job]
    end
    subgraph services [Backing services]
        DB[(PostgreSQL)]
        ST[Blob Storage]
        EM[Email / Graph]
    end
    U --> W
    W --> A
    MC --> A
    A --> DB
    A --> ST
    A --> EM
    M --> DB
```



---

## Development (Docker Compose)

Local stack: `docker compose up` (see root [README.md](../README.md)). Compose runs the apps and emulators.


| Service              | Purpose                    | Host access                                            |
| -------------------- | -------------------------- | ------------------------------------------------------ |
| **PostgreSQL**       | Database (pg18 + pgvector) | `localhost:5432` — `pht` / `1234asdf`                  |
| **Azurite**          | Azure Blob emulator        | `http://localhost:10000/pht` — `pht` / `MTIzNGFzZGY==` |
| **Azure Graph mock** | Email (Graph API mock)     | `http://localhost:8080` — `test` / `1234asdf`          |


API and webapp are configured via env (e.g. `compose.yaml`).

---

## Production (Azure)

Cloud provider: **Azure**. Subscription: **[YOUR_SUBSCRIPTION]**; main regions: **[YOUR_REGION]**.

### High-level architecture

```mermaid
flowchart TB
    subgraph rg[Resource group: <YOUR_RESOURCE_GROUP>]
        subgraph net[Network]
            VNET[<YOUR_VNET>]
            SUB_PRIV[<YOUR_PRIVATE_SUBNET> <CIDR> (PostgreSQL)]
            SUB_PUB[<YOUR_PUBLIC_SUBNET> <CIDR> (Container Apps)]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
        subgraph data[Data & registry]
            PG[(Azure DB for PostgreSQL)]
            SA[(Storage)]
            ACR[(Container Registry)]
        end
        subgraph cae[Container Apps Environment]
            MIGRATE[Container App Job: migrate]
            API[Container App: api]
            WEB[Container App: webapp]
        end
    end
    GHA[CI/CD pipeline] -->|Push images| ACR
    GHA -->|Deploy + env| MIGRATE
    GHA -->|Deploy + env| API
    GHA -->|Deploy + env| WEB
    API --> PG
    API --> SA
    API --> EM_PROD[Azure Graph]
    WEB --> API
    MIGRATE --> PG
    API -.->|api.<YOUR_APPS_DOMAIN>| USER
    WEB -.->|my-pht.<YOUR_APPS_DOMAIN>| USER
    subgraph USER[Users]
        U1[Browser]
    end
```



### Identity & access

- **Service principal**: `[YOUR_SP_NAME]` (e.g. for GitHub Actions).
- **Roles**: AcrPush, Container Apps Contributor, Container Apps Jobs Contributor, Storage Blob Data Reader.

### Network

- **Virtual network**: `[YOUR_VNET]` ([YOUR_REGION]).
- **Subnets**:
  - `[YOUR_PRIVATE_SUBNET]` — [CIDR] (private, PostgreSQL).
  - `[YOUR_PUBLIC_SUBNET]` — [CIDR] (public, Container Apps Environment).
- **Service endpoints** on `[YOUR_PUBLIC_SUBNET]`: ContainerRegistry, KeyVault, Storage, Web.
- **Private DNS**: used for PostgreSQL.

### Storage

- **Account**: `<YOUR_STORAGE_ACCOUNT>` ([YOUR_REGION]).
- **Containers**:
  - `envs-files` — `.env` used by the monorepo apps for deployment (e.g. GitHub Actions).
  - `measurements` — sensor data (e.g. Measurements Customer uploads).
- API has **Storage Blob Data Writer** (access keys) for app use.

### Database

- **Service**: Azure Database for PostgreSQL Flexible Server — `[YOUR_PRIVATE_SUBNET]` ([YOUR_REGION]).
- **Tier**: at least Burstable — Standard_B2s (2 vCores, 4 GiB RAM, 1280 max IOPS).
- **Backup**: at least Daily, 2 weeks retention.

### Container Registry

- **Registry**: `[YOUR_REGISTRY]` ([YOUR_REGION]).
- **Repositories**: `pht-api`, `pht-migrate`, `pht-webapp`.
- **Token**: `[YOUR_SP_NAME]` for example for the GitHub Actions pipeline.

### Container Apps

- **Environment**: `[YOUR_CAE]` ([YOUR_REGION]), subnet `[YOUR_PUBLIC_SUBNET]`.


| Workload    | Type              | Resources       | Notes                                                                  |
| ----------- | ----------------- | --------------- | ---------------------------------------------------------------------- |
| **migrate** | Container App Job | 0.5 vCPU, 1 GiB | Manual trigger (CD or Azure). Runs migrations.                         |
| **api**     | Container App     | 0.5 vCPU, 1 GiB | Ingress HTTP, port 8000. Custom domain: **api.[YOUR_APPS_DOMAIN]**.    |
| **webapp**  | Container App     | 0.5 vCPU, 1 GiB | Ingress HTTP, port 3000. Custom domain: **my-pht.[YOUR_APPS_DOMAIN]**. |


Custom domains require DNS records on `[YOUR_APPS_DOMAIN]` pointing to the Container Apps.

### Deployment (CD)

When the your CD pipeline (e.g. GitHub Actions) succeeds on `main`:

1. Version tag is created; images are built and pushed to ACR.
2. `.env` is loaded from Blob Storage (`envs-files`).
3. **Migrate** job is updated and run; **api** and **webapp** Container Apps are updated (image, env, resources).

Container Apps, the migrate job, and custom domains were created manually; the pipeline only updates images, configuration, and resources.

---

## See also

- [Database](../database/README.md) — schema and migrations.
- [API](../api/README.md) — endpoints and RBAC.

