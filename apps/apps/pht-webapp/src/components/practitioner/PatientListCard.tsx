import { useState, useEffect } from 'react';
import { Patient, HydrationData } from '@/types';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { StatusBadge } from '@/components/ui/StatusBadge';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Users, AlertCircle, Eye, Settings } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';
import { useAuth } from '@/contexts/AuthContext';
import { AlertSettingsModal, PatientAlertSettings } from './AlertSettingsModal';
import { CategorizedAlert } from '@/contexts/AlertsContext';
import { PatientService, type PatientAlertThresholdsResponse } from '@/lib/api/patients';
import { toast } from 'sonner';

interface PatientListCardProps {
  patients: Patient[];
  hydrationData: Map<string, HydrationData>;
  alerts: CategorizedAlert[];
  onViewPatient: (patientId: string) => void;
}

const defaultAlertSettings: PatientAlertSettings = {
  biomarkerAlerts: true,
  populationAlerts: true,
};

const defaultThresholdsBody = {
  hydrationAlertEnabled: true,
  biomarkerAlertEnabled: true,
  usg: 1.015,
  conductivity: 18,
  volume: 200,
  flowmetry: 12,
  hematuria: 0,
  pH: 6.2,
  colorimetry: 1,
  hydrationScore: 75,
};

export function PatientListCard({ patients, hydrationData, alerts, onViewPatient }: PatientListCardProps) {
  const { t } = useLanguage();
  const { token } = useAuth();
  const [settingsModal, setSettingsModal] = useState<{ open: boolean; patientId: string; patientName: string } | null>(null);
  const [alertSettings, setAlertSettings] = useState<Map<string, PatientAlertSettings>>(new Map());
  const [loadedThresholds, setLoadedThresholds] = useState<Map<string, PatientAlertThresholdsResponse | null>>(new Map());
  const [settingsLoading, setSettingsLoading] = useState(false);

  const getPatientAlertCount = (patientId: string) =>
    alerts.filter(a => a.patientId === patientId).length;

  const getSettings = (patientId: string): PatientAlertSettings =>
    alertSettings.get(patientId) || defaultAlertSettings;

  // Load alert thresholds from API when opening settings modal
  useEffect(() => {
    if (!settingsModal?.open || !settingsModal.patientId || !token) return;
    let cancelled = false;
    PatientService.getAlertThresholds(settingsModal.patientId, token)
      .then((data) => {
        if (cancelled) return;
        setLoadedThresholds(prev => new Map(prev).set(settingsModal.patientId!, data));
        setAlertSettings(prev => new Map(prev).set(settingsModal.patientId!, {
          biomarkerAlerts: data.biomarkerAlertEnabled,
          populationAlerts: data.hydrationAlertEnabled,
        }));
      })
      .catch(() => {
        if (cancelled) return;
        setLoadedThresholds(prev => new Map(prev).set(settingsModal.patientId!, null));
        setAlertSettings((prev) => new Map(prev).set(settingsModal.patientId!, defaultAlertSettings));
      })
      .finally(() => {
        if (!cancelled) setSettingsLoading(false);
      });
    return () => { cancelled = true; };
  }, [settingsModal?.open, settingsModal?.patientId, token]);

  const handleSaveSettings = async (settings: PatientAlertSettings) => {
    if (!settingsModal || !token) return;
    const { patientId } = settingsModal;
    setAlertSettings(prev => new Map(prev).set(patientId, settings));

    const stored = loadedThresholds.get(patientId);
    const body = {
      hydrationAlertEnabled: settings.populationAlerts,
      biomarkerAlertEnabled: settings.biomarkerAlerts,
      usg: stored?.usg ?? defaultThresholdsBody.usg,
      conductivity: stored?.conductivity ?? defaultThresholdsBody.conductivity,
      volume: stored?.volume ?? defaultThresholdsBody.volume,
      flowmetry: stored?.flowmetry ?? defaultThresholdsBody.flowmetry,
      hematuria: stored?.hematuria ?? defaultThresholdsBody.hematuria,
      pH: stored?.pH ?? defaultThresholdsBody.pH,
      colorimetry: stored?.colorimetry ?? defaultThresholdsBody.colorimetry,
      hydrationScore: stored?.hydrationScore ?? defaultThresholdsBody.hydrationScore,
    };

    const toTwoFloats = (v: number | number[]): [number, number] => {
      if (Array.isArray(v)) {
        const [a, b] = v;
        return [Number(a), Number(b ?? a)];
      }
      const n = Number(v);
      return [n, n];
    };
    const toTwoInts = (v: number | number[]): [number, number] => {
      if (Array.isArray(v)) {
        const [a, b] = v;
        return [Math.floor(Number(a)), Math.floor(Number(b ?? a))];
      }
      const n = Math.floor(Number(v));
      return [n, n];
    };
    const apiBody: Parameters<typeof PatientService.updateAlertThresholds>[1] = {
      hydrationAlertEnabled: body.hydrationAlertEnabled,
      biomarkerAlertEnabled: body.biomarkerAlertEnabled,
      usg: toTwoFloats(body.usg),
      conductivity: toTwoFloats(body.conductivity),
      volume: toTwoFloats(body.volume),
      flowmetry: toTwoFloats(body.flowmetry),
      hematuria: toTwoFloats(body.hematuria),
      pH: toTwoFloats(body.pH),
      colorimetry: toTwoInts(body.colorimetry),
      hydrationScore: toTwoInts(body.hydrationScore),
    };

    try {
      if (stored != null) {
        await PatientService.updateAlertThresholds(patientId, apiBody, token);
      } else {
        await PatientService.createAlertThresholds(patientId, apiBody, token);
        setLoadedThresholds(prev => new Map(prev).set(patientId, { ...body, patientId, createdAt: '', updatedAt: '' }));
      }
      toast.success(t('common.success'));
    } catch {
      toast.error(t('common.error'));
    }
  };

  return (
    <>
      <Card className="card-elevated">
        <CardHeader className="pb-3">
          <CardTitle className="flex items-center gap-2 text-base">
            <Users className="h-5 w-5 text-primary" />
            {t('practitioner.patients.title')}
            <span className="ml-auto rounded-full bg-primary/10 px-2 py-0.5 text-xs font-medium text-primary">
              {patients.length}
            </span>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          {patients.map((patient) => {
            const hydration = hydrationData.get(patient.id);
            const alertCount = getPatientAlertCount(patient.id);

            return (
              <div
                key={patient.id}
                className="flex w-full items-center gap-4 rounded-lg border border-border/50 bg-muted/30 p-4"
              >
                <div className="flex h-10 w-10 items-center justify-center rounded-full bg-primary/10 shrink-0">
                  <span className="font-semibold text-primary">
                    {patient.name.charAt(0)}
                  </span>
                </div>

                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 flex-wrap">
                    <h4 className="font-medium truncate">{patient.name}</h4>
                    {!patient.profileCompleted && (
                      <span title={t('practitioner.patients.profilePending')}>
                        <AlertCircle className="h-4 w-4 text-warning" />
                      </span>
                    )}
                    {alertCount > 0 && (
                      <Badge variant="secondary" className="text-xs px-2 py-0 h-5">
                        {t('practitioner.alertConfig.alertsCount', { count: alertCount })}
                      </Badge>
                    )}
                  </div>
                  <div className="flex items-center gap-3 mt-1">
                    {hydration && (
                      <StatusBadge status={hydration.state} size="sm" />
                    )}
                  </div>
                </div>

                <div className="flex items-center gap-2 shrink-0">
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => onViewPatient(patient.id)}
                    className="gap-1.5"
                  >
                    <Eye className="h-3.5 w-3.5" />
                    <span className="hidden sm:inline">{t('practitioner.patients.viewDetails')}</span>
                  </Button>
                  <Button
                    variant="ghost"
                    size="icon"
                    className="h-9 w-9"
                    title={t('practitioner.alertConfig.configureAlerts')}
                    onClick={() => {
                      setSettingsLoading(true);
                      setSettingsModal({ open: true, patientId: patient.id, patientName: patient.name });
                    }}
                  >
                    <Settings className="h-4 w-4" />
                  </Button>
                </div>
              </div>
            );
          })}

          {patients.length === 0 && (
            <div className="py-8 text-center text-muted-foreground">
              {t('practitioner.patients.noPatients')}
            </div>
          )}
        </CardContent>
      </Card>

      {settingsModal && (
        <AlertSettingsModal
          open={settingsModal.open}
          onOpenChange={(open) => {
            if (!open) setSettingsModal(null);
          }}
          patientName={settingsModal.patientName}
          settings={settingsLoading ? defaultAlertSettings : getSettings(settingsModal.patientId)}
          onSave={handleSaveSettings}
          loading={settingsLoading}
        />
      )}
    </>
  );
}
