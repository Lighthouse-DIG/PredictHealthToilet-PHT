# pht-migrate

Database migration tool for the **PHT (Predict Health Toilet)** platform.

## Overview

`pht-migrate` manages database schema migrations for the PHT **PostgreSQL 18+** database with the [*uuid-ossp*](https://www.postgresql.org/docs/current/uuid-ossp.html) extension enabled.

> This tool uses [Alembic](https://alembic.sqlalchemy.org/en/latest/) as a migration orchestration framework, but **all database transformations are written in SQL**. The Python Alembic files in `pht_migrate/versions/` are simple wrappers that execute the corresponding SQL files from `pht_migrate/sql/upgrade/` and `pht_migrate/sql/downgrade/` directories.

## Usage

### Running Migrations

Apply all pending migrations:

```sh
uv run pht-migrate migrate
```

### Downgrading Migrations

Downgrade to a specific revision:

```sh
# Downgrade one migration
uv run pht-migrate migrate:rollback

# Downgrade all migrations
uv run pht-migrate migrate:reset
```

### Creating Migrations

Generate a new migration revision:

```sh
uv run pht-migrate make:migration "name"
```

This creates a Python migration file in `pht_migrate/versions/`, and 2 SQL files at `pht_migrate/sql/upgrade/XXXX_description.sql` and `pht_migrate/sql/downgrade/XXXX_description.sql`.

### Running Seeders

You can apply seeder SQL files to populate the database with demo data.

```sh
# Apply all migrations and then run seeders
uv run pht-migrate migrate --seed

# Reset the database, re-apply all migrations from scratch, and run seeders
uv run pht-migrate migrate:refresh --seed
```

Seeder files are located in the `pht_migrate/sql/seeders/` directory and applied in their numeric order.

### Environment Variables

The migration tool requires the following environment variables:

- `POSTGRES_USER` - Database username
- `POSTGRES_PASSWORD` - Database password
- `POSTGRES_DB` - Database name
- `POSTGRES_HOST` - Database host
- `POSTGRES_PORT` - Database port

For development, these values are configured in [`compose.yaml`](../../compose.yaml).

## Development

```sh
uvx uvtask help
````

## Migration Files

Migrations are organized as:
- **Python files**: `pht_migrate/versions/` - Alembic revision wrapper files that execute SQL scripts
- **SQL files**: `pht_migrate/sql/upgrade/` and `pht_migrate/sql/downgrade/` - SQL migration scripts containing all database transformations

Current migrations:
- `0000_init.sql` - Initial database schema
- `0001_events.sql` - **Events** tables (*events*)
- `0002_users.sql` - **Users** tables (*users*) and types (*user_scope_type*, *user_language_type*)
- `0003_personas.sql` - **Personas** tables (*personas*), types (*persona_gender_type*, *persona_address_type*, *persona_type*, *practitioner_typology_type*) and indices
- `0004_patients.sql` - **Patients** tables (*patient_histories*, *patient_daily_profiles*)
- `0005_biomarkers.sql` - **Biomarkers** tables (*biomarkers*, *biomarker_hydration_score_explanations*) and indices
- `0006_dehydrations.sql` - **Dehydrations** tables (*dehydration_states*, *dehydration_state_explanations*, *population_dehydration*, *population_dehydration_explanations*) and indices
- `0007_alerts.sql` - **Alerts** tables (*patient_alert_thresholds*)
- `0008_dehydrations.sql` - **Dehydrations** alters tables (*patient_alert_thresholds*)
- `0009_users.sql` - **Users** alters types (*user_scope_type*)
- `0010_events.sql` - **Events** alters tables (*events*)
- `0011_users.sql` - **Users** alters tables (*users*) and indices
- `0012_personas.sql` - **Personas** alters tables (*personas*)
- `0013_personas.sql` - **Personas** alters tables (*personas*)
- `0014_patients.sql` - **Patients** alters tables (*patient_daily_profiles*)
- `0015_biomarkers.sql` - **Biomarkers** alters tables (*biomarkers*)
- `0016_dehydrations.sql` - **Dehydrations** alters tables (*dehydration_states*)
- `0017_patients.sql` - **Patients** alters tables (*patient_daily_profiles*) and indices
- `0018_alerts.sql` - **Patients** alters tables (*patient_alert_thresholds*)
- `0019_biomarkers.sql` - **Biomarkers** alters tables (*biomarkers*)

> **Note**: Always update this list when adding new migrations. Keep migrations in incremental order.

## Seeders Files

- `0000_init.sql` - Initial database schema
- `0001_dump.sql` - Database snapshot (non-production) exported on 2026-03-01
- `0002_dump.sql` - Database snapshot (non-production) analytics data exported on 2026-03-01

> **Note**: Always update this list when adding or updating new seeders. Keep seeders in incremental order.
