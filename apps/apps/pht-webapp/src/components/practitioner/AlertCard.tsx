import { Alert, AlertType } from '@/types';
import { Card, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { 
  AlertTriangle, 
  Thermometer, 
  FileText,
  Check,
  ChevronRight 
} from 'lucide-react';
import { formatDistanceToNow } from 'date-fns';
import { es, ca, enUS } from 'date-fns/locale';
import { cn } from '@/lib/utils';
import { useLanguage } from '@/hooks/useLanguage';

interface AlertCardProps {
  alert: Alert;
  onMarkRead: (id: string) => void;
  onViewPatient: (patientId: string) => void;
}

const alertIcons: Record<AlertType, React.ComponentType<{ className?: string }>> = {
  biomarker: AlertTriangle,
  population: Thermometer,
  form: FileText,
};

const dateLocales = {
  en: enUS,
  es: es,
  ca: ca,
};

export function AlertCard({ alert, onMarkRead, onViewPatient }: AlertCardProps) {
  const { t, currentLanguage } = useLanguage();
  const Icon = alertIcons[alert.type];
  const locale = dateLocales[currentLanguage] || dateLocales.es;

  return (
    <Card className={cn(
      'card-elevated transition-all border-border/50 bg-card/50',
      !alert.read && 'ring-2 ring-primary/20'
    )}>
      <CardContent className="flex items-start gap-4 p-4">
        <div className={cn(
          'flex h-10 w-10 flex-shrink-0 items-center justify-center rounded-full',
          alert.type === 'biomarker' ? 'bg-warning/20' :
          alert.type === 'population' ? 'bg-destructive/20' :
          'bg-primary/10'
        )}>
          <Icon className={cn(
            'h-5 w-5',
            alert.type === 'biomarker' ? 'text-warning' :
            alert.type === 'population' ? 'text-destructive' :
            'text-primary'
          )} />
        </div>

        <div className="flex-1 min-w-0">
          <span className="font-semibold">{alert.patientName}</span>
          <p className="mt-1 text-sm text-muted-foreground">
            {alert.message}
          </p>
          <p className="mt-2 text-xs text-muted-foreground">
            {formatDistanceToNow(new Date(alert.timestamp), { addSuffix: true, locale })}
          </p>
        </div>

        <div className="flex flex-shrink-0 items-center gap-2">
          {!alert.read && (
            <span className="h-2.5 w-2.5 rounded-full bg-primary" />
          )}
          {!alert.read && (
            <Button
              variant="ghost"
              size="sm"
              onClick={() => onMarkRead(alert.id)}
              className="h-8 w-8 p-0"
              title={t('practitioner.alerts.markRead')}
            >
              <Check className="h-4 w-4" />
            </Button>
          )}
          <Button
            variant="outline"
            size="sm"
            onClick={() => onViewPatient(alert.patientId)}
            className="gap-1"
          >
            {t('common.view')}
            <ChevronRight className="h-4 w-4" />
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}
