import { API_URL } from "@/lib/api/utils";

export type HealthcheckResponse = {
  status: "ok" | "ko";
  errors: string[];
};

export class ProbeService {
  static async healthcheck(): Promise<HealthcheckResponse> {
    return await fetch(`${API_URL}/healthcheck`, { cache: "no-store" })
      .then((res) => res.json() as Promise<HealthcheckResponse>)
      .catch((error) => ({ status: "ko", errors: [error.message] }));
  }
}
