import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { HydrationData, HydrationState } from '@/types';
import { useLanguage } from '@/hooks/useLanguage';
import { Droplets, Info, ChevronDown } from 'lucide-react';
import { cn } from '@/lib/utils';
import {
  Tooltip,
  TooltipContent,
  TooltipProvider,
  TooltipTrigger,
} from '@/components/ui/tooltip';
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from '@/components/ui/collapsible';
import { HYDRATION_STATES } from '@/lib/api/patients';

interface HydrationStateCardProps {
  data?: HydrationData;
}

// State configuration with colors
const stateConfig: Record<HydrationState, { 
  color: string; 
  bgColor: string;
  borderColor: string;
}> = {
  E0: { 
    color: 'bg-success', 
    bgColor: 'bg-success/10',
    borderColor: 'border-success/20'
  },
  E1: { 
    color: 'bg-yellow-400', 
    bgColor: 'bg-yellow-400/10',
    borderColor: 'border-yellow-400/20'
  },
  E2: { 
    color: 'bg-orange-500', 
    bgColor: 'bg-orange-500/10',
    borderColor: 'border-orange-500/20'
  },
  E3: { 
    color: 'bg-destructive', 
    bgColor: 'bg-destructive/10',
    borderColor: 'border-destructive/20'
  },
  E4: { 
    color: 'bg-blue-500', 
    bgColor: 'bg-blue-500/10',
    borderColor: 'border-blue-500/20'
  },
};

export function HydrationStateCard({ data }: HydrationStateCardProps) {
  const { t } = useLanguage();
  const [isExplanationOpen, setIsExplanationOpen] = useState(false);
  const currentState = data?.state;

  if (!data) {
    return (
      <Card className="card-elevated border-2 border-border/50">
        <CardHeader className="pb-4">
          <CardTitle className="flex items-center gap-2 text-lg">
            <Droplets className="h-5 w-5 text-primary" />
            {t('patient.hydrationState.title')}
          </CardTitle>
        </CardHeader>
        <CardContent className="flex flex-col items-center">
          <p className="text-muted-foreground py-4">{t('patient.hydrationState.noData')}</p>
        </CardContent>
      </Card>
    );
  }

  const config = stateConfig[data.state];

  return (
    <Card className={cn('card-elevated', config.borderColor, 'border-2')}>
      <CardHeader className="pb-4">
        <div className="flex items-center justify-between">
          <CardTitle className="flex items-center gap-2 text-lg">
            <Droplets className="h-5 w-5 text-primary" />
            {t('patient.hydrationState.title')}
          </CardTitle>
        </div>
      </CardHeader>
      
      {/* State Indicators - Large circles with labels */}
      <div className="px-6 pb-4">
        <div className="flex items-start justify-center gap-8 rounded-lg bg-muted/30 px-6 py-5 border border-border/50">
          {HYDRATION_STATES.map((state) => (
            <div key={state} className="flex flex-col items-center gap-2">
              <div
                className={cn(
                  'h-12 w-12 rounded-full transition-all duration-300',
                  stateConfig[state].color,
                  state === currentState
                    ? cn(
                        'ring-[3px] ring-offset-2 ring-offset-background scale-110',
                        state === 'E0' && 'ring-success/60',
                        state === 'E1' && 'ring-yellow-400/60',
                        state === 'E2' && 'ring-orange-500/60',
                        state === 'E3' && 'ring-destructive/60',
                        state === 'E4' && 'ring-blue-500/60',
                      )
                    : 'opacity-50'
                )}
                aria-label={t(`patient.hydrationState.legendLabels.${state}`)}
              />
              <span className={cn(
                'text-xs font-medium text-center max-w-[70px] leading-tight',
                state === currentState ? 'text-foreground' : 'text-muted-foreground'
              )}>
                {t(`patient.hydrationState.legendLabels.${state}`)}
              </span>
            </div>
          ))}
        </div>
      </div>
      
      <CardContent className="space-y-6">        
        {/* Explanation - Collapsible, secondary, at bottom */}
        <div className="rounded-lg border-2 border-success/30">
          <Collapsible open={isExplanationOpen} onOpenChange={setIsExplanationOpen}>
            <CollapsibleTrigger className="flex w-full items-center justify-between rounded-lg px-4 py-3 text-left transition-colors hover:bg-muted/50">
              <span className="text-base font-medium text-muted-foreground">
                {t('patient.hydrationState.explanation')}
              </span>
              <ChevronDown 
                className={cn(
                  'h-5 w-5 text-muted-foreground transition-transform duration-200',
                  isExplanationOpen && 'rotate-180'
                )} 
              />
            </CollapsibleTrigger>
            <CollapsibleContent className="overflow-hidden data-[state=closed]:animate-accordion-up data-[state=open]:animate-accordion-down">
              <div className="px-4 pt-2 pb-3">
                <p className="text-base text-foreground leading-relaxed">
                  {data.explanation}
                </p>
              </div>
            </CollapsibleContent>
          </Collapsible>
        </div>
        
        {/* Footer - Info note */}
        <div className="flex items-center gap-2 pt-2 text-xs text-muted-foreground">
          <TooltipProvider>
            <Tooltip>
              <TooltipTrigger asChild>
                <div className="flex cursor-help items-center gap-1">
                  <Info className="h-3.5 w-3.5" />
                  <span>{t('patient.hydrationState.disclaimer')}</span>
                </div>
              </TooltipTrigger>
              <TooltipContent className="max-w-xs">
                <p>{t('patient.hydrationState.disclaimerFull')}</p>
              </TooltipContent>
            </Tooltip>
          </TooltipProvider>
        </div>
      </CardContent>
    </Card>
  );
}
