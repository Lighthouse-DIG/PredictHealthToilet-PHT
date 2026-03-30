# Azure Installation and Configuration Guide -- PHT Apps

A step-by-step guide to set up all Azure cloud resources for the **PHT (Predict Health Toilet)** platform.

This project runs on **Microsoft Azure**. This guide is written for Azure, but each concept includes a reference to the equivalent service in **AWS** (Amazon Web Services) for those who come from that cloud alternative.

> **How to use this guide:** Follow each Part in order. Each Part first explains the concepts you need to understand, then gives you the steps to create the resources. You will find two ways to do each step: the Azure Portal (web browser) and the Azure CLI (terminal commands). Pick the one you feel more comfortable with.

---

## Table of Contents

- [Part 0 -- Before You Start](#part-0----before-you-start)
- [Part 1 -- Create the Azure Foundation](#part-1----create-the-azure-foundation)
- [Part 2 -- Set Up the Database](#part-2----set-up-the-database)
- [Part 3 -- Set Up Storage](#part-3----set-up-storage)
- [Part 4 -- Set Up the Container Registry](#part-4----set-up-the-container-registry)
- [Part 5 -- Set Up Container Apps](#part-5----set-up-container-apps)
- [Part 6 -- Set Up Email (Microsoft Graph)](#part-6----set-up-email-microsoft-graph)
- [Part 7 -- Set Up DNS and Custom Domains](#part-7----set-up-dns-and-custom-domains)
- [Part 8 -- Set Up Pipeline (e.g. GitHub Actions) as CI/CD](#part-8----set-up-github-actions-cicd)
- [Part 9 -- First Deployment](#part-9----first-deployment)
- [Part 10 -- Environment Variables Reference](#part-10----environment-variables-reference)

---

## Part 0 -- Before You Start

### What you need

Before you begin, make sure you have:

- **An Azure account** with an active subscription. If you do not have one, create a free account at [azure.microsoft.com](https://azure.microsoft.com/en-us/free/).
- **A GitHub account** with access to the PHT apps monorepo.
- **A domain name** you own (for example, `we-sharecare.com`). You need access to its DNS settings.
- **Git** installed on your computer.
- **Docker** and **Docker Compose** installed on your computer.
- **Azure CLI** installed. Follow the instructions at [docs.microsoft.com/cli/azure/install-azure-cli](https://docs.microsoft.com/cli/azure/install-azure-cli).

After installing the Azure CLI, log in:

```bash
az login
```

This opens your browser. Sign in with your Azure account. When it works, you will see your subscription information in the terminal.

### What is Azure?

Azure is Microsoft's cloud platform. It lets you run applications, store data, and manage infrastructure on servers around the world without buying your own hardware. If you have used AWS (Amazon Web Services) before, Azure is the Microsoft equivalent. Many concepts are similar but the names are different.

### What is a Region and a Location?

When you create a resource in Azure, you must choose where in the world it will physically live. Azure calls this a **Region** (sometimes labeled **Location** in the Portal or CLI -- they mean the same thing).

A Region is a set of data centers in a specific geographic area. For example, **West Europe** is a region in the Netherlands, and **Spain Central** is a region in Madrid. Each region has a short code you use in CLI commands (like `westeurope` or `spaincentral`).

**Why does the region matter?**

- **Speed:** Resources closer to your users respond faster.
- **Legal rules:** Some countries require data to stay within their borders.
- **Availability:** Not every Azure service is available in every region.
- **Cost:** Prices can differ slightly between regions.

**In this project**, most resources are in **West Europe** (Netherlands) because it is one of the most complete regions in Europe. The Storage Account is in **Spain Central** (Madrid) because it is closer to the project's main users.

> **Note:** Resources in different regions can still work together, but traffic between them may be slightly slower. Keep resources that talk to each other often in the same region when possible.

AWS equivalent: similar to AWS Regions (like `eu-west-1` for Ireland or `eu-south-2` for Spain). The concept is the same -- both Azure and AWS organize their data centers into geographic regions.

Think of it as: choosing which city to rent your office in. You want it close to your customers and where all the services you need are available.

### Architecture Overview

This diagram shows all the Azure resources you will create and how they connect to each other:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        subgraph net["Network"]
            VNET["Virtual Network"]
            SUB_PRIV["Subnet: default (PostgreSQL)"]
            SUB_PUB["Subnet: public (Container Apps)"]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
        subgraph data["Data and Registry"]
            PG[("PostgreSQL Flexible Server")]
            SA[("Storage Account")]
            ACR[("Container Registry")]
        end
        subgraph cae["Container Apps Environment"]
            MIGRATE["Job: migrate"]
            API["App: api"]
            WEB["App: webapp"]
        end
    end
    GHA["GitHub Actions"] -->|"Push images"| ACR
    GHA -->|"Deploy"| MIGRATE
    GHA -->|"Deploy"| API
    GHA -->|"Deploy"| WEB
    API --> PG
    API --> SA
    API --> EMAIL["Email (Microsoft Graph)"]
    WEB --> API
    MIGRATE --> PG
    API -.->|"api.your-domain.com"| USERS["Users"]
    WEB -.->|"app.your-domain.com"| USERS
```



### Names Table

Throughout this guide, you will see placeholder names in `<angle-brackets>`. Before you start, decide what names you want to use for your resources.

> **Note:** Azure has naming rules. Most names must be lowercase, with no spaces. Some names (like storage accounts) must be globally unique and can only use letters and numbers.


| Placeholder              | Example project name               | What it is                                    |
| ------------------------ | ---------------------------------- | --------------------------------------------- |
| `<your-resource-group>`  | `pht`                              | Main resource group for all project resources |
| `<your-vnet>`            | `pht-vnet`                         | Virtual network that connects your resources  |
| `<your-public-subnet>`   | `pht-public`                       | Subnet for Container Apps                     |
| `<your-db-server>`       | `phtpostgresql`                    | PostgreSQL database server name               |
| `<your-db-name>`         | `pht`                              | Name of the database inside the server        |
| `<your-db-user>`         | `phtadmin`                         | Database admin username                       |
| `<your-db-password>`     | *(choose a strong password)*       | Database admin password                       |
| `<your-storage-account>` | `phtstorage`                       | Storage account for files and sensor data     |
| `<your-registry>`        | `phtregistry`                      | Container registry for Docker images          |
| `<your-cae>`             | `pht-cae`                          | Container Apps Environment                    |
| `<your-domain>`          | `we-sharecare.com`                 | Your custom domain name                       |
| `<your-mailer-app>`      | `we-sharecare-mailer`              | Azure AD app for sending emails               |
| `<your-sp-name>`         | `github-actions-pht-apps-monorepo` | Service principal for GitHub Actions          |
| `<your-jwt-secret>`      | *(choose a strong secret)*         | Secret key used to sign JWT tokens            |


---

## Part 1 -- Create the Azure Foundation

### What you need to know

#### Resource Group

A Resource Group is a container (like a folder) where you put all your Azure resources. It helps you organize, manage, and delete related things together. When you delete a Resource Group, everything inside it gets deleted too.

In this project, the Resource Group holds every cloud resource the application needs: the database, storage, container registry, and the apps themselves.

AWS equivalent: similar to an AWS Resource Group or the logical grouping that a CloudFormation Stack provides.

Think of it as: a labeled box where you keep all the parts of one project.

#### Virtual Network (VNet)

A Virtual Network is a private network inside Azure. It lets your resources talk to each other safely, without being open to the whole internet. You divide a VNet into smaller pieces called Subnets.

In this project, the VNet has two subnets:

- **default** (10.0.0.0/24) -- for the PostgreSQL database. This keeps the database private.
- **public** (10.100.0.0/24) -- for the Container Apps. These need to receive traffic from the internet.

AWS equivalent: similar to an AWS VPC (Virtual Private Cloud).

Think of it as: a private office building. Each floor (subnet) is for a different team. The database team is on a private floor with no public entrance. The application team is on a floor with a reception desk that faces the street.

#### Subnet

A Subnet is a section of a Virtual Network. Each subnet has its own range of IP addresses. You can control who can access each subnet.

In this project, you use two subnets to separate the database (private) from the applications (public).

AWS equivalent: similar to an AWS Subnet inside a VPC.

Think of it as: a floor in the office building described above.

#### Service Endpoint

A Service Endpoint is a secure connection from a subnet to an Azure service. Instead of going through the public internet, traffic goes through Azure's internal network. This is faster and more secure.

In this project, the public subnet has service endpoints for Container Registry, Key Vault, Storage, and Web.

AWS equivalent: similar to an AWS VPC Endpoint.

Think of it as: a private corridor that connects your office floor directly to the building's storage room, so you do not need to go outside.

### Steps

#### 1. Create a Resource Group

**Portal:**

1. Go to [portal.azure.com](https://portal.azure.com).
2. In the search bar at the top, type **Resource groups** and click on it.
3. Click **+ Create**.
4. Choose your **Subscription**.
5. For **Resource group**, type `<your-resource-group>` (example: `pht`).
6. For **Region**, select **West Europe**.
7. Click **Review + create**, then click **Create**.

CLI alternative

```bash
az group create \
  --name <your-resource-group> \
  --location westeurope
```



**Check it worked:** In the Portal, go to **Resource groups**. You should see your new resource group in the list.

#### 2. Create a Virtual Network with subnets

**Portal:**

1. In the search bar, type **Virtual networks** and click on it.
2. Click **+ Create**.
3. On the **Basics** tab:
  - Select your **Subscription**.
  - Select your **Resource group**: `<your-resource-group>`.
  - For **Name**, type `<your-vnet>` (example: `pht-vnet`).
  - For **Region**, select **West Europe**.
4. Click **Next: IP Addresses**.
5. You will see a default address space (for example, `10.0.0.0/16`). Keep it or adjust it.
6. Delete any existing subnets, then add two new ones:
  - Click **+ Add a subnet**.
    - **Name**: `default`
    - **Subnet address range**: `10.0.0.0/24`
    - Click **Add**.
  - Click **+ Add a subnet** again.
    - **Name**: `<your-public-subnet>` (example: `pht-public`)
    - **Subnet address range**: `10.100.0.0/24`
    - Under **Service endpoints**, select: **Microsoft.ContainerRegistry**, **Microsoft.KeyVault**, **Microsoft.Storage**, **Microsoft.Web**.
    - Click **Add**.
7. Click **Review + create**, then click **Create**.

CLI alternative

```bash
# Create the virtual network with the default subnet
az network vnet create \
  --resource-group <your-resource-group> \
  --name <your-vnet> \
  --location westeurope \
  --address-prefix 10.0.0.0/16 \
  --subnet-name default \
  --subnet-prefix 10.0.0.0/24

# Create the public subnet with service endpoints
az network vnet subnet create \
  --resource-group <your-resource-group> \
  --vnet-name <your-vnet> \
  --name <your-public-subnet> \
  --address-prefix 10.100.0.0/24 \
  --service-endpoints Microsoft.ContainerRegistry Microsoft.KeyVault Microsoft.Storage Microsoft.Web
```



**Check it worked:** In the Portal, go to **Virtual networks** and click on your VNet. Under **Subnets**, you should see both `default` and `<your-public-subnet>`.

### Permissions


| Action                   | Required Role                              | Who needs it                |
| ------------------------ | ------------------------------------------ | --------------------------- |
| Create a Resource Group  | Contributor or Owner on the Subscription   | You (the person setting up) |
| Create a Virtual Network | Contributor or Owner on the Resource Group | You (the person setting up) |


### Progress

After Part 1, you have this:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        subgraph net["Network"]
            VNET["Virtual Network"]
            SUB_PRIV["default - 10.0.0.0/24"]
            SUB_PUB["public - 10.100.0.0/24"]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
    end
    style rg stroke-width:2px
```



---

## Part 2 -- Set Up the Database

### What you need to know

#### Azure Database for PostgreSQL Flexible Server

This is a managed PostgreSQL database service. "Managed" means Azure takes care of backups, updates, and availability for you. "Flexible Server" is the latest version of this service and gives you more control over configuration.

In this project, the database stores all application data: users, patients, biomarkers, dehydration analysis, and audit events.

AWS equivalent: similar to Amazon RDS for PostgreSQL.

Think of it as: renting a database from Azure instead of installing PostgreSQL on your own server. Azure keeps it running, makes backups, and you just use it.

#### SKU / Tier

A SKU (Stock Keeping Unit) describes how powerful your database server is. Azure offers tiers like Burstable, General Purpose, and Memory Optimized. Burstable is the cheapest and good for workloads that do not need full CPU power all the time.

In this project, you use **Burstable Standard_B2s** (2 CPU cores, 4 GB of RAM, up to 1280 IOPS). This is enough for the example workload.

AWS equivalent: similar to choosing a `db.t3.small` instance in Amazon RDS.

Think of it as: choosing the size of your rented office. A small office is cheaper but enough when you do not have too many employees yet.

#### Private DNS Zone

A Private DNS Zone lets resources inside your Virtual Network find each other by name (for example, `phtpostgresql.postgres.database.azure.com`) without exposing the database to the public internet.

In this project, the database is accessible only from inside the Virtual Network, through the `default` subnet.

AWS equivalent: similar to Amazon Route 53 Private Hosted Zone.

Think of it as: a phone directory that only works inside your office building. People outside cannot look up numbers in it.

#### Database Extensions

Extensions add extra features to PostgreSQL. The `uuid-ossp` extension lets you generate UUID values (unique identifiers like `a1b2c3d4-e5f6-...`), which this project uses as primary keys.

### Steps

#### 1. Create the PostgreSQL Flexible Server

**Portal:**

1. In the search bar, type **Azure Database for PostgreSQL flexible servers** and click on it.
2. Click **+ Create**.
3. On the **Basics** tab:
  - Select your **Subscription** and **Resource group**: `<your-resource-group>`.
  - **Server name**: `<your-db-server>` (example: `phtpostgresql`).
  - **Region**: **West Europe**.
  - **PostgreSQL version**: **18** (or the latest available, minimum 18).
  - **Workload type**: select **Development** (this picks the Burstable tier).
  - **Compute + storage**: click **Configure server**. Select **Burstable**, then **Standard_B2s (2 vCores, 4 GiB)**. Click **Save**.
  - **Admin username**: `<your-db-user>` (example: `phtadmin`).
  - **Password**: `<your-db-password>` (choose a strong password and save it somewhere safe).
4. Click **Next: Networking**.
  - **Connectivity method**: select **Private access (VNet Integration)**.
  - **Virtual network**: select `<your-vnet>`.
  - **Subnet**: select `default`.
  - Azure will ask to create a **Private DNS zone**. Accept the default name (it will be something like `<your-db-server>.private.postgres.database.azure.com`). Click **OK**.
5. Click **Next: Security**. Leave defaults.
6. Click **Next: Tags**. Skip.
7. Click **Review + create**, then click **Create**.

> **Note:** This can take 5-10 minutes. Wait for the deployment to finish.

CLI alternative

```bash
# Create the PostgreSQL Flexible Server
az postgres flexible-server create \
  --resource-group <your-resource-group> \
  --name <your-db-server> \
  --location westeurope \
  --version 18 \
  --sku-name Standard_B2s \
  --tier Burstable \
  --storage-size 32 \
  --admin-user <your-db-user> \
  --admin-password '<your-db-password>' \
  --vnet <your-vnet> \
  --subnet default \
  --private-dns-zone <your-db-server>.private.postgres.database.azure.com
```



**Check it worked:** In the Portal, go to your PostgreSQL server. The **Status** should say **Available**. The **Server name** should show `<your-db-server>.postgres.database.azure.com`.

#### 2. Configure backups

**Portal:**

1. Go to your PostgreSQL server in the Portal.
2. In the left menu, click **Settings** > **Backup and restore**.
3. Set **Backup retention period** to **14 days** (2 weeks).
4. Click **Save**.

> **Note:** Daily backups are enabled by default. You are just adjusting the retention period.

#### 3. Create the database and enable extensions

You need to create the actual database inside the server and enable the `uuid-ossp` extension.

**Portal:**

1. Go to your PostgreSQL server.
2. In the left menu, click **Settings** > **Server parameters**.
3. Search for `azure.extensions`.
4. In the value, add `UUID-OSSP` (check the box if it is a dropdown).
5. Click **Save**.
6. In the left menu, click **Settings** > **Databases**.
7. Click **+ Add**.
8. For **Name**, type `<your-db-name>` (example: `pht`).
9. Click **Save**.

CLI alternative

```bash
# Allow the uuid-ossp extension
az postgres flexible-server parameter set \
  --resource-group <your-resource-group> \
  --server-name <your-db-server> \
  --name azure.extensions \
  --value UUID-OSSP

# Create the database
az postgres flexible-server db create \
  --resource-group <your-resource-group> \
  --server-name <your-db-server> \
  --database-name <your-db-name>
```



**Check it worked:** In the Portal, go to your server > **Databases**. You should see `<your-db-name>` in the list.

### Permissions


| Action                            | Required Role                        | Who needs it                |
| --------------------------------- | ------------------------------------ | --------------------------- |
| Create PostgreSQL Flexible Server | Contributor on the Resource Group    | You (the person setting up) |
| Configure server parameters       | Contributor on the PostgreSQL server | You (the person setting up) |
| Create a database                 | Contributor on the PostgreSQL server | You (the person setting up) |


### Progress

After Part 2, you have added the database:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        subgraph net["Network"]
            VNET["Virtual Network"]
            SUB_PRIV["default - 10.0.0.0/24"]
            SUB_PUB["public - 10.100.0.0/24"]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
        PG[("PostgreSQL Flexible Server")]
        SUB_PRIV --> PG
    end
    style PG stroke-width:3px
```



---

## Part 3 -- Set Up Storage

### What you need to know

#### Storage Account

A Storage Account is a container for all Azure Storage services (blobs, files, queues, tables). Every piece of data you store in Azure goes into a Storage Account. Each account has a unique name across all of Azure.

In this project, the Storage Account holds two types of data: the production environment file (`.env`) and sensor measurements from devices.

AWS equivalent: similar to Amazon S3 (the account is like an S3 namespace).

Think of it as: a filing cabinet. Each drawer (container) holds different types of documents.

#### Blob Storage

Blob Storage is Azure's service for storing unstructured data like files, images, or any binary data. "Blob" stands for Binary Large Object. You organize blobs into Containers (not to be confused with Docker containers).

AWS equivalent: similar to S3 Buckets and Objects.

Think of it as: the drawers in your filing cabinet. Each drawer has a label, and you put files inside.

#### Blob Container

A Container is a folder-like grouping inside a Storage Account. It holds blobs (files). You can set access levels on containers.

In this project, you need two containers:

- `envs-files` -- stores the `.env` file used during deployment.
- `measurements` -- stores sensor data uploaded by devices.

#### Access Keys

Access Keys are passwords for your Storage Account. Each account has two keys (so you can rotate one without downtime). The API uses these keys to read and write data.

AWS equivalent: similar to AWS Access Keys for S3.

Think of it as: the key to your filing cabinet. Anyone with the key can open it.

### Steps

#### 1. Create a Storage Account

**Portal:**

1. In the search bar, type **Storage accounts** and click on it.
2. Click **+ Create**.
3. On the **Basics** tab:
  - Select your **Subscription** and **Resource group**: `<your-resource-group>`.
  - **Storage account name**: `<your-storage-account>` (example: `phtstorage`). Must be globally unique, lowercase, letters and numbers only, 3-24 characters.
  - **Region**: **Spain Central** (or your preferred region).
  - **Performance**: **Standard**.
  - **Redundancy**: **Locally-redundant storage (LRS)** is fine for most cases.
4. Click **Review + create**, then click **Create**.

CLI alternative

```bash
az storage account create \
  --resource-group <your-resource-group> \
  --name <your-storage-account> \
  --location spaincentral \
  --sku Standard_LRS
```



**Check it worked:** Go to **Storage accounts** and verify your account appears with status **Available**.

#### 2. Create Blob Containers

**Portal:**

1. Go to your Storage Account.
2. In the left menu, click **Data storage** > **Containers**.
3. Click **+ Container**.
  - **Name**: `envs-files`
  - **Public access level**: **Private (no anonymous access)**.
  - Click **Create**.
4. Click **+ Container** again.
  - **Name**: `measurements`
  - **Public access level**: **Private (no anonymous access)**.
  - Click **Create**.

CLI alternative

```bash
az storage container create \
  --account-name <your-storage-account> \
  --name envs-files \
  --public-access off

az storage container create \
  --account-name <your-storage-account> \
  --name measurements \
  --public-access off
```



**Check it worked:** In your Storage Account > **Containers**, you should see both `envs-files` and `measurements`.

#### 3. Get your Access Keys

You will need the Storage Account name and key later for the environment variables.

**Portal:**

1. Go to your Storage Account.
2. In the left menu, click **Security + networking** > **Access keys**.
3. Click **Show** next to **key1**.
4. Copy the **Storage account name** and **Key** (key1). Save them somewhere safe.

> **Warning:** Keep your access keys secret. Anyone with them can read and modify all data in your storage account.

CLI alternative

```bash
az storage account keys list \
  --resource-group <your-resource-group> \
  --account-name <your-storage-account> \
  --output table
```



#### 4. Upload the production .env file

You need to create a `.env` file with your production environment variables and upload it to the `envs-files` container. This file is downloaded by the CI/CD pipeline during deployment.

> **Note:** You will fill in the exact values of this file after you have created all resources. Come back to this step at the end. See [Part 10 -- Environment Variables Reference](#part-10----environment-variables-reference) for the full list of variables.

**Portal:**

1. Go to your Storage Account > **Containers** > **envs-files**.
2. Click **Upload**.
3. Select your `.env` file from your computer.
4. Click **Upload**.

CLI alternative

```bash
az storage blob upload \
  --account-name <your-storage-account> \
  --container-name envs-files \
  --name .env \
  --file .env \
  --auth-mode key \
  --account-key '<your-storage-key>'
```



### Permissions


| Action                           | Required Role                     | Who needs it                           |
| -------------------------------- | --------------------------------- | -------------------------------------- |
| Create a Storage Account         | Contributor on the Resource Group | You (the person setting up)            |
| Create Blob Containers           | Storage Account Contributor       | You (the person setting up)            |
| Upload blobs                     | Storage Blob Data Contributor     | You (the person setting up)            |
| Read blobs during deployment     | Storage Blob Data Reader          | The Service Principal (GitHub Actions) |
| Read/write measurements from API | Storage account access keys       | The API (via access key in `.env`)     |


### Progress

After Part 3, you have added storage:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        subgraph net["Network"]
            VNET["Virtual Network"]
            SUB_PRIV["default"]
            SUB_PUB["public"]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
        PG[("PostgreSQL")]
        SUB_PRIV --> PG
        SA[("Storage Account")]
    end
    style SA stroke-width:3px
```



---

## Part 4 -- Set Up the Container Registry

### What you need to know

#### Container Registry

A Container Registry is a private storage place for Docker images. When you build your application into a Docker image, you push it to the registry. When Azure needs to run your application, it pulls the image from the registry.

In this project, the registry stores three images: `pht-api`, `pht-webapp`, and `pht-migrate`.

AWS equivalent: similar to Amazon ECR (Elastic Container Registry).

Think of it as: a private library where you store the packaged versions of your applications. Azure Container Apps borrows books (images) from this library to run them.

#### Docker Image

A Docker Image is a packaged version of your application with everything it needs to run: code, dependencies, and configuration. Images are tagged with version numbers (like `20260311.1`).

#### Repository

Inside a Container Registry, a Repository is a collection of images for one application. For example, the `pht-api` repository holds all versions of the API image.

#### SKU

The SKU determines the features and price of your registry. **Basic** is the cheapest and enough for small teams. **Standard** adds more storage and throughput.

### Steps

#### 1. Create an Azure Container Registry

**Portal:**

1. In the search bar, type **Container registries** and click on it.
2. Click **+ Create**.
3. On the **Basics** tab:
  - Select your **Subscription** and **Resource group**: `<your-resource-group>`.
  - **Registry name**: `<your-registry>` (example: `phtregistry`). Must be globally unique, letters and numbers only, 5-50 characters.
  - **Location**: **West Europe**.
  - **SKU**: **Standard** (recommended) or **Basic** (cheapest).
4. Click **Review + create**, then click **Create**.

CLI alternative

```bash
az acr create \
  --resource-group <your-resource-group> \
  --name <your-registry> \
  --location westeurope \
  --sku Standard
```



**Check it worked:** Go to **Container registries** and verify your registry appears. Note the **Login server** name (it will be `<your-registry>.azurecr.io`). You will need this later.

#### 2. Create a Token for image pulling

The Container Apps need a token to pull images from the registry. This is different from the Service Principal that pushes images (set up in Part 8).

**Portal:**

1. Go to your Container Registry.
2. In the left menu, click **Repository permissions** > **Tokens**.
3. Click **+ Add**.
4. **Token name**: for example `github-actions-apps-monorepo` (example: `github-actions-apps-monorepo`).
5. Create or select a **Scope map** that has `repositories/pht-api/content/read`, `repositories/pht-webapp/content/read`, and `repositories/pht-migrate/content/read` permissions.
6. Click **Create**.
7. After creation, generate a password for this token and save it. This will be the `ACR_TOKEN` secret in GitHub Actions.

CLI alternative

```bash
# Create a scope map for read access
az acr scope-map create \
  --resource-group <your-resource-group> \
  --registry <your-registry> \
  --name pull-scope \
  --repository pht-api content/read \
  --repository pht-webapp content/read \
  --repository pht-migrate content/read

# Create a token with that scope map
az acr token create \
  --resource-group <your-resource-group> \
  --registry <your-registry> \
  --name github-actions-apps-monorepo \
  --scope-map pull-scope
```



**Check it worked:** In the Portal, go to your registry > **Tokens**. You should see the token you created.

### Permissions


| Action                        | Required Role                     | Who needs it                           |
| ----------------------------- | --------------------------------- | -------------------------------------- |
| Create a Container Registry   | Contributor on the Resource Group | You (the person setting up)            |
| Push images to the registry   | AcrPush                           | The Service Principal (GitHub Actions) |
| Pull images from the registry | Token with content/read           | Container Apps (using ACR_TOKEN)       |


### Progress

After Part 4, you have added the container registry:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        subgraph net["Network"]
            VNET["Virtual Network"]
            SUB_PRIV["default"]
            SUB_PUB["public"]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
        PG[("PostgreSQL")]
        SUB_PRIV --> PG
        SA[("Storage Account")]
        ACR[("Container Registry")]
    end
    style ACR stroke-width:3px
```



---

## Part 5 -- Set Up Container Apps

### What you need to know

#### Container Apps Environment

A Container Apps Environment is a shared space where your Container Apps run. All apps in the same environment share the same virtual network and can talk to each other. Think of the environment as a cluster.

In this project, the environment is connected to the `<your-public-subnet>` so the apps can receive internet traffic.

AWS equivalent: similar to an Amazon ECS Cluster or an AWS App Runner environment.

Think of it as: an apartment building. Each apartment (Container App) has its own front door, but they all share the same building (environment) and utilities (network).

#### Container App

A Container App is a running instance of your Docker image. Azure manages the server for you -- you just tell it which image to run, how much CPU and memory it needs, and how to receive traffic (ingress). Azure can also scale it up or down automatically.

In this project, there are two Container Apps:

- **api** -- runs the FastAPI REST API on port 8000.
- **webapp** -- runs the React web application on port 3000.

AWS equivalent: similar to AWS App Runner or Amazon ECS + Fargate service.

Think of it as: an apartment in the building. You move in (deploy your image), and the building manager (Azure) takes care of electricity, water, and maintenance.

#### Container App Job

A Container App Job is similar to a Container App, but it runs once and stops. It is good for tasks like database migrations that need to run once per deployment.

In this project, the **migrate** job runs database migrations every time a new version is deployed.

AWS equivalent: similar to an AWS Batch Job or an ECS Task.

Think of it as: hiring a contractor to install new shelves in your apartment. They come, do the work, and leave. They do not stay.

#### Ingress

Ingress is how a Container App receives traffic from the internet (or from other apps). You configure which port your app listens on and whether it is public (anyone can access) or internal (only other apps in the environment).

#### Revision

Every time you update a Container App (new image, new environment variables), Azure creates a new Revision. You can choose to send traffic to the latest revision or split traffic between revisions.

#### Scaling

Scaling controls how many copies (replicas) of your app are running. You can set a minimum (always running) and a maximum (for high traffic).

### Steps

#### 1. Create a Container Apps Environment

**Portal:**

1. In the search bar, type **Container Apps Environment** and click on it (under "Container Apps Environments").
2. Click **+ Create**.
3. On the **Basics** tab:
  - Select your **Subscription** and **Resource group**: `<your-resource-group>`.
  - **Environment name**: `<your-cae>` (example: `pht-cae`).
  - **Region**: **West Europe**.
4. Click the **Networking** tab.
  - Select **Use your own virtual network**: **Yes**.
  - **Virtual network**: select `<your-vnet>`.
  - **Infrastructure subnet**: select `<your-public-subnet>` (example: `pht-public`).
5. Click **Review + create**, then click **Create**.

> **Note:** This can take a few minutes.

CLI alternative

```bash
az containerapp env create \
  --resource-group <your-resource-group> \
  --name <your-cae> \
  --location westeurope \
  --infrastructure-subnet-resource-id $(az network vnet subnet show \
    --resource-group <your-resource-group> \
    --vnet-name <your-vnet> \
    --name <your-public-subnet> \
    --query id -o tsv)
```



**Check it worked:** In the Portal, go to **Container Apps Environments** and verify `<your-cae>` shows as **Succeeded**.

#### 2. Create Container App: api

**Portal:**

1. In the search bar, type **Container Apps** and click on it.
2. Click **+ Create**.
3. On the **Basics** tab:
  - Select your **Subscription** and **Resource group**: `<your-resource-group>`.
  - **Container app name**: `api`.
  - **Container Apps Environment**: select `<your-cae>`.
4. Click **Next: Container**.
  - Uncheck **Use quickstart image**.
  - **Image source**: select **Azure Container Registry**.
  - **Registry**: select `<your-registry>.azurecr.io`.
  - **Image**: `pht-api`.
  - **Image tag**: use the latest tag (or `latest` for now; the pipeline will update it later).
  - **CPU and Memory**: **0.5 vCPU, 1 GiB**.
  - Add environment variables from your `.env` file (you can also update these later). See [Part 10](#part-10----environment-variables-reference) for the full list.
5. Click **Next: Ingress**.
  - **Ingress**: **Enabled**.
  - **Ingress traffic**: **Accepting traffic from anywhere**.
  - **Target port**: `8000`.
6. Click **Review + create**, then click **Create**.

CLI alternative

```bash
az containerapp create \
  --resource-group <your-resource-group> \
  --name api \
  --environment <your-cae> \
  --image <your-registry>.azurecr.io/pht-api:latest \
  --registry-server <your-registry>.azurecr.io \
  --registry-username <acr-token-name> \
  --registry-password '<acr-token-password>' \
  --target-port 8000 \
  --ingress external \
  --cpu 0.5 \
  --memory 1.0Gi \
  --min-replicas 1
```



**Check it worked:** In the Portal, go to your Container App `api`. Under **Overview**, you should see a URL like `https://api.<random>.westeurope.azurecontainerapps.io`. Visit it and you should get a response.

#### 3. Create Container App: webapp

**Portal:**

Follow the same steps as for the API, but with these differences:

- **Container app name**: `webapp`.
- **Image**: `pht-webapp`.
- **Target port**: `3000`.
- **CPU and Memory**: **0.5 vCPU, 1 GiB**.

CLI alternative

```bash
az containerapp create \
  --resource-group <your-resource-group> \
  --name webapp \
  --environment <your-cae> \
  --image <your-registry>.azurecr.io/pht-webapp:latest \
  --registry-server <your-registry>.azurecr.io \
  --registry-username <acr-token-name> \
  --registry-password '<acr-token-password>' \
  --target-port 3000 \
  --ingress external \
  --cpu 0.5 \
  --memory 1.0Gi \
  --min-replicas 1
```



**Check it worked:** Visit the URL shown in the Container App overview. You should see the webapp loading.

#### 4. Create Container App Job: migrate

**Portal:**

1. In the search bar, type **Container App Jobs** and click on it.
2. Click **+ Create**.
3. On the **Basics** tab:
  - Select your **Subscription** and **Resource group**: `<your-resource-group>`.
  - **Job name**: `migrate`.
  - **Container Apps Environment**: select `<your-cae>`.
  - **Trigger type**: **Manual**.
4. Click **Next: Container**.
  - **Image source**: **Azure Container Registry**.
  - **Registry**: `<your-registry>.azurecr.io`.
  - **Image**: `pht-migrate`.
  - **CPU and Memory**: **0.5 vCPU, 1 GiB**.
  - Add the database environment variables: `POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`.
5. Click **Review + create**, then click **Create**.

CLI alternative

```bash
az containerapp job create \
  --resource-group <your-resource-group> \
  --name migrate \
  --environment <your-cae> \
  --image <your-registry>.azurecr.io/pht-migrate:latest \
  --registry-server <your-registry>.azurecr.io \
  --registry-username <acr-token-name> \
  --registry-password '<acr-token-password>' \
  --trigger-type Manual \
  --cpu 0.5 \
  --memory 1.0Gi \
  --replica-timeout 1800 \
  --replica-retry-limit 1 \
  --replica-completion-count 1 \
  --parallelism 1
```



**Check it worked:** In the Portal, go to **Container App Jobs**. You should see `migrate` listed. You do not need to run it yet -- it will run during the first deployment.

### Permissions


| Action                            | Required Role                     | Who needs it                                        |
| --------------------------------- | --------------------------------- | --------------------------------------------------- |
| Create Container Apps Environment | Contributor on the Resource Group | You (the person setting up)                         |
| Create Container Apps             | Contributor on the Resource Group | You (the person setting up)                         |
| Create Container App Jobs         | Contributor on the Resource Group | You (the person setting up)                         |
| Update Container Apps (deploy)    | Container Apps Contributor        | Service Principal (GitHub Actions)                  |
| Start Container App Jobs (deploy) | Container Apps Jobs Contributor   | Service Principal (GitHub Actions)                  |
| Pull images from ACR              | ACR Token (content/read)          | Container Apps (automatic via registry credentials) |


### Progress

After Part 5, you have added the apps:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        subgraph net["Network"]
            VNET["Virtual Network"]
            SUB_PRIV["default"]
            SUB_PUB["public"]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
        PG[("PostgreSQL")]
        SUB_PRIV --> PG
        SA[("Storage Account")]
        ACR[("Container Registry")]
        subgraph cae["Container Apps Environment"]
            MIGRATE["Job: migrate"]
            API["App: api"]
            WEB["App: webapp"]
        end
        SUB_PUB --> cae
    end
    ACR -.->|"pull images"| cae
    API --> PG
    API --> SA
    MIGRATE --> PG
    style cae stroke-width:3px
```



---

## Part 6 -- Set Up Email (Microsoft Graph)

### What you need to know

#### Azure AD (now called Entra ID)

Azure Active Directory (Azure AD), now renamed to Microsoft Entra ID, is Microsoft's identity service. It manages users, groups, and application registrations. You use it to give your applications permission to call Microsoft services.

In this project, you register an application in Azure AD so the API can send emails through Microsoft Graph.

AWS equivalent: similar to AWS IAM (for service identities) + Amazon SES (for email sending).

Think of it as: the reception desk of a company. You register your application there, get an ID badge (Client ID), and the receptionist (Azure AD) checks your badge before letting you use company services.

#### App Registration

An App Registration is how you create an identity for your application in Azure AD. It gives your app a Client ID and lets you create secrets (passwords) so the app can authenticate.

#### Microsoft Graph API

Microsoft Graph is a REST API that gives access to Microsoft 365 services: email, calendar, users, and more. In this project, the API uses Graph to send emails (welcome emails to new users).

AWS equivalent: similar to using Amazon SES API for sending emails.

Think of it as: the company's internal mail room. Your application sends a letter to the mail room (Graph API), and the mail room delivers it to the recipient's inbox.

#### API Permissions

When you register an app, you must tell Azure AD exactly what it is allowed to do. Permissions can be "Delegated" (act on behalf of a user) or "Application" (act as itself). For sending email without a user logged in, you need Application permissions.

#### Client Secret

A Client Secret is like a password for your app registration. The API uses the Client ID + Client Secret to authenticate with Microsoft Graph.

### Steps

#### 1. Register an Azure AD Application

**Portal:**

1. In the search bar, type **App registrations** and click on it (under Azure Active Directory / Entra ID).
2. Click **+ New registration**.
3. **Name**: `<your-mailer-app>` (example: `we-sharecare-mailer`).
4. **Supported account types**: select **Accounts in this organizational directory only**.
5. Leave **Redirect URI** empty.
6. Click **Register**.
7. After creation, you will see the **Application (client) ID** and **Directory (tenant) ID**. Copy both and save them. These are your `AZURE_GRAPH_CLIENT_ID` and `AZURE_GRAPH_TENANT_ID`.

CLI alternative

```bash
az ad app create --display-name <your-mailer-app>
```

After creation, note the `appId` from the output. This is your Client ID.



#### 2. Configure API Permissions

**Portal:**

1. Go to your App Registration `<your-mailer-app>`.
2. In the left menu, click **API permissions**.
3. Click **+ Add a permission**.
4. Select **Microsoft Graph**.
5. Select **Application permissions** (not Delegated).
6. Search for `Mail.Send` and check the box.
7. Click **Add permissions**.
8. Back on the API permissions page, click **Grant admin consent for [your organization]**. Confirm with **Yes**.

> **Warning:** Only a Global Administrator or Privileged Role Administrator can grant admin consent. If you do not have this role, ask someone who does.

CLI alternative

```bash
# Get your app's object ID
APP_ID=$(az ad app list --display-name <your-mailer-app> --query "[0].appId" -o tsv)

# Add Mail.Send application permission (the permission ID for Mail.Send is b633e1c5-b582-4048-a93e-9f11b44c7e96)
az ad app permission add \
  --id $APP_ID \
  --api 00000003-0000-0000-c000-000000000000 \
  --api-permissions b633e1c5-b582-4048-a93e-9f11b44c7e96=Role

# Grant admin consent
az ad app permission admin-consent --id $APP_ID
```



#### 3. Create a Client Secret

**Portal:**

1. Go to your App Registration.
2. In the left menu, click **Certificates & secrets**.
3. Click **+ New client secret**.
4. **Description**: for example `api-email-secret`.
5. **Expires**: choose a duration (for example, 24 months).
6. Click **Add**.
7. **Immediately copy the Value** (not the Secret ID). This is your `AZURE_GRAPH_CLIENT_SECRET`. You will not be able to see it again after leaving this page.

> **Warning:** Save the secret value right away. Azure only shows it once.

CLI alternative

```bash
az ad app credential reset \
  --id $APP_ID \
  --display-name api-email-secret \
  --years 2
```

Copy the `password` from the output.



#### 4. Set up a mailbox (sender)

The `AZURE_GRAPH_FROM` environment variable needs a valid email address. This email must be a mailbox in your Microsoft 365 organization (for example, `noreply@<your-domain>`). You can create a shared mailbox in the Microsoft 365 Admin Center or use an existing user's email.

> **Note:** If you use a shared mailbox, no license is needed. Go to the [Microsoft 365 Admin Center](https://admin.microsoft.com) > **Teams & groups** > **Shared mailboxes** > **Add a shared mailbox**.

**Check it worked:** You will verify email sending after the first deployment in Part 9.

### Permissions


| Action                                  | Required Role                                 | Who needs it                |
| --------------------------------------- | --------------------------------------------- | --------------------------- |
| Register an App in Azure AD             | Application Developer (or Global Admin)       | You (the person setting up) |
| Grant admin consent for API permissions | Global Administrator or Privileged Role Admin | You or your Azure AD admin  |
| Create a Client Secret                  | Owner of the App Registration                 | You (the person setting up) |


### Progress

After Part 6, you have added email:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        PG[("PostgreSQL")]
        SA[("Storage Account")]
        ACR[("Container Registry")]
        subgraph cae["Container Apps Environment"]
            MIGRATE["Job: migrate"]
            API["App: api"]
            WEB["App: webapp"]
        end
    end
    EMAIL["Microsoft Graph (Email)"]
    API --> PG
    API --> SA
    API --> EMAIL
    MIGRATE --> PG
    ACR -.-> cae
    style EMAIL stroke-width:3px
```



---

## Part 7 -- Set Up DNS and Custom Domains

### What you need to know

> **Note:** This section is more detailed because DNS is often the most confusing part of cloud deployment. Take your time with it.

#### DNS (Domain Name System)

DNS is like the phone book of the internet. When someone types `api.we-sharecare.com` in their browser, DNS translates that name into an IP address that computers can use. You manage DNS records at your domain registrar (where you bought your domain).

AWS equivalent: similar to Amazon Route 53.

Think of it as: a phone directory. You look up a name (domain) and get a phone number (IP address).

#### CNAME Record

A CNAME (Canonical Name) record points one domain name to another domain name. Instead of pointing to an IP address, it says "this name is actually the same as that other name."

In this project, you create CNAME records that point `api.<your-domain>` to the Azure-generated URL of your Container App (like `api.<random>.westeurope.azurecontainerapps.io`).

AWS equivalent: the same concept exists in AWS Route 53.

Think of it as: a forwarding address. When mail arrives for "api.your-domain.com", the post office knows to redirect it to the Container App's address.

#### TXT Record

A TXT (Text) record stores text information in DNS. Azure uses TXT records to verify that you own the domain before it lets you use it.

Think of it as: a proof of ownership document. You put a specific code in your DNS, and Azure checks it to confirm the domain is yours.

#### Domain Verification

Before Azure lets you bind a custom domain to a Container App, it needs to verify that you own the domain. It gives you a TXT record value to add to your DNS. Once Azure can read that TXT record, it knows the domain is yours.

#### TLS/SSL Certificate

A TLS certificate makes your website secure (HTTPS). It encrypts the traffic between the user's browser and your server. The browser shows a padlock icon when TLS is active.

#### Managed Certificate

Azure can create and renew TLS certificates for you automatically. This is free and saves you from buying and managing certificates yourself.

AWS equivalent: similar to AWS Certificate Manager (ACM).

Think of it as: Azure acting as your security guard. It gets the certificate, installs it, and renews it before it expires.

### Steps

#### 1. Get the Container App FQDN

**Portal:**

1. Go to **Container Apps** > `api`.
2. Under **Overview**, look for the **Application Url** (something like `https://api.<random>.westeurope.azurecontainerapps.io`).
3. Copy the domain part (without `https://`): `api.<random>.westeurope.azurecontainerapps.io`.
4. Repeat for the `webapp` Container App.

Write down both FQDNs. You will need them for DNS records.

#### 2. Add DNS records at your domain registrar

Go to where you manage your domain's DNS (for example, Cloudflare, GoDaddy, Namecheap, etc.).

**For the API (`api.<your-domain>`):**

1. **Add a TXT record** for domain verification:
  - **Type**: TXT
  - **Name/Host**: `asuid.api` (Azure requires this prefix)
  - **Value**: You will get this value from Azure in Step 4 below. Come back here after you start the custom domain binding.
2. **Add a CNAME record**:
  - **Type**: CNAME
  - **Name/Host**: `api`
  - **Value**: the FQDN of the api Container App (from Step 1, for example `api.<random>.westeurope.azurecontainerapps.io`)

**For the WebApp (`<your-webapp-subdomain>.<your-domain>`, example: `my-pht`):**

1. **Add a TXT record** for domain verification:
  - **Type**: TXT
  - **Name/Host**: `asuid.my-pht` (or `asuid.<your-webapp-subdomain>`)
  - **Value**: You will get this from Azure in Step 4.
2. **Add a CNAME record**:
  - **Type**: CNAME
  - **Name/Host**: `my-pht` (or `<your-webapp-subdomain>`)
  - **Value**: the FQDN of the webapp Container App

#### 3. Get the verification code from Azure

**Portal:**

1. Go to **Container Apps** > `api`.
2. In the left menu, click **Custom domains**.
3. Click **+ Add custom domain**.
4. Enter your domain: `api.<your-domain>` (example: `api.we-sharecare.com`).
5. Azure will show you a **TXT record value** (a long code like `abc123def456...`). Copy this value.
6. Go back to your domain registrar and set this as the TXT record value from Step 2 above.
7. Repeat for the `webapp` Container App with `<your-webapp-subdomain>.<your-domain>`.

#### 4. Bind custom domains in Azure

**Portal:**

1. After adding the DNS records, wait a few minutes for them to spread (propagate).
2. Go to **Container Apps** > `api` > **Custom domains**.
3. Click **+ Add custom domain**.
4. Enter `api.<your-domain>`.
5. Azure will validate the DNS records. If everything is correct, click **Add**.
6. Repeat for the `webapp` Container App.

CLI alternative

```bash
# Bind custom domain to the api Container App
az containerapp hostname add \
  --resource-group <your-resource-group> \
  --name api \
  --hostname api.<your-domain>

# Bind custom domain to the webapp Container App
az containerapp hostname add \
  --resource-group <your-resource-group> \
  --name webapp \
  --hostname <your-webapp-subdomain>.<your-domain>
```



#### 5. Enable Managed Certificates (HTTPS)

**Portal:**

1. Go to **Container Apps** > `api` > **Custom domains**.
2. You should see your domain listed with a status like **Not Secure**.
3. Click the **...** menu next to your domain, then click **Bind certificate**.
4. Select **Managed certificate (free)**.
5. Click **Bind**.
6. Repeat for the `webapp` Container App.

> **Note:** The managed certificate can take 10-15 minutes to be issued. The status will change from "Not Secure" to "Secure" when it is ready.

CLI alternative

```bash
# Bind managed certificate for api
az containerapp hostname bind \
  --resource-group <your-resource-group> \
  --name api \
  --hostname api.<your-domain> \
  --environment <your-cae> \
  --validation-method CNAME

# Bind managed certificate for webapp
az containerapp hostname bind \
  --resource-group <your-resource-group> \
  --name webapp \
  --hostname <your-webapp-subdomain>.<your-domain> \
  --environment <your-cae> \
  --validation-method CNAME
```



#### 6. Wait and verify

DNS changes can take anywhere from a few minutes to 48 hours to spread across the internet. Here is how to check:

```bash
# Check if the CNAME record is working
nslookup api.<your-domain>

# Or use dig (more detailed)
dig api.<your-domain> CNAME

# Check the TXT record
dig asuid.api.<your-domain> TXT
```

When the CNAME works, `nslookup` will return the Container App FQDN. When the certificate is ready, visiting `https://api.<your-domain>` in a browser should show a padlock icon.

#### 7. Troubleshooting


| Problem                               | Possible cause                                     | Solution                                                                     |
| ------------------------------------- | -------------------------------------------------- | ---------------------------------------------------------------------------- |
| Azure says "Domain validation failed" | TXT record not set or not yet propagated           | Wait 15 minutes and try again. Check with `dig asuid.api.<your-domain> TXT`. |
| The CNAME does not resolve            | DNS propagation is slow                            | Wait up to 48 hours. Some registrars are faster than others.                 |
| Certificate stays in "Not Secure"     | Domain validation not complete                     | Make sure CNAME and TXT records are both correct.                            |
| "Conflicting CNAME record" error      | There is already an A record for the same hostname | Delete the conflicting A record at your registrar.                           |
| DNS works but site does not load      | Container App is not running or has errors         | Check the Container App logs in the Portal.                                  |


### Permissions


| Action                             | Required Role                         | Who needs it                |
| ---------------------------------- | ------------------------------------- | --------------------------- |
| Add custom domain to Container App | Contributor on the Container App      | You (the person setting up) |
| Bind managed certificate           | Contributor on the Container App      | You (the person setting up) |
| Edit DNS records                   | Access to domain registrar (external) | Whoever has access to the domain registrar (ideally the person following this guide) |


### Progress

After Part 7, you have added custom domains:

```mermaid
flowchart TB
    subgraph rg["Resource Group"]
        PG[("PostgreSQL")]
        SA[("Storage Account")]
        ACR[("Container Registry")]
        subgraph cae["Container Apps Environment"]
            MIGRATE["Job: migrate"]
            API["App: api"]
            WEB["App: webapp"]
        end
    end
    EMAIL["Microsoft Graph"]
    API --> PG
    API --> SA
    API --> EMAIL
    MIGRATE --> PG
    ACR -.-> cae
    USERS["Users"] -->|"HTTPS"| API
    USERS -->|"HTTPS"| WEB
    WEB --> API
    style USERS stroke-width:3px
```



---

## Part 8 -- Set Up Pipeline (e.g. GitHub Actions) as CI/CD

### What you need to know

#### Service Principal

A Service Principal is a special identity in Azure AD for applications and automated tools (like a CI/CD pipeline). Instead of using a human user's credentials, you create a Service Principal for GitHub Actions. This way, the pipeline can log in to Azure and deploy without your personal password.

AWS equivalent: similar to an AWS IAM Role for CI/CD.

Think of it as: a robot employee. It has its own ID badge and can do specific tasks (like deploying apps), but it is not a real person.

#### Federated Credentials (OIDC)

OIDC (OpenID Connect) federated credentials let GitHub Actions log in to Azure without storing a password. GitHub sends a token that proves it is really your repository, and Azure trusts that token. This is more secure than using a password or secret.

AWS equivalent: similar to AWS OIDC Identity Provider for GitHub Actions.

Think of it as: a trust agreement. Azure says "I trust GitHub when it says this pipeline belongs to your repository." No password needed.

#### RBAC Role Assignment

RBAC (Role-Based Access Control) in Azure controls what each identity can do. You assign roles (like "AcrPush" or "Contributor") to users or Service Principals on specific resources. If a Service Principal does not have a role, it cannot perform the action.

AWS equivalent: similar to IAM Policies and Role Attachments.

Think of it as: a keycard system. The Service Principal's keycard only opens the doors (resources) you specifically allow.

#### GitHub Secrets and Variables

GitHub Secrets store sensitive values (like passwords and IDs) that your pipeline needs. They are encrypted and not visible in logs. GitHub Variables store non-sensitive configuration values. Both are available in GitHub Actions workflows.

### Steps

#### 1. Create a Service Principal with Federated Credentials

**Portal:**

1. Go to **App registrations** (same place as Part 6).
2. Click **+ New registration**.
3. **Name**: `<your-sp-name>` (example: `github-actions-pht-apps-monorepo`).
4. **Supported account types**: **Accounts in this organizational directory only**.
5. Click **Register**.
6. Copy the **Application (client) ID** -- this will be your `AZURE_CLIENT_ID` secret in GitHub.
7. Go to the left menu > **Certificates & secrets** > **Federated credentials** tab.
8. Click **+ Add credential**.
9. **Federated credential scenario**: select **GitHub Actions deploying Azure resources**.
10. Fill in:
  - **Organization**: your GitHub org or username.
    - **Repository**: the repo name (for example, `pht-apps-monorepo`).
    - **Entity type**: **Branch**.
    - **GitHub branch name**: `main`.
    - **Name**: for example `main-branch`.
11. Click **Add**.

> **Note:** You may want to add another federated credential for **Pull requests** if you want the CI pipeline to use OIDC on PRs too.

CLI alternative

```bash
# Create the app registration
az ad app create --display-name <your-sp-name>

# Get the app ID
APP_ID=$(az ad app list --display-name <your-sp-name> --query "[0].appId" -o tsv)

# Create the service principal
az ad sp create --id $APP_ID

# Add federated credential for GitHub Actions
az ad app federated-credential create --id $APP_ID --parameters '{
  "name": "main-branch",
  "issuer": "https://token.actions.githubusercontent.com",
  "subject": "repo:<your-github-org>/<your-repo-name>:ref:refs/heads/main",
  "audiences": ["api://AzureADTokenExchange"]
}'
```



#### 2. Assign RBAC Roles to the Service Principal

The Service Principal needs these roles to deploy:


| Role                                                                              | Scope              | What it allows                     |
| --------------------------------------------------------------------------------- | ------------------ | ---------------------------------- |
| **AcrPush**                                                                       | Container Registry | Push Docker images                 |
| **Contributor** (or Container Apps Contributor + Container Apps Jobs Contributor) | Resource Group     | Update Container Apps and run jobs |
| **Storage Blob Data Reader**                                                      | Storage Account    | Download the `.env` file           |


**Portal:**

For each role:

1. Go to the resource (Container Registry, Resource Group, or Storage Account).
2. In the left menu, click **Access control (IAM)**.
3. Click **+ Add** > **Add role assignment**.
4. Search for the role name (for example, `AcrPush`).
5. Click **Next**.
6. Select **User, group, or service principal**.
7. Click **+ Select members** and search for `<your-sp-name>`.
8. Select it and click **Review + assign**.

CLI alternative

```bash
# Get the Service Principal object ID
SP_OBJECT_ID=$(az ad sp list --display-name <your-sp-name> --query "[0].id" -o tsv)

# AcrPush on the Container Registry
ACR_ID=$(az acr show --resource-group <your-resource-group> --name <your-registry> --query id -o tsv)
az role assignment create \
  --assignee $SP_OBJECT_ID \
  --role AcrPush \
  --scope $ACR_ID

# Contributor on the Resource Group
RG_ID=$(az group show --name <your-resource-group> --query id -o tsv)
az role assignment create \
  --assignee $SP_OBJECT_ID \
  --role Contributor \
  --scope $RG_ID

# Storage Blob Data Reader on the Storage Account
SA_ID=$(az storage account show --resource-group <your-resource-group> --name <your-storage-account> --query id -o tsv)
az role assignment create \
  --assignee $SP_OBJECT_ID \
  --role "Storage Blob Data Reader" \
  --scope $SA_ID
```



#### 3. Configure GitHub Repository Secrets

Go to your GitHub repository > **Settings** > **Secrets and variables** > **Actions** > **Secrets** tab.

Click **New repository secret** for each of these:


| Secret name              | Where to get the value                                                                                           |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| `AZURE_CLIENT_ID`        | Application (client) ID of the Service Principal (from Step 1)                                                   |
| `AZURE_TENANT_ID`        | Directory (tenant) ID from Azure AD (found in App Registration > Overview)                                       |
| `AZURE_SUBSCRIPTION`     | Your Azure Subscription ID (found in Subscriptions in the Portal)                                                |
| `AZURE_STORAGE_BLOB_URL` | Full URL of the `.env` blob, for example: `https://<your-storage-account>.blob.core.windows.net/envs-files/.env` |
| `AZURE_RESOURCE_GROUP`   | `<your-resource-group>` (example: `pht`)                                                                       |
| `ACR_TOKEN`              | The token password from Part 4, Step 2                                                                           |
| `TEAMS_WEBHOOK_URL`      | Microsoft Teams incoming webhook URL (for deployment notifications; create one in Teams > channel > Connectors)  |


#### 4. Configure GitHub Repository Variables

Go to **Settings** > **Secrets and variables** > **Actions** > **Variables** tab.

Click **New repository variable** for each of these:


| Variable name            | Value                                                                    |
| ------------------------ | ------------------------------------------------------------------------ |
| `REGISTRY_URL`           | `<your-registry>.azurecr.io`                                             |
| `ACR_USERNAME`           | The token name from Part 4 (for example, `github-actions-apps-monorepo`) |
| `CONTINUOUS_INTEGRATION` | `true`                                                                   |
| `CONTINUOUS_DELIVERY`    | `true`                                                                   |
| `CONTINUOUS_DEPLOYMENT`  | `true`                                                                   |


> **Note:** You can set `CONTINUOUS_DEPLOYMENT` to `false` if you want to deploy manually (using workflow_dispatch) instead of automatically after every push to `main`.

### Permissions


| Action                                        | Required Role                                             | Who needs it                 |
| --------------------------------------------- | --------------------------------------------------------- | ---------------------------- |
| Create App Registration and Service Principal | Application Developer (or Global Admin)                   | You (the person setting up)  |
| Create Federated Credentials                  | Owner of the App Registration                             | You (the person setting up)  |
| Assign RBAC roles                             | User Access Administrator or Owner on the target resource | You (the person setting up)  |
| Configure GitHub Secrets                      | Admin on the GitHub repository                            | You (the person setting up)  |
| Pipeline: push images to ACR                  | AcrPush                                                   | Service Principal (via OIDC) |
| Pipeline: update Container Apps               | Contributor                                               | Service Principal (via OIDC) |
| Pipeline: download .env                       | Storage Blob Data Reader                                  | Service Principal (via OIDC) |


### Progress

After Part 8, you have added the CI/CD pipeline:

```mermaid
flowchart TB
    GHA["GitHub Actions (CI/CD)"]
    subgraph rg["Resource Group"]
        PG[("PostgreSQL")]
        SA[("Storage Account")]
        ACR[("Container Registry")]
        subgraph cae["Container Apps Environment"]
            MIGRATE["Job: migrate"]
            API["App: api"]
            WEB["App: webapp"]
        end
    end
    EMAIL["Microsoft Graph"]
    GHA -->|"1. Push images"| ACR
    GHA -->|"2. Download .env"| SA
    GHA -->|"3. Deploy"| MIGRATE
    GHA -->|"3. Deploy"| API
    GHA -->|"3. Deploy"| WEB
    API --> PG
    API --> SA
    API --> EMAIL
    MIGRATE --> PG
    USERS["Users"] --> API
    USERS --> WEB
    WEB --> API
    style GHA stroke-width:3px
```



---

## Part 9 -- First Deployment

### What you need to know

#### Container Image Tag

Every time you build and push a Docker image, it gets a tag (a version label). The project uses the format `YYYYMMDD.N` (for example, `20260311.1` means the first build of March 11, 2026). The CI/CD pipeline creates these tags automatically.

AWS equivalent: same concept in Amazon ECR.

Think of it as: a version number on a package. You know exactly which version of the app is running.

#### Migration

A database migration is a script that changes the database structure (creates tables, adds columns, etc.). Migrations run in order, so the database always ends up in the correct state. In this project, the `migrate` Container App Job runs these migrations.

#### Health Check

A health check is a URL that tells you if the application is running correctly. The API has several: `/healthcheck`, `/startup`, `/liveness`, and `/readiness`. Load balancers and monitoring tools use these to check the app.

### Steps

#### 1. Create the production .env file

Before deploying, you need a complete `.env` file. Use the template below and fill in your values from the resources you created in Parts 1-8.

```env
# Database
POSTGRES_HOST=<your-db-server>.postgres.database.azure.com
POSTGRES_PORT=5432
POSTGRES_USER=<your-db-user>
POSTGRES_PASSWORD=<your-db-password>
POSTGRES_DB=<your-db-name>

# JWT
JWT_SECRET_KEY=<your-jwt-secret>
JWT_ALGORITHM=HS256

# Azure Graph (Email)
AZURE_GRAPH_CLIENT_ID=<client-id-from-part-6>
AZURE_GRAPH_CLIENT_SECRET=<client-secret-from-part-6>
AZURE_GRAPH_TENANT_ID=<tenant-id-from-part-6>
AZURE_GRAPH_FROM=<your-sender-email>

# Azure Storage
AZURE_STORAGE_URL=https://<your-storage-account>.blob.core.windows.net
AZURE_STORAGE_ACCOUNT_NAME=<your-storage-account>
AZURE_STORAGE_ACCOUNT_KEY=<your-storage-key-from-part-3>
AZURE_STORAGE_CONTAINER_NAME=measurements

# Webapp
VITE_PHT_API_URL=https://api.<your-domain>
```

Upload this file to the `envs-files` container in your Storage Account (see Part 3, Step 4).

#### 2. Build and push images (first time)

For the first deployment, you can either push to `main` (which triggers CI/CD) or build and push manually.

**Manual approach:**

```bash
# Log in to your Azure Container Registry
az acr login --name <your-registry>

# From the project root, build and push release images
REGISTRY_URL=<your-registry>.azurecr.io VERSION=initial docker compose build api migrate webapp
REGISTRY_URL=<your-registry>.azurecr.io VERSION=initial docker compose push api migrate webapp
```

This builds and pushes three images: `pht-api:initial`, `pht-webapp:initial`, and `pht-migrate:initial`.

**Automatic approach:**

Push your code to the `main` branch. If CI/CD is configured correctly (Part 8), the pipeline will:

1. Run tests (CI).
2. Build and push images (CD Delivery).
3. Deploy to Azure (CD Deployment).

#### 3. Run the migrate job

If you used the manual approach, run the migration job:

**Portal:**

1. Go to **Container App Jobs** > `migrate`.
2. Update the image to `<your-registry>.azurecr.io/pht-migrate:initial` and set the environment variables.
3. Click **Run now** or **Start**.

CLI alternative

```bash
# Update and run the migrate job
az containerapp job update \
  --subscription <your-subscription-id> \
  --name migrate \
  --resource-group <your-resource-group> \
  --image <your-registry>.azurecr.io/pht-migrate:initial \
  --cpu 0.5 \
  --memory 1.0Gi \
  --replace-env-vars \
    POSTGRES_HOST=<your-db-server>.postgres.database.azure.com \
    POSTGRES_PORT=5432 \
    POSTGRES_USER=<your-db-user> \
    POSTGRES_PASSWORD=<your-db-password> \
    POSTGRES_DB=<your-db-name>

az containerapp job start \
  --name migrate \
  --resource-group <your-resource-group> \
  --image <your-registry>.azurecr.io/pht-migrate:initial
```



**Check it worked:** In the Portal, go to **Container App Jobs** > `migrate` > **Execution history**. The latest execution should show **Succeeded**.

#### 4. Update and verify the API

**Portal:**

1. Go to **Container Apps** > `api`.
2. If you used the manual approach, update the image to `<your-registry>.azurecr.io/pht-api:initial` and set the environment variables from the `.env` file.

**Check it worked:** Visit `https://api.<your-domain>/docs` in your browser. You should see the Swagger UI (API documentation page). Also try:

```bash
curl https://api.<your-domain>/healthcheck
curl https://api.<your-domain>/readiness
```

Both should return a 200 OK response.

#### 5. Update and verify the webapp

**Portal:**

1. Go to **Container Apps** > `webapp`.
2. If you used the manual approach, update the image to `<your-registry>.azurecr.io/pht-webapp:initial` and set the environment variables.

**Check it worked:** Visit `https://<your-webapp-subdomain>.<your-domain>` in your browser. You should see the login page.

#### 6. Final Checklist

Go through this checklist to make sure everything works:

- **API health**: `https://api.<your-domain>/healthcheck` returns 200.
- **API readiness**: `https://api.<your-domain>/readiness` returns 200 (confirms DB and Storage are connected).
- **Webapp loads**: `https://<your-webapp-subdomain>.<your-domain>` shows the login page.
- **DNS resolves**: `nslookup api.<your-domain>` returns a result.
- **HTTPS works**: both URLs show a padlock in the browser.
- **Database migration ran**: The migrate job execution history shows "Succeeded".
- **First user creation**: `POST /users` works (the first user becomes super-admin).
- **Email works** (optional): After creating a user with an email, test the welcome email endpoint.
- **Blob storage works**: The API readiness probe checks storage -- if `/readiness` returns 200, storage is accessible.
- **CI/CD works**: Push a commit to `main` and verify the pipeline runs successfully in GitHub Actions.

### Progress

After Part 9, everything is deployed and running:

```mermaid
flowchart TB
    GHA["GitHub Actions"]
    subgraph rg["Resource Group"]
        subgraph net["Network"]
            VNET["Virtual Network"]
            SUB_PRIV["default"]
            SUB_PUB["public"]
            VNET --> SUB_PRIV
            VNET --> SUB_PUB
        end
        PG[("PostgreSQL")]
        SA[("Storage Account")]
        ACR[("Container Registry")]
        subgraph cae["Container Apps Environment"]
            MIGRATE["Job: migrate"]
            API["App: api"]
            WEB["App: webapp"]
        end
        SUB_PRIV --> PG
        SUB_PUB --> cae
    end
    EMAIL["Microsoft Graph"]
    GHA -->|"Push images"| ACR
    GHA -->|"Download .env"| SA
    GHA -->|"Deploy"| MIGRATE
    GHA -->|"Deploy"| API
    GHA -->|"Deploy"| WEB
    API --> PG
    API --> SA
    API --> EMAIL
    MIGRATE --> PG
    ACR -.->|"Pull images"| cae
    USERS["Users"] -->|"HTTPS"| WEB
    USERS -->|"HTTPS"| API
    WEB --> API
```



---

## Part 10 -- Environment Variables Reference

This table lists every environment variable the applications need. The **Part** column tells you where you created the resource that provides each value.

### API (`pht-api`)


| Variable                       | Description                                             | Where to get the value                                 | Part |
| ------------------------------ | ------------------------------------------------------- | ------------------------------------------------------ | ---- |
| `VERSION`                      | Application version. Set automatically by the pipeline. | Pipeline sets this. Use `initial` for manual setup.      | 9    |
| `POSTGRES_HOST`                | PostgreSQL server hostname.                             | `<your-db-server>.postgres.database.azure.com`         | 2    |
| `POSTGRES_PORT`                | PostgreSQL server port.                                 | `5432`                                                 | 2    |
| `POSTGRES_USER`                | Database username.                                      | `<your-db-user>`                                       | 2    |
| `POSTGRES_PASSWORD`            | Database password.                                      | `<your-db-password>`                                   | 2    |
| `POSTGRES_DB`                  | Database name.                                          | `<your-db-name>`                                       | 2    |
| `JWT_SECRET_KEY`               | Secret key for signing JWT tokens.                      | Choose a long, random string (32+ characters).         | --   |
| `JWT_ALGORITHM`                | JWT signing algorithm.                                  | Use `HS256`.                                           | --   |
| `AZURE_GRAPH_CLIENT_ID`        | Client ID of the email App Registration.                | App Registration > Overview > Application (client) ID. | 6    |
| `AZURE_GRAPH_CLIENT_SECRET`    | Client secret of the email App Registration.            | App Registration > Certificates & secrets > Value.     | 6    |
| `AZURE_GRAPH_TENANT_ID`        | Azure AD Tenant ID.                                     | App Registration > Overview > Directory (tenant) ID.   | 6    |
| `AZURE_GRAPH_FROM`             | Sender email address.                                   | The shared mailbox or user email in Microsoft 365.     | 6    |
| `AZURE_STORAGE_URL`            | Storage Account blob endpoint URL.                      | `https://<your-storage-account>.blob.core.windows.net` | 3    |
| `AZURE_STORAGE_ACCOUNT_NAME`   | Storage Account name.                                   | `<your-storage-account>`                               | 3    |
| `AZURE_STORAGE_ACCOUNT_KEY`    | Storage Account access key (key1).                      | Storage Account > Access keys > Key.                   | 3    |
| `AZURE_STORAGE_CONTAINER_NAME` | Blob container name for measurements.                   | `measurements`                                         | 3    |


### Webapp (`pht-webapp`)


| Variable           | Description                              | Where to get the value      | Part |
| ------------------ | ---------------------------------------- | --------------------------- | ---- |
| `VITE_PHT_API_URL` | Base URL of the API (set at build time). | `https://api.<your-domain>` | 7    |
| `VITE_VERSION`     | App version (optional).                  | Pipeline sets this.         | 9    |


### Migrate (`pht-migrate`)


| Variable            | Description                 | Where to get the value | Part |
| ------------------- | --------------------------- | ---------------------- | ---- |
| `POSTGRES_HOST`     | PostgreSQL server hostname. | Same as API.           | 2    |
| `POSTGRES_PORT`     | PostgreSQL server port.     | `5432`                 | 2    |
| `POSTGRES_USER`     | Database username.          | Same as API.           | 2    |
| `POSTGRES_PASSWORD` | Database password.          | Same as API.           | 2    |
| `POSTGRES_DB`       | Database name.              | Same as API.           | 2    |


### GitHub Actions Secrets


| Secret                   | Description                                | Where to get the value                                                 | Part |
| ------------------------ | ------------------------------------------ | ---------------------------------------------------------------------- | ---- |
| `AZURE_CLIENT_ID`        | Service Principal client ID.               | App Registration > Overview > Application (client) ID.                 | 8    |
| `AZURE_TENANT_ID`        | Azure AD tenant ID.                        | App Registration > Overview > Directory (tenant) ID.                   | 8    |
| `AZURE_SUBSCRIPTION`     | Azure Subscription ID.                     | Portal > Subscriptions.                                                | 8    |
| `AZURE_STORAGE_BLOB_URL` | Full URL to the `.env` blob.               | `https://<your-storage-account>.blob.core.windows.net/envs-files/.env` | 3, 8 |
| `AZURE_RESOURCE_GROUP`   | Resource group name.                       | `<your-resource-group>`                                                | 1, 8 |
| `ACR_TOKEN`              | Container Registry pull token password.    | Created in Part 4, Step 2.                                             | 4    |
| `TEAMS_WEBHOOK_URL`      | Microsoft Teams webhook for notifications. | Teams channel > Connectors > Incoming Webhook.                         | 8    |


### GitHub Actions Variables


| Variable                 | Description                        | Value                                                        |
| ------------------------ | ---------------------------------- | ------------------------------------------------------------ |
| `REGISTRY_URL`           | Container Registry login server.   | `<your-registry>.azurecr.io`                                 |
| `ACR_USERNAME`           | Token name for pulling images.     | Token name from Part 4 (e.g. `github-actions-apps-monorepo`) |
| `CONTINUOUS_INTEGRATION` | Enable CI pipeline.                | `true`                                                       |
| `CONTINUOUS_DELIVERY`    | Enable image building and pushing. | `true`                                                       |
| `CONTINUOUS_DEPLOYMENT`  | Enable automatic deployment.       | `true`                                                       |
