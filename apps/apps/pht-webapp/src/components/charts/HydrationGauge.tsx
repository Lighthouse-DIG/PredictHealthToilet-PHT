import { HydrationData, HydrationState } from '@/types';
import { cn } from '@/lib/utils';
import { useLanguage } from '@/hooks/useLanguage';

interface HydrationGaugeProps {
  data: HydrationData;
  size?: 'sm' | 'md' | 'lg';
}

const sizeConfig = {
  sm: {
    width: 120,
    height: 120,
    strokeWidth: 8,
    fontSize: 'text-lg'
  },
  md: {
    width: 160,
    height: 160,
    strokeWidth: 10,
    fontSize: 'text-2xl'
  },
  lg: {
    width: 200,
    height: 200,
    strokeWidth: 12,
    fontSize: 'text-3xl'
  }
};

export function HydrationGauge({ data, size = 'md' }: HydrationGaugeProps) {
  const { t } = useLanguage();
  const config = sizeConfig[size];
  const radius = (config.width - config.strokeWidth) / 2;
  const circumference = radius * Math.PI * 2;
  
  // Support both new state-based and legacy riskProbability-based data
  const riskProbability = data.riskProbability ?? 0.5;
  const progress = 1 - riskProbability;
  const offset = circumference - progress * circumference;

  const getColor = () => {
    if (riskProbability < 0.3) return 'stroke-success';
    if (riskProbability < 0.6) return 'stroke-warning';
    return 'stroke-destructive';
  };

  const getStatusLabel = () => {
    // Support new state-based system
    if (data.state) {
      return t(`patient.hydrationState.stateLabels.${data.state}`);
    }
    // Legacy support
    switch (data.status) {
      case 'optimal':
        return t('patient.hydration.optimal');
      case 'mild_dehydration':
        return t('patient.hydration.mild');
      case 'moderate_dehydration':
        return t('patient.hydration.moderate');
      case 'severe_dehydration':
        return t('patient.hydration.severe');
      default:
        return t('patient.hydration.adequate');
    }
  };

  return (
    <div className="flex flex-col items-center gap-2">
      <div className="relative" style={{ width: config.width, height: config.width }}>
        <svg className="rotate-[-90deg]" width={config.width} height={config.width}>
          {/* Background circle */}
          <circle
            cx={config.width / 2}
            cy={config.width / 2}
            r={radius}
            strokeWidth={config.strokeWidth}
            fill="none"
            className="stroke-muted"
          />
          {/* Progress circle */}
          <circle
            cx={config.width / 2}
            cy={config.width / 2}
            r={radius}
            strokeWidth={config.strokeWidth}
            fill="none"
            strokeLinecap="round"
            className={cn('transition-all duration-1000', getColor())}
            style={{
              strokeDasharray: circumference,
              strokeDashoffset: offset
            }}
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center opacity-100 border-primary">
          <span className={cn('font-bold', config.fontSize)}>
            {Math.round((1 - riskProbability) * 100)}%
          </span>
          <span className="text-xs text-muted-foreground">{t('patient.hydration.title')}</span>
        </div>
      </div>
      <span className={cn(
        'text-sm font-medium',
        riskProbability < 0.3 ? 'text-success' : riskProbability < 0.6 ? 'text-warning' : 'text-destructive'
      )}>
        {getStatusLabel()}
      </span>
    </div>
  );
}
