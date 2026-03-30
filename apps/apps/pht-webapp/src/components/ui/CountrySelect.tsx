 import { useMemo } from 'react';
 import {
   Select,
   SelectContent,
   SelectItem,
   SelectTrigger,
   SelectValue,
 } from '@/components/ui/select';
 import { useLanguage } from '@/hooks/useLanguage';
 import { getCountriesSortedByLocale, getCountryName, LanguageCode } from '@/config/countries';
 
 interface CountrySelectProps {
   value: string;
   onValueChange: (value: string) => void;
   disabled?: boolean;
   className?: string;
   placeholder?: string;
 }
 
 export function CountrySelect({
   value,
   onValueChange,
   disabled = false,
   className,
   placeholder,
 }: CountrySelectProps) {
   const { currentLanguage, t } = useLanguage();
   
   // Map language to LanguageCode type
   const languageCode: LanguageCode = useMemo(() => {
     if (currentLanguage === 'es' || currentLanguage === 'en' || currentLanguage === 'ca') {
       return currentLanguage;
     }
     return 'es'; // Default to Spanish
   }, [currentLanguage]);
 
   const sortedCountries = useMemo(() => {
     return getCountriesSortedByLocale(languageCode);
   }, [languageCode]);
 
   // Get display name for selected value
   const selectedDisplayName = useMemo(() => {
     if (!value) return undefined;
     return getCountryName(value, languageCode);
   }, [value, languageCode]);
 
   return (
     <Select
       value={value || undefined}
       onValueChange={onValueChange}
       disabled={disabled}
     >
       <SelectTrigger className={className}>
         <SelectValue placeholder={placeholder || t('settings.selectCountry')}>
           {selectedDisplayName}
         </SelectValue>
       </SelectTrigger>
       <SelectContent className="max-h-[300px]">
         {sortedCountries.map((country) => (
           <SelectItem key={country.code} value={country.code}>
             {country.names[languageCode]}
           </SelectItem>
         ))}
       </SelectContent>
     </Select>
   );
 }