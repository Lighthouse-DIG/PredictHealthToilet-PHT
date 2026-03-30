import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

import en from '@/locales/en/common.json';
import es from '@/locales/es/common.json';
import ca from '@/locales/ca/common.json';

export const supportedLanguages = ['es', 'ca', 'en'] as const;
export type SupportedLanguage = typeof supportedLanguages[number];

export const languageLabels: Record<SupportedLanguage, string> = {
  en: 'EN',
  es: 'ES',
  ca: 'CA',
};

export const languageFullNames: Record<SupportedLanguage, string> = {
  en: 'English',
  es: 'Español',
  ca: 'Català',
};

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources: {
      en: { translation: en },
      es: { translation: es },
      ca: { translation: ca },
    },
    defaultNS: 'translation',
    fallbackLng: 'es',
    lng: localStorage.getItem('i18nextLng') || 'es',
    interpolation: {
      escapeValue: false,
    },
    detection: {
      order: ['localStorage', 'navigator'],
      caches: ['localStorage'],
      lookupLocalStorage: 'i18nextLng',
    },
  });

export default i18n;
