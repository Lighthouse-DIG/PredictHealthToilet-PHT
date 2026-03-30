import { useState } from 'react';
import { Card, CardContent } from '@/components/ui/card';
import { Thermometer, AlertTriangle, MapPin, Info, ChevronDown, Sun } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { useLanguage } from '@/hooks/useLanguage';
import { PatientLocation } from '@/types';
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from '@/components/ui/tooltip';
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from '@/components/ui/collapsible';
import { getSpainStatesSortedByLocale, getSpainStateName } from '@/config/countries';
import type { LanguageCode } from '@/config/countries';

interface PopulationDehydrationCardProps {
  risk?: number;
  location: PatientLocation;
  isHeatWave?: boolean;
}

type RiskLevel = 'low' | 'medium' | 'high';

const getRiskLevel = (percentage: number): RiskLevel => {
  if (percentage < 15) return 'low';
  if (percentage < 30) return 'medium';
  return 'high';
};

const riskLevelKeys: Record<RiskLevel, string> = {
  low: 'patient.populationDehydration.riskLevelLow',
  medium: 'patient.populationDehydration.riskLevelMedium',
  high: 'patient.populationDehydration.riskLevelHigh'
};

const riskColors = {
  low: 'text-green-600 dark:text-green-400',
  medium: 'text-amber-600 dark:text-amber-400',
  high: 'text-red-600 dark:text-red-400',
};

const riskBgGradients = {
  low: 'from-green-500/20 to-emerald-500/10',
  medium: 'from-amber-500/20 to-yellow-500/10',
  high: 'from-red-500/20 to-orange-500/10',
};

const riskIconBg = {
  low: 'bg-green-500/15',
  medium: 'bg-amber-500/15',
  high: 'bg-red-500/15',
};

const trafficLightColors = {
  low: { active: 'bg-green-500 shadow-green-500/50', inactive: 'bg-muted-foreground/20' },
  medium: { active: 'bg-amber-500 shadow-amber-500/50', inactive: 'bg-muted-foreground/20' },
  high: { active: 'bg-red-500 shadow-red-500/50', inactive: 'bg-muted-foreground/20' },
};

