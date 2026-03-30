import { Patient, BiomarkerType, BiomarkerReading, HydrationData, PatientHistoryForm, PatientLocation, DailyProfileForm } from '@/types';
import { AlertNavigationContext } from '@/contexts/AlertsContext';
import { HydrationStateCard } from '@/components/patient/HydrationStateCard';
import { BiomarkerPanel } from '@/components/patient/BiomarkerPanel';
import { ClimateSheltersSection } from '@/components/patient/ClimateSheltersSection';
import { PopulationDehydrationCard } from '@/components/patient/PopulationDehydrationCard';
import { FormTileButtons } from '@/components/patient/FormTileButtons';
import { StatusBadge } from '@/components/ui/StatusBadge';
import { Button } from '@/components/ui/button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Avatar, AvatarFallback } from '@/components/ui/avatar';
import { ChevronLeft, User, Users } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';
import { useState, useEffect, useRef } from 'react';
import { SubmittedDailyFormData } from '@/components/patient/DailyProfileModal';
import { getSpainStateName } from '@/config/countries';
import type { LanguageCode } from '@/config/countries';
import type { ClimateShelter } from '@/config/countries';
import { cn } from '@/lib/utils';
import { toast } from 'sonner';
import { PatientService } from '@/lib/api/patients';
import { useAuth } from '@/contexts/AuthContext';

interface PatientDetailViewProps {
  patient: Patient;
  hydration: HydrationData | null;
  biomarkerTypes: BiomarkerType[];
  readings: BiomarkerReading[];
  latestReadings: BiomarkerReading[];
  climateShelters: ClimateShelter[];
  availableCities: string[];
  dailyFormCompleted: boolean;
  medicalHistory?: PatientHistoryForm;
  populationRisk: { risk: number; location: PatientLocation; isHeatWave?: boolean } | null;
  alertContext?: AlertNavigationContext | null;
  submittedDailyDataInitial?: SubmittedDailyFormData;
  onBack: () => void;
}

