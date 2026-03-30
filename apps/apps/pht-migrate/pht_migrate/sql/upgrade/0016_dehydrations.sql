ALTER TABLE dehydration_states DROP CONSTRAINT dehydration_states_patient_id_fkey;
ALTER TABLE dehydration_states ALTER COLUMN patient_id TYPE VARCHAR(36);
