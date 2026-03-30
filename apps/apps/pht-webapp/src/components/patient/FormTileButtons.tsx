import { useState } from 'react';
import { AlertCircle, Eye, Check, FileText, ChevronRight } from 'lucide-react';
import { DailyProfileModal, SubmittedDailyFormData } from './DailyProfileModal';
import { MedicalHistoryModal } from './MedicalHistoryModal';
import { DailyProfileForm, PatientHistoryForm } from '@/types';
import { useLanguage } from '@/hooks/useLanguage';

interface FormTileButtonsProps {
  dailyFormCompleted: boolean;
  medicalHistory?: PatientHistoryForm;
  patientId?: string;
  allowDailyProfileUpdate?: boolean;
  dailyProfileId?: string;
  submittedDailyDataInitial?: SubmittedDailyFormData;
  onMedicalHistorySubmit: (form: Partial<PatientHistoryForm>) => Promise<void>;
  onDailyFormSubmit: (form: Partial<DailyProfileForm>, formData: SubmittedDailyFormData) => void;
  compact?: boolean;
}

export function FormTileButtons({
  dailyFormCompleted,
  medicalHistory,
  patientId,
  allowDailyProfileUpdate,
  dailyProfileId,
  submittedDailyDataInitial,
  onMedicalHistorySubmit,
  onDailyFormSubmit,
  compact = false,
}: FormTileButtonsProps) {
  const { t, formatDate } = useLanguage();
  const [dailyModalOpen, setDailyModalOpen] = useState(false);
  const [historyModalOpen, setHistoryModalOpen] = useState(false);
  const [submittedDailyData, setSubmittedDailyData] = useState<SubmittedDailyFormData | undefined>(undefined);
  const submittedDataForModal = submittedDailyDataInitial ?? submittedDailyData;

  const handleDailyFormSubmit = (form: Partial<DailyProfileForm>, formData: SubmittedDailyFormData) => {
    setSubmittedDailyData(formData);
    onDailyFormSubmit(form, formData);
  };

  return (
    <>
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {/* Daily Profile Tile */}
        <button
          className={`group relative h-auto ${compact ? 'p-3' : 'p-5'} flex items-center ${compact ? 'gap-3' : 'gap-4'} justify-start text-left rounded-2xl border-2 transition-all duration-300 shadow-md hover:shadow-lg hover:scale-[1.02] ${
            dailyFormCompleted 
              ? 'border-success/50 bg-gradient-to-br from-success/20 via-success/10 to-accent/10' 
              : 'border-destructive/50 bg-gradient-to-br from-destructive/15 via-warning/20 to-accent/10'
          }`}
          onClick={() => setDailyModalOpen(true)}
        >
          <div className={`flex ${compact ? 'h-10 w-10' : 'h-14 w-14'} shrink-0 items-center justify-center rounded-xl shadow-sm ${
            dailyFormCompleted 
              ? 'bg-success/30' 
              : 'bg-gradient-to-br from-destructive to-warning'
          }`}>
            {dailyFormCompleted ? (
              <Eye className={`${compact ? 'h-5 w-5' : 'h-7 w-7'} text-success`} />
            ) : (
              <AlertCircle className={`${compact ? 'h-5 w-5' : 'h-7 w-7'} text-destructive-foreground`} />
            )}
          </div>
          <div className="flex-1 min-w-0">
            <h3 className={`font-heading font-bold ${compact ? 'text-sm' : 'text-lg'} ${dailyFormCompleted ? 'text-success' : 'text-foreground'}`}>
              {t('patient.dailyProfile.title')}
            </h3>
            {dailyFormCompleted ? (
              <p className={`${compact ? 'text-xs' : 'text-sm'} flex items-center gap-1.5 text-primary font-medium underline-offset-2 hover:underline cursor-pointer`}>
                <span>✓</span>
                <span>{t('patient.dailyProfile.completed')}</span>
                <ChevronRight className={`${compact ? 'h-3.5 w-3.5' : 'h-4 w-4'} shrink-0`} />
              </p>
            ) : (
              <p className={`${compact ? 'text-xs' : 'text-sm'} text-destructive font-medium`}>
                {`⚠ ${t('patient.dailyProfile.notCompleted')}`}
              </p>
            )}
          </div>
          {!dailyFormCompleted && (
            <div className="absolute top-2 right-2">
              <span className={`flex ${compact ? 'h-2 w-2' : 'h-3 w-3'}`}>
                <span className={`animate-ping absolute inline-flex h-full w-full rounded-full bg-destructive opacity-75`}></span>
                <span className={`relative inline-flex rounded-full ${compact ? 'h-2 w-2' : 'h-3 w-3'} bg-destructive`}></span>
              </span>
            </div>
          )}
        </button>

        {/* Medical History Tile */}
        <button
          className={`group relative h-auto ${compact ? 'p-3' : 'p-5'} flex items-center ${compact ? 'gap-3' : 'gap-4'} justify-start text-left rounded-2xl border-2 transition-all duration-300 shadow-md hover:shadow-lg hover:scale-[1.02] ${
            medicalHistory?.completedAt 
              ? 'border-primary/30 bg-gradient-to-br from-accent/20 via-secondary/20 to-primary/10' 
              : 'border-secondary bg-gradient-to-br from-accent/40 via-secondary/40 to-primary/20'
          }`}
          onClick={() => setHistoryModalOpen(true)}
        >
          <div className={`flex ${compact ? 'h-10 w-10' : 'h-14 w-14'} shrink-0 items-center justify-center rounded-xl shadow-sm ${
            medicalHistory?.completedAt 
              ? 'bg-accent/40' 
              : 'bg-gradient-to-br from-secondary to-accent'
          }`}>
            {medicalHistory?.completedAt ? (
              <Check className={`${compact ? 'h-5 w-5' : 'h-7 w-7'} text-primary`} />
            ) : (
              <FileText className={`${compact ? 'h-5 w-5' : 'h-7 w-7'} text-foreground`} />
            )}
          </div>
          <div className="flex-1 min-w-0">
            <h3 className={`font-heading font-bold ${compact ? 'text-sm' : 'text-lg'} ${medicalHistory?.completedAt ? 'text-primary' : 'text-foreground'}`}>
              {t('patient.medicalHistory.title')}
            </h3>
            <p className={`${compact ? 'text-xs' : 'text-sm'} text-muted-foreground`}>
              {medicalHistory?.completedAt 
                ? `✓ ${t('patient.medicalHistory.updated', { date: formatDate(new Date(medicalHistory.completedAt)) })}` 
                : t('patient.medicalHistory.tapToComplete')}
            </p>
          </div>
          {!medicalHistory?.completedAt && (
            <div className="absolute top-2 right-2">
              <span className={`flex ${compact ? 'h-2 w-2' : 'h-3 w-3'}`}>
                <span className={`animate-ping absolute inline-flex h-full w-full rounded-full bg-secondary opacity-75`}></span>
                <span className={`relative inline-flex rounded-full ${compact ? 'h-2 w-2' : 'h-3 w-3'} bg-secondary`}></span>
              </span>
            </div>
          )}
        </button>
      </div>

      {/* Modals */}
      <DailyProfileModal
        open={dailyModalOpen}
        onOpenChange={setDailyModalOpen}
        completed={dailyFormCompleted}
        submittedData={submittedDataForModal}
        patientId={patientId}
        allowUpdate={allowDailyProfileUpdate}
        existingDailyProfileId={dailyProfileId}
        onSubmit={handleDailyFormSubmit}
      />
      <MedicalHistoryModal
        open={historyModalOpen}
        onOpenChange={setHistoryModalOpen}
        historyForm={medicalHistory}
        onSubmit={onMedicalHistorySubmit}
      />
    </>
  );
}
