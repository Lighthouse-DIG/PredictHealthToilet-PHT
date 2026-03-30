import { API_URL } from "@/lib/api/utils";
import { PatientPractitionerAssignment, Practitioner } from "@/types";

export type PractitionerResponse = {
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
  typology: string;
  externalId: string | null;
  consent: boolean;
  patientsIds: string[];
  createdAt: string;
  updatedAt: string;
};

export function practitionerResponseToPractitioner(response: PractitionerResponse): Practitioner {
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
    // Frontend and "Practitioner"
    role: 'practitioner',
    practitionerType: response.typology,
    patientIds: response.patientsIds,
  } as Practitioner;
}

export type PractitionPatientResponse = {
  id: string;
  givenName: string;
  familyName: string;
};  

export function makePatientPractitionerAssignmentId(patientId: string, practitionerId: string): string {
  return `${patientId}_${practitionerId}`;
}

export function splitPatientPractitionerAssignmentId(id: string): { patientId: string, practitionerId: string } {
  const [patientId, practitionerId] = id.split('_');
  return { patientId, practitionerId };
}

export function practitionerPatientResponseToPractitionerPatient(practitionerId: string, response: PractitionPatientResponse): PatientPractitionerAssignment {
  return {
    id: makePatientPractitionerAssignmentId(response.id, practitionerId),
    patientId: response.id,
    practitionerId: practitionerId,
  } as PatientPractitionerAssignment;
}

export class PractitionerService {
  static async readPractitioner(practitionerId: string, token: string): Promise<PractitionerResponse> {
    const res = await fetch(`${API_URL}/practitioners/${practitionerId}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load practitioner");
    }
    return res.json() as Promise<PractitionerResponse>;
  }

  static async listPractitioners(token: string): Promise<PractitionerResponse[]> {
    const res = await fetch(`${API_URL}/practitioners`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load practitioners");
    }
    return res.json() as Promise<PractitionerResponse[]>;
  }

  private static async listPractitionerPatients(practitionerId: string, token: string): Promise<PractitionPatientResponse[]> {
    const res = await fetch(`${API_URL}/practitioners/${practitionerId}/patients`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load practitioner's patients");
    }
    return res.json() as Promise<PractitionPatientResponse[]>;
  }

  static async listPractitionersPatients(practitionerIds: string[], token: string): Promise<PatientPractitionerAssignment[]> {
    const responses = [];
    for (const practitionerId of practitionerIds) {
      const response = await this.listPractitionerPatients(practitionerId, token);
      responses.push(...response.map(r => practitionerPatientResponseToPractitionerPatient(practitionerId, r)));
    }
    return responses;
  }

  static getTypologies(): PractitionerTypology[] {
    return [
      { code: 'doctor', names: { en: 'Doctor', ca: 'Metge', es: 'Médico' } },
      { code: 'nurse', names: { en: 'Nurse', ca: 'Infermer', es: 'Enfermero' } },
      { code: 'social_assistant', names: { en: 'Social Assistant', ca: 'Assistent Social', es: 'Asistente Social' } },
      { code: 'family_member', names: { en: 'Family Member', ca: 'Familiar', es: 'Familiar' } },
    ];
  }
}

export type PractitionerTypology = {
  code: string;
  names: {
    en: string;
    ca: string;
    es: string;
  };
};
