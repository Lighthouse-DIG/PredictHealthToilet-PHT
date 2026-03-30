import { useState, useEffect } from 'react';
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle } from '@/components/ui/dialog';
import { Switch } from '@/components/ui/switch';
import { Label } from '@/components/ui/label';
import { Activity, Users } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';

export interface PatientAlertSettings {
  biomarkerAlerts: boolean;
  populationAlerts: boolean;
}

interface AlertSettingsModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  patientName: string;
  settings: PatientAlertSettings;
  onSave: (settings: PatientAlertSettings) => void;
  loading?: boolean;
}

export function AlertSettingsModal({
  open,
  onOpenChange,
  patientName,
  settings,
  onSave,
  loading = false,
}: AlertSettingsModalProps) {
  const { t } = useLanguage();
  const [localSettings, setLocalSettings] = useState<PatientAlertSettings>(settings);

  useEffect(() => {
    setLocalSettings(settings);
  }, [settings]);

  const handleToggle = (key: keyof PatientAlertSettings) => {
    const updated = { ...localSettings, [key]: !localSettings[key] };
    setLocalSettings(updated);
    onSave(updated);
  };

  const toggleItems = [
    {
      key: 'biomarkerAlerts' as const,
      icon: Activity,
      label: t('practitioner.alertConfig.biomarkerAlerts'),
      desc: t('practitioner.alertConfig.biomarkerDesc'),
    },
    {
      key: 'populationAlerts' as const,
      icon: Users,
      label: t('practitioner.alertConfig.populationAlerts'),
      desc: t('practitioner.alertConfig.populationDesc'),
    },
  ];

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-md">
        <DialogHeader>
          <DialogTitle className="text-lg">
            {t('practitioner.alertConfig.title')}
          </DialogTitle>
          <DialogDescription>
            {t('practitioner.alertConfig.description')} — {patientName}
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-4 pt-2">
          {loading && (
            <div className="flex justify-center py-4">
              <div className="h-6 w-6 animate-spin rounded-full border-2 border-primary border-t-transparent" />
            </div>
          )}
          {!loading && toggleItems.map(({ key, icon: Icon, label, desc }) => (
            <div
              key={key}
              className="flex items-center justify-between gap-4 rounded-lg border border-border/50 bg-muted/30 p-4"
            >
              <div className="flex items-start gap-3 min-w-0">
                <Icon className="h-5 w-5 mt-0.5 text-primary shrink-0" />
                <div className="min-w-0">
                  <Label htmlFor={key} className="text-sm font-medium cursor-pointer">
                    {label}
                  </Label>
                  <p className="text-xs text-muted-foreground mt-0.5">{desc}</p>
                </div>
              </div>
              <Switch
                id={key}
                checked={localSettings[key]}
                onCheckedChange={() => handleToggle(key)}
              />
            </div>
          ))}
        </div>
      </DialogContent>
    </Dialog>
  );
}