export function PopulationDehydrationCard({
  risk,
  location,
  isHeatWave
}: PopulationDehydrationCardProps) {
  const { currentLanguage } = useLanguage();
  const { t } = useTranslation('translation');
  const language = currentLanguage as LanguageCode;
  const sortedStates = getSpainStatesSortedByLocale(language);
  const cityName = sortedStates.find((s) => s.code === location.state)?.cities?.find((c) => c.code === location.city)?.names[language] ?? location.city;
  const [isExplainOpen, setIsExplainOpen] = useState(false);
  const riskPercentage = Math.round((risk ?? 0) * 100);
  const riskLevel = getRiskLevel(riskPercentage);
  const hasData = risk !== undefined && risk !== null;

  return (
    <Card className="overflow-hidden border-border/40">
      <CardContent className="p-0">
        {/* Header with title – always visible */}
        <div className={`bg-gradient-to-r ${hasData ? riskBgGradients[riskLevel] : 'from-muted/30 to-muted/10'} px-5 py-4`}>
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className={`flex h-10 w-10 items-center justify-center rounded-xl ${hasData ? riskIconBg[riskLevel] : 'bg-muted/50'}`}>
                <Thermometer className={`h-5 w-5 ${hasData ? riskColors[riskLevel] : 'text-muted-foreground'}`} />
              </div>
              <div>
                <h3 className="font-heading text-base font-semibold text-foreground">
                  {t('patient.populationDehydration.title')}
                </h3>
                <div className="flex items-center gap-1.5 mt-0.5">
                  <MapPin className="h-3 w-3 text-muted-foreground" />
                  <span className="text-xs text-muted-foreground">
                    {cityName}, {getSpainStateName(location.state, language)}
                  </span>
                </div>
              </div>
            </div>

            {isHeatWave && (
              <div className="flex items-center gap-1.5 rounded-full bg-destructive/10 px-3 py-1.5 text-xs font-semibold text-destructive">
                <AlertTriangle className="h-3.5 w-3.5" />
                {t('patient.populationDehydration.heatwaveAlert')}
              </div>
            )}
          </div>
        </div>

        {hasData ? (
          <>
            {/* Traffic light + info body */}
            <div className="px-5 py-5">
              <div className="flex items-center gap-6">
                <div className="flex flex-col items-center gap-1.5 rounded-2xl bg-muted/40 px-4 py-4">
                  <div className={`h-5 w-5 rounded-full transition-all ${
                    riskLevel === 'high' ? `${trafficLightColors.high.active} shadow-lg` : trafficLightColors.high.inactive
                  }`} />
                  <div className={`h-5 w-5 rounded-full transition-all ${
                    riskLevel === 'medium' ? `${trafficLightColors.medium.active} shadow-lg` : trafficLightColors.medium.inactive
                  }`} />
                  <div className={`h-5 w-5 rounded-full transition-all ${
                    riskLevel === 'low' ? `${trafficLightColors.low.active} shadow-lg` : trafficLightColors.low.inactive
                  }`} />
                </div>
                <div className="flex-1 space-y-2">
                  <span className={`text-lg font-bold ${riskColors[riskLevel]}`}>
                    {t(riskLevelKeys[riskLevel])}
                  </span>
                  <p className="text-sm leading-relaxed text-muted-foreground">
                    {t('patient.populationDehydration.forecastDescription')}
                  </p>
                  {isHeatWave && (
                    <div className="flex items-start gap-2 rounded-lg bg-destructive/5 p-2.5 text-xs text-destructive">
                      <Sun className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                      <span>{t('patient.populationDehydration.highTempsAlert')}</span>
                    </div>
                  )}
                </div>
              </div>
            </div>

            {/* Explainability accordion */}
        <Collapsible open={isExplainOpen} onOpenChange={setIsExplainOpen}>
          <div className="border-t border-border/30 px-5 py-3">
            <CollapsibleTrigger asChild>
              <button className="flex w-full items-center justify-between rounded-lg px-3 py-2 text-xs font-medium text-muted-foreground hover:text-foreground hover:bg-muted/40 transition-colors min-h-[36px]">
                <span className="flex items-center gap-1.5">
                  <Info className="h-3.5 w-3.5" />
                  {t('patient.populationDehydration.explainabilityTitle')}
                </span>
                <ChevronDown className={`h-3.5 w-3.5 shrink-0 transition-transform duration-200 ${isExplainOpen ? 'rotate-180' : ''}`} />
              </button>
            </CollapsibleTrigger>
          </div>

          <CollapsibleContent>
            <div className="bg-muted/15 px-5 pb-4 space-y-3">
              <p className="text-xs leading-relaxed text-muted-foreground">
                {t('patient.populationDehydration.explainabilityText')}
              </p>
              {isHeatWave && (
                <div className="flex items-start gap-2 rounded-lg border border-destructive/20 bg-destructive/5 p-2.5 text-xs text-destructive">
                  <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                  <span>{t('patient.populationDehydration.explainabilityHeatwave')}</span>
                </div>
              )}
              <TooltipProvider>
                <Tooltip>
                  <TooltipTrigger asChild>
                    <div className="flex cursor-help items-center gap-1.5 text-[11px] text-muted-foreground/70">
                      <Info className="h-3 w-3" />
                      <span>{t('patient.populationDehydration.disclaimer')}</span>
                    </div>
                  </TooltipTrigger>
                  <TooltipContent side="top" className="max-w-xs">
                    <p>{t('patient.populationDehydration.disclaimerFull')}</p>
                  </TooltipContent>
                </Tooltip>
              </TooltipProvider>
            </div>
          </CollapsibleContent>
        </Collapsible>
          </>
        ) : (
          <div className="px-5 py-8 text-center text-sm text-muted-foreground">
            {t('patient.populationDehydration.noData')}
          </div>
        )}
      </CardContent>
    </Card>
  );
}