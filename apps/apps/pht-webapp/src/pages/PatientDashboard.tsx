import { useCallback, useEffect, useState } from 'react';
import { User, Users } from 'lucide-react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { BiomarkerPanel } from '@/components/patient/BiomarkerPanel';
import { HydrationStateCard } from '@/components/patient/HydrationStateCard';
import { ClimateSheltersSection } from '@/components/patient/ClimateSheltersSection';
import { FormTileButtons } from '@/components/patient/FormTileButtons';
import { PopulationDehydrationCard } from '@/components/patient/PopulationDehydrationCard';
import { AssignedPractitionerBadge } from '@/components/patient/AssignedPractitionerBadge';
import { cn } from '@/lib/utils';
import { BiomarkerType, HydrationData, Patient, DailyProfileForm, PatientHistoryForm, PatientLocation, Practitioner } from '@/types';
import { SubmittedDailyFormData } from '@/components/patient/DailyProfileModal';
import { toast } from 'sonner';
import { useLanguage } from '@/hooks/useLanguage';
import { PatientService, patientResponseToPatient, patientResponseToPatientHistoryForm, type PatientBiomarkerResponse, PatientPopulationDehydrationResponse, patientBiomarkersToReadings } from '@/lib/api/patients';
import { apiDailyProfileToSubmittedData } from '@/lib/dailyProfileUtils';
import { PractitionerService, practitionerResponseToPractitioner } from '@/lib/api/practitioners';
import { getSpainClimateSheltersSortedByLocale, getSpainStateName, getSpainStatesSortedByLocale } from '@/config/countries';
import { BIOMARKER_TYPES } from '@/config/biomarkers';

export default function PatientDashboard() {
  const { user, token } = useAuth();
  const { t, currentLanguage } = useLanguage();
  const [patient, setPatient] = useState<Patient | null>(null);
  const [biomarkerTypes, setBiomarkerTypes] = useState<BiomarkerType[]>([]);
  const [biomarkers, setBiomarkers] = useState<PatientBiomarkerResponse[]>([]);
  const [hydrationData, setHydrationData] = useState<HydrationData | null>(null);
  const [dailyFormCompleted, setDailyFormCompleted] = useState(false);
  const [submittedDailyDataInitial, setSubmittedDailyDataInitial] = useState<SubmittedDailyFormData | undefined>(undefined);
  const [medicalHistory, setMedicalHistory] = useState<PatientHistoryForm | undefined>(undefined);
  const [populationDehydration, setPopulationDehydration] = useState<PatientPopulationDehydrationResponse | null>(null);
  const [practitioners, setPractitioners] = useState<Practitioner[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  const loadData = useCallback(async () => {
    try {
      const realPatient = await PatientService.readPatient(user.id, token);
      const patient = patientResponseToPatient(realPatient);
      setPatient(patient);

      const [biomarkersResult, hydration, historyForm, patientPractitioners, populationDehydration] = await Promise.all([
        PatientService.listBiomarkers(patient.id, token, 8766),
        PatientService.getHydrationData(patient.id, token, 168),
        Promise.resolve(patientResponseToPatientHistoryForm(realPatient)),
        PractitionerService.listPractitioners(token).then(practitioners => practitioners.map(practitioner => practitionerResponseToPractitioner(practitioner))),
        PatientService.getPopulationDehydration(patient.id, token),
      ]);

      setBiomarkerTypes(BIOMARKER_TYPES);
      setBiomarkers(biomarkersResult);
      setHydrationData(hydration);
      setDailyFormCompleted(patient.profileCompleted);
      setSubmittedDailyDataInitial(realPatient.dailyProfile ? apiDailyProfileToSubmittedData(realPatient.dailyProfile) : undefined);
      setMedicalHistory(historyForm);
      setPopulationDehydration(populationDehydration);
      setPractitioners(patientPractitioners);
    } catch (error) {
      console.error('Error loading data:', error);
      toast.error(t('common.error'));
    } finally {
      setIsLoading(false);
    }
  }, [user?.id, token, t]);

  useEffect(() => {
    loadData();
  }, [loadData]);

  const handleDailyFormSubmit = (form: Partial<DailyProfileForm>, formData: SubmittedDailyFormData) => {
    setDailyFormCompleted(true);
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

  if (isLoading) {
    return <DashboardLayout>
        <div className="flex h-64 items-center justify-center">
          <div className="text-center">
            <div className="mx-auto mb-4 h-8 w-8 animate-spin rounded-full border-4 border-primary border-t-transparent" />
            <p className="text-muted-foreground">{t('common.loading')}</p>
          </div>
        </div>
      </DashboardLayout>;
  }

  const initialBiomarkerSelection = undefined;
  const { readings, latestReadings } = patientBiomarkersToReadings(patient?.id ?? '', biomarkers);
  
  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Welcome Header with Practitioner Badge */}
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <h1 className="font-heading text-2xl font-bold">
              {t('patient.dashboard.greeting', {
                name: patient?.name?.split(' ')[0],
              })}
            </h1>
          </div>
          <AssignedPractitionerBadge practitioners={practitioners} />
        </div>

        <FormTileButtons
          dailyFormCompleted={dailyFormCompleted}
          medicalHistory={medicalHistory}
          patientId={user?.id}
          submittedDailyDataInitial={submittedDailyDataInitial}
          onMedicalHistorySubmit={handleMedicalHistorySubmit}
          onDailyFormSubmit={handleDailyFormSubmit}
        />

        {/* Tab navigation: Your Health | Your Area */}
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
            <HydrationStateCard data={hydrationData} />
            <BiomarkerPanel
              biomarkerTypes={biomarkerTypes}
              readings={readings}
              latestReadings={latestReadings}
              initialSelectedBiomarkers={initialBiomarkerSelection}
            />
          </TabsContent>

          <TabsContent value="area" className="mt-6 space-y-6">
            <PopulationDehydrationCard
              risk={populationDehydration?.riskPercentage}
              location={{
                country: populationDehydration?.country ?? patient?.location?.country,
                state: populationDehydration?.state ?? patient?.location?.state,
                city: populationDehydration?.city ?? patient?.location?.city,
              }}
              isHeatWave={populationDehydration?.isHeatWave}
            />
            <ClimateSheltersSection
              shelters={getSpainClimateSheltersSortedByLocale(currentLanguage)}
              availableCities={getSpainStatesSortedByLocale(currentLanguage).map((state) => state.names[currentLanguage])}
              userCity={getSpainStateName(patient?.location?.state, currentLanguage)}
            />
          </TabsContent>
        </Tabs>
      </div>
    </DashboardLayout>
  );
}