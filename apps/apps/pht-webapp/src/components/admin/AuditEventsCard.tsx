import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { parseISO } from 'date-fns';
import { useAuth } from '@/contexts/AuthContext';
import { useLanguage } from '@/hooks/useLanguage';
import { AuditService, type EventResponse } from '@/lib/api/audits';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Checkbox } from '@/components/ui/checkbox';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Popover, PopoverContent, PopoverTrigger } from '@/components/ui/popover';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import { Shield, Loader2, ChevronDown, ChevronUp, ChevronLeft, ChevronRight, ChevronsUpDown, Search, Download, X, Key, Ban, RefreshCw } from 'lucide-react';

const MAX_HOURS_AGO = 8766;

const DOMAIN_COLOR_PALETTE = [
  'bg-blue-100 text-blue-800 border-blue-200 dark:bg-blue-950 dark:text-blue-300 dark:border-blue-800',
  'bg-violet-100 text-violet-800 border-violet-200 dark:bg-violet-950 dark:text-violet-300 dark:border-violet-800',
  'bg-emerald-100 text-emerald-800 border-emerald-200 dark:bg-emerald-950 dark:text-emerald-300 dark:border-emerald-800',
  'bg-amber-100 text-amber-800 border-amber-200 dark:bg-amber-950 dark:text-amber-300 dark:border-amber-800',
  'bg-cyan-100 text-cyan-800 border-cyan-200 dark:bg-cyan-950 dark:text-cyan-300 dark:border-cyan-800',
  'bg-rose-100 text-rose-800 border-rose-200 dark:bg-rose-950 dark:text-rose-300 dark:border-rose-800',
  'bg-indigo-100 text-indigo-800 border-indigo-200 dark:bg-indigo-950 dark:text-indigo-300 dark:border-indigo-800',
  'bg-lime-100 text-lime-800 border-lime-200 dark:bg-lime-950 dark:text-lime-300 dark:border-lime-800',
  'bg-orange-100 text-orange-800 border-orange-200 dark:bg-orange-950 dark:text-orange-300 dark:border-orange-800',
  'bg-teal-100 text-teal-800 border-teal-200 dark:bg-teal-950 dark:text-teal-300 dark:border-teal-800',
];

function getDomain(type: string): string {
  const parts = type.split('.');
  if (parts.length < 2) return type;
  return parts[1];
}

function stringifyValue(v: unknown): string {
  if (v === null || v === undefined) return '—';
  if (typeof v === 'object') return JSON.stringify(v);
  return String(v);
}

function flattenRecord(record: Record<string, unknown>): string {
  const entries = Object.entries(record);
  if (entries.length === 0) return '';
  return entries.map(([k, v]) => `${k}: ${stringifyValue(v)}`).join(', ');
}

function KeyValuePills({ data }: { data: Record<string, unknown> }) {
  const entries = Object.entries(data);
  if (entries.length === 0) {
    return <span className="text-muted-foreground">—</span>;
  }
  return (
    <div className="flex flex-wrap gap-1">
      {entries.map(([key, value]) => (
        <span
          key={key}
          className="inline-flex items-baseline gap-1 rounded-md border border-border/60 bg-muted/40 px-1.5 py-0.5 text-xs"
        >
          <span className="font-medium text-muted-foreground">{key}</span>
          <span className="text-foreground">{stringifyValue(value)}</span>
        </span>
      ))}
    </div>
  );
}

function buildTypeGroups(events: EventResponse[]): Record<string, string[]> {
  const groups: Record<string, Set<string>> = {};
  for (const e of events) {
    const domain = getDomain(e.type);
    if (!groups[domain]) groups[domain] = new Set();
    groups[domain].add(e.type);
  }
  const sorted = Object.keys(groups).sort();
  const result: Record<string, string[]> = {};
  for (const key of sorted) {
    result[key] = [...groups[key]].sort();
  }
  return result;
}

function buildDomainColorMap(domains: string[]): Record<string, string> {
  const map: Record<string, string> = {};
  const sorted = [...domains].sort();
  for (let i = 0; i < sorted.length; i++) {
    map[sorted[i]] = DOMAIN_COLOR_PALETTE[i % DOMAIN_COLOR_PALETTE.length];
  }
  return map;
}

