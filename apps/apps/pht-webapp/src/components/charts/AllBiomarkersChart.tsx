import { useMemo } from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';
import { BiomarkerReading, BiomarkerType } from '@/types';
import { format } from 'date-fns';
import { es, ca, enUS } from 'date-fns/locale';
import { useLanguage } from '@/hooks/useLanguage';
import { getBiomarkerConfig, formatBiomarkerValue, getPhInterpretation } from '@/config/biomarkers';
import { BIOMARKER_COLORS } from './chartConstants';

interface ChartDataPoint {
  date: string;
  [key: string]: string | number;
}

interface AllBiomarkersChartProps {
  readings: BiomarkerReading[];
  biomarkerTypes: BiomarkerType[];
}

export function AllBiomarkersChart({ readings, biomarkerTypes }: AllBiomarkersChartProps) {
  const { t, i18n } = useLanguage();

  const dateLocale = i18n.language === 'es' ? es : i18n.language === 'ca' ? ca : enUS;

  // Store original values for tooltip display — keyed by full timestamp + biomarkerId
  const originalValuesMap = useMemo(() => {
    const map = new Map<string, number>();
    readings.forEach((reading) => {
      const dateKey = format(new Date(reading.timestamp), 'dd MMM HH:mm', { locale: dateLocale });
      const key = `${dateKey}-${reading.biomarkerId}`;
      map.set(key, reading.value);
    });
    return map;
  }, [readings, dateLocale]);

  const chartData = useMemo(() => {
    // Each reading is a separate data point (per-void)
    const points: ChartDataPoint[] = [];

    // Group readings by exact timestamp
    const tsMap = new Map<number, ChartDataPoint>();

    readings.forEach((reading) => {
      const ts = new Date(reading.timestamp).getTime();
      const biomarker = biomarkerTypes.find((t) => t.id === reading.biomarkerId);
      if (!biomarker) return;

      const range = biomarker.criticalMax - biomarker.criticalMin;
      const normalizedValue = ((reading.value - biomarker.criticalMin) / range) * 100;

      if (!tsMap.has(ts)) {
        const dateKey = format(new Date(reading.timestamp), 'dd MMM HH:mm', { locale: dateLocale });
        tsMap.set(ts, { date: dateKey });
      }

      const entry = tsMap.get(ts)!;
      entry[reading.biomarkerId] = Math.max(0, Math.min(100, normalizedValue));
    });

    // Sort by timestamp
    const sortedEntries = Array.from(tsMap.entries()).sort(([a], [b]) => a - b);
    sortedEntries.forEach(([, point]) => points.push(point));

    return points;
  }, [readings, biomarkerTypes, dateLocale]);

  // Get localized biomarker label
  const getBiomarkerLabel = (biomarkerId: string): string => {
    const config = getBiomarkerConfig(biomarkerId);
    if (config) {
      return t(config.labelKey);
    }
    const biomarker = biomarkerTypes.find((t) => t.id === biomarkerId);
    return biomarker?.name || biomarkerId;
  };

  if (chartData.length === 0) {
    return (
      <div className="flex h-48 items-center justify-center text-muted-foreground">
        {t('common.noData')}
      </div>
    );
  }

  return (
    <div className="h-56 w-full">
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
            domain={[0, 100]}
            tickFormatter={(value) => {
              if (value === 0) return t('patient.biomarkers.chartLow');
              if (value === 50) return t('patient.biomarkers.chartMid');
              if (value === 100) return t('patient.biomarkers.chartHigh');
              return '';
            }}
            ticks={[0, 50, 100]}
          />
          <Tooltip
            contentStyle={{
              backgroundColor: 'hsl(var(--card))',
              border: '1px solid hsl(var(--border))',
              borderRadius: '8px',
              fontSize: '12px',
            }}
            labelFormatter={(label: string) => {
              return `${label}  ·  ${t('patient.biomarkers.perVoidLabel')}`;
            }}
            formatter={(value: number, name: string, props: { payload?: ChartDataPoint }) => {
              const config = getBiomarkerConfig(name);
              const label = getBiomarkerLabel(name);
              
              if (!props.payload) return [value, label];
              
              const dateKey = props.payload.date;
              const originalValue = originalValuesMap.get(`${dateKey}-${name}`);
              
              if (originalValue !== undefined && config) {
                const formattedValue = formatBiomarkerValue(originalValue, config.type, config.decimals);
                let display = config.unit ? `${formattedValue} ${config.unit}` : formattedValue;
                if (name === 'ph') {
                  display += ` (${t(`patient.biomarkers.ph.${getPhInterpretation(originalValue)}`)})`;
                }
                return [display, label];
              }
              
              const biomarker = biomarkerTypes.find((t) => t.id === name);
              if (originalValue !== undefined && biomarker) {
                return [`${originalValue.toFixed(2)} ${biomarker.unit}`, label];
              }
              
              return [value, label];
            }}
          />
          {biomarkerTypes.map((type, index) => (
            <Line
              key={type.id}
              type="monotone"
              dataKey={type.id}
              stroke={BIOMARKER_COLORS[index % BIOMARKER_COLORS.length]}
              strokeWidth={2}
              dot={{ fill: BIOMARKER_COLORS[index % BIOMARKER_COLORS.length], strokeWidth: 1, r: 3 }}
              activeDot={{ fill: BIOMARKER_COLORS[index % BIOMARKER_COLORS.length], strokeWidth: 2, r: 5 }}
              connectNulls
            />
          ))}
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}