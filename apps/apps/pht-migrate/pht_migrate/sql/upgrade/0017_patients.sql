ALTER TABLE patient_daily_profiles RENAME COLUMN id TO patient_id;
ALTER TABLE patient_daily_profiles DROP CONSTRAINT patient_daily_profiles_pkey;
ALTER TABLE patient_daily_profiles ADD COLUMN id UUID PRIMARY KEY DEFAULT gen_random_uuid();
ALTER TABLE patient_daily_profiles ALTER COLUMN id DROP DEFAULT;