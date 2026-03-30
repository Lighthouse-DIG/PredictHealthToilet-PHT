import { useState, useMemo } from 'react';
import { BiomarkerReading, BiomarkerType } from '@/types';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { BiomarkerChart } from '@/components/charts/BiomarkerChart';
import { AllBiomarkersChart } from '@/components/charts/AllBiomarkersChart';
import { BIOMARKER_COLORS } from '@/components/charts/chartConstants';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import { Button } from '@/components/ui/button';
import { Checkbox } from '@/components/ui/checkbox';
import { Popover, PopoverContent, PopoverTrigger } from '@/components/ui/popover';
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from '@/components/ui/collapsible';
import { TrendingUp, TrendingDown, Minus, Activity, ChevronDown, Check, X, Info } from 'lucide-react';
import { subDays, subMonths, subYears, isAfter } from 'date-fns';
import { useLanguage } from '@/hooks/useLanguage';
import { getBiomarkerConfig, formatBiomarkerValue, getPhInterpretation } from '@/config/biomarkers';
import { cn } from '@/lib/utils';

type TimeRange = 'week' | 'month' | 'year';

interface BiomarkerPanelProps {
  biomarkerTypes: BiomarkerType[];
  readings: BiomarkerReading[];
  latestReadings: BiomarkerReading[];
  // Optional: prefilter to specific biomarkers (e.g., from alert navigation)
  initialSelectedBiomarkers?: string[];
}

