import { HeatwaveForecast } from '@/types';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Sun, CloudSun, Thermometer, AlertTriangle } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useLanguage } from '@/hooks/useLanguage';

interface WeatherForecastProps {
  forecast: HeatwaveForecast[];
}

const alertColors = {
  none: 'bg-muted',
  yellow: 'bg-yellow-100 border-yellow-300',
  orange: 'bg-orange-100 border-orange-300',
  red: 'bg-red-100 border-red-300',
};

const alertTextColors = {
  none: 'text-foreground',
  yellow: 'text-yellow-800',
  orange: 'text-orange-800',
  red: 'text-red-800',
};

export function WeatherForecast({ forecast }: WeatherForecastProps) {
  const { t, formatRelativeDay, formatDate } = useLanguage();
  const hasHeatwaveAlert = forecast.some(f => f.heatwaveAlert);

  return (
    <Card className="card-elevated">
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2 text-base">
            <Thermometer className="h-5 w-5 text-primary" />
            {t('weather.title')}
          </CardTitle>
          {hasHeatwaveAlert && (
            <div className="flex items-center gap-1 rounded-full bg-destructive/10 px-3 py-1 text-xs font-medium text-destructive">
              <AlertTriangle className="h-3 w-3" />
              {t('weather.heatwaveAlert')}
            </div>
          )}
        </div>
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-7 gap-2">
          {forecast.slice(0, 7).map((day, index) => (
            <div
              key={index}
              className={cn(
                'flex flex-col items-center rounded-lg border p-3 transition-colors',
                alertColors[day.alertLevel],
                day.heatwaveAlert && 'shadow-sm'
              )}
            >
              <span className="text-xs font-medium text-muted-foreground">
                {formatRelativeDay(new Date(day.date))}
              </span>
              <span className="text-xs text-muted-foreground">
                {formatDate(new Date(day.date), 'dd')}
              </span>
              <div className="my-2">
                {day.maxTemperature > 35 ? (
                  <Sun className={cn('h-6 w-6', alertTextColors[day.alertLevel])} />
                ) : (
                  <CloudSun className="h-6 w-6 text-muted-foreground" />
                )}
              </div>
              <span className={cn(
                'text-lg font-bold',
                alertTextColors[day.alertLevel]
              )}>
                {Math.round(day.maxTemperature)}°
              </span>
              {day.heatwaveAlert && (
                <AlertTriangle className={cn('mt-1 h-4 w-4', alertTextColors[day.alertLevel])} />
              )}
            </div>
          ))}
        </div>
        {hasHeatwaveAlert && (
          <p className="mt-4 text-sm text-destructive">
            ⚠️ {t('weather.heatwaveWarning')}
          </p>
        )}
      </CardContent>
    </Card>
  );
}
