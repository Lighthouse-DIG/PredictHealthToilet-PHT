import { BiomarkerReading, BiomarkerType } from '@/types';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { BiomarkerChart } from '@/components/charts/BiomarkerChart';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

interface BiomarkerCardProps {
  biomarkerType: BiomarkerType;
  readings: BiomarkerReading[];
  latestReading?: BiomarkerReading;
}

export function BiomarkerCard({ biomarkerType, readings, latestReading }: BiomarkerCardProps) {
  const getTrend = () => {
    const typeReadings = readings
      .filter(r => r.biomarkerId === biomarkerType.id)
      .sort((a, b) => new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime());

    if (typeReadings.length < 2) return 'stable';

    const diff = typeReadings[0].value - typeReadings[1].value;
    if (Math.abs(diff) < 0.01) return 'stable';
    return diff > 0 ? 'up' : 'down';
  };

  const trend = getTrend();

  return (
    <Card className="card-elevated overflow-hidden">
      <CardHeader className="pb-2">
        <div className="flex items-start justify-between">
          <div>
            <CardTitle className="text-base font-semibold">{biomarkerType.name}</CardTitle>
            <p className="text-xs text-muted-foreground">Unit: {biomarkerType.unit}</p>
          </div>
        </div>
      </CardHeader>
      <CardContent>
        {/* Current Value */}
        {latestReading && (
          <div className="mb-4 flex items-center gap-3">
            <span className="text-3xl font-bold">{latestReading.value.toFixed(2)}</span>
            <span className="text-sm text-muted-foreground">{biomarkerType.unit}</span>
            <div className="ml-auto flex items-center gap-1 text-sm">
              {trend === 'up' && <TrendingUp className="h-4 w-4 text-warning" />}
              {trend === 'down' && <TrendingDown className="h-4 w-4 text-info" />}
              {trend === 'stable' && <Minus className="h-4 w-4 text-muted-foreground" />}
            </div>
          </div>
        )}

        {/* Normal Range */}
        <div className="mb-4 flex items-center gap-2 text-xs text-muted-foreground">
          <span>Normal range:</span>
          <span className="font-medium">
            {biomarkerType.normalMin} - {biomarkerType.normalMax} {biomarkerType.unit}
          </span>
        </div>

        {/* Chart */}
        <BiomarkerChart readings={readings} biomarkerType={biomarkerType} />
      </CardContent>
    </Card>
  );
}