export function BiomarkerPanel({ 
  biomarkerTypes, 
  readings, 
  latestReadings,
  initialSelectedBiomarkers,
}: BiomarkerPanelProps) {
  const { t } = useLanguage();
  // Use initialSelectedBiomarkers if provided, otherwise default to all
  const [selectedBiomarkerIds, setSelectedBiomarkerIds] = useState<string[]>(() => {
    if (initialSelectedBiomarkers && initialSelectedBiomarkers.length > 0) {
      // Filter to only include valid biomarker IDs
      const validIds = initialSelectedBiomarkers.filter(id => 
        biomarkerTypes.some(type => type.id === id)
      );
      return validIds.length > 0 ? validIds : biomarkerTypes.map((type) => type.id);
    }
    return biomarkerTypes.map((type) => type.id);
  });
  const [timeRange, setTimeRange] = useState<TimeRange>('week');
  const [popoverOpen, setPopoverOpen] = useState(false);
  const [expandedInfoIds, setExpandedInfoIds] = useState<string[]>([]);

  const selectedBiomarkers = useMemo(
    () => biomarkerTypes.filter((type) => selectedBiomarkerIds.includes(type.id)),
    [biomarkerTypes, selectedBiomarkerIds]
  );

  const filteredReadings = useMemo(() => {
    const now = new Date();
    let cutoffDate: Date;

    switch (timeRange) {
      case 'week':
        cutoffDate = subDays(now, 7);
        break;
      case 'month':
        cutoffDate = subMonths(now, 1);
        break;
      case 'year':
        cutoffDate = subYears(now, 1);
        break;
    }

    return readings.filter((reading) => isAfter(new Date(reading.timestamp), cutoffDate));
  }, [readings, timeRange]);

  const latestReading = useMemo(
    () => selectedBiomarkerIds.length === 1 
      ? latestReadings.find((r) => r.biomarkerId === selectedBiomarkerIds[0])
      : null,
    [latestReadings, selectedBiomarkerIds]
  );

  const getTrend = () => {
    if (selectedBiomarkerIds.length !== 1) return 'stable';
    
    const typeReadings = filteredReadings
      .filter((r) => r.biomarkerId === selectedBiomarkerIds[0])
      .sort((a, b) => new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime());

    if (typeReadings.length < 2) return 'stable';

    const diff = typeReadings[0].value - typeReadings[1].value;
    if (Math.abs(diff) < 0.01) return 'stable';
    return diff > 0 ? 'up' : 'down';
  };

  // Get localized biomarker label from config
  const getBiomarkerLabel = (biomarkerId: string): string => {
    const config = getBiomarkerConfig(biomarkerId);
    if (config) {
      return t(config.labelKey);
    }
    const biomarker = biomarkerTypes.find((type) => type.id === biomarkerId);
    return biomarker?.name || biomarkerId;
  };

  // Get formatted value with unit from config
  const getFormattedValue = (value: number, biomarkerId: string): { value: string; unit: string; extra?: string } => {
    const config = getBiomarkerConfig(biomarkerId);
    if (config) {
      const formatted = formatBiomarkerValue(value, config.type, config.decimals);
      let extra: string | undefined;
      if (config.interpretation === 'ph') {
        const interp = getPhInterpretation(value);
        extra = t(`patient.biomarkers.ph.${interp}`);
      }
      return { value: formatted, unit: config.unit, extra };
    }
    const biomarker = biomarkerTypes.find((type) => type.id === biomarkerId);
    return {
      value: value.toFixed(1),
      unit: biomarker?.unit || '',
    };
  };

  const handleToggleBiomarker = (biomarkerId: string) => {
    setSelectedBiomarkerIds((prev) =>
      prev.includes(biomarkerId)
        ? prev.filter((id) => id !== biomarkerId)
        : [...prev, biomarkerId]
    );
  };

  const handleSelectAll = () => {
    setSelectedBiomarkerIds(biomarkerTypes.map((type) => type.id));
  };

  const handleClearAll = () => {
    setSelectedBiomarkerIds([]);
  };

  const toggleInfoExpanded = (biomarkerId: string) => {
    setExpandedInfoIds((prev) =>
      prev.includes(biomarkerId) ? [] : [biomarkerId]
    );
  };

  // Get the i18n description key for a biomarker
  const getBiomarkerDescriptionKey = (biomarkerId: string): string => {
    const config = getBiomarkerConfig(biomarkerId);
    if (config) {
      return config.labelKey.replace('.types.', '.descriptions.');
    }
    return '';
  };

  const trend = getTrend();
  const isSingleView = selectedBiomarkerIds.length === 1;
  const isMultiView = selectedBiomarkerIds.length > 1;
  const singleBiomarker = isSingleView ? biomarkerTypes.find((t) => t.id === selectedBiomarkerIds[0]) : null;

  if (biomarkerTypes.length === 0) {
    return (
      <Card className="card-elevated">
        <CardContent className="py-8 text-center text-muted-foreground">
          {t('patient.biomarkers.noBiomarkers')}
        </CardContent>
      </Card>
    );
  }

  return (
    <Card className="card-elevated h-full">
      <CardHeader className="pb-2">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <CardTitle className="flex items-center gap-2 text-base">
            <Activity className="h-5 w-5 text-primary" />
            {t('patient.biomarkers.title')}
          </CardTitle>
          <div className="flex flex-col gap-2 sm:flex-row sm:items-center">
            <Select value={timeRange} onValueChange={(v) => setTimeRange(v as TimeRange)}>
              <SelectTrigger className="w-full sm:w-[120px]">
                <SelectValue placeholder={t('patient.biomarkers.timeRange')} />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="week">{t('patient.biomarkers.week')}</SelectItem>
                <SelectItem value="month">{t('patient.biomarkers.month')}</SelectItem>
                <SelectItem value="year">{t('patient.biomarkers.year')}</SelectItem>
              </SelectContent>
            </Select>
            
            {/* Multi-select Biomarker Popover */}
            <Popover open={popoverOpen} onOpenChange={setPopoverOpen}>
              <PopoverTrigger asChild>
                <Button
                  variant="outline"
                  role="combobox"
                  aria-expanded={popoverOpen}
                  className="w-full sm:w-[220px] justify-between"
                >
                  <span className="truncate">
                    {selectedBiomarkerIds.length === 0
                      ? t('patient.biomarkers.selectBiomarker')
                      : selectedBiomarkerIds.length === biomarkerTypes.length
                      ? t('patient.biomarkers.allBiomarkers')
                      : `${selectedBiomarkerIds.length} ${t('patient.biomarkers.selected')}`}
                  </span>
                  <ChevronDown className="ml-2 h-4 w-4 shrink-0 opacity-50" />
                </Button>
              </PopoverTrigger>
              <PopoverContent className="w-[220px] p-0" align="end">
                {/* Quick Actions */}
                <div className="flex border-b p-2 gap-2">
                  <Button
                    variant="ghost"
                    size="sm"
                    className="flex-1 h-8 text-xs"
                    onClick={handleSelectAll}
                  >
                    <Check className="mr-1 h-3 w-3" />
                    {t('common.selectAll')}
                  </Button>
                  <Button
                    variant="ghost"
                    size="sm"
                    className="flex-1 h-8 text-xs"
                    onClick={handleClearAll}
                  >
                    <X className="mr-1 h-3 w-3" />
                    {t('common.clear')}
                  </Button>
                </div>
                {/* Biomarker List */}
                <div className="max-h-[200px] overflow-y-auto p-2 space-y-1">
                  {biomarkerTypes.map((type) => (
                    <div
                      key={type.id}
                      className={cn(
                        "flex items-center gap-2 rounded-md px-2 py-1.5 cursor-pointer hover:bg-accent",
                        selectedBiomarkerIds.includes(type.id) && "bg-accent"
                      )}
                      onClick={() => handleToggleBiomarker(type.id)}
                    >
                      <Checkbox
                        checked={selectedBiomarkerIds.includes(type.id)}
                        onCheckedChange={() => handleToggleBiomarker(type.id)}
                        className="pointer-events-none"
                      />
                      <span className="text-sm">{getBiomarkerLabel(type.id)}</span>
                    </div>
                  ))}
                </div>
              </PopoverContent>
            </Popover>
          </div>
        </div>
      </CardHeader>
      <CardContent className="space-y-4">
        {isMultiView ? (
          <>
            <div className="text-sm text-muted-foreground">
              {t('patient.biomarkers.normalizedView')}
            </div>
            <AllBiomarkersChart 
              readings={filteredReadings.filter((r) => selectedBiomarkerIds.includes(r.biomarkerId))} 
              biomarkerTypes={selectedBiomarkers} 
            />
            {/* Legend + info buttons integrated */}
            <div className="flex flex-wrap justify-center gap-x-3 gap-y-1">
              {selectedBiomarkers.map((biomarker, index) => (
                <button
                  key={biomarker.id}
                  className={cn(
                    "inline-flex items-center gap-1.5 rounded-md px-2 py-1 text-xs transition-colors hover:bg-accent",
                    expandedInfoIds.includes(biomarker.id) && "bg-accent text-foreground"
                  )}
                  onClick={() => toggleInfoExpanded(biomarker.id)}
                >
                  <span
                    className="inline-block h-2.5 w-2.5 rounded-full shrink-0"
                    style={{ backgroundColor: BIOMARKER_COLORS[index % BIOMARKER_COLORS.length] }}
                  />
                  <span className="text-muted-foreground">{getBiomarkerLabel(biomarker.id)}</span>
                  <Info className="h-3 w-3 text-muted-foreground/60" />
                </button>
              ))}
            </div>
            {/* Expanded descriptions */}
            {selectedBiomarkers
              .filter((b) => expandedInfoIds.includes(b.id))
              .map((biomarker) => (
                <div key={biomarker.id} className="rounded-lg border bg-muted/30 p-3 text-sm text-muted-foreground leading-relaxed">
                  <span className="font-medium text-foreground">{getBiomarkerLabel(biomarker.id)}:</span>{' '}
                  {t(getBiomarkerDescriptionKey(biomarker.id))}
                </div>
              ))}
          </>
        ) : isSingleView && singleBiomarker ? (
          <>
            {/* Current Value & Status */}
            <div className="flex flex-wrap items-center justify-between gap-4">
              {latestReading ? (
                <div className="flex items-center gap-3">
                  {(() => {
                    const formatted = getFormattedValue(latestReading.value, selectedBiomarkerIds[0]);
                    return (
                      <>
                        <span className="text-4xl font-bold">{formatted.value}</span>
                        {formatted.unit && <span className="text-lg text-muted-foreground">{formatted.unit}</span>}
                        {formatted.extra && (
                          <span className={cn(
                            "text-sm font-semibold px-2 py-0.5 rounded-full",
                            formatted.extra === t('patient.biomarkers.ph.acid') && "bg-destructive/15 text-destructive",
                            formatted.extra === t('patient.biomarkers.ph.neutral') && "bg-success/15 text-success",
                            formatted.extra === t('patient.biomarkers.ph.basic') && "bg-info/15 text-info",
                          )}>
                            {formatted.extra}
                          </span>
                        )}
                      </>
                    );
                  })()}
                  <div className="flex items-center gap-1">
                    {trend === 'up' && <TrendingUp className="h-5 w-5 text-warning" />}
                    {trend === 'down' && <TrendingDown className="h-5 w-5 text-info" />}
                    {trend === 'stable' && <Minus className="h-5 w-5 text-muted-foreground" />}
                  </div>
                </div>
              ) : (
                <span className="text-muted-foreground">{t('common.noData')}</span>
              )}
            </div>

            {/* Normal Range */}
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
              <span>{t('patient.biomarkers.normalRange')}:</span>
              <span className="font-medium">
                {(() => {
                  const config = getBiomarkerConfig(selectedBiomarkerIds[0]);
                  const unit = config?.unit || singleBiomarker.unit;
                  return `${singleBiomarker.normalMin} – ${singleBiomarker.normalMax} ${unit}`;
                })()}
              </span>
            </div>

            {/* Info Button */}
            <Collapsible
              open={expandedInfoIds.includes(selectedBiomarkerIds[0])}
              onOpenChange={() => toggleInfoExpanded(selectedBiomarkerIds[0])}
            >
              <CollapsibleTrigger asChild>
                <Button variant="ghost" size="sm" className="gap-1.5 text-xs text-muted-foreground hover:text-foreground px-2 h-7">
                  <Info className="h-3.5 w-3.5" />
                  {expandedInfoIds.includes(selectedBiomarkerIds[0])
                    ? t('common.close')
                    : t('common.details')}
                </Button>
              </CollapsibleTrigger>
              <CollapsibleContent>
                <div className="mt-2 rounded-lg border bg-muted/30 p-3 text-sm text-muted-foreground leading-relaxed">
                  {t(getBiomarkerDescriptionKey(selectedBiomarkerIds[0]))}
                </div>
              </CollapsibleContent>
            </Collapsible>

            {/* Chart */}
            <BiomarkerChart readings={filteredReadings} biomarkerType={singleBiomarker} />
          </>
        ) : (
          <div className="py-8 text-center text-muted-foreground">
            {t('patient.biomarkers.selectBiomarker')}
          </div>
        )}
      </CardContent>
    </Card>
  );
}