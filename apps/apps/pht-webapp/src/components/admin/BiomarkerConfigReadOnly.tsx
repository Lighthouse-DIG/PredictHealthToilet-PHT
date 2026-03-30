import { BIOMARKER_CONFIG } from '@/config/biomarkers';
import { Card, CardContent } from '@/components/ui/card';
import { useLanguage } from '@/hooks/useLanguage';
import { Lock } from 'lucide-react';
import { Badge } from '@/components/ui/badge';

export function BiomarkerConfigReadOnly() {
  const { t } = useLanguage();
  const biomarkers = Object.values(BIOMARKER_CONFIG);

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-2">
        <span className="inline-flex items-center gap-1 rounded-full border border-muted-foreground/20 bg-muted/50 px-2.5 py-1 text-xs text-muted-foreground">
          <Lock className="h-3 w-3" />
          {t('admin.biomarkers.readOnly')}
        </span>
      </div>
      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        {biomarkers.map((cfg) => (
          <Card key={cfg.key} className="card-elevated">
            <CardContent className="p-4">
              <div className="mb-3 flex items-center justify-between">
                <h4 className="text-sm font-semibold text-foreground">{t(cfg.labelKey)}</h4>
                <Badge variant="outline" className="text-xs font-mono">
                  {cfg.unit}
                </Badge>
              </div>
              <div className="space-y-2">
                <div className="flex items-center justify-between rounded-md bg-muted/50 px-3 py-2">
                  <span className="text-xs text-muted-foreground">{t('admin.biomarkers.normalRange')}</span>
                  <span className="font-mono text-sm font-medium text-foreground">
                    {cfg.normalRange.min} – {cfg.normalRange.max}
                  </span>
                </div>
                {cfg.expectedRange && (
                  <div className="flex items-center justify-between rounded-md px-3 py-2">
                    <span className="text-xs text-muted-foreground">{t('admin.biomarkers.expectedRange')}</span>
                    <span className="font-mono text-xs text-muted-foreground">
                      {cfg.expectedRange.min} – {cfg.expectedRange.max}
                    </span>
                  </div>
                )}
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
