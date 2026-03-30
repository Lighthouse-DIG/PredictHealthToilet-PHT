import { useTranslation } from 'react-i18next';
import { useCallback, useMemo } from 'react';
import { format as dateFnsFormat, parseISO } from 'date-fns';
import { es, ca, enUS } from 'date-fns/locale';
import { SupportedLanguage, supportedLanguages, languageLabels, languageFullNames } from '@/i18n/config';

const dateLocales = {
  en: enUS,
  es: es,
  ca: ca,
};

const dateFormats = {
  en: 'MM/dd/yyyy',
  es: 'dd/MM/yyyy',
  ca: 'dd/MM/yyyy',
};

const dateTimeFormats = {
  en: 'MM/dd/yyyy HH:mm',
  es: 'dd/MM/yyyy HH:mm',
  ca: 'dd/MM/yyyy HH:mm',
};

export function useLanguage() {
  const { t, i18n } = useTranslation();

  const currentLanguage = i18n.language as SupportedLanguage;

  const changeLanguage = useCallback((lang: SupportedLanguage) => {
    i18n.changeLanguage(lang);
    localStorage.setItem('i18nextLng', lang);
  }, [i18n]);

  const formatDate = useCallback((date: Date | string, formatStr?: string) => {
    const dateObj = typeof date === 'string' ? parseISO(date) : date;
    const locale = dateLocales[currentLanguage] || dateLocales.es;
    const defaultFormat = formatStr || dateFormats[currentLanguage] || dateFormats.es;
    return dateFnsFormat(dateObj, defaultFormat, { locale });
  }, [currentLanguage]);

  const formatDateTime = useCallback((date: Date | string) => {
    const dateObj = typeof date === 'string' ? parseISO(date) : date;
    const locale = dateLocales[currentLanguage] || dateLocales.es;
    const format = dateTimeFormats[currentLanguage] || dateTimeFormats.es;
    return dateFnsFormat(dateObj, format, { locale });
  }, [currentLanguage]);

  const formatRelativeDay = useCallback((date: Date | string) => {
    const dateObj = typeof date === 'string' ? parseISO(date) : date;
    const locale = dateLocales[currentLanguage] || dateLocales.es;
    return dateFnsFormat(dateObj, 'EEE', { locale });
  }, [currentLanguage]);

  const getDateLocale = useMemo(() => {
    return dateLocales[currentLanguage] || dateLocales.es;
  }, [currentLanguage]);

  return {
    t,
    i18n,
    currentLanguage,
    changeLanguage,
    formatDate,
    formatDateTime,
    formatRelativeDay,
    getDateLocale,
    supportedLanguages,
    languageLabels,
    languageFullNames,
  };
}
