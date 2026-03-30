CREATE TYPE persona_gender_type AS ENUM (
    'male',
    'female',
    'other',
    'unknown'
);

CREATE TYPE persona_address_type AS (
    use VARCHAR(100),
    country VARCHAR(10), -- ISO 3166-1 alpha-2
    state VARCHAR(100),
    city VARCHAR(100),
    postal_code VARCHAR(20)
);

CREATE TYPE persona_type AS ENUM (
    'patient', 
    'practitioner', 
    'administrator'
);

CREATE TYPE practitioner_typology_type AS ENUM (
    'social_assistant',
    'doctor',
    'nurse',
    'family_member'
);

CREATE TABLE personas (
    id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    type persona_type NOT NULL,
    given_name VARCHAR(255) NOT NULL,
    family_name VARCHAR(255) NOT NULL,
    birth_date DATE NOT NULL,
    gender persona_gender_type NOT NULL,
    address persona_address_type NOT NULL,
    patients_ids UUID[] NOT NULL CHECK (
        (type = 'patient' AND patients_ids = '{}')
        OR (type = 'administrator' AND patients_ids = '{}')
        OR (type = 'practitioner')
    ),
    practitioners_ids UUID[] NOT NULL CHECK (
        (type = 'practitioner' AND practitioners_ids = '{}')
        OR (type = 'administrator' AND practitioners_ids = '{}')
        OR (type = 'patient')
    ),
    typology practitioner_typology_type CHECK (
        (type = 'practitioner' AND typology IS NOT NULL)
        OR (type <> 'practitioner' AND typology IS NULL)
    ),
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_personas_type ON personas(type);
