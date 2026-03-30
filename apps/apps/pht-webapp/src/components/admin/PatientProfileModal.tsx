import { useState, useEffect, useMemo } from 'react';
import { Patient, PatientLocation, UserScope } from '@/types';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogFooter,
} from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
 import { CountrySelect } from '@/components/ui/CountrySelect';
import { Separator } from '@/components/ui/separator';
import { ScrollArea } from '@/components/ui/scroll-area';
import { User, Mail, MapPin, Calendar, Send, Hash } from 'lucide-react';
import { Pencil } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';
import { useToast } from '@/hooks/use-toast';
import { format } from 'date-fns';
import { 
  PersonaGenderType, 
  PersonaAddressType,
  defaultPersonaAddress, 
  generateUUIDv4,
  PractitionerTypologyType,
  PersonaType
} from '@/types';
import {
  getSpainStatesSortedByLocale,
  type LanguageCode,
} from '@/config/countries';
import { UserService } from '@/lib/api/users';
import { useAuth } from '@/contexts/AuthContext';
import { PatientService } from '@/lib/api/patients';

interface PatientProfileModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  patient: Patient | null;
  onSave: (data: Patient) => void;
  mode: 'create' | 'view';
}

interface UserAndPersonaFormState {
  id: string,
  user: {
    username: string;
    email: string;
    password: string;
    scopes: UserScope[];
    preferredLanguage: LanguageCode;
  },
  persona: {
    type: PersonaType;
    givenName: string;
    familyName: string;
    birthDate: string;
    gender: PersonaGenderType;
    address: PersonaAddressType;
    typology: PractitionerTypologyType | null;
    externalId: string;
  },
};

