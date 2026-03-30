import { useAuth } from '@/contexts/AuthContext';
import { Button } from '@/components/ui/button';
import { EyeOff, ShieldAlert } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';

export function ImpersonationBanner() {
  const { isImpersonating, user, stopImpersonating, impersonatedPatientMissingConsent } = useAuth();
  const { t } = useLanguage();

  if (!isImpersonating) return null;

  return (
    <div className="flex flex-col">
      <div className="flex items-center justify-center gap-3 bg-amber-500 px-4 py-2 text-sm font-medium text-white">
        <EyeOff className="h-4 w-4" />
        <span>
          {t('admin.impersonation.viewing', { name: user?.email ? `${user.name} (${user.email})` : user?.name ?? '' })}
        </span>
        <Button
          variant="secondary"
          size="sm"
          className="h-7 text-xs"
          onClick={stopImpersonating}
        >
          {t('admin.impersonation.stop')}
        </Button>
      </div>
      {impersonatedPatientMissingConsent && (
        <div className="flex items-center justify-center gap-2 bg-orange-100 px-4 py-1.5 text-xs font-medium text-orange-800 dark:bg-orange-950 dark:text-orange-300">
          <ShieldAlert className="h-3.5 w-3.5" />
          <span>{t('admin.impersonation.patientNoConsent')}</span>
        </div>
      )}
    </div>
  );
}