export function PatientDetailView({
  patient,
  hydration,
  biomarkerTypes,
  readings,
  latestReadings,
  climateShelters,
  availableCities,
  dailyFormCompleted,
  medicalHistory,
  populationRisk,
  alertContext,
  submittedDailyDataInitial,
  onBack,
}: PatientDetailViewProps) {
  const { token } = useAuth();
  const { t, currentLanguage } = useLanguage();
  const [localDailyFormCompleted, setLocalDailyFormCompleted] = useState(dailyFormCompleted);
  const [localMedicalHistory, setMedicalHistory] = useState(medicalHistory);
  const formTileRef = useRef<HTMLDivElement>(null);
  const biomarkerRef = useRef<HTMLDivElement>(null);
  const populationRef = useRef<HTMLDivElement>(null);
  const language = currentLanguage as LanguageCode;
  const patientFirstName = patient?.name?.split(' ')[0] ?? '';

  // Handle alert context: scroll to relevant section
  useEffect(() => {
    if (!alertContext) return;

    const scrollToRef = (ref: React.RefObject<HTMLDivElement | null>) => {
      setTimeout(() => {
        ref.current?.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }, 200);
    };

    switch (alertContext.alertType) {
      case 'form':
        if (formTileRef.current) scrollToRef(formTileRef);
        break;
      case 'biomarker':
        if (biomarkerRef.current) scrollToRef(biomarkerRef);
        break;
      case 'population':
        if (populationRef.current) scrollToRef(populationRef);
        break;
    }
  }, [alertContext]);

  // Determine which biomarkers to show based on alert context
  const initialBiomarkerSelection = alertContext?.alertType === 'biomarker' && alertContext.prefilterBiomarkers?.length
    ? alertContext.prefilterBiomarkers
    : undefined; // undefined means show all (default behavior)

  const handleDailyFormSubmit = (form: Partial<DailyProfileForm>, formData: SubmittedDailyFormData) => {
    setLocalDailyFormCompleted(true);
  };

  const handleMedicalHistorySubmit = async (form: Partial<PatientHistoryForm>) => {
    if (!patient?.id) return;
    const payload = {
      isDiabetic: form.diabetic ?? false,
      hasHeartDisease: form.hasHeartProblems ?? false,
      takesSglt2Inhibitors: form.diabetic ? (form.sglt2Inhibitor ?? false) : false,
      takesDiuretics: form.diuretics ?? false,
    };
    try {
      if (form?.completedAt) {
        await PatientService.updateMedicalHistory(patient.id, payload, token);
      } else {
        await PatientService.completeMedicalHistory(patient.id, payload, token);
      }
    } catch (error) {
      console.error('Error submitting medical history:', error);
      toast.error(t('common.error'));
      throw new Error('Medical history save failed', { cause: error });
    }
    setMedicalHistory({
      id: medicalHistory?.id || `ph-${patient.id}`,
      patientId: patient.id,
      diabetic: form.diabetic ?? false,
      sglt2Inhibitor: form.diabetic ? (form.sglt2Inhibitor ?? false) : false,
      hasHeartProblems: form.hasHeartProblems ?? false,
      diuretics: form.diuretics ?? false,
      completedAt: form.completedAt ?? new Date(),
    });
  };

  return (
    <div className="space-y-6">
      {/* Header: Back + Greeting (same as Patient Dashboard) + Patient identity */}
      <div className="flex flex-col gap-4">
        <Button
          variant="ghost"
          size="sm"
          onClick={onBack}
          className="gap-1.5 h-8 w-fit px-2 text-muted-foreground hover:text-foreground"
        >
          <ChevronLeft className="h-4 w-4" />
          {t('practitioner.patientDetail.backToDashboard')}
        </Button>
        <div className="flex flex-wrap items-start justify-between gap-4">
          <h1 className="font-heading text-2xl font-bold">
            {t('patient.dashboard.greeting', { name: patientFirstName })}
          </h1>
          <div className="flex items-center gap-3 px-3 py-2 rounded-lg bg-muted/30">
            <Avatar className="h-10 w-10 border-2 border-primary/20">
              <AvatarFallback className="bg-primary/10 text-primary font-semibold">
                {patient.name.split(' ').map((n) => n.charAt(0)).join('').slice(0, 2)}
              </AvatarFallback>
            </Avatar>
            <div className="flex-1 min-w-0">
              <p className="font-heading text-sm font-semibold truncate">{patient.name}</p>
              <p className="text-xs text-muted-foreground truncate">{patient.email}</p>
            </div>
            {hydration && <StatusBadge status={hydration.state} size="sm" />}
          </div>
        </div>
      </div>

      {/* Form Tile Buttons - same as Patient Dashboard */}
      <div ref={formTileRef}>
        <FormTileButtons
          dailyFormCompleted={localDailyFormCompleted}
          medicalHistory={localMedicalHistory}
          patientId={patient.id}
          submittedDailyDataInitial={submittedDailyDataInitial}
          onDailyFormSubmit={handleDailyFormSubmit}
          onMedicalHistorySubmit={handleMedicalHistorySubmit}
        />
      </div>

      {/* Tab navigation: Your Health | Your Area - same as Patient Dashboard */}
      <Tabs defaultValue="health" className="w-full">
        <TabsList className="grid w-full grid-cols-2 rounded-xl bg-muted/60 p-1 h-12">
          <TabsTrigger
            value="health"
            className={cn(
              'flex items-center justify-center gap-2 rounded-lg font-medium transition-all data-[state=inactive]:bg-transparent data-[state=inactive]:text-muted-foreground data-[state=inactive]:hover:bg-muted/80',
              'data-[state=active]:bg-gradient-to-r data-[state=active]:from-violet-500 data-[state=active]:to-teal-500 data-[state=active]:text-white data-[state=active]:shadow-sm'
            )}
          >
            <User className="h-4 w-4" />
            {t('patient.dashboard.tabYourHealth')}
          </TabsTrigger>
          <TabsTrigger
            value="area"
            className={cn(
              'flex items-center justify-center gap-2 rounded-lg font-medium transition-all data-[state=inactive]:bg-transparent data-[state=inactive]:text-muted-foreground data-[state=inactive]:hover:bg-muted/80',
              'data-[state=active]:bg-gradient-to-r data-[state=active]:from-violet-500 data-[state=active]:to-teal-500 data-[state=active]:text-white data-[state=active]:shadow-sm'
            )}
          >
            <Users className="h-4 w-4" />
            {t('patient.dashboard.tabYourArea')}
          </TabsTrigger>
        </TabsList>

        <TabsContent value="health" className="mt-6 space-y-6">
          <HydrationStateCard data={hydration ?? null} />
          <div ref={biomarkerRef}>
            <BiomarkerPanel
              biomarkerTypes={biomarkerTypes}
              readings={readings}
              latestReadings={latestReadings}
              initialSelectedBiomarkers={initialBiomarkerSelection}
            />
          </div>
        </TabsContent>

        <TabsContent value="area" className="mt-6 space-y-6">
          <div ref={populationRef}>
            <PopulationDehydrationCard
              risk={populationRisk?.risk}
              location={populationRisk?.location ?? patient?.location ?? { city: '', state: '' }}
              isHeatWave={populationRisk?.isHeatWave ?? false}
            />
          </div>
          <ClimateSheltersSection
            shelters={climateShelters}
            availableCities={availableCities}
            userCity={getSpainStateName(patient?.location?.state, language)}
          />
        </TabsContent>
      </Tabs>
    </div>
  );
}