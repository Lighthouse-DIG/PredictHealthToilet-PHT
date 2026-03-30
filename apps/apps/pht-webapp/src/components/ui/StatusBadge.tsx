import { cn } from '@/lib/utils';
import { HydrationState } from '@/types';
import { useLanguage } from '@/hooks/useLanguage';
interface StatusBadgeProps {
  status: HydrationState;
  size?: 'sm' | 'md' | 'lg';
  showIcon?: boolean;
}

// State configuration matching HydrationStateCard colors
const stateConfig: Record<HydrationState, {
  className: string;
  dotColor: string;
}> = {
  E0: {
    className: 'bg-success/10 text-success border-success/20',
    dotColor: 'bg-success'
  },
  E1: {
    className: 'bg-yellow-400/10 text-yellow-600 border-yellow-400/20',
    dotColor: 'bg-yellow-400'
  },
  E2: {
    className: 'bg-orange-500/10 text-orange-600 border-orange-500/20',
    dotColor: 'bg-orange-500'
  },
  E3: {
    className: 'bg-destructive/10 text-destructive border-destructive/20',
    dotColor: 'bg-destructive'
  },
  E4: {
    className: 'bg-blue-500/10 text-blue-600 border-blue-500/20',
    dotColor: 'bg-blue-500'
  }
};
const sizeClasses = {
  sm: 'px-2 py-0.5 text-xs',
  md: 'px-3 py-1 text-sm',
  lg: 'px-4 py-1.5 text-base'
};
export function StatusBadge({
  status,
  size = 'md',
  showIcon = true
}: StatusBadgeProps) {
  const { t } = useLanguage();
  const config = stateConfig[status];
  const label = t(`patient.hydrationState.legendLabels.${status}`);
  
  return (
    <span
      className={cn(
        'inline-flex items-center gap-1.5 rounded-full border font-medium',
        config.className,
        sizeClasses[size]
      )}
    >
      {showIcon && (
        <span className={cn('h-2 w-2 rounded-full', config.dotColor)} />
      )}
      {label}
    </span>
  );
}