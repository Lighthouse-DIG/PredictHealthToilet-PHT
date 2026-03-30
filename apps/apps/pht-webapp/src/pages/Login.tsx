import { useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { UserRole } from '@/types';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { User, Stethoscope, Shield, Droplets } from 'lucide-react';
import { cn } from '@/lib/utils';
import { useLanguage } from '@/hooks/useLanguage';
import { LanguageSwitcher } from '@/components/layout/LanguageSwitcher';
import { Footer } from '@/components/layout/Footer';

export default function LoginPage() {
  const { login } = useAuth();
  const { t } = useLanguage();
  const [selectedRole, setSelectedRole] = useState<UserRole>('patient');
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const roles: {
    id: UserRole;
    label: string;
    icon: React.ElementType;
    description: string;
  }[] = [{
    id: 'patient',
    label: t('roles.patient'),
    icon: User,
    description: t('roles.patientDesc')
  }, {
    id: 'practitioner',
    label: t('roles.practitioner'),
    icon: Stethoscope,
    description: t('roles.practitionerDesc')
  }, {
    id: 'admin',
    label: t('roles.admin'),
    icon: Shield,
    description: t('roles.adminDesc')
  }];

  const handleLogin = async () => {
    setError(null);
    if (!username.trim() || !password) {
      setError(t('auth.errorMissingFields') ?? 'Please enter username and password.');
      return;
    }
    setIsLoading(true);
    try {
      await login(username.trim(), password);
    } catch (err) {
      setError(err instanceof Error ? err.message : t('auth.errorLogin') ?? 'Login failed. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };
  return <div className="relative flex min-h-screen flex-col overflow-hidden bg-background">
      {/* Language Switcher */}
      <div className="absolute top-4 right-4 z-20">
        <LanguageSwitcher />
      </div>

      {/* Animated Background */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -left-1/4 -top-1/4 h-[600px] w-[600px] rounded-full bg-primary/10 blur-3xl" />
        <div className="absolute -bottom-1/4 -right-1/4 h-[600px] w-[600px] rounded-full bg-accent/20 blur-3xl" />
        <div className="absolute left-1/2 top-1/2 h-[400px] w-[400px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-secondary/30 blur-3xl" />
      </div>

      <div className="relative z-10 flex flex-1 items-center justify-center p-4">
        <div className="w-full max-w-md">
          {/* Logo & Branding */}
          <div className="mb-8 text-center">
            <div className="mx-auto mb-4 flex h-16 w-16 items-center justify-center rounded-2xl gradient-primary shadow-lg shadow-primary/30">
              <Droplets className="h-8 w-8 text-primary-foreground" />
            </div>
            <h1 className="font-heading text-3xl font-bold text-foreground">{t('header.appName')}</h1>
          </div>

          <Card className="card-elevated border-0 shadow-xl">
            <CardHeader className="text-center">
              <CardTitle className="text-xl">{t('auth.welcomeBack')}</CardTitle>
              <CardDescription>{t('auth.selectRole')}</CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              {/* Role Selection */}
              <div className="grid grid-cols-3 gap-3">
                {roles.map(role => {
                const Icon = role.icon;
                const isSelected = selectedRole === role.id;
                return <button key={role.id} onClick={() => setSelectedRole(role.id)} className={cn('flex flex-col items-center gap-2 rounded-xl border-2 p-4 transition-all', isSelected ? 'border-primary bg-primary/10 shadow-md' : 'border-border hover:border-primary/50 hover:bg-muted/50')}>
                      <div className={cn('flex h-10 w-10 items-center justify-center rounded-full', isSelected ? 'bg-primary text-primary-foreground' : 'bg-muted')}>
                        <Icon className="h-5 w-5" />
                      </div>
                      <span className={cn('text-xs font-medium', isSelected ? 'text-primary' : 'text-muted-foreground')}>
                        {role.label}
                      </span>
                    </button>;
              })}
              </div>

              <p className="text-center text-sm text-muted-foreground">
                {roles.find(r => r.id === selectedRole)?.description}
              </p>

              {/* Login Form */}
              <div className="space-y-4">
                {error && (
                  <p className="text-sm text-destructive" role="alert">
                    {error}
                  </p>
                )}
                <div className="space-y-2">
                  <Label htmlFor="username">{t('auth.usernameOrEmail')}</Label>
                  <Input
                    id="username"
                    type="text"
                    autoComplete="username"
                    value={username}
                    onChange={e => setUsername(e.target.value)}
                    disabled={isLoading}
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="password">{t('auth.password')}</Label>
                  <Input
                    id="password"
                    type="password"
                    autoComplete="current-password"
                    value={password}
                    onChange={e => setPassword(e.target.value)}
                    disabled={isLoading}
                  />
                </div>
              </div>

              <Button
                onClick={handleLogin}
                className="w-full gradient-primary text-primary-foreground"
                size="lg"
                disabled={isLoading || !username.trim() || !password}
              >
                {isLoading ? t('auth.signingIn') : t('auth.login')}
              </Button>
            </CardContent>
          </Card>
        </div>
      </div>

      <div className="relative z-10">
        <Footer />
      </div>
    </div>;
}