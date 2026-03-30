DROP TABLE IF EXISTS patient_alert_thresholds CASCADE;
CREATE TABLE patient_alert_thresholds (
    patient_id UUID PRIMARY KEY REFERENCES personas(id) ON DELETE CASCADE,
    -- Start alerts enabled flags...
    hydration_alert_enabled BOOLEAN NOT NULL,
    biomarker_alert_enabled BOOLEAN NOT NULL,
    --- ...end alerts enabled flags
    -- Start biomarker_typology_type(s)...
    usg FLOAT[] NOT NULL,
    conductivity FLOAT[] NOT NULL,
    volume FLOAT[] NOT NULL,
    flowmetry FLOAT[] NOT NULL,
    hematuria FLOAT[] NOT NULL,
    ph FLOAT[] NOT NULL,
    colorimetry INTEGER[] NOT NULL,
    hydration_score INTEGER[] NOT NULL,
    -- ...end biomarker_typology_type(s)
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE
);