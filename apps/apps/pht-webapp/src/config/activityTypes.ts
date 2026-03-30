import { ActivityType, DemandLevel } from '@/types';

/**
 * Canonical activity options with stable numeric enum values and i18n keys.
 * This is the SINGLE SOURCE OF TRUTH for activity types.
 * 
 * - `value`: Stable numeric enum value (0-11, used in payloads)
 * - `labelKey`: i18n translation key for display labels
 */
export const ACTIVITY_OPTIONS: { value: ActivityType; labelKey: string }[] = [
  { value: ActivityType.NONE, labelKey: 'activity.NONE' },
  { value: ActivityType.WALKING_LIGHT, labelKey: 'activity.WALKING_LIGHT' },
  { value: ActivityType.WALKING_LONG, labelKey: 'activity.WALKING_LONG' },
  { value: ActivityType.STRENGTH_TRAINING, labelKey: 'activity.STRENGTH_TRAINING' },
  { value: ActivityType.CARDIO_MODERATE, labelKey: 'activity.CARDIO_MODERATE' },
  { value: ActivityType.CARDIO_INTENSE, labelKey: 'activity.CARDIO_INTENSE' },
  { value: ActivityType.SPORT_TEAM, labelKey: 'activity.SPORT_TEAM' },
  { value: ActivityType.ENDURANCE, labelKey: 'activity.ENDURANCE' },
  { value: ActivityType.OUTDOOR_WORK, labelKey: 'activity.OUTDOOR_WORK' },
  { value: ActivityType.SWIMMING, labelKey: 'activity.SWIMMING' },
  { value: ActivityType.HOT_YOGA_SAUNA, labelKey: 'activity.HOT_YOGA_SAUNA' },
  { value: ActivityType.OTHER, labelKey: 'activity.OTHER' },
];

/**
 * Canonical mapping from ActivityType (numeric) to DemandLevel.
 * This is BACKEND-ONLY and should NEVER be displayed in the UI.
 * 
 * Keyed by numeric enum values (0-11).
 */
export const ACTIVITY_TO_DEMAND: Record<ActivityType, DemandLevel> = {
  [ActivityType.NONE]: DemandLevel.LOW,           // 0 → LOW
  [ActivityType.WALKING_LIGHT]: DemandLevel.LOW,  // 1 → LOW
  [ActivityType.WALKING_LONG]: DemandLevel.MED,   // 2 → MED
  [ActivityType.STRENGTH_TRAINING]: DemandLevel.MED, // 3 → MED
  [ActivityType.CARDIO_MODERATE]: DemandLevel.MED,   // 4 → MED
  [ActivityType.CARDIO_INTENSE]: DemandLevel.HIGH,   // 5 → HIGH
  [ActivityType.SPORT_TEAM]: DemandLevel.HIGH,       // 6 → HIGH
  [ActivityType.ENDURANCE]: DemandLevel.HIGH,        // 7 → HIGH
  [ActivityType.OUTDOOR_WORK]: DemandLevel.HIGH,     // 8 → HIGH
  [ActivityType.SWIMMING]: DemandLevel.MED,          // 9 → MED
  [ActivityType.HOT_YOGA_SAUNA]: DemandLevel.HIGH,   // 10 → HIGH
  [ActivityType.OTHER]: DemandLevel.MED,             // 11 → MED
};

/**
 * Safely get demand level for an activity type with fallback and warning.
 * Returns demand level and a warning flag if mapping was missing.
 */
export function getDemandLevel(activityType: ActivityType): { demandLevel: DemandLevel; mappingWarning: boolean } {
  const demandLevel = ACTIVITY_TO_DEMAND[activityType];
  
  if (demandLevel === undefined) {
    console.warn(`[Activity Config] Missing demand level mapping for activity type: ${activityType}. Defaulting to MED.`);
    return { demandLevel: DemandLevel.MED, mappingWarning: true };
  }
  
  return { demandLevel, mappingWarning: false };
}

/**
 * Get the label key for an activity type value.
 * Useful for displaying the translated label for a numeric activity type.
 */
export function getActivityLabelKey(activityType: ActivityType): string {
  const option = ACTIVITY_OPTIONS.find(opt => opt.value === activityType);
  return option?.labelKey ?? 'activity.OTHER';
}

/**
 * Validate that all activity options have corresponding demand mappings.
 * Call this in development to catch configuration errors early.
 */
export function validateActivityConfig(): void {
  const missingMappings: number[] = [];
  
  for (const option of ACTIVITY_OPTIONS) {
    if (ACTIVITY_TO_DEMAND[option.value] === undefined) {
      missingMappings.push(option.value);
    }
  }
  
  if (missingMappings.length > 0) {
    console.warn(
      `[Activity Config] Missing demand level mappings for activity types: ${missingMappings.join(', ')}. ` +
      `These will default to MED demand level.`
    );
  }
  
  // Verify all numeric values 0-11 have mappings
  for (let i = 0; i <= 11; i++) {
    if (ACTIVITY_TO_DEMAND[i as ActivityType] === undefined) {
      console.warn(`[Activity Config] Missing mapping for numeric activity type ${i}`);
    }
  }
}

// Run validation in development mode
if (import.meta.env.DEV) {
  validateActivityConfig();
}
