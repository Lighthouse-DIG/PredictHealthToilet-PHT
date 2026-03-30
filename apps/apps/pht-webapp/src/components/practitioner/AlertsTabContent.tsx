import { Bell, AlertTriangle, Thermometer, FileText, ChevronRight } from 'lucide-react';
import { formatDistanceToNow } from 'date-fns';
import { es, ca, enUS } from 'date-fns/locale';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { useAlerts, CategorizedAlert, AlertNavigationContext } from '@/contexts/AlertsContext';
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
  onNavigate: (patientId: string, context: AlertNavigationContext) => void;
}

function AlertItem({ alert, onNavigate }: AlertItemProps) {
  const { currentLanguage } = useLanguage();
  const { getNavigationContext } = useAlerts();
  const Icon = alertIcons[alert.type];
  const locale = dateLocales[currentLanguage] || dateLocales.es;

  const handleClick = () => {
    const navContext = getNavigationContext(alert);
    onNavigate(alert.patientId, navContext);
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
  onNavigate: (patientId: string, context: AlertNavigationContext) => void;
}

function AlertSection({ title, icon, alerts, onNavigate }: AlertSectionProps) {
  if (alerts.length === 0) {
    return null;
  }

  return (
    <div className="space-y-2">
      <div className="flex items-center gap-2 py-2">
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

interface AlertsTabContentProps {
  onViewPatient: (patientId: string, context?: AlertNavigationContext) => void;
  assignedPatientIds: string[];
}

export function AlertsTabContent({ onViewPatient, assignedPatientIds }: AlertsTabContentProps) {
  const { biomarkerAlerts, populationAlerts } = useAlerts();
  const { t } = useLanguage();
  const filteredBiomarker = biomarkerAlerts.filter(a => assignedPatientIds.includes(a.patientId));
  const filteredPopulation = populationAlerts.filter(a => assignedPatientIds.includes(a.patientId));

  const totalAlerts = filteredBiomarker.length + filteredPopulation.length;
  const hasAlerts = totalAlerts > 0;

  const handleNavigate = (patientId: string, context: AlertNavigationContext) => {
    onViewPatient(patientId, context);
  };

  return (
    <Card className="card-elevated">
      <CardHeader className="pb-3">
        <CardTitle className="flex items-center gap-2 text-base">
          <Bell className="h-5 w-5 text-primary" />
          {t('practitioner.alerts.title')}
          {totalAlerts > 0 && (
            <span className="ml-2 rounded-full bg-muted px-2 py-0.5 text-xs font-medium text-muted-foreground">
              {totalAlerts}
            </span>
          )}
        </CardTitle>
      </CardHeader>
      <CardContent>
        {!hasAlerts ? (
          <div className="flex flex-col items-center justify-center py-12 text-center">
            <div className="flex h-16 w-16 items-center justify-center rounded-full bg-success/10 mb-4">
              <Bell className="h-8 w-8 text-success" />
            </div>
            <h3 className="font-semibold">{t('practitioner.alerts.noAlerts')}</h3>
          </div>
        ) : (
          <div className="space-y-6">
            <AlertSection
              title={t('practitioner.alerts.biomarkerAlerts')}
              icon={<AlertTriangle className="h-4 w-4 text-muted-foreground" />}
              alerts={filteredBiomarker}
              onNavigate={handleNavigate}
            />
            <AlertSection
              title={t('practitioner.alerts.populationAlerts')}
              icon={<Thermometer className="h-4 w-4 text-muted-foreground" />}
              alerts={filteredPopulation}
              onNavigate={handleNavigate}
            />
          </div>
        )}
      </CardContent>
    </Card>
  );
}
