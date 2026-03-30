import { API_URL } from "@/lib/api/utils";
import { Patient, PatientHistoryForm, BiomarkerReading, HydrationData, HydrationState, PatientLocation } from "@/types";
import { getBiomarkerConfig } from "@/config/biomarkers";
import i18n from "@/i18n/config";

export type PatientResponse = {
  id: string;
  type: string;
  givenName: string;
  familyName: string;
  birthDate: string;
  gender: string;
  address: {
    use: string;
    country: string;
    state: string;
    city: string;
    postalCode: string;
  };
  typology: string | null;
  externalId: string | null;
  practitionersIds: string[];
  consent: boolean;
  createdAt: string;
  updatedAt: string;
  dailyProfile: {
    id: string;
    activityType: number;
    activityLevel: number;
    hadFever: boolean;
    hadDigestiveSymptoms: boolean;
    hadSweating: boolean;
    tookAlcohol: boolean;
    consumedCaffeine: number;
    dizziness: boolean;
    energyLevel: number;
    createdAt: string;
    updatedAt: string;
  } | null;
  history: {
    isDiabetic: boolean;
    hasHeartDisease: boolean;
    takesSglt2Inhibitors: boolean;
    takesDiuretics: boolean;
    createdAt: string;
    updatedAt: string;
  } | null;
};

export type PatientDailyProfileFromApi = NonNullable<PatientResponse['dailyProfile']>;

export type PatientAlertThresholdsResponse = {
  patientId: string;
  hydrationAlertEnabled: boolean;
  biomarkerAlertEnabled: boolean;
  usg: number;
  conductivity: number;
  volume: number;
  flowmetry: number;
  hematuria: number;
  pH: number;
  colorimetry: number;
  hydrationScore: number;
  createdAt: string;
  updatedAt: string;
};


export type PatientBiomarkerResponse = {
  id: string;
  usg: number;
  conductivity: number;
  volume: number;
  flowmetry: number;
  hematuria: number;
  pH: number;
  colorimetry: number;
  hydrationScore: number;
  createdAt: string;
  occurredAt: string;
};

const BIOMARKER_METRICS: { key: string; getValue: (r: PatientBiomarkerResponse) => number }[] = [
  { key: 'USG', getValue: (r) => r.usg },
  { key: 'CONDUCTIVIDAD', getValue: (r) => r.conductivity },
  { key: 'VOLUMEN', getValue: (r) => r.volume },
  { key: 'FLUJOMETRIA', getValue: (r) => r.flowmetry },
  { key: 'HEMATURIA', getValue: (r) => r.hematuria },
  { key: 'PH', getValue: (r) => r.pH },
  { key: 'COLORIMETRIA', getValue: (r) => r.colorimetry },
  { key: 'SCORE_HIDRATACION', getValue: (r) => r.hydrationScore },
];

function statusFromValue(biomarkerId: string, value: number): 'normal' | 'warning' | 'critical' {
  const config = getBiomarkerConfig(biomarkerId);
  if (!config) return 'normal';
  const { normalRange, expectedRange } = config;
  const range = expectedRange ?? normalRange;
  if (value >= normalRange.min && value <= normalRange.max) return 'normal';
  if (range && value >= range.min && value <= range.max) return 'warning';
  return 'critical';
}

export function patientBiomarkersToReadings(
  patientId: string,
  apiList: PatientBiomarkerResponse[]
): { readings: BiomarkerReading[]; latestReadings: BiomarkerReading[] } {
  const readings: BiomarkerReading[] = [];
  const latestByKey = new Map<string, BiomarkerReading>();

  for (const row of apiList) {
    const ts = new Date(row.occurredAt);

    for (const { key, getValue } of BIOMARKER_METRICS) {
      const value = getValue(row);
      if (Number.isNaN(value)) continue;

      const status = statusFromValue(key, value);
      const reading: BiomarkerReading = {
        id: `${row.id}-${key}`,
        patientId,
        biomarkerId: key,
        value,
        timestamp: ts,
        status,
      };
      readings.push(reading);

      const existing = latestByKey.get(key);
      if (!existing || ts.getTime() > new Date(existing.timestamp).getTime()) {
        latestByKey.set(key, reading);
      }
    }
  }

  return { readings, latestReadings: Array.from(latestByKey.values()) };
}

export const HYDRATION_STATES: HydrationState[] = ['E0', 'E1', 'E2', 'E3', 'E4'];

