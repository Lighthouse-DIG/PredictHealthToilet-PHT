import { useState, useEffect } from 'react';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { 
  Droplets,
  Heart,
  Pill,
  Check,
  X,
  Pencil,
  Lock
} from 'lucide-react';
import { PatientHistoryForm } from '@/types';
import { toast } from 'sonner';
import { cn } from '@/lib/utils';
import { useLanguage } from '@/hooks/useLanguage';

interface MedicalHistoryModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  historyForm?: PatientHistoryForm;
  onSubmit: (form: Partial<PatientHistoryForm>) => Promise<void>;
}

interface YesNoQuestionProps {
  icon: React.ReactNode;
  label: string;
  helperText?: string;
  value: boolean | undefined;
  onChange?: (value: boolean) => void;
  disabled?: boolean;
}

function YesNoQuestion({ icon, label, helperText, value, onChange, disabled }: YesNoQuestionProps) {
  const { t } = useLanguage();
  
  return (
    <div className="space-y-4">
      <div className="flex items-start gap-3">
        <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-primary/10">
          {icon}
        </div>
        <div>
          <p className="text-lg font-medium leading-relaxed pt-1">{label}</p>
          {helperText && (
            <p className="text-sm text-muted-foreground mt-1">{helperText}</p>
          )}
        </div>
      </div>
      
      {disabled ? (
        <div className="flex justify-center">
          <div className={cn(
            "inline-flex items-center gap-2 rounded-xl px-6 py-3 text-lg font-semibold",
            value ? "bg-success/20 text-success" : "bg-muted text-muted-foreground"
          )}>
            {value ? (
              <>
                <Check className="h-5 w-5" />
                {t('common.yes')}
              </>
            ) : (
              <>
                <X className="h-5 w-5" />
                {t('common.no')}
              </>
            )}
          </div>
        </div>
      ) : (
        <div className="flex gap-4 justify-center">
          <button
            type="button"
            onClick={() => onChange?.(true)}
            className={cn(
              "flex-1 max-w-[140px] flex items-center justify-center gap-2 rounded-xl py-4 text-xl font-bold transition-all",
              value === true
                ? "bg-success text-success-foreground shadow-lg scale-105"
                : "bg-muted hover:bg-success/20 text-muted-foreground hover:text-success"
            )}
          >
            <Check className="h-6 w-6" />
            {t('common.yes')}
          </button>
          <button
            type="button"
            onClick={() => onChange?.(false)}
            className={cn(
              "flex-1 max-w-[140px] flex items-center justify-center gap-2 rounded-xl py-4 text-xl font-bold transition-all",
              value === false
                ? "bg-destructive/80 text-destructive-foreground shadow-lg scale-105"
                : "bg-muted hover:bg-destructive/20 text-muted-foreground hover:text-destructive"
            )}
          >
            <X className="h-6 w-6" />
            {t('common.no')}
          </button>
        </div>
      )}
    </div>
  );
}

