SELECT 'This migration is not reversible' AS message;
-- ALTER TABLE dehydration_states ALTER COLUMN patient_id TYPE UUID USING patient_id::uuid;
-- ALTER TABLE dehydration_states ADD FOREIGN KEY (patient_id) REFERENCES personas(id) ON DELETE CASCADE;
