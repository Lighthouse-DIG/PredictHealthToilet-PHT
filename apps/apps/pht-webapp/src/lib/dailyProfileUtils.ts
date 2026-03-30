import type { ActivityType, DemandLevel } from '@/types';
import type { SubmittedDailyFormData } from '@/components/patient/DailyProfileModal';
import { getDemandLevel } from '@/config/activityTypes';
import type { PatientDailyProfileFromApi } from '@/lib/api/patients';

/** Convert API daily profile to modal SubmittedDailyFormData (for practitioner view display + edit prefill) */
export function apiDailyProfileToSubmittedData(dp: PatientDailyProfileFromApi): SubmittedDailyFormData {
  const activityType = dp.activityType as ActivityType;
  const demandLevel = (dp.activityLevel + 1) as DemandLevel;
  const { mappingWarning } = getDemandLevel(activityType);
  return {
    activityType,
    demandLevel,
    mappingWarning,
    had_fever: dp.hadFever,
    had_vomiting_or_diarrhea: dp.hadDigestiveSymptoms,
    had_heavy_sweating: dp.hadSweating,
    had_dizziness: dp.dizziness,
    consumed_alcohol: dp.tookAlcohol,
    caffeine_level: dp.consumedCaffeine as 0 | 1 | 2,
    energy_level: dp.energyLevel as 0 | 1 | 2,
    submittedAt: new Date(dp.createdAt),
  };
}
