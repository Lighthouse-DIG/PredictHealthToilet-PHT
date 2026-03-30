// Persona Types matching database schema for Azure API integration

// Gender enum - exact DB values
export type PersonaGenderType = "male" | "female" | "other" | "unknown";

// Persona type enum - exact DB values
export type PersonaType = "patient" | "practitioner" | "administrator";

// Practitioner typology enum - exact DB values (only for practitioners)
export type PractitionerTypologyType = 
  | "social_assistant"
  | "doctor"
  | "nurse"
  | "family_member";

// Address type structure matching DB schema
export interface PersonaAddressType {
  use: string;
  country: string;
  state: string;
  city: string;
  postalCode: string;
}

// Base Persona interface matching DB schema
export interface Persona {
  id: string; // UUID
  type: PersonaType;
  givenName: string;
  familyName: string;
  birthDate: string; // YYYY-MM-DD format
  gender: PersonaGenderType;
  address: PersonaAddressType;
}

// Extended Persona for practitioners with practitioner typology
export interface PractitionerPersona extends Persona {
  type: "practitioner";
  practitionerTypology: PractitionerTypologyType;
}

// Extended Persona for patients with externalId
export interface PatientPersona extends Persona {
  type: "patient";
  externalId: string; // External patient identifier (business ID)
}

// Extended Persona for administrators
export interface AdministratorPersona extends Persona {
  type: "administrator";
}

export type PersonaAddressUseType = "home" | "work" | "temp" | "old" | "billing";

// Default empty persona for form initialization
export const defaultPersonaAddress: PersonaAddressType = {
  use: "home" as PersonaAddressUseType,
  country: "ES",
  state: "",
  city: "",
  postalCode: "",
};

export function generateUUIDv4(): string {
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
    const r = Math.random() * 16 | 0;
    const v = c === 'x' ? r : (r & 0x3 | 0x8);
    return v.toString(16);
  });
}

export type UserScope = "role:patient" | "role:practitioner" | "role:admin" | "role:super-admin" | "measurements:write" | "analysis:write";

export type UserRole = "patient" | "practitioner" | "admin";

export type PractitionerType = "doctor" | "nurse" | "social_worker" | "family" | "other" | PractitionerTypologyType;

export interface User {
  id: string;
  email: string;
  name: string;
  role: UserRole;
  createdAt: Date;
  // Persona schema fields
  birthDate?: string;
  gender?: PersonaGenderType;
  address?: PersonaAddressType;
}

export interface Patient extends User {
  role: "patient";
  externalId: string; // Required unique identifier for patient
  practitionerIds: string[];
  profileCompleted: boolean;
  historyCompleted: boolean;
  location?: PatientLocation;
  populationCatDehydrationRisk?: number;
  consent: boolean;
}

export interface PatientLocation {
  country?: string;
  city: string;
  state: string;
}

export interface Practitioner extends User {
  role: "practitioner";
  practitionerType: PractitionerType;
  patientIds: string[];
}

export interface Admin extends User {
  role: "admin";
}

// Biomarker Types
export interface BiomarkerType {
  id: string; // Matches BIOMARKER_CONFIG key (e.g., 'USG', 'PH')
  name: string;
  unit: string;
  normalMin: number;
  normalMax: number;
  criticalMin: number;
  criticalMax: number;
}

export interface BiomarkerReading {
  id: string;
  patientId: string;
  biomarkerId: string; // Matches BIOMARKER_CONFIG key
  value: number;
  timestamp: Date;
  status: "normal" | "warning" | "critical";
}

// Hydration Types - Discrete State Machine (E0-E4)
export type HydrationState = "E0" | "E1" | "E2" | "E3" | "E4";

// Legacy type for backward compatibility
export type HydrationStatus = "optimal" | "mild_dehydration" | "moderate_dehydration" | "severe_dehydration";

export interface HydrationData {
  patientId: string;
  state: HydrationState;
  explanation: string; // Stored in DB - explains why user is in this state
  recommendation: string; // Stored in DB - personalized based on health conditions
  lastUpdated: Date;
  // Legacy fields for backward compatibility
  status?: HydrationStatus;
  riskProbability?: number;
  message?: string;
}

// Alert Types - Only 3 types: biomarker, population, form
export type AlertType = "biomarker" | "population" | "form";

