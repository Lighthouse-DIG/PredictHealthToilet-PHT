ALTER TABLE patient_daily_profiles DROP COLUMN id;
ALTER TABLE patient_daily_profiles RENAME COLUMN patient_id TO id;