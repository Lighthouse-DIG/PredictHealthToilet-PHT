import { useState } from 'react';
import { Patient, Practitioner, PatientPractitionerAssignment } from '@/types';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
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
import { Link2, X, Plus, ArrowLeftRight, User, Cross } from 'lucide-react';
import { toast } from 'sonner';
import { useLanguage } from '@/hooks/useLanguage';
import {
  Tooltip,
  TooltipContent,
  TooltipProvider,
  TooltipTrigger,
} from '@/components/ui/tooltip';
import { ToggleGroup, ToggleGroupItem } from '@/components/ui/toggle-group';
import { PractitionerService, splitPatientPractitionerAssignmentId } from '@/lib/api/practitioners';

interface AssignmentCardProps {
  patients: Patient[];
  practitioners: Practitioner[];
  assignments: PatientPractitionerAssignment[];
  onCreateAssignment: (patientId: string, practitionerId: string) => void;
  onDeleteAssignment: (patientId: string, practitionerId: string) => void;
}

type AssignmentMode = 'patient-to-practitioner' | 'practitioner-to-patient';
type ViewMode = 'by-patient' | 'by-practitioner';

export function AssignmentCard({
  patients,
  practitioners,
  assignments,
  onCreateAssignment,
  onDeleteAssignment,
}: AssignmentCardProps) {
  const { t, currentLanguage } = useLanguage();
  const [leftSelection, setLeftSelection] = useState<string>('');
  const [rightSelection, setRightSelection] = useState<string>('');
  const [deleteAssignmentId, setDeleteAssignmentId] = useState<string | null>(null);
  const [assignmentMode, setAssignmentMode] = useState<AssignmentMode>('patient-to-practitioner');
  const [viewMode, setViewMode] = useState<ViewMode>('by-patient');
  const practitionerTypologies = PractitionerService.getTypologies();

  const handleConfirmDeleteAssignment = () => {
    if (deleteAssignmentId) {
      const { patientId, practitionerId } = splitPatientPractitionerAssignmentId(deleteAssignmentId);
      onDeleteAssignment(patientId, practitionerId);
      toast.success(t('admin.assignments.deleted'));
      setDeleteAssignmentId(null);
    }
  };

  const toggleAssignmentMode = () => {
    setAssignmentMode(prev => 
      prev === 'patient-to-practitioner' ? 'practitioner-to-patient' : 'patient-to-practitioner'
    );
    const temp = leftSelection;
    setLeftSelection(rightSelection);
    setRightSelection(temp);
  };

  const handleAssign = () => {
    if (!leftSelection || !rightSelection) {
      toast.error(t('validation.selectOption'));
      return;
    }

    const patientId = assignmentMode === 'patient-to-practitioner' ? leftSelection : rightSelection;
    const practitionerId = assignmentMode === 'patient-to-practitioner' ? rightSelection : leftSelection;

    const patient = patients.find(p => p.id === patientId);
    if (patient && !patient.consent) {
      toast.error(t('admin.assignments.patientNoConsent'));
      return;
    }

    const exists = assignments.some(
      a => a.patientId === patientId && a.practitionerId === practitionerId
    );

    if (exists) {
      toast.error(t('admin.assignments.alreadyExists'));
      return;
    }

    onCreateAssignment(patientId, practitionerId);
    toast.success(t('admin.assignments.created'));
    setLeftSelection('');
    setRightSelection('');
  };

  const getPatientName = (id: string) => patients.find(p => p.id === id)?.name || 'Unknown';
  const getPractitionerName = (id: string) => practitioners.find(c => c.id === id)?.name || 'Unknown';
  const getPractitionerTypeLabel = (practitionerType?: string) => {
    if (!practitionerType) return '';
    return (
      practitionerTypologies.find((typology) => typology.code === practitionerType)?.names[currentLanguage] ??
      practitionerType
    );
  };

  const assignmentsByPatient = patients
    .map(patient => ({
      patient,
      practitionerAssignments: assignments.filter(a => a.patientId === patient.id),
    }))
    .filter(group => group.practitionerAssignments.length > 0);

  const assignmentsByPractitioner = practitioners
    .map(practitioner => ({
      practitioner,
      patientAssignments: assignments.filter(a => a.practitionerId === practitioner.id),
    }))
    .filter(group => group.patientAssignments.length > 0);

  const assignablePatients = patients.filter(p => p.consent);
  const leftItems = assignmentMode === 'patient-to-practitioner' ? assignablePatients : practitioners;
  const rightItems = assignmentMode === 'patient-to-practitioner' ? practitioners : assignablePatients;
  const leftLabel = assignmentMode === 'patient-to-practitioner' ? t('roles.patient') : t('roles.practitioner');
  const rightLabel = assignmentMode === 'patient-to-practitioner' ? t('roles.practitioner') : t('roles.patient');
  const leftPlaceholder = assignmentMode === 'patient-to-practitioner' 
    ? t('admin.assignments.selectPatient') 
    : t('admin.assignments.selectPractitioner');
  const rightPlaceholder = assignmentMode === 'patient-to-practitioner' 
    ? t('admin.assignments.selectPractitioner') 
    : t('admin.assignments.selectPatient');

  return (
    <Card className="card-elevated">
      <CardHeader className="pb-3">
        <CardTitle className="flex items-center gap-2 text-base">
          <Link2 className="h-5 w-5 text-primary" />
          {t('admin.assignments.title')}
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-6">
        {/* New Assignment Form */}
        <div className="flex flex-wrap items-end gap-3 rounded-lg border border-dashed border-primary/30 bg-primary/5 p-4">
          <div className="flex-1 min-w-[180px] space-y-2">
            <label className="text-sm font-medium">{leftLabel}</label>
            <Select value={leftSelection} onValueChange={setLeftSelection}>
              <SelectTrigger>
                <SelectValue placeholder={leftPlaceholder} />
              </SelectTrigger>
              <SelectContent>
                {leftItems.map((item) => (
                  <SelectItem key={item.id} value={item.id}>
                    {item.name}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>
          
          <TooltipProvider>
            <Tooltip>
              <TooltipTrigger asChild>
                <Button
                  variant="outline"
                  size="icon"
                  onClick={toggleAssignmentMode}
                  className="h-10 w-10 shrink-0"
                >
                  <ArrowLeftRight className="h-4 w-4" />
                </Button>
              </TooltipTrigger>
              <TooltipContent>
                <p>{t('admin.assignments.toggleAssignmentMode')}</p>
              </TooltipContent>
            </Tooltip>
          </TooltipProvider>

          <div className="flex-1 min-w-[180px] space-y-2">
            <label className="text-sm font-medium">{rightLabel}</label>
            <Select value={rightSelection} onValueChange={setRightSelection}>
              <SelectTrigger>
                <SelectValue placeholder={rightPlaceholder} />
              </SelectTrigger>
              <SelectContent>
                {rightItems.map((item) => (
                  <SelectItem key={item.id} value={item.id}>
                    {item.name}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>
          <Button onClick={handleAssign} className="gap-2">
            <Plus className="h-4 w-4" />
            {t('admin.assignments.assign')}
          </Button>
        </div>

        {/* Existing Assignments */}
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <h4 className="text-sm font-medium text-muted-foreground">{t('admin.assignments.currentAssignments')}</h4>
            <div className="flex items-center gap-2">
              <span className="text-sm text-muted-foreground">
                {viewMode === 'by-patient' ? t('admin.assignments.groupByPatient') : t('admin.assignments.groupByPractitioner')}
              </span>
              <ToggleGroup 
                type="single" 
                value={viewMode} 
                onValueChange={(value) => value && setViewMode(value as ViewMode)}
                className="border rounded-lg p-1"
              >
                <ToggleGroupItem value="by-patient" aria-label={t('admin.assignments.viewByPatient')} size="sm">
                  <User className="h-4 w-4" />
                </ToggleGroupItem>
                <ToggleGroupItem value="by-practitioner" aria-label={t('admin.assignments.viewByPractitioner')} size="sm">
                  <Cross className="h-4 w-4" />
                </ToggleGroupItem>
              </ToggleGroup>
            </div>
          </div>

          {assignments.length === 0 ? (
            <p className="py-4 text-center text-sm text-muted-foreground">
              {t('admin.assignments.noAssignments')}
            </p>
          ) : viewMode === 'by-patient' ? (
            <div className="space-y-4">
              {assignmentsByPatient.map(({ patient, practitionerAssignments }) => (
                <div key={patient.id} className="rounded-lg border bg-card">
                  <div className="flex items-center gap-3 border-b bg-muted/30 px-4 py-3">
                    <div className="flex h-8 w-8 items-center justify-center rounded-full bg-primary/10 text-sm font-medium text-primary">
                      {patient.name.charAt(0)}
                    </div>
                    <div>
                      <p className="font-medium">{patient.name}</p>
                      <p className="text-xs text-muted-foreground">
                        {practitionerAssignments.length} {practitionerAssignments.length === 1 ? 'profesional' : 'profesionales'}
                      </p>
                    </div>
                  </div>
                  <div className="divide-y">
                    {practitionerAssignments.map((assignment) => {
                      const practitioner = practitioners.find(c => c.id === assignment.practitionerId);
                      return (
                        <div
                          key={assignment.id}
                          className="flex items-center justify-between px-4 py-2.5"
                        >
                          <div className="flex items-center gap-2">
                            <span className="text-sm">{getPractitionerName(assignment.practitionerId)}</span>
                            {practitioner?.practitionerType && (
                              <span className="rounded-full bg-secondary px-2 py-0.5 text-xs text-muted-foreground">
                                {getPractitionerTypeLabel(practitioner.practitionerType)}
                              </span>
                            )}
                          </div>
                          <Button
                            variant="ghost"
                            size="icon"
                            onClick={() => setDeleteAssignmentId(assignment.id)}
                            className="h-7 w-7"
                            title={t('common.delete')}
                          >
                            <X className="h-4 w-4" />
                          </Button>
                        </div>
                      );
                    })}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="space-y-4">
              {assignmentsByPractitioner.map(({ practitioner, patientAssignments }) => (
                <div key={practitioner.id} className="rounded-lg border bg-card">
                  <div className="flex items-center gap-3 border-b bg-muted/30 px-4 py-3">
                    <div className="flex h-8 w-8 items-center justify-center rounded-full bg-primary/10 text-sm font-medium text-primary">
                      {practitioner.name.charAt(0)}
                    </div>
                    <div>
                      <div className="flex items-center gap-2">
                        <p className="font-medium">{practitioner.name}</p>
                        {practitioner.practitionerType && (
                          <span className="rounded-full bg-secondary px-2 py-0.5 text-xs text-muted-foreground">
                            {getPractitionerTypeLabel(practitioner.practitionerType)}
                          </span>
                        )}
                      </div>
                      <p className="text-xs text-muted-foreground">
                        {patientAssignments.length} {patientAssignments.length === 1 ? 'paciente' : 'pacientes'}
                      </p>
                    </div>
                  </div>
                  <div className="divide-y">
                    {patientAssignments.map((assignment) => (
                      <div
                        key={assignment.id}
                        className="flex items-center justify-between px-4 py-2.5"
                      >
                        <span className="text-sm">{getPatientName(assignment.patientId)}</span>
                        <Button
                          variant="ghost"
                          size="icon"
                          onClick={() => setDeleteAssignmentId(assignment.id)}
                          className="h-7 w-7"
                          title={t('common.delete')}
                        >
                          <X className="h-4 w-4" />
                        </Button>
                      </div>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Delete Assignment Confirmation */}
        <AlertDialog open={!!deleteAssignmentId} onOpenChange={() => setDeleteAssignmentId(null)}>
          <AlertDialogContent>
            <AlertDialogHeader>
              <AlertDialogTitle>{t('admin.assignments.confirmDelete')}</AlertDialogTitle>
              <AlertDialogDescription>
                {t('admin.assignments.confirmDeleteDesc')}
              </AlertDialogDescription>
            </AlertDialogHeader>
            <AlertDialogFooter>
              <AlertDialogCancel>{t('common.cancel')}</AlertDialogCancel>
              <AlertDialogAction
                onClick={handleConfirmDeleteAssignment}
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
