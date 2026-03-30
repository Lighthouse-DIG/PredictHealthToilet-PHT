import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { 
  Building2, 
  Droplet, 
  MapPin, 
  ExternalLink, 
  Clock,
  Filter
} from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import { Input } from '@/components/ui/input';
import { ClimateShelter, getSpainStateByClimateShelterId } from '@/config/countries';

type FilterType = 'all' | 'with_water';

interface ClimateSheltersSectionProps {
  shelters: ClimateShelter[];
  availableCities: string[];
  userCity?: string;
}

export function ClimateSheltersSection({ 
  shelters, 
  availableCities,
  userCity 
}: ClimateSheltersSectionProps) {
  const { t, currentLanguage } = useLanguage();
  const [selectedCity, setSelectedCity] = useState<string>(userCity || 'all');
  const [filter, setFilter] = useState<FilterType>('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [currentPage, setCurrentPage] = useState(1);
  const sheltersPerPage = 9;

  const [prevUserCity, setPrevUserCity] = useState(userCity);
  if (userCity !== prevUserCity) {
    setPrevUserCity(userCity);
    if (userCity) {
      setSelectedCity(userCity);
      setCurrentPage(1);
    }
  }

  // Filter shelters based on city and water availability
  const filteredShelters = shelters.filter((shelter) => {
    const cityMatch = selectedCity === 'all' || 
      getSpainStateByClimateShelterId(shelter.id)?.names[currentLanguage].toLowerCase() === selectedCity.toLowerCase();
    const waterMatch = filter === 'all' || shelter.hasWater;
    const normalizedSearch = searchQuery.trim().toLowerCase();
    const searchMatch =
      !normalizedSearch ||
      shelter.name.toLowerCase().includes(normalizedSearch) ||
      shelter.address.toLowerCase().includes(normalizedSearch);
    return cityMatch && waterMatch && searchMatch;
  });

  const sheltersWithWater = filteredShelters.filter(s => s.hasWater).length;
  const totalFiltered = filteredShelters.length;
  const totalPages = Math.max(1, Math.ceil(totalFiltered / sheltersPerPage));
  const startIndex = (currentPage - 1) * sheltersPerPage;
  const paginatedShelters = filteredShelters.slice(startIndex, startIndex + sheltersPerPage);

  if (currentPage > totalPages) {
    setCurrentPage(totalPages);
  }

  return (
    <Card className="card-elevated">
      <CardHeader className="pb-4">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <CardTitle className="flex items-center gap-2 text-lg">
            <Building2 className="h-5 w-5 text-primary" />
            {t('climateShelters.title')}
          </CardTitle>

          {/* Filters */}
          <div className="flex flex-wrap items-center gap-3">
            <Input
              value={searchQuery}
              onChange={(e) => { setSearchQuery(e.target.value); setCurrentPage(1); }}
              placeholder={t('climateShelters.searchPlaceholder')}
              className="w-[220px]"
            />

            {/* City Selector */}
            <Select value={selectedCity} onValueChange={(v) => { setSelectedCity(v); setCurrentPage(1); }}>
              <SelectTrigger className="w-[160px]">
                <MapPin className="mr-2 h-4 w-4 text-muted-foreground" />
                <SelectValue placeholder={t('climateShelters.selectCity')} />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">{t('climateShelters.allCities')}</SelectItem>
                {availableCities.map((city) => (
                  <SelectItem key={city} value={city}>
                    {city}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>

            {/* Filter Pills */}
            <div className="flex items-center gap-2 rounded-lg border bg-muted/30 p-1">
              <Button
                variant={filter === 'all' ? 'default' : 'ghost'}
                size="sm"
                onClick={() => { setFilter('all'); setCurrentPage(1); }}
                className="h-8 px-3"
              >
                <Filter className="mr-1.5 h-3.5 w-3.5" />
                {t('climateShelters.filter.all')}
              </Button>
              <Button
                variant={filter === 'with_water' ? 'default' : 'ghost'}
                size="sm"
                onClick={() => { setFilter('with_water'); setCurrentPage(1); }}
                className="h-8 px-3"
              >
                <Droplet className="mr-1.5 h-3.5 w-3.5" />
                {t('climateShelters.filter.withWater')}
              </Button>
            </div>
          </div>
        </div>

        {/* Stats */}
        <div className="mt-2 flex items-center gap-4 text-sm text-muted-foreground">
          <span>
            {t('climateShelters.showing', { count: totalFiltered })}
          </span>
          <span className="flex items-center gap-1">
            <Droplet className="h-3.5 w-3.5 text-info" />
            {t('climateShelters.withWaterCount', { count: sheltersWithWater })}
          </span>
        </div>
      </CardHeader>

      <CardContent>
        {filteredShelters.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-8 text-center">
            <Building2 className="mb-3 h-12 w-12 text-muted-foreground/50" />
            <p className="text-muted-foreground">
              {t('climateShelters.noResults')}
            </p>
          </div>
        ) : (
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
            {paginatedShelters.map((shelter) => (
              <ShelterCard key={shelter.id} shelter={shelter} />
            ))}
          </div>
        )}

        {filteredShelters.length > 0 && totalPages > 1 && (
          <div className="mt-4 flex items-center justify-between gap-3">
            <p className="text-sm text-muted-foreground">
              {t('climateShelters.pageLabel', { current: currentPage, total: totalPages })}
            </p>
            <div className="flex items-center gap-2">
              <Button
                variant="outline"
                size="sm"
                onClick={() => setCurrentPage((prev) => Math.max(1, prev - 1))}
                disabled={currentPage === 1}
              >
                {t('common.back')}
              </Button>
              <Button
                variant="outline"
                size="sm"
                onClick={() => setCurrentPage((prev) => Math.min(totalPages, prev + 1))}
                disabled={currentPage === totalPages}
              >
                {t('common.next')}
              </Button>
            </div>
          </div>
        )}

        {/* Source Attribution */}
        <div className="mt-6 rounded-lg border border-border/50 bg-muted/20 p-3">
          <p className="text-xs text-muted-foreground">
            {t('climateShelters.source')}{' '}
            <a 
              href="https://interior.gencat.cat/ca/arees_dactuacio/proteccio_civil/refugis-climatics/"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1 text-primary hover:underline"
            >
              {t('climateShelters.sourceLink')}
              <ExternalLink className="h-3 w-3" />
            </a>
          </p>
        </div>
      </CardContent>
    </Card>
  );
}

function ShelterCard({ shelter }: { shelter: ClimateShelter }) {
  const { t } = useLanguage();

  const openMaps = () => {
    const url = `https://www.google.com/maps/search/?api=1&query=${shelter.latitude},${shelter.longitude}`;
    window.open(url, '_blank', 'noopener,noreferrer');
  };

  return (
    <div className="flex flex-col rounded-lg border border-border/50 bg-card p-4 transition-shadow hover:shadow-md">
      <div className="mb-3 flex items-start justify-between gap-2">
        <div className="flex-1">
          <h4 className="font-medium leading-tight">{shelter.name}</h4>
          <p className="mt-1 text-sm text-muted-foreground">{shelter.address}</p>
        </div>
        {shelter.hasWater && (
          <Badge variant="secondary" className="shrink-0 bg-info/10 text-info">
            <Droplet className="mr-1 h-3 w-3" />
            {t('climateShelters.water')}
          </Badge>
        )}
      </div>

      <div className="mt-auto flex items-center justify-between pt-2">
        {shelter.openHours && (
          <div className="flex items-center gap-1.5 text-xs text-muted-foreground">
            <Clock className="h-3.5 w-3.5" />
            <span>{shelter.openHours}</span>
          </div>
        )}
        <Button 
          variant="ghost" 
          size="sm" 
          onClick={openMaps}
          className="ml-auto h-8 px-2"
        >
          <MapPin className="mr-1.5 h-3.5 w-3.5" />
          {t('climateShelters.openMap')}
        </Button>
      </div>
    </div>
  );
}
