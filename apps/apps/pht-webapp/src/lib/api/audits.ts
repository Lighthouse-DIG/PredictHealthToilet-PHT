import { API_URL } from "@/lib/api/utils";

export type EventResponse = {
  id: string;
  occurredOn: string;
  type: string;
  attributes: Record<string, unknown>;
  meta: Record<string, unknown>;
};

const MAX_HOURS_AGO = 8766; // ~1 year

export class AuditService {
  static async listEvents(
    token: string,
    params?: { hoursAgo?: number; types?: string[]; limit?: number },
  ): Promise<EventResponse[]> {
    const query = new URLSearchParams();
    query.set("hoursAgo", String(params?.hoursAgo ?? MAX_HOURS_AGO));
    if (params?.limit) query.set("limit", String(params.limit));
    if (params?.types?.length) {
      for (const t of params.types) query.append("types", t);
    }

    const res = await fetch(`${API_URL}/audits/events?${query}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail =
        (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(
        typeof detail === "string" ? detail : "Failed to load audit events",
      );
    }
    return res.json() as Promise<EventResponse[]>;
  }
}
