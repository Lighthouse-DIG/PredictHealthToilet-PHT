import { useState } from 'react';
import { User, LogOut, Settings } from 'lucide-react';
import { useAuth } from '@/contexts/AuthContext';
import { Button } from '@/components/ui/button';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { SecureBadge } from '@/components/ui/SecureBadge';
import { LanguageSwitcher } from './LanguageSwitcher';
import { PatientProfileSettingsModal } from '@/components/settings/PatientProfileSettingsModal';
import { PractitionerProfileSettingsModal } from '@/components/settings/PractitionerProfileSettingsModal';
import { useLanguage } from '@/hooks/useLanguage';

export function Header() {
  const { user, role, logout } = useAuth();
  const { t } = useLanguage();
  const [settingsOpen, setSettingsOpen] = useState(false);

  // Determine which settings modal to show based on role
  const showPatientSettings = role === 'patient';
  const showPractitionerSettings = role === 'practitioner';

  return (
    <>
      <header className="sticky top-0 z-50 w-full border-b border-border/50 bg-card/80 backdrop-blur-md">
        <div className="container flex h-16 items-center justify-between px-4">
          {/* Logo */}
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl gradient-primary">
              <span className="text-lg font-bold text-primary-foreground">W</span>
            </div>
            <div className="flex flex-col">
              <span className="font-heading text-lg font-bold text-foreground">{t('header.appName')}</span>
              <span className="text-[10px] text-muted-foreground">{t('header.tagline')}</span>
            </div>
          </div>

          {/* Right side */}
          <div className="flex items-center gap-4">
            <SecureBadge variant="compact" />

            {/* Language Switcher */}
            <LanguageSwitcher />

            {/* User Menu */}
            <DropdownMenu>
              <DropdownMenuTrigger asChild>
                <Button variant="ghost" size="icon" className="rounded-full">
                  <div className="flex h-8 w-8 items-center justify-center rounded-full bg-primary/10">
                    <User className="h-4 w-4 text-primary" />
                  </div>
                </Button>
              </DropdownMenuTrigger>
              <DropdownMenuContent align="end" className="w-56">
                <DropdownMenuLabel>
                  <div className="flex flex-col">
                    <span>{user?.name}</span>
                    <span className="text-xs font-normal text-muted-foreground">{user?.email}</span>
                  </div>
                </DropdownMenuLabel>
                <DropdownMenuSeparator />
                {(showPatientSettings || showPractitionerSettings) && (
                  <>
                    <DropdownMenuItem onClick={() => setSettingsOpen(true)}>
                      <Settings className="mr-2 h-4 w-4" />
                      {t('settings.title')}
                    </DropdownMenuItem>
                    <DropdownMenuSeparator />
                  </>
                )}
                <DropdownMenuItem onClick={logout} className="text-destructive">
                  <LogOut className="mr-2 h-4 w-4" />
                  {t('auth.logout')}
                </DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </div>
        </div>
      </header>

      {/* Settings Modals */}
      {showPatientSettings && (
        <PatientProfileSettingsModal
          open={settingsOpen}
          onOpenChange={setSettingsOpen}
        />
      )}
      {showPractitionerSettings && (
        <PractitionerProfileSettingsModal
          open={settingsOpen}
          onOpenChange={setSettingsOpen}
        />
      )}
    </>
  );
}
