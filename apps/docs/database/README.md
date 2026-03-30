# PHT Database Schema

Database schema documentation for the **PHT (Predict Health Toilet)** platform.

## Overview

The PHT database is built on **PostgreSQL 18+** with the [`uuid-ossp`](https://www.postgresql.org/docs/current/uuid-ossp.html) extension enabled. The schema follows a domain-driven design with clear separation between authentication, user profiles, patient data, biomarkers, and dehydration analysis.

## Database Diagram

![Database Schema Diagram](./diagram.png)

## Schema Structure

### Core Tables

#### `events`
Event logging table for system-wide events.

- `id` (UUID, PK) - Event identifier
- `type` (VARCHAR) - Event type
- `occurred_on` (TIMESTAMP WITH TIME ZONE) - Event timestamp
- `attributes` (JSONB) - Event-specific attributes
- `meta` (JSONB) - Meta-specific attributes

#### `users`
User authentication and authorization table.

- `id` (UUID, PK) - User identifier
- `username` (VARCHAR, UNIQUE) - Username
- `email` (VARCHAR, NULLABLE) - Email address
- `password` (VARCHAR) - Hashed password
- `scopes` (user_scope_type[]) - User permissions/roles
- `preferred_language` (user_language_type) - User's preferred language
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

**Types:**
- `user_scope_type`: `'role:patient'`, `'role:practitioner'`, `'role:admin'`, `'measurements:write'`, `'analytics:write'`
- `user_language_type`: `'en'`, `'es'`, `'ca'` (ISO 639-1 alpha-2)

#### `personas`
User profile information linked to authentication.

> **Note**: The `personas` table structure follows [HL7 FHIR](https://www.hl7.org/fhir/) definitions where applicable, particularly for patient and practitioner data models.

- `id` (UUID, PK, FK → `users.id`) - Persona identifier (1:1 with users)
- `type` (persona_type) - Persona type: `'patient'`, `'practitioner'`, `'administrator'`
- `given_name`, `family_name` (VARCHAR) - Name fields (aligned with FHIR `Patient.name` and `Practitioner.name`)
- `birth_date` (DATE) - Date of birth (aligned with FHIR `Patient.birthDate`)
- `gender` (persona_gender_type) - Gender: `'male'`, `'female'`, `'other'`, `'unknown'` (aligned with FHIR `Patient.gender`)
- `address` (persona_address_type) - Address composite type (use, country, state, city, postal_code) (aligned with FHIR `Patient.address`)
- `patients_ids` (UUID[]) - Array of patient IDs (for practitioners)
- `practitioners_ids` (UUID[]) - Array of practitioner IDs (for patients)
- `typology` (practitioner_typology_type) - Practitioner specialization (only for practitioners)
- `consent` (BOOLEAN, NULLABLE) - Practitioner consent
- `external_id` (VARCHAR(36), NULLABLE) - External Persona identifier (e.g. from Measurements Customer, required for Patient creation)
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

**Types:**
- `persona_type`: `'patient'`, `'practitioner'`, `'administrator'`
- `persona_gender_type`: `'male'`, `'female'`, `'other'`, `'unknown'`
- `persona_address_type`: Composite type (use, country, state, city, postal_code)
- `practitioner_typology_type`: `'social_assistant'`, `'doctor'`, `'nurse'`, `'family_member'`

**Constraints:**
- Patients and administrators must have empty `patients_ids` array
- Practitioners and administrators must have empty `practitioners_ids` array
- Only practitioners can have a `typology` value

### Patient-Specific Tables

#### `patient_daily_profiles`
Daily activity and symptom tracking for patients.

- `id` (UUID, PK) - Patient Daily Profile identifier
- `patient_id` (UUID, FK → `personas.id`) - Patient identifier (1:1 with patient personas)
- `activity_type` (INTEGER, 0-11) - Activity type (none, walking_light, walking_long, strength_training, cardio_moderate, cardio_intense, sport_team, endurance, outdoor_work, swimming, hot_yoga_sauna, other)
- `activity_level` (INTEGER, 0-2) - Activity demand level (low, medium, high)
- `had_fever`, `had_digestive_symptoms`, `had_sweating`, `took_alcohol`, `dizziness` (BOOLEAN) - Symptom flags
- `consumed_caffeine` (INTEGER, 0-2) - Caffeine consumption level (low, medium, high)
- `energy_level` (INTEGER, 0-2) - Energy level (low, medium high)
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

#### `patient_histories`
Medical history for patients.

- `id` (UUID, PK, FK → `personas.id`) - Patient identifier (1:1 with patient personas)
- `is_diabetic`, `has_heart_disease` (BOOLEAN) - Medical conditions
- `takes_sglt2_inhibitors`, `takes_diuretics` (BOOLEAN) - Medication flags
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

### Biomarker Tables

#### `biomarkers`
Biomarker measurements from toilet sensors.

- `id` (VARCHAR(36), PK) - Biomarker identifier
- `patient_id` (VARCHAR(36), FK → `personas.external_id`) - Patient identifier
- `usg`, `conductivity`, `volume`, `flowmetry`, `hematuria`, `ph` (FLOAT) - Sensor measurements
- `colorimetry` (INTEGER) - Color measurement
- `hydration_score` (INTEGER) - Calculated hydration score
- `occurred_at` (TIMESTAMP WITH TIME ZONE) - Timestamp
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

**Indexes:**
- Time-based indexes on `created_at` (week, month, quarter, year)
- Composite indexes on `(patient_id, created_at)` for time-based queries

#### `biomarker_hydration_score_explanations`
Multilingual explanations for biomarker hydration scores.

- `biomarker_id` (VARCHAR(36), FK → `biomarkers.id`) - Biomarker identifier
- `language` (user_language_type) - Language code
- `explanation` (TEXT) - Explanation text
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps
- Primary key: `(biomarker_id, language)`

### Dehydration Analysis Tables

#### `dehydration_states`
Dehydration state assessments based on biomarkers.

- `id` (VARCHAR(36), PK, FK → `biomarkers.id`) - Dehydration state identifier (1:1 with biomarkers)
- `patient_id` (VARCHAR(36), FK → `personas.external_id`) - Patient identifier
- `state` (INTEGER, 0-4) - Dehydration state (normal, mild, moderate, severe, critical)
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

**Indexes:**
- Composite indexes on `(patient_id, created_at)` for time-based queries (week, month, quarter, year)

#### `dehydration_state_explanations`
Multilingual explanations and recommendations for dehydration states.

- `dehydration_state_id` (VARCHAR(36), FK → `dehydration_states.id`) - Dehydration state identifier
- `language` (user_language_type) - Language code
- `explanation` (TEXT) - Explanation text
- `recommendation` (TEXT) - Recommendation text
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps
- Primary key: `(dehydration_state_id, language)`

#### `population_dehydration`
Population-level dehydration risk predictions.

- `id` (UUID, PK) - Population dehydration identifier
- `country`, `state`, `city` (VARCHAR) - Geographic location
- `hri_prediction` (INTEGER) - Heat Risk Index prediction
- `risk_percentage` (FLOAT) - Risk percentage
- `is_heat_wave` (BOOLEAN) - Heat wave prediction
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

**Indexes:**
- Time-based indexes on `created_at` (week, month, quarter, year)

#### `population_dehydration_explanations`
Multilingual explanations for population dehydration data.

- `population_dehydration_id` (UUID, FK → `population_dehydration.id`) - Population dehydration identifier
- `language` (user_language_type) - Language code
- `explanation` (TEXT) - Explanation text
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps
- Primary key: `(population_dehydration_id, language)`

### Alert tables

#### `patient_alert_thresholds`
Patient-specific alert thresholds.

- `patient_id` (UUID, PK, FK → `personas.id`) - Patient identifier (1:1 with patient personas)
- `hydration_alert_enabled`, `biomarker_alert_enabled` (BOOLEAN) - Enabled flags
- `usg`, `conductivity`, `volume`, `flowmetry`, `hematuria`, `ph` (FLOAT[MIN, MAX]) - Threshold values
- `colorimetry`, `hydration_score` (INTEGER[MIN, MAX]) - Threshold values
- `created_at`, `updated_at`, `deleted_at` (TIMESTAMP WITH TIME ZONE) - Timestamps

## Relationships

### Primary Relationships

1. **users → personas** (1:1)
   - `personas.id` references `users.id` ON DELETE CASCADE
   - Each user has exactly one persona profile

2. **personas → patient_daily_profiles** (1:1, patients only)
   - `patient_daily_profiles.patient_id` references `personas.id` ON DELETE CASCADE
   - Only patient personas have daily profiles

3. **personas → patient_histories** (1:1, patients only)
   - `patient_histories.id` references `personas.id` ON DELETE CASCADE
   - Only patient personas have medical histories

4. **personas → biomarkers** (1:many)
   - `biomarkers.patient_id` references `personas.external_id` ON DELETE CASCADE
   - Patients can have multiple biomarker measurements

5. **biomarkers → dehydration_states** (1:1)
   - `dehydration_states.id` references `biomarkers.id` ON DELETE CASCADE
   - Each biomarker measurement has one dehydration state assessment

6. **biomarkers → biomarker_hydration_score_explanations** (1:many)
   - `biomarker_hydration_score_explanations.biomarker_id` references `biomarkers.id` ON DELETE CASCADE
   - Each biomarker can have explanations in multiple languages

7. **dehydration_states → dehydration_state_explanations** (1:many)
   - `dehydration_state_explanations.dehydration_state_id` references `dehydration_states.id` ON DELETE CASCADE
   - Each dehydration state can have explanations in multiple languages

8. **population_dehydration → population_dehydration_explanations** (1:many)
   - `population_dehydration_explanations.population_dehydration_id` references `population_dehydration.id` ON DELETE CASCADE
   - Each population dehydration record can have explanations in multiple languages

9. **personas → patient_alert_thresholds** (1:1, patients only)
   - `patient_alert_thresholds.patient_id` references `personas.id` ON DELETE CASCADE
   - Each patient has one set of alert thresholds

### Many-to-Many Relationships

- **personas (practitioners) ↔ personas (patients)**: Managed through array fields
  - Practitioners: `personas.patients_ids` contains array of patient UUIDs
  - Patients: `personas.practitioners_ids` contains array of practitioner UUIDs

## Indexes

The schema includes strategic indexes for performance:

- **Time-based aggregation**: Indexes on `created_at` with date truncation (week, month, quarter, year) for efficient time-series queries
- **Composite indexes**: Patient-specific time-based queries use composite indexes on `(patient_id, created_at)`
- **Type filtering**: Index on `personas.type` for efficient persona type filtering

## Soft Deletes

Most tables implement soft deletes using the `deleted_at` timestamp field:
- `users`, `personas`, `patient_daily_profiles`, `patient_histories`
- `biomarkers`, `biomarker_hydration_score_explanations`
- `dehydration_states`, `dehydration_state_explanations`
- `population_dehydration`, `population_dehydration_explanations`
- `patient_alert_thresholds` 

## Multilingual Support

Several tables support multilingual content using composite primary keys with `language`:
- `biomarker_hydration_score_explanations`
- `dehydration_state_explanations`
- `population_dehydration_explanations`

All use the `user_language_type` enum (`'en'`, `'es'`, `'ca'`) (ISO 639-1 alpha-2).

## Migration Management

Database migrations are managed through [`pht-migrate`](../../apps/pht-migrate/README.md) application. See the migration tool documentation for details on creating and applying migrations.
