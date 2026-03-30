import { useState, useMemo } from 'react';
import { Patient, Practitioner, PractitionerType } from '@/types';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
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
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import { Users, UserPlus, Trash2, Stethoscope, ArrowUpAZ, ArrowDownAZ, Eye } from 'lucide-react';
import { toast } from 'sonner';
import { useAuth } from '@/contexts/AuthContext';
import { useLanguage } from '@/hooks/useLanguage';
import { PatientProfileModal } from './PatientProfileModal';
import { PractitionerProfileModal } from './PractitionerProfileModal';
import { Badge } from '@/components/ui/badge';
import { PractitionerService } from '@/lib/api/practitioners';

type PatientSortOrder = 'a-z' | 'z-a';

interface UserManagementCardProps {
  patients: Patient[];
  practitioners: Practitioner[];
  onCreatePatient: (data: Patient) => void;
  onUpdatePatient: (id: string, data: Patient) => void;
  onDeletePatient: (id: string) => void;
  onCreatePractitioner: (data: Practitioner) => void;
  onUpdatePractitioner: (id: string, data: Practitioner) => void;
  onDeletePractitioner: (id: string) => void;
}

export function UserManagementCard({
  patients,
  practitioners,
  onCreatePatient,
  onUpdatePatient,
  onDeletePatient,
  onCreatePractitioner,
  onUpdatePractitioner,
  onDeletePractitioner,
}: UserManagementCardProps) {
  const { t, currentLanguage } = useLanguage();
  const { scopes, impersonate } = useAuth();
  const isSuperAdmin = scopes.includes('role:super-admin');

  const handleImpersonate = async (userId: string) => {
    try {
      await impersonate(userId);
    } catch (error) {
      toast.error(error instanceof Error ? error.message : t('common.error'));
    }
  };

  // Patient modal state
  const [patientModalOpen, setPatientModalOpen] = useState(false);
  const [patientModalMode, setPatientModalMode] = useState<'create' | 'view'>('view');
  const [selectedPatient, setSelectedPatient] = useState<Patient | null>(null);
  
  // Practitioner modal state
  const [practitionerModalOpen, setPractitionerModalOpen] = useState(false);
  const [practitionerModalMode, setPractitionerModalMode] = useState<'create' | 'view'>('view');
  const [selectedPractitioner, setSelectedPractitioner] = useState<Practitioner | null>(null);
  
  // Delete confirmation state
  const [deletePatientId, setDeletePatientId] = useState<string | null>(null);
  const [deletePractitionerId, setDeletePractitionerId] = useState<string | null>(null);

  // Filter/Sort state
  const [patientSortOrder, setPatientSortOrder] = useState<PatientSortOrder>('a-z');
  const [practitionerTypeFilter, setPractitionerTypeFilter] = useState<PractitionerType | 'all'>('all');

  const practitionerTypologies = PractitionerService.getTypologies();

  // Sorted patients
  const sortedPatients = useMemo(() => {
    const sorted = [...patients].sort((a, b) => {
      const nameA = a.name.toLowerCase();
      const nameB = b.name.toLowerCase();
      return patientSortOrder === 'a-z' 
        ? nameA.localeCompare(nameB) 
        : nameB.localeCompare(nameA);
    });
    return sorted;
  }, [patients, patientSortOrder]);

  // Filtered practitioners
  const filteredPractitioners = useMemo(() => {
    if (practitionerTypeFilter === 'all') return practitioners;
    return practitioners.filter(c => c.practitionerType === practitionerTypeFilter);
  }, [practitioners, practitionerTypeFilter]);

  // Patient handlers
  const handleOpenPatientModal = (mode: 'create' | 'view', patient: Patient | null = null) => {
    setPatientModalMode(mode);
    setSelectedPatient(patient);
    setPatientModalOpen(true);
  };

  const handleSavePatient = (data: Patient) => {
    if (patientModalMode === 'create') {
      onCreatePatient(data);
    } else if (selectedPatient) {
      onUpdatePatient(selectedPatient.id, data);
    }
  };

  const handleConfirmDeletePatient = () => {
    if (deletePatientId) {
      onDeletePatient(deletePatientId);
      toast.success(t('common.success'));
      setDeletePatientId(null);
    }
  };

  // Practitioner handlers
  const handleOpenPractitionerModal = (mode: 'create' | 'view', practitioner: Practitioner | null = null) => {
    setPractitionerModalMode(mode);
    setSelectedPractitioner(practitioner);
    setPractitionerModalOpen(true);
  };

  const handleSavePractitioner = (data: Practitioner) => {
    if (practitionerModalMode === 'create') {
      onCreatePractitioner(data);
    } else if (selectedPractitioner) {
      onUpdatePractitioner(selectedPractitioner.id, data);
    }
  };

  const handleConfirmDeletePractitioner = () => {
    if (deletePractitionerId) {
      onDeletePractitioner(deletePractitionerId);
      toast.success(t('common.success'));
      setDeletePractitionerId(null);
    }
  };

  return (
    <Card className="card-elevated">
      <CardHeader className="pb-3">
        <CardTitle className="flex items-center gap-2 text-base">
          <Users className="h-5 w-5 text-primary" />
          {t('admin.users.title')}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <Tabs defaultValue="patients">
          <TabsList className="mb-4 w-full grid grid-cols-2 h-12 p-1">
            <TabsTrigger 
              value="patients" 
              className="h-full text-base font-medium data-[state=active]:bg-primary data-[state=active]:text-primary-foreground data-[state=active]:shadow-md transition-all"
            >
              {t('admin.users.patients')}
            </TabsTrigger>
            <TabsTrigger 
              value="practitioners"
              className="h-full text-base font-medium data-[state=active]:bg-primary data-[state=active]:text-primary-foreground data-[state=active]:shadow-md transition-all"
            >
              {t('admin.users.practitioners')}
            </TabsTrigger>
          </TabsList>

          <TabsContent value="patients" className="space-y-4">
            <div className="flex items-center justify-between gap-2 flex-wrap">
              <Button 
                className="gradient-primary gap-2"
                onClick={() => handleOpenPatientModal('create')}
              >
                <UserPlus className="h-4 w-4" />
                {t('admin.users.createPatient')}
              </Button>
              
              <Button
                variant="outline"
                size="sm"
                onClick={() => setPatientSortOrder(patientSortOrder === 'a-z' ? 'z-a' : 'a-z')}
                className="gap-2"
              >
                {patientSortOrder === 'a-z' ? (
                  <>
                    <ArrowUpAZ className="h-4 w-4" />
                    A-Z
                  </>
                ) : (
                  <>
                    <ArrowDownAZ className="h-4 w-4" />
                    Z-A
                  </>
                )}
              </Button>
            </div>

            <div className="space-y-2">
              {sortedPatients.length === 0 ? (
                <p className="py-4 text-center text-muted-foreground">{t('admin.users.noPatients')}</p>
              ) : (
                sortedPatients.map((patient) => (
                  <div
                    key={patient.id}
                    className={`flex items-center justify-between rounded-lg border p-3 hover:bg-muted/50 transition-colors cursor-pointer ${!patient.consent ? 'opacity-75 bg-muted/30' : ''}`}
                    onClick={() => handleOpenPatientModal('view', patient)}
                  >
                    <div className="flex items-center gap-2 flex-1 min-w-0">
                      <p className="font-medium truncate">{patient.name}</p>
                      {!patient.consent && (
                        <Badge variant="secondary" className="text-xs text-muted-foreground">
                          {t('admin.users.notActivated')}
                        </Badge>
                      )}
                      {patient.externalId && (
                        <Badge className="bg-pink-100 text-pink-700 hover:bg-pink-100 text-xs">
                          {patient.externalId}
                        </Badge>
                      )}
                    </div>
                    <div className="flex gap-1" onClick={(e) => e.stopPropagation()}>
                      {isSuperAdmin && (
                        <Button
                          variant="ghost"
                          size="icon"
                          onClick={() => handleImpersonate(patient.id)}
                          title={t('admin.impersonation.impersonate')}
                        >
                          <Eye className="h-4 w-4 text-primary" />
                        </Button>
                      )}
                      <Button
                        variant="ghost"
                        size="icon"
                        onClick={() => setDeletePatientId(patient.id)}
                        title={t('common.delete')}
                      >
                        <Trash2 className="h-4 w-4 text-destructive" />
                      </Button>
                    </div>
                  </div>
                ))
              )}
            </div>
          </TabsContent>

          <TabsContent value="practitioners" className="space-y-4">
            <div className="flex items-center justify-between gap-2 flex-wrap">
              <Button 
                className="gradient-primary gap-2"
                onClick={() => handleOpenPractitionerModal('create')}
              >
                <Stethoscope className="h-4 w-4" />
                {t('admin.users.createPractitioner')}
              </Button>

              <Select
                value={practitionerTypeFilter}
                onValueChange={(value) => setPractitionerTypeFilter(value as PractitionerType | 'all')}
              >
                <SelectTrigger className="w-[180px]">
                  <SelectValue placeholder={t('admin.users.filterByType')} />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="all">{t('admin.users.allTypes')}</SelectItem>
                  {practitionerTypologies.map((type) => (
                    <SelectItem key={type.code} value={type.code}>
                      {type.names[currentLanguage]}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              {filteredPractitioners.length === 0 ? (
                <p className="py-4 text-center text-muted-foreground">{t('admin.users.noPractitioners')}</p>
              ) : (
                filteredPractitioners.map((practitioner) => (
                  <div
                    key={practitioner.id}
                    className="flex items-center justify-between rounded-lg border p-3 hover:bg-muted/50 transition-colors cursor-pointer"
                    onClick={() => handleOpenPractitionerModal('view', practitioner)}
                  >
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-2">
                        <p className="font-medium truncate">{practitioner.name}</p>
                        <Badge variant="secondary" className="text-xs">
                          {practitionerTypologies.find(typology => typology.code === practitioner.practitionerType)?.names[currentLanguage]}
                        </Badge>
                      </div>
                    </div>
                    <div className="flex gap-1" onClick={(e) => e.stopPropagation()}>
                      {isSuperAdmin && (
                        <Button
                          variant="ghost"
                          size="icon"
                          onClick={() => handleImpersonate(practitioner.id)}
                          title={t('admin.impersonation.impersonate')}
                        >
                          <Eye className="h-4 w-4 text-primary" />
                        </Button>
                      )}
                      <Button
                        variant="ghost"
                        size="icon"
                        onClick={() => setDeletePractitionerId(practitioner.id)}
                        title={t('common.delete')}
                      >
                        <Trash2 className="h-4 w-4 text-destructive" />
                      </Button>
                    </div>
                  </div>
                ))
              )}
            </div>
          </TabsContent>
        </Tabs>

        {/* Patient Profile Modal (Create/Edit/View) */}
        <PatientProfileModal
          open={patientModalOpen}
          onOpenChange={setPatientModalOpen}
          patient={selectedPatient}
          onSave={handleSavePatient}
          mode={patientModalMode}
        />

        {/* Practitioner Profile Modal (Create/Edit/View) */}
        <PractitionerProfileModal
          open={practitionerModalOpen}
          onOpenChange={setPractitionerModalOpen}
          practitioner={selectedPractitioner}
          onSave={handleSavePractitioner}
          mode={practitionerModalMode}
        />

        {/* Delete Patient Confirmation */}
        <AlertDialog open={!!deletePatientId} onOpenChange={() => setDeletePatientId(null)}>
          <AlertDialogContent>
            <AlertDialogHeader>
              <AlertDialogTitle>{t('admin.users.confirmDelete')}</AlertDialogTitle>
              <AlertDialogDescription>
                {t('admin.users.confirmDeletePatientDesc')}
              </AlertDialogDescription>
            </AlertDialogHeader>
            <AlertDialogFooter>
              <AlertDialogCancel>{t('common.cancel')}</AlertDialogCancel>
              <AlertDialogAction
                onClick={handleConfirmDeletePatient}
                className="bg-destructive text-destructive-foreground hover:bg-destructive/90"
              >
                {t('common.delete')}
              </AlertDialogAction>
            </AlertDialogFooter>
          </AlertDialogContent>
        </AlertDialog>

        {/* Delete Practitioner Confirmation */}
        <AlertDialog open={!!deletePractitionerId} onOpenChange={() => setDeletePractitionerId(null)}>
          <AlertDialogContent>
            <AlertDialogHeader>
              <AlertDialogTitle>{t('admin.users.confirmDelete')}</AlertDialogTitle>
              <AlertDialogDescription>
                {t('admin.users.confirmDeletePractitionerDesc')}
              </AlertDialogDescription>
            </AlertDialogHeader>
            <AlertDialogFooter>
              <AlertDialogCancel>{t('common.cancel')}</AlertDialogCancel>
              <AlertDialogAction
                onClick={handleConfirmDeletePractitioner}
                className="bg-destructive text-destructive-foreground hover:bg-destructive/90"
              >
                {t('common.delete')}
              </AlertDialogAction>
            </AlertDialogFooter>
          </AlertDialogContent>
        </AlertDialog>
      </CardContent>
    </Card>
  );
}
