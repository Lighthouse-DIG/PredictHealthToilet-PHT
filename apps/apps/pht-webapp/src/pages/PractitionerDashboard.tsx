import { useCallback, useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { PatientListCard } from '@/components/practitioner/PatientListCard';
import { PatientDetailView } from '@/components/practitioner/PatientDetailView';
import { AlertsTabContent } from '@/components/practitioner/AlertsTabContent';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Bell, Users } from 'lucide-react';
import { Patient, Practitioner, BiomarkerType, HydrationData, PatientHistoryForm, PatientLocation } from '@/types';
import { AlertNavigationContext } from '@/contexts/AlertsContext';
import { toast } from 'sonner';
import { useLanguage } from '@/hooks/useLanguage';
import { useAlerts } from '@/contexts/AlertsContext';
import { PractitionerService } from '@/lib/api/practitioners';
import { PatientService, patientResponseToPatient, patientResponseToPatientHistoryForm, patientBiomarkersToReadings, type PatientDailyProfileFromApi, type PatientBiomarkerResponse } from '@/lib/api/patients';
import { apiDailyProfileToSubmittedData } from '@/lib/dailyProfileUtils';
import { BIOMARKER_TYPES } from '@/config/biomarkers';
import { getSpainClimateSheltersSortedByLocale, getSpainStatesSortedByLocale } from '@/config/countries';

