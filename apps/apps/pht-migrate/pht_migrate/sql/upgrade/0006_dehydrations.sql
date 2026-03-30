CREATE TABLE dehydration_states (
    id VARCHAR(36) PRIMARY KEY REFERENCES biomarkers(id) ON DELETE CASCADE,
    patient_id UUID NOT NULL REFERENCES personas(id) ON DELETE CASCADE,
    -- dehydration_state_type: 'stable', 'mild', 'moderate', 'high', 'recovery'
    state INTEGER NOT NULL CHECK (state BETWEEN 0 AND 4),
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE,
    UNIQUE(patient_id, id)
);

CREATE INDEX idx_dehydration_states_patientid_createdat_week
    ON dehydration_states (patient_id, date_trunc('week', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_dehydration_states_patientid_createdat_month
    ON dehydration_states (patient_id, date_trunc('month', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_dehydration_states_patientid_createdat_quarter
    ON dehydration_states (patient_id, date_trunc('quarter', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_dehydration_states_patientid_createdat_year
    ON dehydration_states (patient_id, date_trunc('year', created_at AT TIME ZONE 'UTC'));

CREATE TABLE dehydration_state_explanations (
    dehydration_state_id VARCHAR(36) NOT NULL REFERENCES dehydration_states(id) ON DELETE CASCADE,
    language user_language_type NOT NULL,
    explanation TEXT NOT NULL,
    recommendation TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE,
    PRIMARY KEY (dehydration_state_id, language)
);

CREATE TABLE population_dehydration (
    id UUID PRIMARY KEY,
    country VARCHAR(10) NOT NULL,
    state VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    hri_prediction INTEGER NOT NULL,
    risk_percentage FLOAT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_population_dehydration_createdat_week
    ON population_dehydration (date_trunc('week', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_population_dehydration_createdat_month
    ON population_dehydration (date_trunc('month', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_population_dehydration_createdat_quarter
    ON population_dehydration (date_trunc('quarter', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_population_dehydration_createdat_year
    ON population_dehydration (date_trunc('year', created_at AT TIME ZONE 'UTC'));

CREATE TABLE population_dehydration_explanations (
    population_dehydration_id UUID NOT NULL REFERENCES population_dehydration(id) ON DELETE CASCADE,
    language user_language_type NOT NULL,
    explanation TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE,
    PRIMARY KEY (population_dehydration_id, language)
);