function dehydrationStateToHydrationData(
  patientId: string,
  row: { state: number; created_at?: string; createdAt?: string }
): HydrationData {
  const stateIndex = Math.min(4, Math.max(0, Number(row.state)));
  const state = HYDRATION_STATES[stateIndex];
  const created = row.created_at ?? row.createdAt ?? new Date().toISOString();
  return {
    patientId,
    state,
    explanation: i18n.t(`patient.hydrationState.defaultExplanations.${state}`),
    recommendation: i18n.t(`patient.hydrationState.defaultRecommendations.${state}`),
    lastUpdated: new Date(created),
  };
}

export function patientResponseToPatient(response: PatientResponse): Patient {
  return {
    /* User */
    id: response.id,
    email: "",
    name: `${response.givenName} ${response.familyName}`,
    /* Persona */
    birthDate: response.birthDate,
    gender: response.gender,
    address: response.address,
    // Timestamps
    createdAt: new Date(response.createdAt),
    // Frontend and "Patient"
    role: 'patient',
    externalId: response.externalId,
    practitionerIds: response.practitionersIds,
    consent: response.consent,
    profileCompleted: response.dailyProfile !== null,
    historyCompleted: response.history !== null,
    location: {
      city: response.address.city,
      state: response.address.state,
    },
    populationCatDehydrationRisk: 0, /* TODO */
  } as Patient;
}

export function patientResponseToPatientHistoryForm(response: PatientResponse): PatientHistoryForm {
  return {
    id: response.id,
    patientId: response.id,
    diabetic: response.history?.isDiabetic ?? false,
    sglt2Inhibitor: response.history?.takesSglt2Inhibitors ?? false,
    hasHeartProblems: response.history?.hasHeartDisease ?? false,
    diuretics: response.history?.takesDiuretics ?? false,
    completedAt: response.history?.updatedAt ? new Date(response.history.updatedAt) : undefined,
  };
}

export type PatientPractitionerResponse = {
  id: string;
  givenName: string;
  familyName: string;
  typology: string;
};

export type PatientPopulationDehydrationResponse = {
  id: string;
  country: string;
  state: string;
  city: string;
  hriPrediction: number;
  riskPercentage: number;
  isHeatWave: boolean;
  createdAt: string;
};

export class PatientService {
  static async getPopulationDehydration(patientId: string, token: string, hoursAgo: number = 72): Promise<PatientPopulationDehydrationResponse | null> {
    const res = await fetch(
      `${API_URL}/patients/${patientId}/population-dehydration?hoursAgo=${hoursAgo}`, 
      { headers: { Authorization: `Bearer ${token}` }
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load population dehydration");
    }
    return (await res.json()) as PatientPopulationDehydrationResponse | null;
  }

  static async listBiomarkers(
    patientId: string,
    token: string,
    hoursAgo: number = 168
  ): Promise<PatientBiomarkerResponse[]> {
    const res = await fetch(
      `${API_URL}/patients/${patientId}/biomarkers?hoursAgo=${hoursAgo}`,
      { headers: { Authorization: `Bearer ${token}` } }
    );
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load biomarkers");
    }
    return (await res.json()) as PatientBiomarkerResponse[];
  }

