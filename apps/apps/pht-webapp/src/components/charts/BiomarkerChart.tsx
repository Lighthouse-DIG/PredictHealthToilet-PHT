import { useMemo } from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  ReferenceLine,
} from 'recharts';
import { BiomarkerReading, BiomarkerType } from '@/types';
import { format } from 'date-fns';
import { useLanguage } from '@/hooks/useLanguage';
import { getBiomarkerConfig, formatBiomarkerValue } from '@/config/biomarkers';

interface BiomarkerChartProps {
  readings: BiomarkerReading[];
  biomarkerType: BiomarkerType;
}

export function BiomarkerChart({ readings, biomarkerType }: BiomarkerChartProps) {
  const { t } = useLanguage();
  
  const config = getBiomarkerConfig(biomarkerType.id);
  
  const chartData = useMemo(() => {
    return readings
      .filter(r => r.biomarkerId === biomarkerType.id)
      .sort((a, b) => new Date(a.timestamp).getTime() - new Date(b.timestamp).getTime())
      .map(r => ({
        date: format(new Date(r.timestamp), 'MMM dd'),
        value: r.value,
        status: r.status,
      }));
  }, [readings, biomarkerType]);

  // Get the localized label
  const biomarkerLabel = config ? t(config.labelKey) : biomarkerType.name;
  
  // Get the unit from config or fallback to type
  const unit = config?.unit || biomarkerType.unit;

  return (
    <div className="h-48 w-full">
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={chartData} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
          <XAxis
            dataKey="date"
            tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }}
            axisLine={{ stroke: 'hsl(var(--border))' }}
          />
          <YAxis
            tick={{ fontSize: 11, fill: 'hsl(var(--muted-foreground))' }}
            axisLine={{ stroke: 'hsl(var(--border))' }}
            domain={[
              config?.expectedRange ? config.expectedRange.min : biomarkerType.criticalMin * 0.95,
              config?.expectedRange ? config.expectedRange.max : biomarkerType.criticalMax * 1.05,
            ]}
            tickFormatter={(value: number) => {
              if (config) {
                return formatBiomarkerValue(value, config.type, config.decimals);
              }
              return String(value);
            }}
          />
          <Tooltip
            contentStyle={{
              backgroundColor: 'hsl(var(--card))',
              border: '1px solid hsl(var(--border))',
              borderRadius: '8px',
              fontSize: '12px',
            }}
            labelFormatter={(label: string, payload: Array<{ payload?: { fullDate?: string } }>) => {
              const fullDate = payload?.[0]?.payload?.fullDate || label;
              return fullDate;
            }}
            formatter={(value: number) => {
              const formattedValue = config 
                ? formatBiomarkerValue(value, config.type, config.decimals)
                : value.toFixed(2);
              return [`${formattedValue} ${unit}`, biomarkerLabel];
            }}
          />
          <ReferenceLine
            y={biomarkerType.normalMin}
            stroke="hsl(var(--success))"
            strokeDasharray="5 5"
            strokeOpacity={0.5}
          />
          <ReferenceLine
            y={biomarkerType.normalMax}
            stroke="hsl(var(--success))"
            strokeDasharray="5 5"
            strokeOpacity={0.5}
          />
          <Line
            type="monotone"
            dataKey="value"
            stroke="hsl(var(--primary))"
            strokeWidth={2}
            dot={{
              fill: 'hsl(var(--primary))',
              strokeWidth: 2,
              r: 4,
            }}
            activeDot={{
              fill: 'hsl(var(--primary))',
              strokeWidth: 2,
              r: 6,
            }}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
