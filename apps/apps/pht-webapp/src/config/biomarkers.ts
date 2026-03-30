// Centralized biomarker configuration - single source of truth
// This config drives dropdown options, chart labels, tooltips, and data validation

import { BiomarkerType } from "@/types";

export type BiomarkerValueType = 'float' | 'int';

export interface BiomarkerConfig {
  key: string;
  labelKey: string; // i18n translation key
  unit: string;
  type: BiomarkerValueType;
  decimals: number;
  expectedRange: { min: number; max: number } | null;
  /** Fixed clinical normal range — read-only, not configurable */
  normalRange: { min: number; max: number };
  interpretation?: string;
}

// Main biomarker configuration map
export const BIOMARKER_CONFIG: Record<string, BiomarkerConfig> = {
  USG: {
    key: 'USG',
    labelKey: 'patient.biomarkers.types.usg',
    unit: 'USG',
    type: 'float',
    decimals: 0,
    expectedRange: { min: 1000, max: 1040 },
    normalRange: { min: 1003, max: 1015 },
  },
  CONDUCTIVIDAD: {
    key: 'CONDUCTIVIDAD',
    labelKey: 'patient.biomarkers.types.conductividad',
    unit: 'mS/cm',
    type: 'float',
    decimals: 1,
    expectedRange: { min: 0, max: 40 },
    normalRange: { min: 1.5, max: 15 },
  },
  VOLUMEN: {
    key: 'VOLUMEN',
    labelKey: 'patient.biomarkers.types.volumen',
    unit: 'mL',
    type: 'float',
    decimals: 0,
    expectedRange: { min: 0, max: 3000 },
    normalRange: { min: 1000, max: 2500 },
  },
  FLUJOMETRIA: {
    key: 'FLUJOMETRIA',
    labelKey: 'patient.biomarkers.types.flujometria',
    unit: 'mL/s',
    type: 'float',
    decimals: 1,
    expectedRange: { min: 0, max: 50 },
    normalRange: { min: 15, max: 30 },
  },
  HEMATURIA: {
    key: 'HEMATURIA',
    labelKey: 'patient.biomarkers.types.hematuria',
    unit: '',
    type: 'float',
    decimals: 0,
    expectedRange: { min: 0, max: 25 },
    normalRange: { min: 0, max: 0 },
  },
  PH: {
    key: 'PH',
    labelKey: 'patient.biomarkers.types.ph',
    unit: 'pH',
    type: 'float',
    decimals: 1,
    expectedRange: { min: 4.5, max: 8.5 },
    normalRange: { min: 5, max: 7 },
    interpretation: 'ph',
  },
  COLORIMETRIA: {
    key: 'COLORIMETRIA',
    labelKey: 'patient.biomarkers.types.colorimetria',
    unit: '',
    type: 'int',
    decimals: 0,
    expectedRange: { min: 1, max: 8 },
    normalRange: { min: 1, max: 3 },
  },
  SCORE_HIDRATACION: {
    key: 'SCORE_HIDRATACION',
    labelKey: 'patient.biomarkers.types.scoreHidratacion',
    unit: '',
    type: 'int',
    decimals: 0,
    expectedRange: { min: 20, max: 100 },
    normalRange: { min: 66, max: 95 },
  },
};

// Get all biomarker keys as an array
export const BIOMARKER_KEYS = Object.keys(BIOMARKER_CONFIG);

// Helper to get config by key
export function getBiomarkerConfig(key: string): BiomarkerConfig | undefined {
  return BIOMARKER_CONFIG[key];
}

// Format value based on biomarker type
export function formatBiomarkerValue(value: number, type: BiomarkerValueType, decimals: number): string {
  const d = decimals ?? (type === 'int' ? 0 : 1);
  return value.toFixed(d);
}

// Get display string with value and unit
export function formatBiomarkerDisplay(value: number, config: BiomarkerConfig): string {
  const formattedValue = formatBiomarkerValue(value, config.type, config.decimals);
  return `${formattedValue} ${config.unit}`;
}

export const BIOMARKER_TYPES: BiomarkerType[] = Object.values(BIOMARKER_CONFIG).map(cfg => ({
  id: cfg.key,
  name: cfg.key, // Display name resolved via i18n at render time
  unit: cfg.unit,
  normalMin: cfg.normalRange.min,
  normalMax: cfg.normalRange.max,
  criticalMin: cfg.expectedRange?.min ?? 0,
  criticalMax: cfg.expectedRange?.max ?? 100,
}));

export function getPhInterpretation(value: number): 'acid' | 'neutral' | 'basic' {
  if (value < 7) return 'acid';
  if (value > 7) return 'basic';
  return 'neutral';
}