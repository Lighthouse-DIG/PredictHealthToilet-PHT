import { useState, useEffect } from 'react';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import {
  AlertDialog,
  AlertDialogAction,
  AlertDialogCancel,
  AlertDialogContent,
  AlertDialogDescription,
  AlertDialogFooter,
  AlertDialogHeader,
  AlertDialogTitle,
} from '@/components/ui/alert-dialog';
import { Button } from '@/components/ui/button';
import { Label } from '@/components/ui/label';
import { DailyProfileForm, ActivityType, DemandLevel } from '@/types';
import { ACTIVITY_OPTIONS, getDemandLevel } from '@/config/activityTypes';
import { toast } from 'sonner';
import { Check, ChevronRight, ChevronLeft, Activity, Thermometer, AlertTriangle, Droplets, Wine, Lock, Eye, Coffee, CircleDot, Zap } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';
import { useAuth } from '@/contexts/AuthContext';
import { PatientService } from '@/lib/api/patients';

// Caffeine level numeric enum
export type CaffeineLevel = 0 | 1 | 2;

// Energy level numeric enum
export type EnergyLevel = 0 | 1 | 2;

// Submitted form data interface for read-only view
export interface SubmittedDailyFormData {
  activityType: ActivityType;
  demandLevel: DemandLevel;
  mappingWarning: boolean;
  had_fever: boolean;
  had_vomiting_or_diarrhea: boolean;
  had_heavy_sweating: boolean;
  had_dizziness: boolean;
  consumed_alcohol: boolean;
  caffeine_level: CaffeineLevel;
  energy_level: EnergyLevel;
  submittedAt: Date;
}

interface DailyProfileModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  completed: boolean;
  submittedData?: SubmittedDailyFormData;
  patientId?: string;
  allowUpdate?: boolean;
  existingDailyProfileId?: string;
  onSubmit: (form: Partial<DailyProfileForm>, formData: SubmittedDailyFormData) => void;
}

