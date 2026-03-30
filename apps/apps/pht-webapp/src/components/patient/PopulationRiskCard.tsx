import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Users } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';

interface PopulationRiskCardProps {
  risk: number;
  location: {
    city: string;
    state: string;
  };
}

export function PopulationRiskCard({ risk, location }: PopulationRiskCardProps) {
  const { t } = useLanguage();
  const riskPercentage = Math.round(risk * 100);
  
  // Determine risk level for styling
  const getRiskLevel = (percentage: number) => {
    if (percentage < 15) return 'low';
    if (percentage < 30) return 'medium';
    return 'high';
  };
  
  const riskLevel = getRiskLevel(riskPercentage);
  
  const riskColors = {
    low: 'text-green-600 dark:text-green-400',
    medium: 'text-yellow-600 dark:text-yellow-400',
    high: 'text-red-600 dark:text-red-400',
  };

  const bgColors = {
    low: 'bg-green-500/10',
    medium: 'bg-yellow-500/10',
    high: 'bg-red-500/10',
  };

  return (
    <Card className="card-elevated">
      <CardContent className="py-6">
        <div className="flex flex-col items-center gap-6 sm:flex-row sm:items-center sm:justify-between">
          {/* Left: Title and Icon */}
          <div className="flex items-center gap-3">
            <div className={`flex h-12 w-12 items-center justify-center rounded-full ${bgColors[riskLevel]}`}>
              <Users className={`h-6 w-6 ${riskColors[riskLevel]}`} />
            </div>
            <div>
              <h3 className="font-heading text-lg font-semibold text-foreground">
                {t('patient.populationRisk.title')}
              </h3>
              <p className="text-sm text-muted-foreground">
                {location.city}, {location.state}
              </p>
            </div>
          </div>

          {/* Center: Risk Percentage */}
          <div className="flex items-center gap-4">
            <div className={`flex h-20 w-20 items-center justify-center rounded-full ${bgColors[riskLevel]}`}>
              <span className={`text-3xl font-bold ${riskColors[riskLevel]}`}>
                {riskPercentage}%
              </span>
            </div>
          </div>

          {/* Right: Description */}
          <div className="max-w-xs text-center sm:text-right">
            <p className="text-sm text-muted-foreground leading-relaxed">
              {t('patient.populationRisk.description')}
            </p>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
