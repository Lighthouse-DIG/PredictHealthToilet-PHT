import { useCallback, useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { UserManagementCard } from '@/components/admin/UserManagementCard';
import { AssignmentCard } from '@/components/admin/AssignmentCard';
import { BiomarkerConfigReadOnly } from '@/components/admin/BiomarkerConfigReadOnly';
import { AuditEventsCard } from '@/components/admin/AuditEventsCard';
import { BIOMARKER_CONFIG, BIOMARKER_TYPES } from '@/config/biomarkers';

import { Card, CardContent } from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import {
  Users,
  Link2,
  Activity,
  Shield,
} from 'lucide-react';
import {
  Patient,
  Practitioner,
  PatientPractitionerAssignment,
  BiomarkerType,
} from '@/types';
import { toast } from 'sonner';
import { useLanguage } from '@/hooks/useLanguage';
import { PatientService, patientResponseToPatient } from '@/lib/api/patients';
import { PractitionerService, makePatientPractitionerAssignmentId, practitionerResponseToPractitioner } from '@/lib/api/practitioners';
import { UserService } from '@/lib/api/users';

export default function AdminDashboard() {
  const { token, scopes } = useAuth();
  const { t, currentLanguage } = useLanguage();
  const isSuperAdmin = scopes.includes('role:super-admin');

  const [patients, setPatients] = useState<Patient[]>([]);
  const [practitioners, setPractitioners] = useState<Practitioner[]>([]);
  const [assignments, setAssignments] = useState<PatientPractitionerAssignment[]>([]);
  const [_, setBiomarkerTypes] = useState<BiomarkerType[]>([]); // read-only, no editing
  const [__, setPractitionerTypes] = useState<{ id: string; label: string }[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  const loadData = useCallback(async () => {
    try {
      const [patientsDataResponse, practitionersData] = await Promise.all([
        await PatientService.listPatients(token).then(p => p.map(patientResponseToPatient)),
        await PractitionerService.listPractitioners(token).then(p => p.map(practitionerResponseToPractitioner)),
      ]);
      const assignmentsData = await PractitionerService.listPractitionersPatients(practitionersData.map(p => p.id), token);

      setPatients(patientsDataResponse);
      setPractitioners(practitionersData);
      setAssignments(assignmentsData);
      setBiomarkerTypes(BIOMARKER_TYPES);
      setPractitionerTypes(PractitionerService.getTypologies().map(t => ({ id: t.code, label: t.names[currentLanguage] })));
    } catch (error) {
      console.error('Error loading data:', error);
      toast.error(t('common.error'));
    } finally {
      setIsLoading(false);
    }
  }, [t, token, currentLanguage]);

  useEffect(() => {
    loadData();
  }, [loadData]);

  // Patient handlers
  const handleCreatePatient = async (newPatient: Patient) => {
    setPatients([...patients, newPatient]);
  };

  const handleUpdatePatient = async (id: string, data: Patient) => {
    setPatients(patients.map(p => p.id === id ? data : p));
  };

  const handleDeletePatient = async (id: string) => {
    await UserService.deleteUserAndPersona(id, token);
    setPatients(patients.filter(p => p.id !== id));
  };

  // Practitioner handlers
  const handleCreatePractitioner = async (newPractitioner: Practitioner) => {
    setPractitioners([...practitioners, newPractitioner]);
  };

  const handleUpdatePractitioner = async (id: string, data: Practitioner) => {
    setPractitioners(practitioners.map(c => c.id === id ? data : c));
  };

  const handleDeletePractitioner = async (id: string) => {
    await UserService.deleteUserAndPersona(id, token);
    setPractitioners(practitioners.filter(c => c.id !== id));
  };

  // Assignment handlers
  const handleCreateAssignment = async (patientId: string, practitionerId: string) => {
    await PatientService.assignPractitioner(patientId, practitionerId, token);
    setAssignments([...assignments, {
      id: makePatientPractitionerAssignmentId(patientId, practitionerId),
      patientId,
      practitionerId,
    }]);
  };

  const handleDeleteAssignment = async (patientId: string, practitionerId: string) => {
    await PatientService.unassignPractitioner(patientId, practitionerId, token);
    setAssignments(assignments.filter(a => makePatientPractitionerAssignmentId(a.patientId, a.practitionerId) !== makePatientPractitionerAssignmentId(patientId, practitionerId)));
  };

  if (isLoading) {
    return (
      <DashboardLayout>
        <div className="flex h-64 items-center justify-center">
          <div className="text-center">
            <div className="mx-auto mb-4 h-8 w-8 animate-spin rounded-full border-4 border-primary border-t-transparent" />
            <p className="text-muted-foreground">{t('common.loading')}</p>
          </div>
        </div>
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div>
          <h1 className="font-heading text-2xl font-bold">{t('admin.dashboard.title')}</h1>
          <p className="text-muted-foreground">
            {t('admin.users.title')}
          </p>
        </div>

        {/* Stats */}
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <Card className="card-elevated">
            <CardContent className="flex items-center gap-4 pt-6">
              <div className="flex h-12 w-12 items-center justify-center rounded-full bg-primary/10">
                <Users className="h-6 w-6 text-primary" />
              </div>
              <div>
                <p className="text-2xl font-bold">{patients.length}</p>
                <p className="text-sm text-muted-foreground">{t('admin.dashboard.stats.totalPatients')}</p>
              </div>
            </CardContent>
          </Card>
          <Card className="card-elevated">
            <CardContent className="flex items-center gap-4 pt-6">
              <div className="flex h-12 w-12 items-center justify-center rounded-full bg-secondary">
                <Users className="h-6 w-6 text-secondary-foreground" />
              </div>
              <div>
                <p className="text-2xl font-bold">{practitioners.length}</p>
                <p className="text-sm text-muted-foreground">{t('admin.dashboard.stats.totalPractitioners')}</p>
              </div>
            </CardContent>
          </Card>
          <Card className="card-elevated">
            <CardContent className="flex items-center gap-4 pt-6">
              <div className="flex h-12 w-12 items-center justify-center rounded-full bg-accent">
                <Link2 className="h-6 w-6 text-accent-foreground" />
              </div>
              <div>
                <p className="text-2xl font-bold">{assignments.length}</p>
                <p className="text-sm text-muted-foreground">{t('admin.dashboard.stats.activeAssignments')}</p>
              </div>
            </CardContent>
          </Card>
          <Card className="card-elevated">
            <CardContent className="flex items-center gap-4 pt-6">
              <div className="flex h-12 w-12 items-center justify-center rounded-full bg-primary/10">
                <Activity className="h-6 w-6 text-primary" />
              </div>
              <div>
                <p className="text-2xl font-bold">{Object.keys(BIOMARKER_CONFIG).length}</p>
                <p className="text-sm text-muted-foreground">{t('admin.dashboard.stats.biomarkers')}</p>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Main Tabs */}
        <Tabs defaultValue="users">
          <TabsList>
            <TabsTrigger value="users" className="gap-2">
              <Users className="h-4 w-4" />
              {t('admin.users.title')}
            </TabsTrigger>
            <TabsTrigger value="assignments" className="gap-2">
              <Link2 className="h-4 w-4" />
              {t('admin.assignments.title')}
            </TabsTrigger>
            <TabsTrigger value="biomarkers" className="gap-2">
              <Activity className="h-4 w-4" />
              {t('admin.biomarkers.title')}
            </TabsTrigger>
            {isSuperAdmin && (
              <TabsTrigger value="audit" className="gap-2">
                <Shield className="h-4 w-4" />
                {t('admin.audit.title')}
              </TabsTrigger>
            )}
          </TabsList>

          <TabsContent value="users" className="pt-4">
            <UserManagementCard
              patients={patients}
              practitioners={practitioners}
              onCreatePatient={handleCreatePatient}
              onUpdatePatient={handleUpdatePatient}
              onDeletePatient={handleDeletePatient}
              onCreatePractitioner={handleCreatePractitioner}
              onUpdatePractitioner={handleUpdatePractitioner}
              onDeletePractitioner={handleDeletePractitioner}
            />
          </TabsContent>

          <TabsContent value="assignments" className="pt-4">
            <AssignmentCard
              patients={patients}
              practitioners={practitioners}
              assignments={assignments}
              onCreateAssignment={handleCreateAssignment}
              onDeleteAssignment={handleDeleteAssignment}
            />
          </TabsContent>

          <TabsContent value="biomarkers" className="pt-4">
            <BiomarkerConfigReadOnly />
          </TabsContent>

          {isSuperAdmin && (
            <TabsContent value="audit" className="pt-4">
              <AuditEventsCard />
            </TabsContent>
          )}
        </Tabs>
      </div>
    </DashboardLayout>
  );
}
