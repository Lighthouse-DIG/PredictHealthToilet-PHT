import { useState, useEffect, useMemo } from "react";
import { Settings, User, MapPin, Calendar, Briefcase, Mail, Pencil } from "lucide-react";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { CountrySelect } from "@/components/ui/CountrySelect";
import { useLanguage } from "@/hooks/useLanguage";
import { PractitionerProfile, GenderType, PractitionerTypologyType } from "@/types";
import { useToast } from "@/hooks/use-toast";
import { useAuth } from "@/contexts/AuthContext";
import { PractitionerService } from "@/lib/api/practitioners";
import { UserService } from "@/lib/api/users";
import { getSpainStatesSortedByLocale, type LanguageCode } from "@/config/countries";

interface PractitionerProfileSettingsModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

export function PractitionerProfileSettingsModal({
  open,
  onOpenChange,
}: PractitionerProfileSettingsModalProps) {
  const { t, currentLanguage } = useLanguage();
  const language = currentLanguage as LanguageCode;
  const { toast } = useToast();
  const { user, token } = useAuth();
  const [profile, setProfile] = useState<PractitionerProfile | null>(null);
  const [savedProfile, setSavedProfile] = useState<PractitionerProfile | null>(null);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [isEditing, setIsEditing] = useState(false);
  const [username, setUsername] = useState<string | null>(null);
  const [isSaving, setIsSaving] = useState(false);

  const sortedStates = getSpainStatesSortedByLocale(language);
  const selectedState = sortedStates.find((s) => s.code === profile?.address.state);
  const cities = useMemo(() => selectedState?.cities ?? [], [selectedState]);

  useEffect(() => {
    (async () => {
      const [practitioner, backendUser] = await Promise.all([
        PractitionerService.readPractitioner(user.id, token),
        UserService.readUser(user.id, token),
      ]);
      const profile: PractitionerProfile = {
        givenName: practitioner.givenName,
        familyName: practitioner.familyName,
        birthDate: practitioner.birthDate,
        gender: practitioner.gender as GenderType,
        email: backendUser.email || user.email || "",
        address: practitioner.address,
        practitionerTypology: (practitioner.typology as PractitionerTypologyType) || "",
      };
      setUsername(backendUser.username ?? null);
      setProfile(profile);
      setSavedProfile(profile);
      setIsEditing(false);
      setErrors({});
    })();
  }, [user.id, user.email, token]);

  // Keep city in sync with selected state
  useEffect(() => {
    if (!profile?.address.state || !profile.address.city) return;
    const cityBelongsToState = cities.some((c) => c.code === profile.address.city);
    if (!cityBelongsToState) {
      setProfile((prev) => (prev ? { ...prev, address: { ...prev.address, city: "" } } : prev));
    }
  }, [profile?.address.state, profile?.address.city, cities]);

  const isFormValid = (): boolean => {
    if (!profile) return false;
    if (!profile.givenName.trim()) return false;
    if (!profile.familyName.trim()) return false;
    if (!profile.birthDate) return false;
    if (!profile.gender || profile.gender === "unknown") return false;
    if (!profile.email || !profile.email.trim()) return false;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(profile.email)) return false;
    if (!profile.practitionerTypology) return false;
    if (!profile.address.use) return false;
    if (!profile.address.country || profile.address.country.length < 2) return false;
    if (!profile.address.state.trim()) return false;
    if (!profile.address.city.trim()) return false;
    if (!profile.address.postalCode.trim()) return false;
    return true;
  };

  const validateForm = (): boolean => {
    if (!profile) return false;
    const newErrors: Record<string, string> = {};

    if (!profile.givenName.trim()) {
      newErrors.givenName = t("settings.errors.required");
    }
    if (!profile.familyName.trim()) {
      newErrors.familyName = t("settings.errors.required");
    }
    if (!profile.birthDate) {
      newErrors.birthDate = t("settings.errors.required");
    }
    if (!profile.gender || profile.gender === "unknown") {
      newErrors.gender = t("settings.errors.required");
    }
    if (!profile.email || !profile.email.trim()) {
      newErrors.email = t("settings.errors.required");
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(profile.email)) {
      newErrors.email = t("settings.errors.invalidEmail");
    }
    if (!profile.practitionerTypology) {
      newErrors.practitionerTypology = t("settings.errors.required");
    }
    if (!profile.address.use) {
      newErrors["address.use"] = t("settings.errors.required");
    }
    if (!profile.address.country || profile.address.country.length < 2) {
      newErrors["address.country"] = t("settings.errors.required");
    }
    if (!profile.address.state.trim()) {
      newErrors["address.state"] = t("settings.errors.required");
    }
    if (!profile.address.city.trim()) {
      newErrors["address.city"] = t("settings.errors.required");
    }
    if (!profile.address.postalCode.trim()) {
      newErrors["address.postalCode"] = t("settings.errors.required");
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSave = async () => {
    if (!validateForm()) {
      toast({
        title: t("settings.errors.validationFailed"),
        description: t("settings.errors.pleaseFixErrors"),
        variant: "destructive",
      });
      return;
    }

    if (!profile) return;

    setIsSaving(true);
    try {
      await UserService.updateUserAndPersona(
        user.id,
        {
          username,
          email: profile.email?.trim() || null,
        },
        {
          givenName: profile.givenName,
          familyName: profile.familyName,
          birthDate: profile.birthDate,
          gender: profile.gender,
          address: profile.address,
          typology: profile.practitionerTypology || null,
          externalId: null,
        },
        token
      );

      setSavedProfile(profile);
      toast({
        title: t("settings.saved"),
        description: t("settings.profileSavedSuccess"),
      });
      setIsEditing(false);
    } catch {
      toast({
        title: t("common.error"),
        description: t("settings.errors.pleaseFixErrors"),
        variant: "destructive",
      });
    } finally {
      setIsSaving(false);
    }
  };

  const handleCancelEdit = () => {
    setProfile(savedProfile);
    setErrors({});
    setIsEditing(false);
  };

  const handleClose = () => {
    setProfile(savedProfile);
    setErrors({});
    setIsEditing(false);
    onOpenChange(false);
  };

  if (!profile) return null;

  const inputClassName = (hasError: boolean = false) => {
    const base = "h-12 text-base";
    const errorClass = hasError ? "border-destructive" : "";
    const viewClass = !isEditing ? "bg-muted/50 cursor-default" : "";
    return `${base} ${errorClass} ${viewClass}`.trim();
  };

  const updateField = (field: keyof PractitionerProfile, value: string) => {
    if (!isEditing) return;
    setProfile((prev) => ({ ...prev, [field]: value }));
    if (errors[field]) {
      setErrors((prev) => ({ ...prev, [field]: "" }));
    }
  };

  const updateAddress = (field: keyof PractitionerProfile["address"], value: string) => {
    if (!isEditing) return;
    setProfile((prev) => ({
      ...prev,
      address: { ...prev.address, [field]: value },
    }));
    if (errors[`address.${field}`]) {
      setErrors((prev) => ({ ...prev, [`address.${field}`]: "" }));
    }
  };

  return (
    <Dialog open={open} onOpenChange={handleClose}>
      <DialogContent className="max-w-2xl max-h-[90vh] overflow-y-auto">
        <DialogHeader className="pr-12">
          <div className="flex items-center justify-between">
            <DialogTitle className="flex items-center gap-2 text-xl">
              <Settings className="h-5 w-5 text-primary" />
              {t("settings.practitionerProfile")}
            </DialogTitle>
            {!isEditing && (
              <Button
                onClick={() => setIsEditing(true)}
                size="sm"
                className="gap-2"
              >
                <Pencil className="h-4 w-4" />
                {t("common.edit")}
              </Button>
            )}
          </div>
          <DialogDescription>
            {t("settings.practitionerProfileDescription")}
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-8 py-4">
          {/* Personal Details Section */}
          <section className="space-y-4">
            <div className="flex items-center gap-2 border-b border-border pb-2">
              <User className="h-5 w-5 text-primary" />
              <h3 className="text-lg font-semibold">{t("settings.personalDetails")}</h3>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Given Name */}
              <div className="space-y-2">
                <Label htmlFor="givenName" className="text-base font-medium">
                  {t("settings.givenName")} <span className="text-destructive">*</span>
                </Label>
                <Input
                  id="givenName"
                  value={profile.givenName}
                  onChange={(e) => updateField("givenName", e.target.value)}
                  placeholder={t("settings.givenNamePlaceholder")}
                  className={inputClassName(!!errors.givenName)}
                  readOnly={!isEditing}
                />
                {errors.givenName && (
                  <p className="text-sm text-destructive">{errors.givenName}</p>
                )}
              </div>

              {/* Family Name */}
              <div className="space-y-2">
                <Label htmlFor="familyName" className="text-base font-medium">
                  {t("settings.familyName")} <span className="text-destructive">*</span>
                </Label>
                <Input
                  id="familyName"
                  value={profile.familyName}
                  onChange={(e) => updateField("familyName", e.target.value)}
                  placeholder={t("settings.familyNamePlaceholder")}
                  className={inputClassName(!!errors.familyName)}
                  readOnly={!isEditing}
                />
                {errors.familyName && (
                  <p className="text-sm text-destructive">{errors.familyName}</p>
                )}
              </div>

              {/* Birth Date */}
              <div className="space-y-2">
                <Label htmlFor="birthDate" className="text-base font-medium">
                  {t("settings.birthDate")} <span className="text-destructive">*</span>
                </Label>
                <div className="relative">
                  <Calendar className="absolute left-3 top-1/2 -translate-y-1/2 h-5 w-5 text-muted-foreground" />
                  <Input
                    id="birthDate"
                    type="date"
                    value={profile.birthDate}
                    onChange={(e) => updateField("birthDate", e.target.value)}
                    className={`${inputClassName(!!errors.birthDate)} pl-10`}
                    readOnly={!isEditing}
                  />
                </div>
                {errors.birthDate && (
                  <p className="text-sm text-destructive">{errors.birthDate}</p>
                )}
              </div>

              {/* Gender */}
              <div className="space-y-2">
                <Label htmlFor="gender" className="text-base font-medium">
                  {t("settings.gender")} <span className="text-destructive">*</span>
                </Label>
                <Select
                  value={profile.gender}
                  onValueChange={(value: GenderType) => updateField("gender", value)}
                  disabled={!isEditing}
                >
                  <SelectTrigger className={inputClassName(!!errors.gender)}>
                    <SelectValue placeholder={t("settings.selectGender")} />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="male">{t("settings.genderMale")}</SelectItem>
                    <SelectItem value="female">{t("settings.genderFemale")}</SelectItem>
                    <SelectItem value="other">{t("settings.genderOther")}</SelectItem>
                    <SelectItem value="unknown">{t("settings.genderUnknown")}</SelectItem>
                  </SelectContent>
                </Select>
                {errors.gender && (
                  <p className="text-sm text-destructive">{errors.gender}</p>
                )}
              </div>

              {/* Email */}
              <div className="space-y-2 md:col-span-2">
                <Label htmlFor="email" className="text-base font-medium">
                  {t("settings.email")} <span className="text-destructive">*</span>
                </Label>
                <div className="relative">
                  <Mail className="absolute left-3 top-1/2 -translate-y-1/2 h-5 w-5 text-muted-foreground" />
                  <input
                    id="email"
                    type="email"
                    value={profile.email || ""}
                    onChange={(e) => updateField("email", e.target.value)}
                    placeholder={t("settings.emailPlaceholder")}
                    className={`flex h-12 w-full rounded-md border border-input bg-background px-3 py-2 text-base ring-offset-background placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50 pl-10 ${errors.email ? "border-destructive" : ""} ${!isEditing ? "bg-muted/50 cursor-default" : ""}`}
                    readOnly={!isEditing}
                  />
                </div>
                {errors.email && (
                  <p className="text-sm text-destructive">{errors.email}</p>
                )}
              </div>
            </div>
          </section>

          {/* Professional Details Section */}
          <section className="space-y-4">
            <div className="flex items-center gap-2 border-b border-border pb-2">
              <Briefcase className="h-5 w-5 text-primary" />
              <h3 className="text-lg font-semibold">{t("settings.professionalDetails")}</h3>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Practitioner Typology */}
              <div className="space-y-2 md:col-span-2">
                <Label htmlFor="practitionerTypology" className="text-base font-medium">
                  {t("settings.practitionerTypology")} <span className="text-destructive">*</span>
                </Label>
                <Select
                  value={profile.practitionerTypology}
                  onValueChange={(value: PractitionerTypologyType) => updateField("practitionerTypology", value)}
                  disabled={!isEditing}
                >
                  <SelectTrigger className={inputClassName(!!errors.practitionerTypology)}>
                    <SelectValue placeholder={t("settings.selectPractitionerTypology")} />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="social_assistant">{t("settings.practitionerTypes.social_assistant")}</SelectItem>
                    <SelectItem value="doctor">{t("settings.practitionerTypes.doctor")}</SelectItem>
                    <SelectItem value="nurse">{t("settings.practitionerTypes.nurse")}</SelectItem>
                    <SelectItem value="family_member">{t("settings.practitionerTypes.family_member")}</SelectItem>
                  </SelectContent>
                </Select>
                {errors.practitionerTypology && (
                  <p className="text-sm text-destructive">{errors.practitionerTypology}</p>
                )}
              </div>
            </div>
          </section>

          {/* Address Section */}
          <section className="space-y-4">
            <div className="flex items-center gap-2 border-b border-border pb-2">
              <MapPin className="h-5 w-5 text-primary" />
              <h3 className="text-lg font-semibold">{t("settings.address")}</h3>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {/* Address Use */}
              <div className="space-y-2">
                <Label htmlFor="address_use" className="text-base font-medium">
                  {t("settings.addressUse")} <span className="text-destructive">*</span>
                </Label>
                <Select
                  value={profile.address.use}
                  onValueChange={(value) => updateAddress("use", value)}
                  disabled={!isEditing}
                >
                  <SelectTrigger className={inputClassName(!!errors["address.use"])}>
                    <SelectValue placeholder={t("settings.selectAddressUse")} />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="home">{t("settings.addressHome")}</SelectItem>
                    <SelectItem value="work">{t("settings.addressWork")}</SelectItem>
                    <SelectItem value="temporary">{t("settings.addressTemporary")}</SelectItem>
                  </SelectContent>
                </Select>
                {errors["address.use"] && (
                  <p className="text-sm text-destructive">{errors["address.use"]}</p>
                )}
              </div>

               {/* Country */}
               <div className="space-y-2">
                 <Label htmlFor="country" className="text-base font-medium">
                   {t("settings.country")} <span className="text-destructive">*</span>
                 </Label>
                 <CountrySelect
                   value={profile.address.country}
                   onValueChange={(value) => updateAddress("country", value)}
                   disabled={true}
                   className={inputClassName(!!errors["address.country"])}
                   placeholder={t("settings.selectCountry")}
                 />
                 {errors["address.country"] && (
                   <p className="text-sm text-destructive">{errors["address.country"]}</p>
                 )}
               </div>

              {/* State */}
              <div className="space-y-2">
                <Label htmlFor="state" className="text-base font-medium">
                  {t("settings.state")} <span className="text-destructive">*</span>
                </Label>
                <Select
                  value={profile.address.state}
                  onValueChange={(value) => {
                    updateAddress("state", value);
                    updateAddress("city", "");
                  }}
                  disabled={!isEditing}
                >
                  <SelectTrigger className={inputClassName(!!errors["address.state"])}>
                    <SelectValue placeholder={t("settings.statePlaceholder")} />
                  </SelectTrigger>
                  <SelectContent>
                    {sortedStates.map((state) => (
                      <SelectItem key={state.code} value={state.code}>
                        {state.names[language]}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
                {errors["address.state"] && (
                  <p className="text-sm text-destructive">{errors["address.state"]}</p>
                )}
              </div>

              {/* City */}
              <div className="space-y-2">
                <Label htmlFor="city" className="text-base font-medium">
                  {t("settings.city")} <span className="text-destructive">*</span>
                </Label>
                <Select
                  value={profile.address.city && cities.some((c) => c.code === profile.address.city) ? profile.address.city : ""}
                  onValueChange={(value) => updateAddress("city", value)}
                  disabled={!isEditing || !profile.address.state}
                >
                  <SelectTrigger className={inputClassName(!!errors["address.city"])}>
                    <SelectValue placeholder={t("settings.cityPlaceholder")} />
                  </SelectTrigger>
                  <SelectContent>
                    {cities.map((city) => (
                      <SelectItem key={city.code} value={city.code}>
                        {city.names[language]}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
                {errors["address.city"] && (
                  <p className="text-sm text-destructive">{errors["address.city"]}</p>
                )}
              </div>

              {/* Postal Code */}
              <div className="space-y-2">
                <Label htmlFor="postalCode" className="text-base font-medium">
                  {t("settings.postalCode")} <span className="text-destructive">*</span>
                </Label>
                <Input
                  id="postalCode"
                  value={profile.address.postalCode}
                  onChange={(e) => updateAddress("postalCode", e.target.value)}
                  placeholder={t("settings.postalCodePlaceholder")}
                  className={inputClassName(!!errors["address.postalCode"])}
                  readOnly={!isEditing}
                />
                {errors["address.postalCode"] && (
                  <p className="text-sm text-destructive">{errors["address.postalCode"]}</p>
                )}
              </div>
            </div>
          </section>
        </div>

        {/* Actions */}
        {isEditing && (
          <div className="flex flex-col-reverse sm:flex-row sm:justify-end gap-3 pt-4 border-t border-border">
            <Button
              variant="outline"
              onClick={handleCancelEdit}
              className="h-12 text-base"
            >
              {t("common.cancel")}
            </Button>
            <Button
              onClick={handleSave}
              className="h-12 text-base"
              disabled={!isFormValid() || isSaving}
            >
              {t("common.saveChanges")}
            </Button>
          </div>
        )}
      </DialogContent>
    </Dialog>
  );
}