export default function PractitionerDashboard() {
  const { user, token } = useAuth();
  const { t, currentLanguage } = useLanguage();
  const { alerts } = useAlerts();
  const [practitioner, _] = useState<Practitioner | null>(null);
  const [patients, setPatients] = useState<Patient[]>([]);
  const assignedPatientIds = patients.map(p => p.id);
  const alertsForAssigned = alerts.filter(a => assignedPatientIds.includes(a.patientId));
  const alertsCount = alertsForAssigned.filter(a => a.category === 'biomarker' || a.category === 'population').length;
  const [hydrationMap, setHydrationMap] = useState<Map<string, HydrationData>>(new Map());
  const [selectedPatientId, setSelectedPatientId] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<'alerts' | 'patients' | 'patient-detail'>('patients');

  // Alert navigation context - used to pass prefilter info to patient detail
  const [alertContext, setAlertContext] = useState<AlertNavigationContext | null>(null);

  // Patient detail state
  const [patientBiomarkerTypes, setPatientBiomarkerTypes] = useState<BiomarkerType[]>([]);
  const [patientBiomarkers, setPatientBiomarkers] = useState<PatientBiomarkerResponse[]>([]);
  const [patientHydration, setPatientHydration] = useState<HydrationData | null>(null);
  const [patientDailyFormCompleted, setPatientDailyFormCompleted] = useState(false);
  const [patientDailyProfile, setPatientDailyProfile] = useState<PatientDailyProfileFromApi | null>(null);
  const [patientMedicalHistory, setPatientMedicalHistory] = useState<PatientHistoryForm | undefined>(undefined);
  const [patientPopulationRisk, setPatientPopulationRisk] = useState<{
    risk: number;
    location: PatientLocation;
    isHeatWave?: boolean;
  } | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  const loadInitialData = useCallback(async () => {
    try {
      const practitioner = await PractitionerService.readPractitioner(user.id, token);
      const assignedPatients = await PractitionerService.listPractitionersPatients([practitioner.id], token);
      const patients = await Promise.all(assignedPatients.map(p => PatientService.readPatient(p.patientId, token).then(patientResponseToPatient)));
      setPatients(patients);
      const hydrationResults = await Promise.all(
        patients.map(p => PatientService.getHydrationData(p.id, token, 168).catch(() => null))
      );
      const hydrationDataMap = new Map<string, HydrationData>();
      hydrationResults.forEach((h, i) => {
        if (h) hydrationDataMap.set(patients[i].id, h);
      });
      setHydrationMap(hydrationDataMap);
    } catch (error) {
      console.error('Error loading data:', error);
      toast.error(t('common.error'));
    } finally {
      setIsLoading(false);
    }
  }, [user.id, token, t]);

  useEffect(() => {
    loadInitialData();
  }, [loadInitialData]);

  const loadPatientDetails = async (patientId: string) => {
    try {
      const [fullPatient, biomarkersResult, hydration, popDehydration] = await Promise.all([
        PatientService.readPatient(patientId, token),
        PatientService.listBiomarkers(patientId, token, 8766),
        PatientService.getHydrationData(patientId, token, 168),
        PatientService.getPopulationDehydration(patientId, token).catch(() => null),
      ]);
      setPatientBiomarkerTypes(BIOMARKER_TYPES);
      setPatientBiomarkers(biomarkersResult);
      setPatientHydration(hydration || null);
      setPatientDailyProfile(fullPatient.dailyProfile ?? null);
      setPatientDailyFormCompleted(fullPatient.dailyProfile != null);
      setPatientMedicalHistory(patientResponseToPatientHistoryForm(fullPatient));
      setPatientPopulationRisk(
        popDehydration
          ? {
              risk: popDehydration.riskPercentage,
              location: {
                country: popDehydration.country,
                state: popDehydration.state,
                city: popDehydration.city,
              },
              isHeatWave: popDehydration.isHeatWave,
            }
          : null
      );
    } catch (error) {
      console.error('Error loading patient details:', error);
      toast.error(t('common.error'));
    }
  };

  // Handle navigation from alert with context
  const handleViewPatientFromAlert = async (patientId: string, context?: AlertNavigationContext) => {
    setSelectedPatientId(patientId);
    setAlertContext(context || null);
    await loadPatientDetails(patientId);
    setActiveTab('patient-detail');
  };

  // Handle normal patient list navigation (no alert context)
  const handleViewPatient = async (patientId: string) => {
    setSelectedPatientId(patientId);
    setAlertContext(null); // Clear any previous alert context
    await loadPatientDetails(patientId);
    setActiveTab('patient-detail');
  };
  const handleBackToList = () => {
    setSelectedPatientId(null);
    setAlertContext(null);
    setActiveTab('patients');
  };
  const selectedPatient = patients.find(p => p.id === selectedPatientId);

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

  return <DashboardLayout>
      <div className="space-y-6">
        {/* Header - Only show when NOT in patient detail view */}
        {activeTab !== 'patient-detail' && <div className="flex flex-wrap items-start justify-between gap-3">
            <div>
              <h1 className="font-heading text-xl font-bold">
                {t('practitioner.dashboard.greeting', {
              name: practitioner?.name
            })}
              </h1>
              <p className="text-sm text-muted-foreground">
                {t('practitioner.dashboard.title')}
              </p>
            </div>
          </div>}

        {/* Main Content */}
        {activeTab === 'patient-detail' && selectedPatient
          ? (() => {
              const { readings, latestReadings } = patientBiomarkersToReadings(selectedPatient.id, patientBiomarkers);
              const climateShelters = getSpainClimateSheltersSortedByLocale(currentLanguage);
              const availableCities = getSpainStatesSortedByLocale(currentLanguage).map((s) => s.names[currentLanguage]);
              return (
                <PatientDetailView
                  patient={selectedPatient}
                  hydration={patientHydration}
                  biomarkerTypes={patientBiomarkerTypes}
                  readings={readings}
                  latestReadings={latestReadings}
                  climateShelters={climateShelters}
                  availableCities={availableCities}
                  dailyFormCompleted={patientDailyFormCompleted}
                  medicalHistory={patientMedicalHistory}
                  populationRisk={patientPopulationRisk}
                  alertContext={alertContext}
                  submittedDailyDataInitial={
                    patientDailyProfile ? apiDailyProfileToSubmittedData(patientDailyProfile) : undefined
                  }
                  onBack={handleBackToList}
                />
              );
            })()
          :
      // Main Dashboard View
      <Tabs value={activeTab} onValueChange={v => setActiveTab(v as 'alerts' | 'patients')}>
            <TabsList className="h-auto w-full gap-2 bg-transparent p-0">
              <TabsTrigger value="patients" className="flex-1 gap-2 rounded-lg border border-border/50 bg-card px-4 py-3 text-sm font-medium shadow-sm transition-all data-[state=active]:border-primary data-[state=active]:bg-primary/10 data-[state=active]:text-primary data-[state=active]:shadow-md hover:bg-muted/50">
                <Users className="h-4 w-4" />
                {t('practitioner.patients.title')}
                <span className="ml-1 rounded-full bg-muted px-2 py-0.5 text-xs font-medium">
                  {patients.length}
                </span>
              </TabsTrigger>
              <TabsTrigger value="alerts" className="flex-1 gap-2 rounded-lg border border-border/50 bg-card px-4 py-3 text-sm font-medium shadow-sm transition-all data-[state=active]:border-primary data-[state=active]:bg-primary/10 data-[state=active]:text-primary data-[state=active]:shadow-md hover:bg-muted/50">
                <Bell className="h-4 w-4" />
                {t('practitioner.alerts.title')}
                {alertsCount > 0 && <span className="ml-1 rounded-full bg-destructive px-2 py-0.5 text-xs font-semibold text-destructive-foreground">
                    {alertsCount}
                  </span>}
              </TabsTrigger>
            </TabsList>

            <TabsContent value="patients" className="pt-4">
              <PatientListCard patients={patients} hydrationData={hydrationMap} alerts={alerts.filter(a => patients.some(p => p.id === a.patientId))} onViewPatient={handleViewPatient} />
            </TabsContent>

            <TabsContent value="alerts" className="pt-4">
              <AlertsTabContent onViewPatient={handleViewPatientFromAlert} assignedPatientIds={assignedPatientIds} />
            </TabsContent>
          </Tabs>}
      </div>
    </DashboardLayout>;
}
