CREATE TABLE biomarkers (
    id VARCHAR(36) PRIMARY KEY,
    patient_id UUID NOT NULL REFERENCES personas(id) ON DELETE CASCADE,
    -- Start biomarker_typology_type(s)...
    usg FLOAT NOT NULL,
    conductivity FLOAT NOT NULL,
    volume FLOAT NOT NULL,
    flowmetry FLOAT NOT NULL,
    hematuria FLOAT NOT NULL,
    ph FLOAT NOT NULL,
    colorimetry INTEGER NOT NULL,
    hydration_score INTEGER NOT NULL,
    -- ...end biomarker_typology_type(s)
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE,
    UNIQUE(patient_id, id)
);

CREATE INDEX idx_biomarkers_createdat_week
    ON biomarkers (date_trunc('week', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_biomarkers_createdat_month
    ON biomarkers (date_trunc('month', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_biomarkers_createdat_quarter
    ON biomarkers (date_trunc('quarter', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_biomarkers_createdat_year
    ON biomarkers (date_trunc('year', created_at AT TIME ZONE 'UTC'));

CREATE INDEX idx_biomarkers_patientid_createdat_week
    ON biomarkers (patient_id, date_trunc('week', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_biomarkers_patientid_createdat_month
    ON biomarkers (patient_id, date_trunc('month', created_at AT TIME ZONE 'UTC'));
CREATE INDEX idx_biomarkers_patientid_createdat_quarter
    ON biomarkers (patient_id, date_trunc('quarter', created_at AT TIME ZONE 'UTC'));  
CREATE INDEX idx_biomarkers_patientid_createdat_year
    ON biomarkers (patient_id, date_trunc('year', created_at AT TIME ZONE 'UTC'));

CREATE TABLE biomarker_hydration_score_explanations (
    biomarker_id VARCHAR(36) NOT NULL REFERENCES biomarkers(id) ON DELETE CASCADE,
    language user_language_type NOT NULL,
    explanation TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE,
    PRIMARY KEY (biomarker_id, language)
);
