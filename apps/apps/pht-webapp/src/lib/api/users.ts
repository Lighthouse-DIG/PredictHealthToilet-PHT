import { API_URL } from "@/lib/api/utils";

export type TokenResponse = {
  access_token: string;
  token_type: string;
};

export type UserResponse = {
  id: string;
  username: string;
  email: string;
  scopes: string[];
  preferredLanguage: string;
};

export type LoginResponse = {
  user: UserResponse;
  token: string;
};

export function getUserIdFromToken(accessToken: string): string {
  const parts = accessToken.split(".");
  if (parts.length !== 3) throw new Error("Invalid token format");
  const payload = JSON.parse(atob(parts[1])) as { sub?: string };
  if (typeof payload.sub !== "string") throw new Error("Token missing sub");
  return payload.sub;
}

export class UserService {
  static async token(
    username: string,
    password: string,
  ): Promise<TokenResponse> {
    const res = await fetch(`${API_URL}/token`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ username, password }).toString(),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Invalid credentials");
    }
    return res.json() as Promise<TokenResponse>;
  }

  static async impersonate(
    userId: string,
    token: string,
  ): Promise<TokenResponse> {
    const res = await fetch(`${API_URL}/users/${userId}/impersonate`, {
      method: "POST",
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Impersonation failed");
    }
    return res.json() as Promise<TokenResponse>;
  }

  static async readUser(id: string, token: string): Promise<UserResponse> {
    const res = await fetch(`${API_URL}/users/${id}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to load user");
    }
    return res.json() as Promise<UserResponse>;
  }

  private static async updateUser(
    id: string,
    user: {
      username: string | null;
      email: string | null;
    },
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/users/${id}`, {
      method: "PATCH",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(user),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to update user");
    }
  }

  static async updateUserPassword(
    id: string,
    password: string,
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/users/${id}/password`, {
      method: "PATCH",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ password }),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to update password");
    }
  }

  static async sendWelcomeEmail(
    id: string,
    password: string,
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/users/${id}/send-welcome-email`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ password }),
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to send welcome email");
    }
  }

  static async createUserAndPersona(
    id: string,
    user: {
      username: string;
      email: string | null;
      password: string;
      scopes: string[];
      preferredLanguage: string;
    },
    persona: {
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
    },
    token: string
  ): Promise<void> {
    const userRes = await fetch(`${API_URL}/users`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({...user, id}),
    });
    if (userRes.status !== 409 && !userRes.ok) {
      const detail = (await userRes.json().catch(() => ({})))?.detail ?? userRes.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to create user");
    }
    const personaRes = await fetch(`${API_URL}/personas`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({...persona, id}),
    });
    if (!personaRes.ok) {
      const detail = (await personaRes.json().catch(() => ({})))?.detail ?? personaRes.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to create persona");
    }
  }

  private static async updatePersona(
    id: string,
    persona: {
      givenName: string;
      familyName: string;
      birthDate: string;
      gender: string;
    },
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/personas/${id}`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(persona),
      });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to update persona");
    }
  }

  static async updateUserAndPersona(
    id: string,
    user: {
      username: string | null;
      email: string | null;
    },
    persona: {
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
    },
    token: string
  ): Promise<void> {
    await this.updateUser(id, {
      username: user.username === '' ? null : user.username,
      email: user.email === '' ? null : user.email,
    }, token);
    await this.updatePersona(id, persona, token);
  }

  static async deleteUserAndPersona(
    id: string,
    token: string
  ): Promise<void> {
    await this.deleteUser(id, token);
    await this.deletePersona(id, token);
  }

  private static async deleteUser(
    id: string,
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/users/${id}`, {
      method: "DELETE",
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to delete user");
    }
  }

  private static async deletePersona(
    id: string,
    token: string
  ): Promise<void> {
    const res = await fetch(`${API_URL}/personas/${id}`, {
      method: "DELETE",
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const detail = (await res.json().catch(() => ({})))?.detail ?? res.statusText;
      throw new Error(typeof detail === "string" ? detail : "Failed to delete persona");
    }
  }
}
