import { useState, useEffect } from 'react';
import { Practitioner, UserScope } from '@/types';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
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
import { Stethoscope, Mail, Briefcase, Calendar, MapPin, Send, User } from 'lucide-react';
import { Pencil } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';
import { useToast } from '@/hooks/use-toast';
import { format } from 'date-fns';
import { 
  PersonaGenderType, 
  PersonaAddressType, 
  PractitionerTypologyType,
  generateUUIDv4, 
  defaultPersonaAddress 
} from '@/types';
import {
  getSpainStatesSortedByLocale,
  type LanguageCode,
} from '@/config/countries';
import { UserService } from '@/lib/api/users';
import { PractitionerService } from '@/lib/api/practitioners';
import { useAuth } from '@/contexts/AuthContext';

interface PractitionerProfileModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  practitioner: Practitioner | null;
  onSave: (data: Partial<Practitioner>) => void;
  mode: 'create' | 'view';
}

interface PractitionerFormState {
  userName: string;
  password: string;
  scopes: UserScope[];
  preferredLanguage: LanguageCode;
  givenName: string;
  familyName: string;
  birthDate: string;
  gender: PersonaGenderType;
  email: string;
  address: PersonaAddressType;
  practitionerTypology: PractitionerTypologyType;
  userId: string;
}

const defaultFormState: PractitionerFormState = {
  userName: '',
  password: '',
  scopes: ['role:practitioner'],
  preferredLanguage: 'en',
  givenName: '',
  familyName: '',
  birthDate: '',
  gender: 'unknown',
  email: '',
  address: { ...defaultPersonaAddress },
  practitionerTypology: 'doctor',
  userId: '',
};

const practitionerTypologies: { id: PractitionerTypologyType; labelKey: string }[] = [
  { id: 'social_assistant', labelKey: 'admin.users.typeSocialAssistant' },
  { id: 'doctor', labelKey: 'admin.users.typeDoctor' },
  { id: 'nurse', labelKey: 'admin.users.typeNurse' },
  { id: 'family_member', labelKey: 'admin.users.typeFamilyMember' },
];

