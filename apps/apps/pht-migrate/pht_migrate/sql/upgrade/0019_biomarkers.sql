ALTER TABLE biomarkers ADD COLUMN occurred_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW();
UPDATE biomarkers SET occurred_at = created_at;
ALTER TABLE biomarkers ALTER COLUMN occurred_at DROP DEFAULT;