function exportJson(events: EventResponse[]) {
  const blob = new Blob([JSON.stringify(events, null, 2)], { type: 'application/json;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `audit-events-${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  URL.revokeObjectURL(url);
}

function exportCsv(events: EventResponse[], formatDateTime: (d: string) => string) {
  const SEP = ';';
  const header = ['id', 'occurred_on', 'type', 'attributes', 'meta'].join(SEP);
  const escape = (v: string) => `"${v.replace(/"/g, '""')}"`;
  const rows = events.map(
    (e) =>
      [
        escape(e.id),
        escape(formatDateTime(e.occurredOn)),
        escape(e.type),
        escape(flattenRecord(e.attributes)),
        escape(flattenRecord(e.meta)),
      ].join(SEP),
  );
  const blob = new Blob([header + '\n' + rows.join('\n')], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `audit-events-${new Date().toISOString().slice(0, 10)}.csv`;
  a.click();
  URL.revokeObjectURL(url);
}

export function AuditEventsCard() {
  const { token } = useAuth();
  const { t, formatDate, formatDateTime } = useLanguage();

  const [events, setEvents] = useState<EventResponse[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedTypes, setSelectedTypes] = useState<string[]>([]);
  const [typeSearch, setTypeSearch] = useState('');
  const [searchQuery, setSearchQuery] = useState('');
  const [dateFrom, setDateFrom] = useState('');
  const [dateTo, setDateTo] = useState('');
  const [selectedActorIds, setSelectedActorIds] = useState<string[]>([]);
  const [actorSearch, setActorSearch] = useState('');
  const [correlationIdFilter, setCorrelationIdFilter] = useState('');
  const [excludeQuery, setExcludeQuery] = useState('');
  const [keyFilters, setKeyFilters] = useState<string[]>([]);
  const [keyFilterInput, setKeyFilterInput] = useState('');
  const [excludeKeyFilters, setExcludeKeyFilters] = useState<string[]>([]);
  const [excludeKeyFilterInput, setExcludeKeyFilterInput] = useState('');
  const [sortColumn, setSortColumn] = useState<'occurredOn' | 'type' | null>(null);
  const [sortDirection, setSortDirection] = useState<'asc' | 'desc'>('desc');
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(10);
  const domainColorMapRef = useRef<Record<string, string>>({});
  const typesInitialized = useRef(false);
  const actorsInitialized = useRef(false);

  const loadEvents = useCallback(async () => {
    setIsLoading(true);
    try {
      const data = await AuditService.listEvents(token!, {
        hoursAgo: MAX_HOURS_AGO,
        limit: 100000,
      });
      setEvents(data);
    } catch (error) {
      console.error('Failed to load audit events:', error);
      setEvents([]);
    } finally {
      setIsLoading(false);
    }
  }, [token]);

  useEffect(() => {
    loadEvents();
  }, [loadEvents]);

  const typeGroups = useMemo(() => buildTypeGroups(events), [events]);
  const allTypesList = useMemo(() => Object.values(typeGroups).flat(), [typeGroups]);

  useEffect(() => {
    if (!typesInitialized.current && allTypesList.length > 0 && events.length > 0) {
      setSelectedTypes(allTypesList);
      typesInitialized.current = true;
    }
  }, [allTypesList, events.length]);

  const domainColorMap = useMemo(() => {
    const map = buildDomainColorMap(Object.keys(typeGroups));
    domainColorMapRef.current = map;
    return map;
  }, [typeGroups]);

  const uniqueActorIds = useMemo(() => {
    const ids = new Set<string>();
    for (const e of events) {
      const aid = e.meta?.actor_id;
      if (typeof aid === 'string' && aid) ids.add(aid);
    }
    return [...ids].sort();
  }, [events]);

  useEffect(() => {
    if (!actorsInitialized.current && uniqueActorIds.length > 0 && events.length > 0) {
      setSelectedActorIds(uniqueActorIds);
      actorsInitialized.current = true;
    }
  }, [uniqueActorIds, events.length]);

  const allActorsSelected = selectedActorIds.length >= uniqueActorIds.length;

  const toggleActorId = (id: string) => {
    setSelectedActorIds((prev) =>
      prev.includes(id) ? prev.filter((a) => a !== id) : [...prev, id],
    );
  };

  const toggleType = (type: string) => {
    setSelectedTypes((prev) =>
      prev.includes(type) ? prev.filter((t) => t !== type) : [...prev, type],
    );
  };

  const toggleGroup = (groupTypes: string[]) => {
    const allSelected = groupTypes.every((t) => selectedTypes.includes(t));
    if (allSelected) {
      setSelectedTypes((prev) => prev.filter((t) => !groupTypes.includes(t)));
    } else {
      setSelectedTypes((prev) => [...new Set([...prev, ...groupTypes])]);
    }
  };

  const filteredEvents = useMemo(() => {
    let result = events;

    if (selectedTypes.length < allTypesList.length) {
      result = result.filter((e) => selectedTypes.includes(e.type));
    }

    if (dateFrom) {
      const from = new Date(dateFrom);
      result = result.filter((e) => parseISO(e.occurredOn) >= from);
    }
    if (dateTo) {
      const to = new Date(dateTo);
      result = result.filter((e) => parseISO(e.occurredOn) <= to);
    }

    if (selectedActorIds.length < uniqueActorIds.length) {
      result = result.filter((e) => {
        const aid = e.meta?.actor_id;
        return typeof aid === 'string' && selectedActorIds.includes(aid);
      });
    }

    if (correlationIdFilter.trim()) {
      const cid = correlationIdFilter.trim().toLowerCase();
      result = result.filter((e) => {
        const val = e.meta?.correlation_id;
        return typeof val === 'string' && val.toLowerCase().includes(cid);
      });
    }

    if (keyFilters.length > 0) {
      result = result.filter((e) =>
        keyFilters.every(
          (key) => key in e.attributes || key in e.meta,
        ),
      );
    }

    if (excludeKeyFilters.length > 0) {
      result = result.filter((e) =>
        excludeKeyFilters.every(
          (key) => !(key in e.attributes) && !(key in e.meta),
        ),
      );
    }

    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase();
      result = result.filter(
        (e) =>
          e.type.toLowerCase().includes(q) ||
          flattenRecord(e.attributes).toLowerCase().includes(q) ||
          flattenRecord(e.meta).toLowerCase().includes(q),
      );
    }

    if (excludeQuery.trim()) {
      const eq = excludeQuery.toLowerCase();
      result = result.filter(
        (e) =>
          !e.type.toLowerCase().includes(eq) &&
          !flattenRecord(e.attributes).toLowerCase().includes(eq) &&
          !flattenRecord(e.meta).toLowerCase().includes(eq),
      );
    }

    return result;
  }, [events, selectedTypes, searchQuery, excludeQuery, dateFrom, dateTo, selectedActorIds, correlationIdFilter, keyFilters, excludeKeyFilters, allTypesList.length, uniqueActorIds.length]);

  const toggleSort = (col: 'occurredOn' | 'type') => {
    if (sortColumn === col) {
      setSortDirection((d) => (d === 'asc' ? 'desc' : 'asc'));
    } else {
      setSortColumn(col);
      setSortDirection('asc');
    }
  };

  const sortedEvents = useMemo(() => {
    if (!sortColumn) return filteredEvents;
    const sorted = [...filteredEvents];
    const dir = sortDirection === 'asc' ? 1 : -1;
    if (sortColumn === 'occurredOn') {
      sorted.sort((a, b) => (a.occurredOn < b.occurredOn ? -dir : a.occurredOn > b.occurredOn ? dir : 0));
    } else {
      sorted.sort((a, b) => dir * a.type.localeCompare(b.type));
    }
    return sorted;
  }, [filteredEvents, sortColumn, sortDirection]);

  const totalPages = Math.max(1, Math.ceil(sortedEvents.length / rowsPerPage));
  const paginatedEvents = useMemo(
    () => sortedEvents.slice(page * rowsPerPage, (page + 1) * rowsPerPage),
    [sortedEvents, page, rowsPerPage],
  );

  useEffect(() => { setPage(0); }, [filteredEvents.length, rowsPerPage]);

  const dateMin = useMemo(() => {
    const d = new Date();
    d.setFullYear(d.getFullYear() - 1);
    return d.toISOString().slice(0, 16);
  }, []);
  const dateMax = useMemo(() => new Date().toISOString().slice(0, 16), []);

  const allTypesSelected = selectedTypes.length >= allTypesList.length;
  const typeFilterLabel = allTypesSelected
    ? t('admin.audit.allTypes')
    : t('admin.audit.selectedTypes', { count: selectedTypes.length });

  return (
    <Card>
      <CardHeader>
        <div className="flex flex-col gap-3">
          <div className="flex items-center justify-between">
            <CardTitle className="flex items-center gap-2">
              <Shield className="h-5 w-5" />
              {t('admin.audit.title')}
              {!isLoading && events.length > 0 && (
                <Badge variant="secondary" className="ml-1 text-xs font-normal">
                  {t('admin.audit.filteredCount', { filtered: filteredEvents.length, total: events.length })}
                </Badge>
              )}
            </CardTitle>
            <div className="flex items-center gap-2">
              <p className="text-xs text-muted-foreground">
                {t('admin.audit.last12Months')}
              </p>
              <Button
                variant="outline"
                size="icon"
                className="h-8 w-8"
                disabled={isLoading}
                onClick={loadEvents}
                title={t('admin.audit.refresh')}
              >
                <RefreshCw className={`h-4 w-4 ${isLoading ? 'animate-spin' : ''}`} />
              </Button>
            </div>
          </div>

          {/* Row 1: type filter + date range */}
          <div className="flex flex-wrap items-end gap-2">
            <Popover>
              <PopoverTrigger asChild>
                <Button variant="outline" className="w-[280px] justify-between">
                  <span className="truncate">{typeFilterLabel}</span>
                  <ChevronDown className="ml-2 h-4 w-4 shrink-0 opacity-50" />
                </Button>
              </PopoverTrigger>
              <PopoverContent className="w-[320px] p-3" align="start">
                <div className="flex gap-2 pb-2 mb-2 border-b">
                  <Button
                    variant="ghost"
                    size="sm"
                    className="flex-1"
                    disabled={allTypesSelected}
                    onClick={() => { setSelectedTypes(allTypesList); setTypeSearch(''); }}
                  >
                    {t('common.selectAll')}
                  </Button>
                  <Button
                    variant="ghost"
                    size="sm"
                    className="flex-1"
                    disabled={selectedTypes.length === 0}
                    onClick={() => { setSelectedTypes([]); setTypeSearch(''); }}
                  >
                    {t('common.clear')}
                  </Button>
                </div>
                <Input
                  value={typeSearch}
                  onChange={(e) => setTypeSearch(e.target.value)}
                  placeholder={t('admin.audit.filterByType')}
                  className="mb-2 text-xs"
                />
                <div className="max-h-[300px] overflow-y-auto space-y-3">
                  {Object.entries(typeGroups)
                    .map(([domain, types]) => {
                      const filtered = typeSearch.trim()
                        ? types.filter((t) => t.toLowerCase().includes(typeSearch.toLowerCase()))
                        : types;
                      if (filtered.length === 0) return null;
                      return (
                        <div key={domain}>
                          <button
                            type="button"
                            className="mb-1 flex w-full items-center gap-2 text-xs font-semibold uppercase tracking-wide text-muted-foreground hover:text-foreground"
                            onClick={() => toggleGroup(filtered)}
                          >
                            <Checkbox
                              checked={
                                filtered.every((t) => selectedTypes.includes(t))
                                  ? true
                                  : filtered.some((t) => selectedTypes.includes(t))
                                    ? 'indeterminate'
                                    : false
                              }
                              className="pointer-events-none"
                            />
                            {domain}
                          </button>
                          <div className="ml-6 space-y-1">
                            {filtered.map((type) => (
                              <label
                                key={type}
                                className="flex cursor-pointer items-center gap-2 rounded px-1 py-0.5 text-sm hover:bg-accent"
                              >
                                <Checkbox
                                  checked={selectedTypes.includes(type)}
                                  onCheckedChange={() => toggleType(type)}
                                />
                                <span className="truncate">{type}</span>
                              </label>
                            ))}
                          </div>
                        </div>
                      );
                    })
                    .filter(Boolean)}
                </div>
              </PopoverContent>
            </Popover>

            <div className="flex flex-col gap-1">
              <Label className="text-xs text-muted-foreground">{t('admin.audit.dateFrom')}</Label>
              <Input
                type="datetime-local"
                value={dateFrom}
                min={dateMin}
                max={dateTo || dateMax}
                onFocus={() => {
                  if (!dateFrom) {
                    setDateFrom(`${new Date().toISOString().slice(0, 10)}T00:00`);
                  }
                }}
                onChange={(e) => {
                  const v = e.target.value;
                  if (!v) { setDateFrom(''); return; }
                  const [newDate] = v.split('T');
                  const [oldDate] = (dateFrom || '').split('T');
                  if (newDate !== oldDate) {
                    setDateFrom(`${newDate}T00:00`);
                  } else {
                    setDateFrom(v);
                  }
                }}
                className="w-[190px]"
              />
            </div>
            <div className="flex flex-col gap-1">
              <Label className="text-xs text-muted-foreground">{t('admin.audit.dateTo')}</Label>
              <Input
                type="datetime-local"
                value={dateTo}
                min={dateFrom || dateMin}
                max={dateMax}
                onFocus={() => {
                  if (!dateTo) {
                    setDateTo(`${new Date().toISOString().slice(0, 10)}T23:59`);
                  }
                }}
                onChange={(e) => {
                  const v = e.target.value;
                  if (!v) { setDateTo(''); return; }
                  const [newDate] = v.split('T');
                  const [oldDate] = (dateTo || '').split('T');
                  if (newDate !== oldDate) {
                    setDateTo(`${newDate}T23:59`);
                  } else {
                    setDateTo(v);
                  }
                }}
                className="w-[190px]"
              />
            </div>
            {(dateFrom || dateTo) && (
              <Button
                variant="ghost"
                size="sm"
                className="self-end"
                onClick={() => { setDateFrom(''); setDateTo(''); }}
              >
                &times;
              </Button>
            )}

            <Popover>
              <PopoverTrigger asChild>
                <Button variant="outline" className="w-[220px] justify-between">
                  <span className="truncate">
                    {allActorsSelected
                      ? t('admin.audit.allActors')
                      : t('admin.audit.selectedActors', { count: selectedActorIds.length })}
                  </span>
                  <ChevronDown className="ml-2 h-4 w-4 shrink-0 opacity-50" />
                </Button>
              </PopoverTrigger>
              <PopoverContent className="w-[300px] p-3" align="start">
                <div className="flex gap-2 pb-2 mb-2 border-b">
                  <Button
                    variant="ghost"
                    size="sm"
                    className="flex-1"
                    disabled={allActorsSelected}
                    onClick={() => { setSelectedActorIds(uniqueActorIds); setActorSearch(''); }}
                  >
                    {t('common.selectAll')}
                  </Button>
                  <Button
                    variant="ghost"
                    size="sm"
                    className="flex-1"
                    disabled={selectedActorIds.length === 0}
                    onClick={() => { setSelectedActorIds([]); setActorSearch(''); }}
                  >
                    {t('common.clear')}
                  </Button>
                </div>
                <Input
                  value={actorSearch}
                  onChange={(e) => setActorSearch(e.target.value)}
                  placeholder={t('admin.audit.actorId')}
                  className="mb-2 font-mono text-xs"
                />
                <div className="max-h-[240px] space-y-1 overflow-y-auto">
                  {uniqueActorIds
                    .filter((id) => !actorSearch.trim() || id.toLowerCase().includes(actorSearch.toLowerCase()))
                    .map((id) => (
                      <label
                        key={id}
                        className="flex cursor-pointer items-center gap-2 rounded px-1 py-0.5 text-sm hover:bg-accent"
                      >
                        <Checkbox
                          checked={selectedActorIds.includes(id)}
                          onCheckedChange={() => toggleActorId(id)}
                        />
                        <span className="truncate font-mono text-xs">{id}</span>
                      </label>
                    ))}
                </div>
              </PopoverContent>
            </Popover>

            <div className="flex flex-1 flex-col gap-1 min-w-[180px]">
              <Label className="text-xs text-muted-foreground">{t('admin.audit.correlationId')}</Label>
              <Input
                value={correlationIdFilter}
                onChange={(e) => setCorrelationIdFilter(e.target.value)}
                placeholder={t('admin.audit.correlationIdPlaceholder')}
                className="font-mono text-xs"
              />
            </div>
          </div>

          {/* Row 2: search (left) + exclude (right) */}
          <div className="flex items-center gap-2">
            <div className="relative flex-1">
              <Search className="absolute left-2.5 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
              <Input
                placeholder={t('admin.audit.search')}
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="pl-9"
              />
            </div>
            <div className="relative flex-1">
              <Ban className="absolute left-2.5 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
              <Input
                placeholder={t('admin.audit.exclude')}
                value={excludeQuery}
                onChange={(e) => setExcludeQuery(e.target.value)}
                className="pl-9"
              />
            </div>
          </div>

          {/* Row 3: include keys (left) + exclude keys (right) */}
          <div className="grid grid-cols-2 gap-4">
            <div className="flex flex-wrap items-center gap-2">
              <div className="flex items-center gap-1.5">
                <Key className="h-4 w-4 text-muted-foreground" />
                <Label className="text-xs text-muted-foreground">{t('admin.audit.keyFilter')}</Label>
              </div>
              <Input
                value={keyFilterInput}
                onChange={(e) => setKeyFilterInput(e.target.value.replace(/\s/g, ''))}
                onKeyDown={(e) => {
                  if (e.key === 'Enter') {
                    e.preventDefault();
                    const key = keyFilterInput.trim();
                    if (key && !keyFilters.includes(key)) {
                      setKeyFilters((prev) => [...prev, key]);
                    }
                    setKeyFilterInput('');
                  }
                }}
                placeholder={t('admin.audit.keyFilterPlaceholder')}
                className="w-[200px] text-xs font-mono"
              />
              {keyFilters.map((key) => (
                <Badge
                  key={key}
                  variant="secondary"
                  className="gap-1 pl-2 pr-1 py-0.5 font-mono text-xs cursor-pointer hover:bg-destructive/10"
                  onClick={() => setKeyFilters((prev) => prev.filter((k) => k !== key))}
                >
                  {key}
                  <X className="h-3 w-3" />
                </Badge>
              ))}
              {keyFilters.length > 0 && (
                <Button
                  variant="ghost"
                  size="sm"
                  className="h-6 px-2 text-xs"
                  onClick={() => setKeyFilters([])}
                >
                  {t('common.clear')}
                </Button>
              )}
            </div>

            <div className="flex flex-wrap items-center gap-2">
              <div className="flex items-center gap-1.5">
                <Ban className="h-4 w-4 text-muted-foreground" />
                <Label className="text-xs text-muted-foreground">{t('admin.audit.excludeKeyFilter')}</Label>
              </div>
              <Input
                value={excludeKeyFilterInput}
                onChange={(e) => setExcludeKeyFilterInput(e.target.value.replace(/\s/g, ''))}
                onKeyDown={(e) => {
                  if (e.key === 'Enter') {
                    e.preventDefault();
                    const key = excludeKeyFilterInput.trim();
                    if (key && !excludeKeyFilters.includes(key)) {
                      setExcludeKeyFilters((prev) => [...prev, key]);
                    }
                    setExcludeKeyFilterInput('');
                  }
                }}
                placeholder={t('admin.audit.excludeKeyFilterPlaceholder')}
                className="w-[200px] text-xs font-mono"
              />
              {excludeKeyFilters.map((key) => (
                <Badge
                  key={key}
                  variant="destructive"
                  className="gap-1 pl-2 pr-1 py-0.5 font-mono text-xs cursor-pointer hover:opacity-80"
                  onClick={() => setExcludeKeyFilters((prev) => prev.filter((k) => k !== key))}
                >
                  {key}
                  <X className="h-3 w-3" />
                </Badge>
              ))}
              {excludeKeyFilters.length > 0 && (
                <Button
                  variant="ghost"
                  size="sm"
                  className="h-6 px-2 text-xs"
                  onClick={() => setExcludeKeyFilters([])}
                >
                  {t('common.clear')}
                </Button>
              )}
            </div>
          </div>

          {/* Row 4: export */}
          <div className="flex justify-end gap-2">
            <Button
              variant="outline"
              size="sm"
              className="gap-1.5 shrink-0"
              disabled={filteredEvents.length === 0}
              onClick={() => exportCsv(filteredEvents, formatDateTime)}
            >
              <Download className="h-4 w-4" />
              {t('admin.audit.export')}
            </Button>
            <Button
              variant="outline"
              size="sm"
              className="gap-1.5 shrink-0"
              disabled={filteredEvents.length === 0}
              onClick={() => exportJson(filteredEvents)}
            >
              <Download className="h-4 w-4" />
              {t('admin.audit.exportJson')}
            </Button>
          </div>

        </div>
      </CardHeader>
      <CardContent>
        {isLoading ? (
          <div className="flex h-40 items-center justify-center">
            <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
          </div>
        ) : filteredEvents.length === 0 ? (
          <div className="flex h-40 items-center justify-center">
            <p className="text-muted-foreground">{t('admin.audit.noEvents')}</p>
          </div>
        ) : (
          <>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>
                  <button
                    type="button"
                    className="inline-flex items-center gap-1 hover:text-foreground"
                    onClick={() => toggleSort('occurredOn')}
                  >
                    {t('admin.audit.columns.occurredOn')}
                    {sortColumn === 'occurredOn'
                      ? (sortDirection === 'asc' ? <ChevronUp className="h-3.5 w-3.5" /> : <ChevronDown className="h-3.5 w-3.5" />)
                      : <ChevronsUpDown className="h-3.5 w-3.5 opacity-40" />}
                  </button>
                </TableHead>
                <TableHead>
                  <button
                    type="button"
                    className="inline-flex items-center gap-1 hover:text-foreground"
                    onClick={() => toggleSort('type')}
                  >
                    {t('admin.audit.columns.type')}
                    {sortColumn === 'type'
                      ? (sortDirection === 'asc' ? <ChevronUp className="h-3.5 w-3.5" /> : <ChevronDown className="h-3.5 w-3.5" />)
                      : <ChevronsUpDown className="h-3.5 w-3.5 opacity-40" />}
                  </button>
                </TableHead>
                <TableHead>{t('admin.audit.columns.attributes')}</TableHead>
                <TableHead>{t('admin.audit.columns.meta')}</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {paginatedEvents.map((event) => (
                <TableRow key={event.id}>
                  <TableCell className="whitespace-nowrap align-top">
                    {formatDate(event.occurredOn, 'yyyy-MM-dd HH:mm:ss')}
                  </TableCell>
                  <TableCell className="align-top whitespace-nowrap">
                    <Badge
                      variant="outline"
                      className={domainColorMap[getDomain(event.type)] ?? ''}
                    >
                      {event.type}
                    </Badge>
                  </TableCell>
                  <TableCell className="align-top">
                    <KeyValuePills data={event.attributes} />
                  </TableCell>
                  <TableCell className="align-top">
                    <KeyValuePills data={event.meta} />
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <div className="flex items-center justify-between pt-3">
            <div className="flex items-center gap-2">
              <span className="text-sm text-muted-foreground">{t('admin.audit.rowsPerPage')}</span>
              <Select value={String(rowsPerPage)} onValueChange={(v) => setRowsPerPage(Number(v))}>
                <SelectTrigger className="w-[70px] h-8">
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="10">10</SelectItem>
                  <SelectItem value="25">25</SelectItem>
                  <SelectItem value="50">50</SelectItem>
                </SelectContent>
              </Select>
            </div>
            <div className="flex items-center gap-2">
              <span className="text-sm text-muted-foreground">
                {t('admin.audit.pageOf', { current: page + 1, total: totalPages })}
              </span>
              <Button
                variant="outline"
                size="icon"
                className="h-8 w-8"
                disabled={page === 0}
                onClick={() => setPage((p) => p - 1)}
              >
                <ChevronLeft className="h-4 w-4" />
              </Button>
              <Button
                variant="outline"
                size="icon"
                className="h-8 w-8"
                disabled={page >= totalPages - 1}
                onClick={() => setPage((p) => p + 1)}
              >
                <ChevronRight className="h-4 w-4" />
              </Button>
            </div>
          </div>
          </>
        )}
      </CardContent>
    </Card>
  );
}