export function DailyProfileModal({ open, onOpenChange, completed, submittedData, patientId, allowUpdate, existingDailyProfileId, onSubmit }: DailyProfileModalProps) {
  const { t, formatDate } = useLanguage();
  const { token } = useAuth();
  const [currentStep, setCurrentStep] = useState(0);
  const [selectedActivity, setSelectedActivity] = useState<ActivityType | null>(null);
  const [hadFever, setHadFever] = useState<boolean | null>(null);
  const [hadVomitingOrDiarrhea, setHadVomitingOrDiarrhea] = useState<boolean | null>(null);
  const [hadHeavySweating, setHadHeavySweating] = useState<boolean | null>(null);
  const [hadDizziness, setHadDizziness] = useState<boolean | null>(null);
  const [consumedAlcohol, setConsumedAlcohol] = useState<boolean | null>(null);
  
  const [caffeineLevel, setCaffeineLevel] = useState<CaffeineLevel | null>(null);
  const [energyLevel, setEnergyLevel] = useState<EnergyLevel | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [showConfirmDialog, setShowConfirmDialog] = useState(false);
  /** When true, practitioner is editing an existing daily profile (show step form instead of read-only) */
  const [isEditMode, setIsEditMode] = useState(false);

  // Steps: Activity, Fever, Vomiting, Sweating, Dizziness, Alcohol, Caffeine, Energy, Review
  const totalSteps = 9;

  const canProceed = () => {
    switch (currentStep) {
      case 0: return selectedActivity !== null;
      case 1: return hadFever !== null;
      case 2: return hadVomitingOrDiarrhea !== null;
      case 3: return hadHeavySweating !== null;
      case 4: return hadDizziness !== null;
      case 5: return consumedAlcohol !== null;
      case 6: return caffeineLevel !== null;
      case 7: return energyLevel !== null;
      case 8: return true; // Review step
      default: return false;
    }
  };

  const handleNext = () => {
    if (currentStep < totalSteps - 1) {
      setCurrentStep(prev => prev + 1);
    }
  };

  const handleBack = () => {
    if (currentStep > 0) {
      setCurrentStep(prev => prev - 1);
    }
  };

  const handleSubmitClick = () => {
    setShowConfirmDialog(true);
  };

  const handleConfirmedSubmit = async () => {
    setShowConfirmDialog(false);
    setIsSubmitting(true);

    const symptoms: string[] = [];
    if (hadFever) symptoms.push('Fever');
    if (hadVomitingOrDiarrhea) symptoms.push('Vomiting or diarrhea');
    if (hadHeavySweating) symptoms.push('Heavy sweating');
    if (hadDizziness) symptoms.push('Dizziness');

    // Get demand level from canonical mapping (backend-only)
    const { demandLevel, mappingWarning } = getDemandLevel(selectedActivity!);

    const activityLevelMap: Record<DemandLevel, 'sedentary' | 'light' | 'moderate' | 'active'> = {
      [DemandLevel.LOW]: 'sedentary',
      [DemandLevel.MED]: 'moderate',
      [DemandLevel.HIGH]: 'active',
    };

    const formData: SubmittedDailyFormData = {
      activityType: selectedActivity!,
      demandLevel,
      mappingWarning,
      had_fever: hadFever!,
      had_vomiting_or_diarrhea: hadVomitingOrDiarrhea!,
      had_heavy_sweating: hadHeavySweating!,
      had_dizziness: hadDizziness!,
      consumed_alcohol: consumedAlcohol!,
      caffeine_level: caffeineLevel!,
      energy_level: energyLevel!,
      submittedAt: new Date(),
    };

    const localForm: Partial<DailyProfileForm> = {
      symptoms,
      activityLevel: activityLevelMap[demandLevel],
      activityType: selectedActivity ?? undefined,
      demandLevel: demandLevel ?? undefined,
      completed: true,
    };

    const activityLevelForApi = demandLevel - 1;
    const payload = {
      id: existingDailyProfileId ?? crypto.randomUUID(),
      activityType: selectedActivity!,
      activityLevel: activityLevelForApi,
      hadFever: hadFever!,
      hadDigestiveSymptoms: hadVomitingOrDiarrhea!,
      hadSweating: hadHeavySweating!,
      tookAlcohol: consumedAlcohol!,
      consumedCaffeine: caffeineLevel!,
      dizziness: hadDizziness!,
      energyLevel: energyLevel!,
    };

    try {
      if (existingDailyProfileId) {
        await PatientService.updateDailyProfile(patientId, payload, token);
      } else {
        await PatientService.completeDailyProfile(patientId, payload, token);
      }

      onSubmit(localForm, formData);
      toast.success(t('common.success'));
      setCurrentStep(0);
      onOpenChange(false);
    } catch (error) {
      console.error('Error submitting daily profile:', error);
      toast.error(t('common.error'));
    } finally {
      setIsSubmitting(false);
    }
  };

  const resetForm = () => {
    setCurrentStep(0);
    setSelectedActivity(null);
    setHadFever(null);
    setHadVomitingOrDiarrhea(null);
    setHadHeavySweating(null);
    setHadDizziness(null);
    setConsumedAlcohol(null);
    setCaffeineLevel(null);
    setEnergyLevel(null);
    setIsEditMode(false);
  };

  // Pre-fill form when practitioner opens "Edit" on an existing daily profile
  useEffect(() => {
    if (!open || !isEditMode || !submittedData) return;
    setSelectedActivity(submittedData.activityType);
    setHadFever(submittedData.had_fever);
    setHadVomitingOrDiarrhea(submittedData.had_vomiting_or_diarrhea);
    setHadHeavySweating(submittedData.had_heavy_sweating);
    setHadDizziness(submittedData.had_dizziness);
    setConsumedAlcohol(submittedData.consumed_alcohol);
    setCaffeineLevel(submittedData.caffeine_level);
    setEnergyLevel(submittedData.energy_level);
  }, [open, isEditMode, submittedData]);

  // Get localized activity label from stable enum value
  const getActivityLabel = (activityType?: ActivityType) => {
    const typeToUse = activityType ?? selectedActivity;
    if (!typeToUse) return t('common.noData');
    const option = ACTIVITY_OPTIONS.find(opt => opt.value === typeToUse);
    return option ? t(option.labelKey) : typeToUse;
  };

  const getBooleanLabel = (value: boolean | null | undefined) => {
    if (value === null || value === undefined) return t('common.noData');
    return value ? t('common.yes') : t('common.no');
  };

  const getCaffeineLevelLabel = (value: CaffeineLevel | null | undefined) => {
    if (value === null || value === undefined) return t('common.noData');
    switch (value) {
      case 0: return t('patient.dailyProfile.questions.caffeine.options.none');
      case 1: return t('patient.dailyProfile.questions.caffeine.options.low');
      case 2: return t('patient.dailyProfile.questions.caffeine.options.high');
      default: return t('common.noData');
    }
  };

  const getEnergyLevelLabel = (value: EnergyLevel | null | undefined) => {
    if (value === null || value === undefined) return t('common.noData');
    switch (value) {
      case 0: return t('patient.dailyProfile.questions.energy.options.low');
      case 1: return t('patient.dailyProfile.questions.energy.options.normal');
      case 2: return t('patient.dailyProfile.questions.energy.options.high');
      default: return t('common.noData');
    }
  };

  // Determine if current step is the review step
  const isReviewStep = currentStep === 8;

  // Read-only view when form is completed and not editing (practitioner can switch to edit mode)
  if (completed && !isEditMode) {
    return (
      <Dialog open={open} onOpenChange={(openState) => { if (!openState) setIsEditMode(false); onOpenChange(openState); }}>
        <DialogContent className="sm:max-w-xl max-h-[90vh] overflow-y-auto">
          <DialogHeader>
            <DialogTitle className="text-2xl font-bold text-center flex items-center justify-center gap-2">
              <Eye className="h-6 w-6 text-primary" />
              {t('patient.dailyProfile.todaysProfile')}
            </DialogTitle>
            <DialogDescription className="sr-only">
              {t('patient.dailyProfile.lockedMessage')}
            </DialogDescription>
            <p className="text-center text-muted-foreground mt-2">
              {t('patient.dailyProfile.submittedAt')} {submittedData?.submittedAt ? formatDate(submittedData.submittedAt, 'HH:mm') : ''}
            </p>
          </DialogHeader>
          
          <div className="py-6">
            <div className="flex items-center gap-2 mb-4 p-3 rounded-lg bg-muted/50 border border-border">
              <Lock className="h-5 w-5 text-muted-foreground" />
              <p className="text-sm text-muted-foreground">
                {t('patient.dailyProfile.lockedMessage')}
              </p>
            </div>

            {submittedData ? (
              <div className="space-y-3">
                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <Activity className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.activity')}</p>
                    <p className="text-lg font-semibold">{getActivityLabel(submittedData.activityType)}</p>
                  </div>
                </div>

                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <Thermometer className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.fever')}</p>
                    <p className="text-lg font-semibold">{getBooleanLabel(submittedData.had_fever)}</p>
                  </div>
                </div>

                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <AlertTriangle className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.vomiting')}</p>
                    <p className="text-lg font-semibold">{getBooleanLabel(submittedData.had_vomiting_or_diarrhea)}</p>
                  </div>
                </div>

                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <Droplets className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.sweating')}</p>
                    <p className="text-lg font-semibold">{getBooleanLabel(submittedData.had_heavy_sweating)}</p>
                  </div>
                </div>

                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <CircleDot className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.dizziness')}</p>
                    <p className="text-lg font-semibold">{getBooleanLabel(submittedData.had_dizziness)}</p>
                  </div>
                </div>

                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <Wine className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.alcohol')}</p>
                    <p className="text-lg font-semibold">{getBooleanLabel(submittedData.consumed_alcohol)}</p>
                  </div>
                </div>


                {/* Caffeine Level */}
                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <Coffee className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.caffeine')}</p>
                    <p className="text-lg font-semibold">{getCaffeineLevelLabel(submittedData.caffeine_level)}</p>
                  </div>
                </div>

                {/* Energy Level */}
                <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                    <Zap className="h-5 w-5 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.energy')}</p>
                    <p className="text-lg font-semibold">{getEnergyLevelLabel(submittedData.energy_level)}</p>
                  </div>
                </div>
              </div>
            ) : (
              <div className="flex flex-col items-center gap-6 py-8">
                <div className="flex h-20 w-20 items-center justify-center rounded-full bg-success/20">
                  <Check className="h-10 w-10 text-success" />
                </div>
                <p className="text-center text-xl text-muted-foreground">
                  {t('patient.dailyProfile.completed')}
                </p>
              </div>
            )}
          </div>

          <div className="flex gap-4 pt-4 border-t">
            {allowUpdate && (
              <Button
                variant="default"
                size="lg"
                className="flex-1 text-lg h-14"
                onClick={() => setIsEditMode(true)}
              >
                {t('common.edit')}
              </Button>
            )}
            <Button 
              variant="outline" 
              size="lg"
              className="flex-1 text-lg h-14"
              onClick={() => onOpenChange(false)}
            >
              {t('common.close')}
            </Button>
          </div>
        </DialogContent>
      </Dialog>
    );
  }

  return (
    <>
      <Dialog open={open} onOpenChange={(open) => {
        if (!open) resetForm();
        onOpenChange(open);
      }}>
        <DialogContent className="sm:max-w-xl max-h-[90vh] overflow-y-auto">
          <DialogHeader className="pb-2">
            <DialogTitle className="text-2xl font-bold text-center">
              {isReviewStep ? t('patient.dailyProfile.review') : t('patient.dailyProfile.modalTitle')}
            </DialogTitle>
            <DialogDescription className="sr-only">
              {isReviewStep
                ? t('patient.dailyProfile.confirmDescription')
                : t('patient.dailyProfile.step', { current: currentStep + 1, total: totalSteps - 1 })}
            </DialogDescription>
            <p className="text-center text-lg text-muted-foreground mt-2">
              {isReviewStep ? '' : t('patient.dailyProfile.step', { current: currentStep + 1, total: totalSteps - 1 })}
            </p>
            <div className="w-full bg-muted rounded-full h-3 mt-4">
              <div 
                className="bg-gradient-to-r from-primary to-accent h-3 rounded-full transition-all duration-300"
                style={{ width: `${((currentStep + 1) / totalSteps) * 100}%` }}
              />
            </div>
          </DialogHeader>

          <div className="py-6 min-h-[320px]">
            {/* Step 1: Physical Activity - Uses stable enum values */}
            {currentStep === 0 && (
              <div className="space-y-6">
                <Label className="text-xl font-semibold leading-relaxed block">
                  {t('patient.dailyProfile.questions.activity.title')}
                </Label>
                <div className="space-y-3 mt-6 max-h-[40vh] overflow-y-auto pr-2">
                  {ACTIVITY_OPTIONS.map((activity) => (
                    <button
                      key={activity.value}
                      onClick={() => setSelectedActivity(activity.value)}
                      className={`w-full p-4 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        selectedActivity === activity.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        selectedActivity === activity.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {selectedActivity === activity.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{t(activity.labelKey)}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Step 2: Fever */}
            {currentStep === 1 && (
              <div className="space-y-6">
                <div>
                  <Label className="text-xl font-semibold leading-relaxed block">
                    {t('patient.dailyProfile.questions.fever.title')}
                  </Label>
                  <p className="text-sm text-muted-foreground mt-1">
                    {t('patient.dailyProfile.questions.fever.helper')}
                  </p>
                </div>
                <div className="space-y-4 mt-6">
                  {[
                    { value: true, label: t('common.yes') },
                    { value: false, label: t('common.no') },
                  ].map((option) => (
                    <button
                      key={String(option.value)}
                      onClick={() => setHadFever(option.value)}
                      className={`w-full p-5 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        hadFever === option.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        hadFever === option.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {hadFever === option.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Step 3: Vomiting or Diarrhea */}
            {currentStep === 2 && (
              <div className="space-y-6">
                <Label className="text-xl font-semibold leading-relaxed block">
                  {t('patient.dailyProfile.questions.vomiting.title')}
                </Label>
                <div className="space-y-4 mt-6">
                  {[
                    { value: true, label: t('common.yes') },
                    { value: false, label: t('common.no') },
                  ].map((option) => (
                    <button
                      key={String(option.value)}
                      onClick={() => setHadVomitingOrDiarrhea(option.value)}
                      className={`w-full p-5 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        hadVomitingOrDiarrhea === option.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        hadVomitingOrDiarrhea === option.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {hadVomitingOrDiarrhea === option.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Step 4: Heavy Sweating */}
            {currentStep === 3 && (
              <div className="space-y-6">
                <div>
                  <Label className="text-xl font-semibold leading-relaxed block">
                    {t('patient.dailyProfile.questions.sweating.title')}
                  </Label>
                  <p className="text-sm text-muted-foreground mt-1">
                    {t('patient.dailyProfile.questions.sweating.helper')}
                  </p>
                </div>
                <div className="space-y-4 mt-6">
                  {[
                    { value: true, label: t('common.yes') },
                    { value: false, label: t('common.no') },
                  ].map((option) => (
                    <button
                      key={String(option.value)}
                      onClick={() => setHadHeavySweating(option.value)}
                      className={`w-full p-5 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        hadHeavySweating === option.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        hadHeavySweating === option.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {hadHeavySweating === option.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Step 5: Dizziness */}
            {currentStep === 4 && (
              <div className="space-y-6">
                <Label className="text-xl font-semibold leading-relaxed block">
                  {t('patient.dailyProfile.questions.dizziness.title')}
                </Label>
                <div className="space-y-4 mt-6">
                  {[
                    { value: true, label: t('common.yes') },
                    { value: false, label: t('common.no') },
                  ].map((option) => (
                    <button
                      key={String(option.value)}
                      onClick={() => setHadDizziness(option.value)}
                      className={`w-full p-5 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        hadDizziness === option.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        hadDizziness === option.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {hadDizziness === option.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Step 6: Alcohol */}
            {currentStep === 5 && (
              <div className="space-y-6">
                <Label className="text-xl font-semibold leading-relaxed block">
                  {t('patient.dailyProfile.questions.alcohol.title')}
                </Label>
                <div className="space-y-4 mt-6">
                  {[
                    { value: true, label: t('common.yes') },
                    { value: false, label: t('common.no') },
                  ].map((option) => (
                    <button
                      key={String(option.value)}
                      onClick={() => setConsumedAlcohol(option.value)}
                      className={`w-full p-5 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        consumedAlcohol === option.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        consumedAlcohol === option.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {consumedAlcohol === option.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Step 7: Caffeine Level */}
            {currentStep === 6 && (
              <div className="space-y-6">
                <Label className="text-xl font-semibold leading-relaxed block">
                  {t('patient.dailyProfile.questions.caffeine.title')}
                </Label>
                <div className="space-y-4 mt-6">
                  {[
                    { value: 0 as CaffeineLevel, labelKey: 'patient.dailyProfile.questions.caffeine.options.none' },
                    { value: 1 as CaffeineLevel, labelKey: 'patient.dailyProfile.questions.caffeine.options.low' },
                    { value: 2 as CaffeineLevel, labelKey: 'patient.dailyProfile.questions.caffeine.options.high' },
                  ].map((option) => (
                    <button
                      key={option.value}
                      onClick={() => setCaffeineLevel(option.value)}
                      className={`w-full p-5 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        caffeineLevel === option.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        caffeineLevel === option.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {caffeineLevel === option.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{t(option.labelKey)}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Step 8: Energy Level */}
            {currentStep === 7 && (
              <div className="space-y-6">
                <div>
                  <Label className="text-xl font-semibold leading-relaxed block">
                    {t('patient.dailyProfile.questions.energy.title')}
                  </Label>
                  <p className="text-sm text-muted-foreground mt-1">
                    {t('patient.dailyProfile.questions.energy.helper')}
                  </p>
                </div>
                <div className="space-y-4 mt-6">
                  {[
                    { value: 0 as EnergyLevel, labelKey: 'patient.dailyProfile.questions.energy.options.low' },
                    { value: 1 as EnergyLevel, labelKey: 'patient.dailyProfile.questions.energy.options.normal' },
                    { value: 2 as EnergyLevel, labelKey: 'patient.dailyProfile.questions.energy.options.high' },
                  ].map((option) => (
                    <button
                      key={option.value}
                      onClick={() => setEnergyLevel(option.value)}
                      className={`w-full p-5 rounded-xl border-2 text-left text-lg font-medium transition-all flex items-center gap-4 ${
                        energyLevel === option.value
                          ? 'border-primary bg-primary/10 text-primary'
                          : 'border-border bg-card hover:border-primary/50 hover:bg-muted/50'
                      }`}
                    >
                      <div className={`w-7 h-7 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${
                        energyLevel === option.value
                          ? 'border-primary bg-primary'
                          : 'border-muted-foreground'
                      }`}>
                        {energyLevel === option.value && (
                          <Check className="h-4 w-4 text-primary-foreground" />
                        )}
                      </div>
                      <span className="flex-1">{t(option.labelKey)}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Review Step */}
            {isReviewStep && (
              <div className="space-y-4">
                <div className="space-y-3">
                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <Activity className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.activity')}</p>
                      <p className="text-lg font-semibold">{getActivityLabel()}</p>
                    </div>
                  </div>

                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <Thermometer className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.fever')}</p>
                      <p className="text-lg font-semibold">{getBooleanLabel(hadFever)}</p>
                    </div>
                  </div>

                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <AlertTriangle className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.vomiting')}</p>
                      <p className="text-lg font-semibold">{getBooleanLabel(hadVomitingOrDiarrhea)}</p>
                    </div>
                  </div>

                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <Droplets className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.sweating')}</p>
                      <p className="text-lg font-semibold">{getBooleanLabel(hadHeavySweating)}</p>
                    </div>
                  </div>

                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <CircleDot className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.dizziness')}</p>
                      <p className="text-lg font-semibold">{getBooleanLabel(hadDizziness)}</p>
                    </div>
                  </div>

                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <Wine className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.alcohol')}</p>
                      <p className="text-lg font-semibold">{getBooleanLabel(consumedAlcohol)}</p>
                    </div>
                  </div>


                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <Coffee className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.caffeine')}</p>
                      <p className="text-lg font-semibold">{getCaffeineLevelLabel(caffeineLevel)}</p>
                    </div>
                  </div>

                  <div className="flex items-start gap-4 p-4 rounded-xl bg-muted/50 border border-border">
                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/20">
                      <Zap className="h-5 w-5 text-primary" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-muted-foreground">{t('patient.dailyProfile.summary.energy')}</p>
                      <p className="text-lg font-semibold">{getEnergyLevelLabel(energyLevel)}</p>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Navigation */}
          <div className="flex gap-4 pt-4 border-t">
            {currentStep > 0 && (
              <Button 
                variant="outline" 
                size="lg"
                className="flex-1 text-lg h-14"
                onClick={handleBack}
              >
                <ChevronLeft className="mr-2 h-5 w-5" />
                {t('common.back')}
              </Button>
            )}
            
            {currentStep < totalSteps - 1 ? (
              <Button 
                size="lg"
                className="flex-1 text-lg h-14 gradient-primary"
                onClick={handleNext}
                disabled={!canProceed()}
              >
                {t('common.next')}
                <ChevronRight className="ml-2 h-5 w-5" />
              </Button>
            ) : (
              <Button 
                size="lg"
                className="flex-1 text-lg h-14 gradient-primary"
                onClick={handleSubmitClick}
                disabled={isSubmitting}
              >
                {isSubmitting ? t('common.loading') : t('common.submit')}
              </Button>
            )}
          </div>
        </DialogContent>
      </Dialog>

      {/* Confirmation Dialog */}
      <AlertDialog open={showConfirmDialog} onOpenChange={setShowConfirmDialog}>
        <AlertDialogContent>
          <AlertDialogHeader>
            <AlertDialogTitle className="text-xl">{t('patient.dailyProfile.confirmTitle')}</AlertDialogTitle>
            <AlertDialogDescription className="text-base">
              {t('patient.dailyProfile.confirmDescription')}
            </AlertDialogDescription>
          </AlertDialogHeader>
          <AlertDialogFooter>
            <AlertDialogCancel className="text-base">{t('common.cancel')}</AlertDialogCancel>
            <AlertDialogAction onClick={handleConfirmedSubmit} className="text-base gradient-primary">
              {t('patient.dailyProfile.confirmSubmit')}
            </AlertDialogAction>
          </AlertDialogFooter>
        </AlertDialogContent>
      </AlertDialog>
    </>
  );
}
