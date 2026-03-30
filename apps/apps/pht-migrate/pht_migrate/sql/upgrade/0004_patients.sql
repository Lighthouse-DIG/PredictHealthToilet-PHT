CREATE TABLE patient_daily_profiles (
    id UUID PRIMARY KEY REFERENCES personas(id) ON DELETE CASCADE,
    -- patient_daily_profile_activity_type: 'none', 'walking_light', 'walking_long', 'strength_training', 'cardio_moderate', 'cardio_intense', 'sport_team', 'endurance', 'outdoor_work', 'swimming', 'hot_yoga_sauna', 'other'
    activity_type INTEGER NOT NULL CHECK (activity_type BETWEEN 0 AND 11),
    -- patient_daily_profile_demand_level_type: 'low', 'medium', 'high'
    activity_level INTEGER NOT NULL CHECK (activity_level BETWEEN 0 AND 2),
    had_fever BOOLEAN NOT NULL,
    had_digestive_symptoms BOOLEAN NOT NULL,
    had_sweating BOOLEAN NOT NULL,
    took_alcohol BOOLEAN NOT NULL,
    -- patient_daily_profile_demand_level_type: 'low', 'medium', 'high'
    consumed_caffeine INTEGER NOT NULL CHECK (consumed_caffeine BETWEEN 0 AND 2),
    dizziness BOOLEAN NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE TABLE patient_histories (
    id UUID PRIMARY KEY REFERENCES personas(id) ON DELETE CASCADE,
    is_diabetic BOOLEAN NOT NULL,
    has_heart_disease BOOLEAN NOT NULL,
    takes_sglt2_inhibitors BOOLEAN NOT NULL,
    takes_diuretics BOOLEAN NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL,
    deleted_at TIMESTAMP WITH TIME ZONE
);