  static async getHydrationData(
    patientId: string,
    token: string,
    hoursAgo: number = 168
  ): Promise<HydrationData | null> {
    const res = await fetch(
      `${API_URL}/patients/${patientId}/dehydration-states?hoursAgo=${hoursAgo}`,
      { headers: { Authorization: `Bearer ${token}` } }
    );
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load dehydration state");
    }
    const data = (await res.json()) as { id: string; state: number; created_at?: string; createdAt?: string }[];
    if (!Array.isArray(data) || data.length === 0) return null;
    const sorted = [...data].sort((a, b) => {
      const ta = a.created_at ?? a.createdAt ?? '';
      const tb = b.created_at ?? b.createdAt ?? '';
      return tb.localeCompare(ta);
    });
    const latest = sorted[0];
    return dehydrationStateToHydrationData(patientId, latest);
  }

  static async readPatient(patientId: string, token: string): Promise<PatientResponse> {
    const res = await fetch(`${API_URL}/patients/${patientId}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load patient");
    }
    const data = (await res.json()) as PatientResponse & { daily_profile?: PatientResponse['dailyProfile']; history?: PatientResponse['history'] };
    if (data.dailyProfile == null && data.daily_profile != null) data.dailyProfile = data.daily_profile as PatientResponse['dailyProfile'];
    return data as PatientResponse;
  }

  static async listPatients(token: string): Promise<PatientResponse[]> {
    const res = await fetch(`${API_URL}/patients`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load patients");
    }
    return res.json() as Promise<PatientResponse[]>;
  }

  static async listPractitioners(patientId: string, token: string): Promise<PatientPractitionerResponse[]> {
    const res = await fetch(`${API_URL}/patients/${patientId}/practitioners`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load patient's practitioners");
    }
    return res.json() as Promise<PatientPractitionerResponse[]>;
  }

  static async assignPractitioner(patientId: string, practitionerId: string, token: string): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/practitioners/${practitionerId}`, {
      method: 'PUT',
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to assign practitioner to patient");
    }
  }

  static async unassignPractitioner(patientId: string, practitionerId: string, token: string): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/practitioners/${practitionerId}`, {
      method: 'DELETE',
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to unassign practitioner from patient");
    }
  }

  static async updatePatientConsent(patientId: string, consent: boolean, token: string): Promise<void> {
    const res = await fetch(`${API_URL}/personas/${patientId}/consent`, {
      method: 'PUT',
      headers: { Authorization: `Bearer ${token}` },
      body: JSON.stringify({ consent }),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to update patient consent");
    }
  }

  static async completeDailyProfile(
      patientId: string, 
      dailyProfile: {
        id: string;
        activityType: number;
        activityLevel: number;
        hadFever: boolean;
        hadDigestiveSymptoms: boolean;
        hadSweating: boolean;
        tookAlcohol: boolean;
        consumedCaffeine: number;
        dizziness: boolean;
        energyLevel: number;
      }, 
      token: string
    ): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/daily-profile`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(dailyProfile),
    });
    if (res.status !== 409 && !res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to complete daily profile");
    }
  }

  static async updateDailyProfile(
      patientId: string,
      dailyProfile: {
        id: string;
        activityType: number;
        activityLevel: number;
        hadFever: boolean;
        hadDigestiveSymptoms: boolean;
        hadSweating: boolean;
        tookAlcohol: boolean;
        consumedCaffeine: number;
        dizziness: boolean;
        energyLevel: number;
      },
      token: string
    ): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/daily-profile`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(dailyProfile),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to update daily profile");
    }
  }

  static async completeMedicalHistory(
      patientId: string, 
      medicalHistory: {
        isDiabetic: boolean;
        hasHeartDisease: boolean;
        takesSglt2Inhibitors: boolean;
        takesDiuretics: boolean;
      }, 
      token: string,
    ): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/history`, {
      method: 'POST',
      headers: { 
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(medicalHistory),
    });
    if (res.status !== 409 && !res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to complete medical history");
    }
  }

  static async updateMedicalHistory(
      patientId: string, 
      medicalHistory: {
        isDiabetic: boolean;
        hasHeartDisease: boolean;
        takesSglt2Inhibitors: boolean;
        takesDiuretics: boolean;
      }, token: string): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/history`, {
      method: 'PUT',
      headers: { 
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(medicalHistory),
    });
    if (res.status === 409) {
      await this.completeMedicalHistory(patientId, medicalHistory, token);
    } else if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to update medical history");
    }
  }

  static async getAlertThresholds(patientId: string, token: string): Promise<PatientAlertThresholdsResponse> {
    const res = await fetch(`${API_URL}/patients/${patientId}/alerts`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load alert thresholds");
    }
    return (await res.json()) as PatientAlertThresholdsResponse;
  }

  static async updateAlertThresholds(
    patientId: string,
    body: PatientAlertThresholdsBody,
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/alerts`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(body),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to update alert thresholds");
    }
  }

  static async createAlertThresholds(
    patientId: string,
    body: PatientAlertThresholdsBody,
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/patients/${patientId}/alerts`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(body),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to create alert thresholds");
    }
  }
}

export type PatientAlertThresholdsBody = {
  hydrationAlertEnabled: boolean;
  biomarkerAlertEnabled: boolean;
  usg: number[];
  conductivity: number[];
  volume: number[];
  flowmetry: number[];
  hematuria: number[];
  pH: number[];
  colorimetry: number[];
  hydrationScore: number[];
};

