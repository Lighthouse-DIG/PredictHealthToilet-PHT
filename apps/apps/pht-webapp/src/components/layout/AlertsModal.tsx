import { useState } from 'react';
import { Bell, AlertTriangle, Thermometer, FileText, ChevronRight } from 'lucide-react';
import { formatDistanceToNow } from 'date-fns';
import { es, ca, enUS } from 'date-fns/locale';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { ScrollArea } from '@/components/ui/scroll-area';
import { useAlerts, CategorizedAlert } from '@/contexts/AlertsContext';
import { useAuth } from '@/contexts/AuthContext';
import { useLanguage } from '@/hooks/useLanguage';
import { cn } from '@/lib/utils';

const dateLocales = {
  en: enUS,
  es: es,
  ca: ca,
};

const alertIcons = {
  biomarker: AlertTriangle,
  population: Thermometer,
  form: FileText,
};

interface AlertItemProps {
  alert: CategorizedAlert;
  onNavigate: (alert: CategorizedAlert) => void;
}

function AlertItem({ alert, onNavigate }: AlertItemProps) {
  const { currentLanguage } = useLanguage();
  const Icon = alertIcons[alert.type];
  const locale = dateLocales[currentLanguage] || dateLocales.es;

  const handleClick = () => {
    onNavigate(alert);
  };

  // Only show timestamp for form alerts
  const showTimestamp = alert.type === 'form';

  return (
    <div
      className={cn(
        'group relative flex items-start gap-3 rounded-lg border p-3 transition-all cursor-pointer hover:bg-accent/50',
        'border-border/50 bg-card/50'
      )}
      onClick={handleClick}
    >
      <div className="flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-muted">
        <Icon className="h-4 w-4 text-muted-foreground" />
      </div>

      <div className="flex-1 min-w-0 pl-1">
        <div className="flex items-center gap-2">
          <span className="font-medium text-sm">{alert.patientName}</span>
        </div>
        <p className="mt-0.5 text-xs text-muted-foreground">
          {alert.message}
        </p>
        {showTimestamp && (
          <p className="mt-1 text-[10px] text-muted-foreground/70">
            {formatDistanceToNow(new Date(alert.timestamp), { addSuffix: true, locale })}
          </p>
        )}
      </div>

      <ChevronRight className="h-4 w-4 text-muted-foreground opacity-0 group-hover:opacity-100 transition-opacity" />
    </div>
  );
}

interface AlertSectionProps {
  title: string;
  icon: React.ReactNode;
  alerts: CategorizedAlert[];
  onNavigate: (alert: CategorizedAlert) => void;
}

function AlertSection({ title, icon, alerts, onNavigate }: AlertSectionProps) {
  if (alerts.length === 0) {
    return null;
  }

  return (
    <div className="space-y-2">
      <div className="flex items-center gap-2 sticky top-0 bg-background py-2 z-10">
        {icon}
        <h3 className="font-semibold text-sm">{title}</h3>
        <span className="ml-auto flex h-5 min-w-5 items-center justify-center rounded-full bg-muted px-1.5 text-[10px] font-medium text-muted-foreground">
          {alerts.length}
        </span>
      </div>
      <div className="space-y-2">
        {alerts.map(alert => (
          <AlertItem
            key={alert.id}
            alert={alert}
            onNavigate={onNavigate}
          />
        ))}
      </div>
    </div>
  );
}

export function AlertsModal() {
  const [open, setOpen] = useState(false);
  const { biomarkerAlerts, populationAlerts, formAlerts } = useAlerts();
  const { role } = useAuth();
  const { t } = useLanguage();

  // Don't show for patients (as per memory/auth/patient-role-restrictions)
  if (role === 'patient') {
    return null;
  }

  const handleNavigate = (alert: CategorizedAlert) => {
    // Navigation logic - for demo, we close modal
    // In a real app, this would use react-router navigation
    setOpen(false);
  };

  const totalAlerts = biomarkerAlerts.length + populationAlerts.length + formAlerts.length;
  const hasAlerts = totalAlerts > 0;

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger asChild>
        <Button variant="ghost" size="icon" className="relative">
          <Bell className="h-5 w-5" />
          {totalAlerts > 0 && (
            <span className="absolute -right-1 -top-1 flex h-4 w-4 items-center justify-center rounded-full bg-muted text-[10px] font-medium text-muted-foreground">
              {totalAlerts > 9 ? '9+' : totalAlerts}
            </span>
          )}
        </Button>
      </DialogTrigger>
      <DialogContent className="sm:max-w-md">
        <DialogHeader className="pb-2">
          <DialogTitle className="flex items-center gap-2">
            <Bell className="h-5 w-5 text-primary" />
            {t('practitioner.alerts.title', 'Alerts')}
            {totalAlerts > 0 && (
              <span className="ml-2 rounded-full bg-muted px-2 py-0.5 text-xs font-medium text-muted-foreground">
                {totalAlerts}
              </span>
            )}
          </DialogTitle>
        </DialogHeader>

        <ScrollArea className="max-h-[60vh] pr-4">
          {!hasAlerts ? (
            <div className="flex flex-col items-center justify-center py-8 text-center">
              <Bell className="h-12 w-12 text-muted-foreground/30 mb-3" />
              <p className="text-sm text-muted-foreground">
                {t('practitioner.alerts.noAlerts', 'No alerts at this time')}
              </p>
            </div>
          ) : (
            <div className="space-y-6">
              <AlertSection
                title={t('practitioner.alerts.biomarkerAlerts', 'Biomarker Status Alerts')}
                icon={<AlertTriangle className="h-4 w-4 text-muted-foreground" />}
                alerts={biomarkerAlerts}
                onNavigate={handleNavigate}
              />
              <AlertSection
                title={t('practitioner.alerts.populationAlerts', 'Population Alerts')}
                icon={<Thermometer className="h-4 w-4 text-muted-foreground" />}
                alerts={populationAlerts}
                onNavigate={handleNavigate}
              />
              <AlertSection
                title={t('practitioner.alerts.formAlerts', 'Pending Forms Alerts')}
                icon={<FileText className="h-4 w-4 text-muted-foreground" />}
                alerts={formAlerts}
                onNavigate={handleNavigate}
              />
            </div>
          )}
        </ScrollArea>
      </DialogContent>
    </Dialog>
  );
}