export function MedicalHistoryModal({ open, onOpenChange, historyForm, onSubmit }: MedicalHistoryModalProps) {
  const { t, formatDate } = useLanguage();
  const [isEditing, setIsEditing] = useState(!historyForm?.completedAt);
  const [isSubmitting, setIsSubmitting] = useState(false);

  // Form state
  const [diabetic, setDiabetic] = useState<boolean | undefined>(historyForm?.diabetic);
  const [sglt2Inhibitor, setSglt2Inhibitor] = useState<boolean | undefined>(historyForm?.sglt2Inhibitor);
  const [hasHeartProblems, setHasHeartProblems] = useState<boolean | undefined>(historyForm?.hasHeartProblems);
  const [diuretics, setDiuretics] = useState<boolean | undefined>(historyForm?.diuretics);

  useEffect(() => {
    if (historyForm) {
      setDiabetic(historyForm.diabetic);
      setSglt2Inhibitor(historyForm.sglt2Inhibitor);
      setHasHeartProblems(historyForm.hasHeartProblems);
      setDiuretics(historyForm.diuretics);
      setIsEditing(!historyForm.completedAt);
    } else {
      setDiabetic(undefined);
      setSglt2Inhibitor(undefined);
      setHasHeartProblems(undefined);
      setDiuretics(undefined);
      setIsEditing(true);
    }
  }, [historyForm, open]);

  // Reset sglt2 when diabetic changes to false
  useEffect(() => {
    if (diabetic === false) {
      setSglt2Inhibitor(undefined);
    }
  }, [diabetic]);

  const isFormComplete = diabetic !== undefined && hasHeartProblems !== undefined && diuretics !== undefined && (diabetic === false || sglt2Inhibitor !== undefined);

  const handleSubmit = async () => {
    if (!isFormComplete) {
      toast.error(t('validation.selectOption'));
      return;
    }
    
    setIsSubmitting(true);
    try {
      await onSubmit({
        diabetic,
        sglt2Inhibitor: diabetic ? sglt2Inhibitor : false,
        hasHeartProblems,
        diuretics,
        completedAt: new Date(),
      });
      setIsEditing(false);
      toast.success(t('patient.medicalHistory.saved'));
    } catch (error) {
      toast.error(t('common.error'));
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleEdit = () => {
    setIsEditing(true);
  };

  const handleCancel = () => {
    if (historyForm) {
      setDiabetic(historyForm.diabetic);
      setSglt2Inhibitor(historyForm.sglt2Inhibitor);
      setHasHeartProblems(historyForm.hasHeartProblems);
      setDiuretics(historyForm.diuretics);
    }
    setIsEditing(false);
  };

  const isViewMode = historyForm?.completedAt && !isEditing;

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-lg max-h-[90vh] overflow-y-auto">
        <DialogHeader>
          <div className="flex items-center justify-between">
            <DialogTitle className="text-xl font-heading">
              {t('patient.medicalHistory.modalTitle')}
            </DialogTitle>
            {isViewMode && (
              <Button variant="outline" size="sm" onClick={handleEdit} className="gap-2">
                <Pencil className="h-4 w-4" />
                {t('patient.medicalHistory.editMode')}
              </Button>
            )}
          </div>
          <DialogDescription>
            {t('patient.medicalHistory.modalDescription')}
          </DialogDescription>
          {historyForm?.completedAt && (
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
              <Lock className="h-4 w-4" />
              {t('patient.medicalHistory.lastSaved', { date: formatDate(new Date(historyForm.completedAt)) })}
            </div>
          )}
        </DialogHeader>

        <div className="space-y-8 py-6">
          {/* Question 1: Diabetes */}
          <YesNoQuestion
            icon={<Droplets className="h-5 w-5 text-primary" />}
            label={t('patient.medicalHistory.questions.diabetes')}
            value={diabetic}
            onChange={setDiabetic}
            disabled={isViewMode}
          />

          {/* Question 2: SGLT2 Inhibitor (conditional on diabetic === true) */}
          {diabetic === true && (
            <YesNoQuestion
              icon={<Pill className="h-5 w-5 text-info" />}
              label={t('patient.medicalHistory.questions.sglt2Inhibitor')}
              value={sglt2Inhibitor}
              onChange={setSglt2Inhibitor}
              disabled={isViewMode}
            />
          )}

          {/* Question 3: Heart Problems */}
          <YesNoQuestion
            icon={<Heart className="h-5 w-5 text-destructive" />}
            label={t('patient.medicalHistory.questions.heartCondition')}
            value={hasHeartProblems}
            onChange={setHasHeartProblems}
            disabled={isViewMode}
          />

          {/* Question 4: Diuretics */}
          <YesNoQuestion
            icon={<Pill className="h-5 w-5 text-warning" />}
            label={t('patient.medicalHistory.questions.diuretics')}
            helperText={t('patient.medicalHistory.questions.diureticsHelper')}
            value={diuretics}
            onChange={setDiuretics}
            disabled={isViewMode}
          />

          {/* Action Buttons */}
          {isEditing && (
            <div className="flex gap-3 pt-4">
              <Button
                className="flex-1 gradient-primary text-lg py-6"
                onClick={handleSubmit}
                disabled={isSubmitting || !isFormComplete}
              >
                {isSubmitting ? t('common.loading') : t('patient.medicalHistory.saveChanges')}
              </Button>
              {historyForm?.completedAt && (
                <Button
                  variant="outline"
                  onClick={handleCancel}
                  disabled={isSubmitting}
                  className="py-6"
                >
                  {t('common.cancel')}
                </Button>
              )}
            </div>
          )}

          {isViewMode && (
            <div className="rounded-xl bg-success/10 p-4 text-center">
              <p className="text-success font-medium">
                ✓ {t('patient.medicalHistory.saved')}
              </p>
            </div>
          )}
        </div>
      </DialogContent>
    </Dialog>
  );
}
