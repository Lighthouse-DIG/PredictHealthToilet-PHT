import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { User, UserRole } from '@/types';
import {
  UserService,
  getUserIdFromToken,
  type UserResponse,
} from '@/lib/api/users';

export const AUTH_TOKEN_KEY = 'pht_access_token';
const ORIGINAL_TOKEN_KEY = 'pht_original_token';

interface AuthContextType {
  user: User | null;
  role: UserRole | null;
  scopes: string[];
  token: string | null;
  isAuthenticated: boolean;
  isImpersonating: boolean;
  impersonatedPatientMissingConsent: boolean;
  setImpersonatedPatientMissingConsent: (value: boolean) => void;
  login: (username: string, password: string) => Promise<void>;
  logout: () => void;
  impersonate: (userId: string) => Promise<void>;
  stopImpersonating: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

function scopeToRole(scopes: string[]): UserRole {
  if (scopes.includes('role:super-admin') || scopes.includes('role:admin'))
    return 'admin';
  if (scopes.includes('role:practitioner')) return 'practitioner';
  if (scopes.includes('role:patient')) return 'patient';
  return 'patient';
}

function userResponseToUser(r: UserResponse, role: UserRole): User {
  return {
    id: r.id,
    email: r.email ?? '',
    name: r.username,
    role,
    createdAt: new Date(),
  };
}

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [role, setRole] = useState<UserRole | null>(null);
  const [scopes, setScopes] = useState<string[]>([]);
  const [token, setToken] = useState<string | null>(() =>
    localStorage.getItem(AUTH_TOKEN_KEY)
  );
  const [originalToken, setOriginalToken] = useState<string | null>(() =>
    sessionStorage.getItem(ORIGINAL_TOKEN_KEY)
  );
  const isImpersonating = !!originalToken;
  const [impersonatedPatientMissingConsent, setImpersonatedPatientMissingConsent] = useState(false);

  const applySessionFromToken = async (
    accessToken: string,
    options?: { persist?: boolean; clearPatientConsent?: boolean }
  ) => {
    const userId = getUserIdFromToken(accessToken);
    const userResponse = await UserService.readUser(userId, accessToken);
    const derivedRole = scopeToRole(userResponse.scopes);
    const loggedInUser = userResponseToUser(userResponse, derivedRole);
    if (options?.clearPatientConsent && derivedRole === 'patient') {
      localStorage.removeItem(`patient_consent_${loggedInUser.id}`);
    }
    if (options?.persist) {
      localStorage.setItem(AUTH_TOKEN_KEY, accessToken);
    }
    setUser(loggedInUser);
    setRole(derivedRole);
    setScopes(userResponse.scopes);
    setToken(accessToken);
  };

  useEffect(() => {
    if (!token || user || localStorage.getItem(AUTH_TOKEN_KEY) !== token) return;
    let cancelled = false;
    (async () => {
      try {
        await applySessionFromToken(token);
      } catch {
        if (!cancelled) {
          localStorage.removeItem(AUTH_TOKEN_KEY);
          setToken(null);
        }
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [token, user]);

  const login = async (username: string, password: string) => {
    const { access_token } = await UserService.token(username, password);
    await applySessionFromToken(access_token, {
      persist: true,
      clearPatientConsent: true,
    });
  };

  const impersonate = async (userId: string) => {
    if (!token) return;
    const adminToken = token;
    const { access_token } = await UserService.impersonate(userId, adminToken);
    sessionStorage.setItem(ORIGINAL_TOKEN_KEY, adminToken);
    setOriginalToken(adminToken);
    await applySessionFromToken(access_token, { persist: true });
  };

  const stopImpersonating = async () => {
    if (!originalToken) return;
    sessionStorage.removeItem(ORIGINAL_TOKEN_KEY);
    setOriginalToken(null);
    setImpersonatedPatientMissingConsent(false);
    await applySessionFromToken(originalToken, { persist: true });
  };

  const logout = () => {
    localStorage.removeItem(AUTH_TOKEN_KEY);
    sessionStorage.removeItem(ORIGINAL_TOKEN_KEY);
    setUser(null);
    setRole(null);
    setScopes([]);
    setToken(null);
    setOriginalToken(null);
    setImpersonatedPatientMissingConsent(false);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        role,
        scopes,
        token,
        isAuthenticated: !!user,
        isImpersonating,
        impersonatedPatientMissingConsent,
        setImpersonatedPatientMissingConsent,
        login,
        logout,
        impersonate,
        stopImpersonating,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

// eslint-disable-next-line react-refresh/only-export-components -- useAuth is the context hook API
export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}