export function PractitionerProfileModal({
  open,
  onOpenChange,
  practitioner,
  onSave,
  mode,
}: PractitionerProfileModalProps) {
  const { token } = useAuth();
  const { t, currentLanguage } = useLanguage();
  const { toast } = useToast();
  const language = currentLanguage as LanguageCode;
  const sortedStates = getSpainStatesSortedByLocale(language);
  const isCreateMode = mode === 'create';
  const [isEditing, setIsEditing] = useState(false);
  const [isSendingEmail, setIsSendingEmail] = useState(false);
  
  const [form, setForm] = useState<PractitionerFormState>(defaultFormState);
  const [savedForm, setSavedForm] = useState<PractitionerFormState>(defaultFormState);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [prevInitKey, setPrevInitKey] = useState('');

  const selectedState = sortedStates.find((s) => s.code === form.address.state);
  const cities = selectedState?.cities ?? [];

  if (form.address.state && form.address.city && !cities.some((c) => c.code === form.address.city)) {
    setForm((prev) => ({
      ...prev,
      address: { ...prev.address, city: '' },
    }));
  }

  const isViewMode = !isCreateMode && !isEditing;

  const initKey = `${practitioner?.id ?? ''}-${open}-${isCreateMode}-${language}`;
  if (initKey !== prevInitKey) {
    setPrevInitKey(initKey);
    if (!practitioner || isCreateMode) {
      const newForm: PractitionerFormState = { ...defaultFormState, preferredLanguage: language };
      setForm(newForm);
      setSavedForm(newForm);
      setErrors({});
      setIsEditing(isCreateMode);
    } else {
      setIsEditing(false);
      setErrors({});
    }
  }

  useEffect(() => {
    if (practitioner && !isCreateMode) {
      (async () => {
        const backendUser = await UserService.readUser(practitioner.id, token);
        const backendPractitioner = await PractitionerService.readPractitioner(practitioner.id, token);
        const mappedForm: PractitionerFormState = {
          userName: backendUser.username,
          password: '',
          scopes: backendUser.scopes as UserScope[],
          preferredLanguage: backendUser.preferredLanguage as LanguageCode,
          givenName: backendPractitioner.givenName || '',
          familyName: backendPractitioner.familyName || '',
          birthDate: backendPractitioner.birthDate || '',
          gender: (backendPractitioner.gender as PersonaGenderType) || 'unknown',
          email: backendUser.email || '',
          address: backendPractitioner.address || { ...defaultPersonaAddress },
          practitionerTypology: (backendPractitioner.typology as PractitionerTypologyType) || 'doctor',
          userId: backendUser.id || '',
        };
        setForm(mappedForm);
        setSavedForm(mappedForm);
        setErrors({});
        setIsEditing(isCreateMode);
      })();
    }
  }, [practitioner, open, isCreateMode, token, language]);

  const validateEmail = (email: string): boolean => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
  };

  const validateForm = (): boolean => {
    const newErrors: Record<string, string> = {};
    
    if (!form.givenName.trim()) {
      newErrors.givenName = t('validation.required');
    }
    if (!form.familyName.trim()) {
      newErrors.familyName = t('validation.required');
    }
    if (!form.birthDate) {
      newErrors.birthDate = t('validation.required');
    }
    if (!form.gender || form.gender === 'unknown') {
      newErrors.gender = t('validation.required');
    }
    if (!form.email.trim()) {
      newErrors.email = t('validation.required');
    } else if (!validateEmail(form.email)) {
      newErrors.email = t('validation.invalidEmail');
    }
    if (!form.practitionerTypology) {
      newErrors.practitionerTypology = t('validation.required');
    }
    
    if (!form.address.use) {
      newErrors['address.use'] = t('validation.required');
    }
    if (!form.address.country) {
      newErrors['address.country'] = t('validation.required');
    }
    if (!form.address.state.trim()) {
      newErrors['address.state'] = t('validation.required');
    }
    if (!form.address.city.trim()) {
      newErrors['address.city'] = t('validation.required');
    }
    if (!form.address.postalCode.trim()) {
      newErrors['address.postalCode'] = t('validation.required');
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const isFormValid = (): boolean => {
    if (!form.givenName.trim()) return false;
    if (!form.familyName.trim()) return false;
    if (!form.birthDate) return false;
    if (!form.gender || form.gender === 'unknown') return false;
    if (!form.email.trim() || !validateEmail(form.email)) return false;
    if (!form.practitionerTypology) return false;
    if (!form.address.use) return false;
    if (!form.address.country) return false;
    if (!form.address.state.trim()) return false;
    if (!form.address.city.trim()) return false;
    if (!form.address.postalCode.trim()) return false;
    return true;
  };

  const handleSendWelcomeEmail = async () => {
    const email = form.email.trim();
    if (!email || !validateEmail(email)) {
      setErrors(prev => ({ ...prev, email: t('validation.invalidEmail') }));
      return;
    }
    setIsSendingEmail(true);

    let passwordToSend = form.password;
    if (!isCreateMode) {
      passwordToSend = generateUUIDv4();
      await UserService.updateUserPassword(form.userId, passwordToSend, token);
    }

    try {
      await UserService.sendWelcomeEmail(form.userId, passwordToSend, token);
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
    const afterSave = (data: Practitioner) => {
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
    };

    (async () => {
      const userId = isCreateMode ? generateUUIDv4() : form.userId;
      const user = {
        username: isCreateMode ? generateUUIDv4() : form.userName,
        email: form.email,
        password: isCreateMode ? generateUUIDv4() : form.password,
        scopes: form.scopes,
        preferredLanguage: form.preferredLanguage,
      };
      const persona = {
        type: 'practitioner',
        givenName: form.givenName,
        familyName: form.familyName,
        birthDate: form.birthDate,
        gender: form.gender,
        address: form.address,
        typology: form.practitionerTypology,
        externalId: null,
      };

      if (isCreateMode) {
        await UserService.createUserAndPersona(userId, user, persona, token).catch((error) => {
          toast({
            title: t('common.error'),
            description: error.message,
            variant: 'destructive',
          });
          throw error;
        });
      } else {
        await UserService.updateUserAndPersona(
          userId,
          { username: user.username, email: user.email },
          {
            givenName: persona.givenName,
            familyName: persona.familyName,
            birthDate: persona.birthDate,
            gender: persona.gender,
            address: persona.address,
            typology: persona.typology,
            externalId: persona.externalId,
          },
          token
        ).catch((error) => {
          toast({
            title: t('common.error'),
            description: error.message,
            variant: 'destructive',
          });
          throw error;
        });
      }

      afterSave({
        id: userId,
        email: user.email,
        name: `${persona.givenName} ${persona.familyName}`,
        role: 'practitioner',
        createdAt: isCreateMode ? new Date() : practitioner?.createdAt ?? new Date(),
        birthDate: persona.birthDate,
        gender: persona.gender,
        address: persona.address,
        practitionerType: persona.typology,
        patientIds: practitioner?.patientIds ?? [],
      });
      setForm((prev) => ({ ...prev, userId, userName: user.username, password: user.password }));
    })();
  };

  const getTitle = () => {
    if (isCreateMode) return t('admin.users.createPractitioner');
    return t('admin.users.practitionerDetails');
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
      address: { ...prev.address, [field]: value },
    }));
    if (errors[`address.${field}`]) {
      setErrors(prev => ({ ...prev, [`address.${field}`]: '' }));
    }
  };

  return (
    <Dialog open={open} onOpenChange={handleClose}>
      <DialogContent className="max-w-lg">
        <DialogHeader className="pr-12">
          <div className="flex items-center justify-between">
            <DialogTitle className="flex items-center gap-2">
              <Stethoscope className="h-5 w-5 text-primary" />
              {getTitle()}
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
            {t('admin.users.practitionerProfileDescription')}
          </DialogDescription>
        </DialogHeader>
        
        <ScrollArea className="max-h-[60vh] pr-4">
          <div className="space-y-6 py-4">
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
                    value={form.givenName}
                    onChange={(e) => {
                      setForm({ ...form, givenName: e.target.value });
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
                    value={form.familyName}
                    onChange={(e) => {
                      setForm({ ...form, familyName: e.target.value });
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
                    value={form.birthDate}
                    onChange={(e) => {
                      setForm({ ...form, birthDate: e.target.value });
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
                    value={form.gender}
                    onValueChange={(value: PersonaGenderType) => {
                      setForm({ ...form, gender: value });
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
                    value={form.email}
                    onChange={(e) => {
                      setForm({ ...form, email: e.target.value });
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

            {/* Professional Information */}
            <div className="space-y-4">
              <h3 className="flex items-center gap-2 text-sm font-medium text-muted-foreground">
                <Briefcase className="h-4 w-4" />
                {t('admin.users.professionalInfo')}
              </h3>
              
              <div className="space-y-2">
                <Label>{t('admin.users.practitionerTypology')} {!isViewMode && <span className="text-destructive">*</span>}</Label>
                <Select
                  value={form.practitionerTypology}
                  onValueChange={(value: PractitionerTypologyType) => {
                    setForm({ ...form, practitionerTypology: value });
                    if (errors.practitionerTypology) setErrors(prev => ({ ...prev, practitionerTypology: '' }));
                  }}
                  disabled={isViewMode}
                >
                  <SelectTrigger className={inputClassName(!!errors.practitionerTypology)}>
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    {practitionerTypologies.map((type) => (
                      <SelectItem key={type.id} value={type.id}>
                        {t(type.labelKey)}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
                {errors.practitionerTypology && <p className="text-sm text-destructive">{errors.practitionerTypology}</p>}
              </div>
            </div>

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
                    value={form.address.use}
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
                     value={form.address.country}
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
                    value={form.address.state}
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
                    value={form.address.city && cities.some((c) => c.code === form.address.city) ? form.address.city : ''}
                    onValueChange={(value) => updateAddress('city', value)}
                    disabled={isViewMode || !form.address.state}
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
                    value={form.address.postalCode}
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
            {!isEditing && practitioner && (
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
                      <span>{format(new Date(practitioner.createdAt), 'PPP')}</span>
                    </div>
                    <div className="flex justify-between text-sm">
                      <span className="text-muted-foreground">{t('admin.users.assignedPatients')}</span>
                      <span>{practitioner.patientIds?.length || 0}</span>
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
                disabled={isSendingEmail || !form.email}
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