export interface Alert {
  id: string;
  patientId: string;
  patientName: string;
  type: AlertType;
  message: string;
  timestamp: Date;
  read: boolean;
  // For biomarker alerts: which biomarkers are out of range
  outOfRangeBiomarkers?: string[];
}

export interface AlertConfiguration {
  id: string;
  patientId: string;
  biomarkerId: string;
  thresholdMin: number;
  thresholdMax: number;
  enabled: boolean;
}

// Weather Types
export interface HeatwaveForecast {
  date: Date;
  maxTemperature: number;
  heatwaveAlert: boolean;
  alertLevel: "none" | "yellow" | "orange" | "red";
}

// Location Types - Climate Shelters (from Catalan Government dataset)
export interface ClimateShelter {
  id: string;
  name: string;
  address: string;
  city: string;
  latitude: number;
  longitude: number;
  openHours?: string;
  hasWater: boolean; // "Agua" column from official dataset
}

// Legacy Location type for backward compatibility
export interface Location {
  id: string;
  name: string;
  address: string;
  type: "climate_shelter" | "water_point";
  latitude: number;
  longitude: number;
  openHours?: string;
}

// Activity Type Enum (numeric values for backend compatibility)
export enum ActivityType {
  NONE = 0,
  WALKING_LIGHT = 1,
  WALKING_LONG = 2,
  STRENGTH_TRAINING = 3,
  CARDIO_MODERATE = 4,
  CARDIO_INTENSE = 5,
  SPORT_TEAM = 6,
  ENDURANCE = 7,
  OUTDOOR_WORK = 8,
  SWIMMING = 9,
  HOT_YOGA_SAUNA = 10,
  OTHER = 11,
}

// Demand Level Enum
export enum DemandLevel {
  LOW = 1,
  MED = 2,
  HIGH = 3,
}

// Caffeine Level Enum
export enum CaffeineLevel {
  NONE = 0,
  LOW = 1,
  HIGH = 2,
}

// Energy Level Enum
export enum EnergyLevel {
  LOW = 0,
  NORMAL = 1,
  HIGH = 2,
}

// Form Types
export interface DailyProfileForm {
  id: string;
  patientId: string;
  date: Date;
  waterIntake: number;
  urineColor: number;
  symptoms: string[];
  activityLevel: "sedentary" | "light" | "moderate" | "active";
  activityType?: ActivityType;
  demandLevel?: DemandLevel;
  outdoorExposure: number;
  energyLevel?: EnergyLevel;
  completed: boolean;
}

export interface PatientHistoryForm {
  id: string;
  patientId: string;
  // Medical history boolean fields
  diabetic: boolean;
  sglt2Inhibitor?: boolean; // Only present when diabetic === true
  hasHeartProblems: boolean;
  diuretics: boolean;
  completedAt?: Date;
}

// Assignment Types
export interface PatientPractitionerAssignment {
  id: string;
  patientId: string;
  practitionerId: string;
}

// Profile Types matching database schema for Azure API integration

export type GenderType = "male" | "female" | "other" | "unknown";

export type AddressUseType = "home" | "work" | "temporary" | "old" | "billing";



export interface ProfileAddress {
  use: string;
  country: string;
  state: string;
  city: string;
  postalCode: string;
}

export interface PatientProfile {
  givenName: string;
  familyName: string;
  birthDate: string; // YYYY-MM-DD format
  gender: GenderType;
  email?: string; // Optional for patients
  address: ProfileAddress;
  externalId?: string; // Read-only after creation
}

export interface PractitionerProfile {
  givenName: string;
  familyName: string;
  birthDate: string; // YYYY-MM-DD format
  gender: GenderType;
  email: string; // Required for practitioners
  address: ProfileAddress;
  practitionerTypology: PractitionerTypologyType | ""; // Required - maps to backend enum
}

export const defaultPatientProfile: PatientProfile = {
  givenName: "",
  familyName: "",
  birthDate: "",
  gender: "unknown",
  email: "",
  address: {
    use: "home",
    country: "ES",
    state: "",
    city: "",
    postalCode: "",
  },
  externalId: "",
};

export const defaultPractitionerProfile: PractitionerProfile = {
  givenName: "",
  familyName: "",
  birthDate: "",
  gender: "unknown",
  email: "",
  address: {
    use: "home",
    country: "ES",
    state: "",
    city: "",
    postalCode: "",
  },
  practitionerTypology: "",
};