export function PatientProfileModal({
  open,
  onOpenChange,
  patient: frontendPatient,
  onSave,
  mode,
}: PatientProfileModalProps) {
  const { token } = useAuth();
  const { t, currentLanguage } = useLanguage();
  const { toast } = useToast();
  const language = currentLanguage as LanguageCode;
  const sortedStates = getSpainStatesSortedByLocale(language);
  const isCreateMode = mode === 'create';
  const [isEditing, setIsEditing] = useState(false);
  const [isSendingEmail, setIsSendingEmail] = useState(false);

  const defaultFormState = useMemo<UserAndPersonaFormState>(
    () => ({
      id: isCreateMode ? generateUUIDv4() : '',
      user: {
        username: isCreateMode ? generateUUIDv4() : '',
        email: '',
        password: isCreateMode ? generateUUIDv4() : '',
        scopes: ['role:patient'],
        preferredLanguage: language,
      },
      persona: {
        type: 'patient',
        givenName: '',
        familyName: '',
        birthDate: '',
        gender: 'unknown' as PersonaGenderType,
        address: { ...defaultPersonaAddress } as PersonaAddressType,
        typology: null,
        externalId: '',
      },
    }),
    [language, isCreateMode]
  );

  const [form, setForm] = useState<UserAndPersonaFormState>(defaultFormState);
  const [savedForm, setSavedForm] = useState<UserAndPersonaFormState>(defaultFormState);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [prevInitKey, setPrevInitKey] = useState('');

  const selectedState = sortedStates.find((s) => s.code === form.persona.address.state);
  const cities = selectedState?.cities ?? [];

  if (form.persona.address.state && form.persona.address.city && !cities.some((c) => c.code === form.persona.address.city)) {
    setForm((prev) => ({
      ...prev,
      persona: { ...prev.persona, address: { ...prev.persona.address, city: '' } },
    }));
  }

  const isViewMode = !isCreateMode && !isEditing;

  const initKey = `${frontendPatient?.id ?? ''}-${open}-${isCreateMode}-${language}`;
  if (initKey !== prevInitKey) {
    setPrevInitKey(initKey);
    if (!frontendPatient || isCreateMode) {
      const mappedForm: UserAndPersonaFormState = { ...defaultFormState };
      setForm(mappedForm);
      setSavedForm(mappedForm);
      setErrors({});
      setIsEditing(isCreateMode);
    } else {
      setIsEditing(false);
      setErrors({});
    }
  }

  useEffect(() => {
    if (frontendPatient && !isCreateMode) {
      (async () => {
        const backendUser = await UserService.readUser(frontendPatient.id, token);
        const backendPatient = await PatientService.readPatient(frontendPatient.id, token);

        const mappedForm: UserAndPersonaFormState = {
          id: backendUser.id,
          user: {
            username: backendUser.username,
            email: backendUser.email || '',
            password: '',
            scopes: backendUser.scopes as UserScope[],
            preferredLanguage: backendUser.preferredLanguage as LanguageCode,
          },
          persona: {
            type: 'patient',
            givenName: backendPatient.givenName,
            familyName: backendPatient.familyName,
            birthDate: backendPatient.birthDate,
            gender: backendPatient.gender as PersonaGenderType,
            address: backendPatient.address as PersonaAddressType,
            typology: backendPatient.typology as PractitionerTypologyType | null,
            externalId: backendPatient.externalId ?? '',
          },
        };

        setForm(mappedForm);
        setSavedForm(mappedForm);
        setErrors({});
        setIsEditing(isCreateMode);
      })();
    }
  }, [frontendPatient, open, isCreateMode, token, defaultFormState]);

  const validateEmail = (email: string): boolean => {
    if (email.trim() === '') return true;
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
  };

  const validateForm = (): boolean => {
    const newErrors: Record<string, string> = {};
    
    if (!form.persona.givenName.trim()) {
      newErrors.givenName = t('validation.required');
    }
    if (!form.persona.familyName.trim()) {
      newErrors.familyName = t('validation.required');
    }
    if (!form.persona.birthDate) {
      newErrors.birthDate = t('validation.required');
    }
    if (!form.persona.gender || form.persona.gender === 'unknown') {
      newErrors.gender = t('validation.required');
    }
    if (!form.user.email.trim()) {
      newErrors.email = t('validation.required');
    } else if (!validateEmail(form.user.email)) {
      newErrors.email = t('validation.invalidEmail');
    }
    if (!form.persona.address.use) {
      newErrors['address.use'] = t('validation.required');
    }
    if (!form.persona.address.country) {
      newErrors['address.country'] = t('validation.required');
    }
    if (!form.persona.address.state.trim()) {
      newErrors['address.state'] = t('validation.required');
    }
    if (!form.persona.address.city.trim()) {
      newErrors['address.city'] = t('validation.required');
    }
    if (!form.persona.address.postalCode.trim()) {
      newErrors['address.postalCode'] = t('validation.required');
    }
    if (!form.persona.externalId.trim()) {
      newErrors.externalId = t('validation.required');
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const isFormValid = (): boolean => {
    if (!form.persona.givenName.trim()) return false;
    if (!form.persona.familyName.trim()) return false;
    if (!form.persona.birthDate) return false;
    if (!form.persona.gender || form.persona.gender === 'unknown') return false;
    if (!form.persona.address.use) return false;
    if (!form.persona.address.country) return false;
    if (!form.persona.address.state.trim()) return false;
    if (!form.persona.address.city.trim()) return false;
    if (!form.persona.address.postalCode.trim()) return false;
    if (!form.user.email?.trim()) return false;
    if (!validateEmail(form.user.email ?? '')) return false;
    if (!form.persona.externalId.trim()) return false;
    return true;
  };

  const handleSendWelcomeEmail = async () => {
    const email = form.user.email.trim();
    if (!email.trim() || !validateEmail(email)) {
      setErrors(prev => ({ ...prev, email: t('validation.invalidEmail') }));
      return;
    }
    setIsSendingEmail(true);

    let passwordToSend = form.user.password;
    if (!isCreateMode) {
      passwordToSend = generateUUIDv4();
      await UserService.updateUserPassword(form.id, passwordToSend, token);
    }
    
    try {
      await UserService.sendWelcomeEmail(form.id, passwordToSend, token);

      toast({
        title: t('admin.users.welcomeEmailSent'),
        description: t('admin.users.welcomeEmailSentDesc', { email }),
      });
      setIsSendingEmail(false);
      handleClose();
    } catch {
      toast({
        title: t('admin.users.welcomeEmailFailed'),
        description: t('admin.users.welcomeEmailFailedDesc'),
        variant: 'destructive',
      });
      setIsSendingEmail(false);
    }
  };

  const handleSave = () => {
    if (!validateForm()) return;

    const afterSave = (data: Patient) => {
      onSave(data);
      toast({
        title: isCreateMode ? t('admin.users.userCreated') : t('common.success'),
        description: isCreateMode ? t('admin.users.userCreatedDesc') : undefined,
      });
      setSavedForm(form);
      setIsEditing(false);
      if (!isCreateMode) {
        onOpenChange(false);
      }
    }

    (async () => {
      if (isCreateMode) {
        await UserService.createUserAndPersona(form.id, form.user, form.persona, token).catch((error) => {
          toast({
            title: t('common.error'),
            description: error.message,
            variant: 'destructive',
          });
          throw error;
        });
        await PatientService.createAlertThresholds(form.id, {
          hydrationAlertEnabled: true,
          biomarkerAlertEnabled: true,
          usg: [1003, 1015],
          conductivity: [1.5, 15],
          volume: [1000, 2500],
          flowmetry: [15, 30],
          hematuria: [0, 0],
          pH: [5, 7],
          colorimetry: [1, 3],
          hydrationScore: [66, 95],
        }, token).catch((error) => {
          toast({
            title: t('common.error'),
            description: error.message,
            variant: 'destructive',
          });
          throw error;
        });
      } else {
        await UserService.updateUserAndPersona(form.id, form.user, form.persona, token).catch((error) => {
          toast({
            title: t('common.error'),
            description: error.message,
            variant: 'destructive',
          });
          throw error;
        });
      }
      const patientResponse = await PatientService.readPatient(form.id, token);
      afterSave({
        id: form.id,
        email: form.user.email,
        name: `${form.persona.givenName} ${form.persona.familyName}`,
        role: 'patient',
        createdAt: new Date(),
        birthDate: form.persona.birthDate,
        gender: form.persona.gender as PersonaGenderType,
        address: form.persona.address as PersonaAddressType,
        practitionerIds: [],
        profileCompleted: false,
        historyCompleted: false,
        location: {
          city: form.persona.address.city,
          state: form.persona.address.state,
        } as PatientLocation,
        populationCatDehydrationRisk: undefined,
        externalId: form.persona.externalId,
        consent: patientResponse.consent,
      });
    })();
  };

  const handleCancelEdit = () => {
    setForm(savedForm);
    setErrors({});
    setIsEditing(false);
  };

  const handleClose = () => {
    setForm(savedForm);
    setErrors({});
    setIsEditing(false);
    onOpenChange(false);
  };

  const inputClassName = (hasError: boolean = false) => {
    const errorClass = hasError ? 'border-destructive' : '';
    const viewClass = isViewMode ? 'bg-muted/50 cursor-default' : '';
    return `${errorClass} ${viewClass}`.trim();
  };

  const updateAddress = (field: keyof PersonaAddressType, value: string) => {
    setForm(prev => ({
      ...prev,
      persona: { ...prev.persona, address: { ...prev.persona.address, [field]: value } },
    }));
    if (errors[`persona.address.${field}`]) {
      setErrors(prev => ({ ...prev, [`persona.address.${field}`]: '' }));
    }
  };

  return (
    <Dialog open={open} onOpenChange={handleClose}>
      <DialogContent className="max-w-lg">
        <DialogHeader className="pr-12">
          <div className="flex items-center justify-between">
            <DialogTitle className="flex items-center gap-2">
              <User className="h-5 w-5 text-primary" />
              {isCreateMode ? t('admin.users.createPatient') : t('admin.users.patientDetails')}
            </DialogTitle>
            {!isCreateMode && !isEditing && (
              <Button
                onClick={() => setIsEditing(true)}
                size="sm"
                className="gap-2"
              >
                <Pencil className="h-4 w-4" />
                {t('common.edit')}
              </Button>
            )}
          </div>
          <DialogDescription>
            {t('admin.users.patientProfileDescription')}
          </DialogDescription>
        </DialogHeader>
        
        <ScrollArea className="max-h-[60vh] pr-4">
          <div className="space-y-6 py-4">
            {/* External ID Section - At Top */}
            <div className="space-y-4">
              <h3 className="flex items-center gap-2 text-sm font-medium text-muted-foreground">
                <Hash className="h-4 w-4" />
                {t('admin.users.userId')} {!isViewMode ? <span className="text-destructive">*</span> : ''}
              </h3>
              
              <div className="space-y-2">
                <Input
                    value={form.persona.externalId}
                  onChange={(e) => {
                    setForm({ ...form, persona: { ...form.persona, externalId: e.target.value } });
                    if (errors.externalId) setErrors(prev => ({ ...prev, externalId: '' }));
                  }}
                  readOnly={isViewMode || (form.persona.externalId.trim() !== '' && !isCreateMode)}
                  placeholder={t('admin.users.externalIdPlaceholder')}
                  className={inputClassName(!!errors.externalId)}
                />
                {errors.externalId && <p className="text-sm text-destructive">{errors.externalId}</p>}
                {isCreateMode && (
                  <p className="text-xs text-muted-foreground">{t('admin.users.externalIdHint')}</p>
                )}
              </div>
            </div>

            <Separator />

            {/* Personal Details Section */}
            <div className="space-y-4">
              <h3 className="text-sm font-medium text-muted-foreground">
                {t('settings.personalDetails')}
              </h3>
              
              <div className="grid gap-4 sm:grid-cols-2">
                <div className="space-y-2">
                  <Label className="flex items-center gap-2">
                    <User className="h-4 w-4" />
                    {t('settings.givenName')} {!isViewMode && <span className="text-destructive">*</span>}
                  </Label>
                  <Input
                    value={form.persona.givenName}
                    onChange={(e) => {
                      setForm({ ...form, persona: { ...form.persona, givenName: e.target.value } });
                      if (errors.givenName) setErrors(prev => ({ ...prev, givenName: '' }));
                    }}
                  readOnly={isViewMode}
                    placeholder={t('settings.givenNamePlaceholder')}
                  className={inputClassName(!!errors.givenName)}
                  />
                  {errors.givenName && <p className="text-sm text-destructive">{errors.givenName}</p>}
                </div>

                <div className="space-y-2">
                  <Label className="flex items-center gap-2">
                    {t('settings.familyName')} {!isViewMode && <span className="text-destructive">*</span>}
                  </Label>
                  <Input
                    value={form.persona.familyName}
                    onChange={(e) => {
                      setForm({ ...form, persona: { ...form.persona, familyName: e.target.value } });
                      if (errors.familyName) setErrors(prev => ({ ...prev, familyName: '' }));
                    }}
                  readOnly={isViewMode}
                    placeholder={t('settings.familyNamePlaceholder')}
                  className={inputClassName(!!errors.familyName)}
                  />
                  {errors.familyName && <p className="text-sm text-destructive">{errors.familyName}</p>}
                </div>
              </div>

              <div className="grid gap-4 sm:grid-cols-2">
                <div className="space-y-2">
                  <Label className="flex items-center gap-2">
                    <Calendar className="h-4 w-4" />
                    {t('settings.birthDate')} {!isViewMode && <span className="text-destructive">*</span>}
                  </Label>
                  <Input
                    type="date"
                    value={form.persona.birthDate}
                    onChange={(e) => {
                      setForm({ ...form, persona: { ...form.persona, birthDate: e.target.value } });
                      if (errors.birthDate) setErrors(prev => ({ ...prev, birthDate: '' }));
                    }}
                  readOnly={isViewMode}
                  className={inputClassName(!!errors.birthDate)}
                  />
                  {errors.birthDate && <p className="text-sm text-destructive">{errors.birthDate}</p>}
                </div>

                <div className="space-y-2">
                  <Label>
                    {t('settings.gender')} {!isViewMode && <span className="text-destructive">*</span>}
                  </Label>
                  <Select
                    value={form.persona.gender}
                    onValueChange={(value: PersonaGenderType) => {
                      setForm({ ...form, persona: { ...form.persona, gender: value } });
                      if (errors.gender) setErrors(prev => ({ ...prev, gender: '' }));
                    }}
                    disabled={isViewMode}
                  >
                  <SelectTrigger className={inputClassName(!!errors.gender)}>
                      <SelectValue placeholder={t('settings.selectGender')} />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="male">{t('settings.genderMale')}</SelectItem>
                      <SelectItem value="female">{t('settings.genderFemale')}</SelectItem>
                      <SelectItem value="other">{t('settings.genderOther')}</SelectItem>
                      <SelectItem value="unknown">{t('settings.genderUnknown')}</SelectItem>
                    </SelectContent>
                  </Select>
                  {errors.gender && <p className="text-sm text-destructive">{errors.gender}</p>}
                </div>
              </div>
              
              <div className="space-y-2">
                <Label className="flex items-center gap-2">
                  <Mail className="h-4 w-4" />
                  {t('admin.users.email')} {!isViewMode && <span className="text-destructive">*</span>}
                </Label>
                <div className="flex gap-2">
                  <Input
                    type="email"
                    value={form.user.email}
                    onChange={(e) => {
                      setForm({ ...form, user: { ...form.user, email: e.target.value } });
                      if (errors.email) setErrors(prev => ({ ...prev, email: '' }));
                    }}
                  readOnly={isViewMode}
                    placeholder={t('admin.users.emailPlaceholder')}
                  className={`flex-1 ${inputClassName(!!errors.email)}`}
                  />
                </div>
                {errors.email && <p className="text-sm text-destructive">{errors.email}</p>}
              </div>
            </div>

            <Separator />

            {/* Address Section */}
            <div className="space-y-4">
              <h3 className="flex items-center gap-2 text-sm font-medium text-muted-foreground">
                <MapPin className="h-4 w-4" />
                {t('settings.address')}
              </h3>
              
              <div className="grid gap-4 sm:grid-cols-2">
                <div className="space-y-2">
                  <Label>{t('settings.addressUse')} {!isViewMode && <span className="text-destructive">*</span>}</Label>
                  <Select
                    value={form.persona.address.use}
                    onValueChange={(value) => updateAddress('use', value)}
                    disabled={isViewMode}
                  >
                  <SelectTrigger className={inputClassName(!!errors['address.use'])}>
                      <SelectValue placeholder={t('settings.selectAddressUse')} />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="home">{t('settings.addressHome')}</SelectItem>
                      <SelectItem value="work">{t('settings.addressWork')}</SelectItem>
                      <SelectItem value="temporary">{t('settings.addressTemporary')}</SelectItem>
                    </SelectContent>
                  </Select>
                  {errors['address.use'] && <p className="text-sm text-destructive">{errors['address.use']}</p>}
                </div>

                 <div className="space-y-2">
                   <Label>{t('settings.country')} {!isViewMode && <span className="text-destructive">*</span>}</Label>
                   <CountrySelect
                     value={form.persona.address.country}
                     onValueChange={(value) => updateAddress('country', value)}
                     disabled={true}
                     className={inputClassName(!!errors['address.country'])}
                     placeholder={t('settings.selectCountry')}
                   />
                   {errors['address.country'] && <p className="text-sm text-destructive">{errors['address.country']}</p>}
                 </div>

                <div className="space-y-2">
                  <Label>{t('settings.state')} {!isViewMode && <span className="text-destructive">*</span>}</Label>
                  <Select
                    value={form.persona.address.state}
                    onValueChange={(value) => {
                      updateAddress('state', value);
                      updateAddress('city', '');
                    }}
                    disabled={isViewMode}
                  >
                    <SelectTrigger className={inputClassName(!!errors['address.state'])}>
                      <SelectValue placeholder={t('settings.statePlaceholder')} />
                    </SelectTrigger>
                    <SelectContent>
                      {sortedStates.map((state) => (
                        <SelectItem key={state.code} value={state.code}>
                          {state.names[language]}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                  {errors['address.state'] && <p className="text-sm text-destructive">{errors['address.state']}</p>}
                </div>

                <div className="space-y-2">
                  <Label>{t('settings.city')} {!isViewMode && <span className="text-destructive">*</span>}</Label>
                  <Select
                    value={form.persona.address.city && cities.some((c) => c.code === form.persona.address.city) ? form.persona.address.city : ''}
                    onValueChange={(value) => updateAddress('city', value)}
                    disabled={isViewMode || !form.persona.address.state}
                  >
                    <SelectTrigger className={inputClassName(!!errors['address.city'])}>
                      <SelectValue placeholder={t('settings.cityPlaceholder')} />
                    </SelectTrigger>
                    <SelectContent>
                      {cities.map((city) => (
                        <SelectItem key={city.code} value={city.code}>
                          {city.names[language]}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                  {errors['address.city'] && <p className="text-sm text-destructive">{errors['address.city']}</p>}
                </div>

                <div className="space-y-2">
                  <Label>{t('settings.postalCode')} {!isViewMode && <span className="text-destructive">*</span>}</Label>
                  <Input
                    value={form.persona.address.postalCode}
                    onChange={(e) => updateAddress('postalCode', e.target.value)}
                  readOnly={isViewMode}
                    placeholder={t('settings.postalCodePlaceholder')}
                  className={inputClassName(!!errors['address.postalCode'])}
                  />
                  {errors['address.postalCode'] && <p className="text-sm text-destructive">{errors['address.postalCode']}</p>}
                </div>
              </div>
            </div>

            {/* Metadata (view mode only) */}
            {!isEditing && frontendPatient && (
              <>
                <Separator />
                <div className="space-y-4">
                  <h3 className="flex items-center gap-2 text-sm font-medium text-muted-foreground">
                    <Calendar className="h-4 w-4" />
                    {t('admin.users.metadata')}
                  </h3>
                  
                  <div className="rounded-lg bg-muted/50 p-4 space-y-2">
                    <div className="flex justify-between text-sm">
                      <span className="text-muted-foreground">{t('admin.users.createdAt')}</span>
                      <span>{format(new Date(frontendPatient.createdAt), 'PPP')}</span>
                    </div>
                    <div className="flex justify-between text-sm">
                      <span className="text-muted-foreground">{t('admin.users.assignedPractitioners')}</span>
                      <span>{frontendPatient.practitionerIds?.length || 0}</span>
                    </div>
                  </div>
                </div>
              </>
            )}
          </div>
        </ScrollArea>
        
        <DialogFooter>
          {isEditing ? (
            <>
              <Button variant="outline" onClick={isCreateMode ? handleClose : handleCancelEdit}>
                {t('common.cancel')}
              </Button>
              <Button onClick={handleSave} disabled={!isFormValid()}>
                {isCreateMode ? t('common.create') : t('common.saveChanges')}
              </Button>
            </>
          ) : (
            <div className="flex w-full justify-between">
              <Button
                variant="outline"
                onClick={handleSendWelcomeEmail}
                disabled={isSendingEmail || !form.user.email}
                className="gap-2"
              >
                <Send className={`h-4 w-4 ${isSendingEmail ? 'animate-pulse' : ''}`} />
                {isSendingEmail ? t('common.sending') : t('admin.users.sendWelcomeEmail')}
              </Button>
              <Button variant="outline" onClick={handleClose}>
                {t('common.close')}
              </Button>
            </div>
          )}
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
