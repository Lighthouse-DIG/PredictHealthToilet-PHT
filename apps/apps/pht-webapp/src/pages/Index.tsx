import { lazy, Suspense, useState, useEffect } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { useToast } from '@/hooks/use-toast';
import { useLanguage } from '@/hooks/useLanguage';
import { PatientService } from '@/lib/api/patients';
import { PatientConsentModal } from '@/components/patient/PatientConsentModal';

const Login = lazy(() => import('@/pages/Login'));
const PatientDashboard = lazy(() => import('@/pages/PatientDashboard'));
const PractitionerDashboard = lazy(() => import('@/pages/PractitionerDashboard'));
const AdminDashboard = lazy(() => import('@/pages/AdminDashboard'));

const getConsentKey = (userId: string) => `patient_consent_${userId}`;

const Index = () => {
  const { isAuthenticated, role, user, logout, token, isImpersonating, setImpersonatedPatientMissingConsent } = useAuth();
  const { toast } = useToast();
  const { t } = useLanguage();
  const isPatient = isAuthenticated && role === 'patient' && !!user;
  const [showConsent, setShowConsent] = useState(false);
  const [consentChecked, setConsentChecked] = useState(!isPatient);

  const [prevIsPatient, setPrevIsPatient] = useState(isPatient);
  if (isPatient !== prevIsPatient) {
    setPrevIsPatient(isPatient);
    if (isPatient) {
      setShowConsent(false);
      setConsentChecked(false);
    } else {
      setShowConsent(false);
      setConsentChecked(true);
    }
  }

  useEffect(() => {
    if (!isPatient || !user) return;
    let cancelled = false;
    (async () => {
      const patient = await PatientService.readPatient(user.id, token);
      if (cancelled) return;
      if (!patient.consent) {
        if (isImpersonating) {
          setImpersonatedPatientMissingConsent(true);
        } else {
          setShowConsent(true);
        }
      } else if (isImpersonating) {
        setImpersonatedPatientMissingConsent(false);
      }
      setConsentChecked(true);
    })();
    return () => { cancelled = true; };
  }, [isPatient, user, token, isImpersonating, setImpersonatedPatientMissingConsent]);

  if (!isAuthenticated) {
    return <Suspense fallback={null}><Login /></Suspense>;
  }

  // Wait for consent check before rendering
  if (!consentChecked) return null;

  const handleAcceptConsent = async () => {
    if (user) {
      await PatientService.updatePatientConsent(user.id, true, token);
      localStorage.setItem(getConsentKey(user.id), 'true');
    }
    setShowConsent(false);
  };

  const handleDeclineConsent = () => {
    setShowConsent(false);
    toast({
      title: t('practitionerConsent.accessDenied'),
      variant: 'destructive',
    });
    logout();
  };

  // If patient hasn't accepted consent, show modal over login background
  if (role === 'patient' && showConsent) {
    return (
      <Suspense fallback={null}>
        <Login />
        <PatientConsentModal
          open={true}
          onAccept={handleAcceptConsent}
          onDecline={handleDeclineConsent}
        />
      </Suspense>
    );
  }

  const dashboard = (() => {
    switch (role) {
      case 'patient':
        return <PatientDashboard />;
      case 'practitioner':
        return <PractitionerDashboard />;
      case 'admin':
        return <AdminDashboard />;
      default:
        return <Login />;
    }
  })();

  return <Suspense fallback={null}>{dashboard}</Suspense>;
};

export default Index;
