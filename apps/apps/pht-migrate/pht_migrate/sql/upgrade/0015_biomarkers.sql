ALTER TABLE biomarkers DROP CONSTRAINT biomarkers_patient_id_fkey;
ALTER TABLE biomarkers ALTER COLUMN patient_id TYPE VARCHAR(36);
