CREATE TYPE user_scope_type AS ENUM (
    'role:patient', 
    'role:practitioner', 
    'role:admin',
    'role:super-admin',
    'measurements:write',
    'analysis:write'
);

-- ISO 639-1 alpha-2
CREATE TYPE user_language_type AS ENUM ('en', 'es', 'ca');

CREATE TABLE users (
    id UUID PRIMARY KEY,
    username VARCHAR(255) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    scopes user_scope_type[] NOT NULL,
    preferred_language user_language_type NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE
);
