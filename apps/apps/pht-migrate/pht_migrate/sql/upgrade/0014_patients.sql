ALTER TABLE patient_daily_profiles ADD COLUMN energy_level INTEGER NOT NULL CHECK (energy_level BETWEEN 0 AND 2) DEFAULT 1;
ALTER TABLE patient_daily_profiles ALTER COLUMN energy_level DROP DEFAULT;
