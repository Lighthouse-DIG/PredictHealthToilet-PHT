import React, { createContext, useContext, useState, ReactNode, useMemo, useEffect } from 'react';
import { Alert } from '@/types';
import { useLanguage } from '@/hooks/useLanguage';
import { PatientService, patientResponseToPatient, patientBiomarkersToReadings } from '@/lib/api/patients';
import { useAuth } from './AuthContext';
import { BIOMARKER_TYPES } from '@/config/biomarkers';

// Extended alert types for grouping - now 3 categories
export type AlertCategory = 'biomarker' | 'population' | 'form';

export interface CategorizedAlert extends Alert {
  category: AlertCategory;
}

// Navigation context when clicking an alert
export interface AlertNavigationContext {
  alertType: AlertCategory;
  // For biomarker alerts: which biomarkers to prefilter
  prefilterBiomarkers?: string[];
  // For form alerts: should focus daily profile
  focusDailyProfile?: boolean;
}

interface AlertsContextType {
  alerts: CategorizedAlert[];
  unreadCount: number;
  markAsRead: (alertId: string) => void;
  markAllAsRead: () => void;
  biomarkerAlerts: CategorizedAlert[];
  populationAlerts: CategorizedAlert[];
  formAlerts: CategorizedAlert[];
  getNavigationContext: (alert: CategorizedAlert) => AlertNavigationContext;
}

const AlertsContext = createContext<AlertsContextType | undefined>(undefined);

export function AlertsProvider({ children }: { children: ReactNode }) {
  const { token, role, isAuthenticated } = useAuth();
  const { t } = useLanguage();
  const [alerts, setAlerts] = useState<CategorizedAlert[]>([]);

  useEffect(() => {
    async function generateAlerts() {
      const [patientsList, heatwaveForecasts] = await Promise.all([
        isAuthenticated && role !== 'patient' ? PatientService.listPatients(token).then(patients => patients.map(patient => patientResponseToPatient(patient))) : Promise.resolve([]),
        Promise.resolve([]),
      ]);

      const generatedAlerts: CategorizedAlert[] = [];
      const now = new Date();

      // Biomarker alerts: use real API (backend model); expand to per-metric readings for status check
      for (let i = 0; i < patientsList.length; i++) {
        const patient = patientsList[i];
        try {
          const biomarkers = await PatientService.listBiomarkers(patient.id, token, 168);
          const { latestReadings } = patientBiomarkersToReadings(patient.id, biomarkers);
          const outOfRange = latestReadings.filter(r => r.status !== 'normal');

          if (outOfRange.length > 0) {
            const biomarkerNames = outOfRange.map(r => {
              const type = BIOMARKER_TYPES.find(t => t.id === r.biomarkerId);
              return type?.name || r.biomarkerId;
            });
            generatedAlerts.push({
              id: `biomarker-${patient.id}-${now.getTime()}-${i}`,
              patientId: patient.id,
              patientName: patient.name,
              type: 'biomarker',
              category: 'biomarker',
              message: t('practitioner.alerts.messages.biomarkerOutOfRange', {
                count: biomarkerNames.length,
                list: biomarkerNames.join(', '),
              }),
              timestamp: now,
              read: false,
              outOfRangeBiomarkers: outOfRange.map(r => r.biomarkerId),
            });
          }
        } catch {
          // Skip this patient if biomarkers fail (e.g. 403)
        }
      }

      // Population alerts (heatwave)
      const hasHeatwave = heatwaveForecasts.some(f => f.heatwaveAlert);
      if (hasHeatwave) {
        patientsList.forEach((patient, idx) => {
          generatedAlerts.push({
            id: `population-heatwave-${patient.id}`,
            patientId: patient.id,
            patientName: patient.name,
            type: 'population',
            category: 'population',
            message: t('practitioner.alerts.messages.heatwave'),
            timestamp: new Date(now.getTime() - 1000 * 60 * 60 * (3 + idx)),
            read: idx > 0,
          });
        });
      }

      // Form alerts: daily profile not completed (from API patient.profileCompleted)
      patientsList.forEach((patient, idx) => {
        if (!patient.profileCompleted) {
          generatedAlerts.push({
            id: `form-daily-${patient.id}`,
            patientId: patient.id,
            patientName: patient.name,
            type: 'form',
            category: 'form',
            message: t('practitioner.alerts.messages.dailyFormNotCompleted'),
            timestamp: new Date(now.getTime() - 1000 * 60 * 60 * (6 + idx * 2)),
            read: idx > 1,
          });
        }
      });

      setAlerts(generatedAlerts);
    }

    generateAlerts();
  }, [t, token, isAuthenticated, role]);

  const sortedAlerts = useMemo(() => {
    return [...alerts].sort((a, b) => 
      new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime()
    );
  }, [alerts]);

  const biomarkerAlerts = useMemo(() => 
    sortedAlerts.filter(alert => alert.category === 'biomarker'),
    [sortedAlerts]
  );

  const populationAlerts = useMemo(() => 
    sortedAlerts.filter(alert => alert.category === 'population'),
    [sortedAlerts]
  );

  const formAlerts = useMemo(() => 
    sortedAlerts.filter(alert => alert.category === 'form'),
    [sortedAlerts]
  );

  const unreadCount = useMemo(() => 
    alerts.filter(alert => !alert.read).length,
    [alerts]
  );

  const markAsRead = (alertId: string) => {
    setAlerts(prev => 
      prev.map(alert => 
        alert.id === alertId ? { ...alert, read: true } : alert
      )
    );
  };

  const markAllAsRead = () => {
    setAlerts(prev => prev.map(alert => ({ ...alert, read: true })));
  };

  const getNavigationContext = (alert: CategorizedAlert): AlertNavigationContext => {
    switch (alert.category) {
      case 'biomarker':
        return {
          alertType: 'biomarker',
          prefilterBiomarkers: alert.outOfRangeBiomarkers || [],
        };
      case 'population':
        return {
          alertType: 'population',
        };
      case 'form':
        return {
          alertType: 'form',
          focusDailyProfile: true,
        };
      default:
        return { alertType: alert.category };
    }
  };

  return (
    <AlertsContext.Provider
      value={{
        alerts: sortedAlerts,
        unreadCount,
        markAsRead,
        markAllAsRead,
        biomarkerAlerts,
        populationAlerts,
        formAlerts,
        getNavigationContext,
      }}
    >
      {children}
    </AlertsContext.Provider>
  );
}

// Hook is the primary API for this context; allow export alongside provider
// eslint-disable-next-line react-refresh/only-export-components
export function useAlerts() {
  const context = useContext(AlertsContext);
  if (context === undefined) {
    throw new Error('useAlerts must be used within an AlertsProvider');
  }
  return context;
}
