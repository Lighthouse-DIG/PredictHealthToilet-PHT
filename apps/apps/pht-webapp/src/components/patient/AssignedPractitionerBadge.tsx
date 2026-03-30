import { useState } from 'react';
import { Practitioner, PractitionerType } from '@/types';
import { useLanguage } from '@/hooks/useLanguage';
import { User, UserCheck, ChevronDown } from 'lucide-react';
import { cn } from '@/lib/utils';
import {
  Collapsible,
  CollapsibleContent,
  CollapsibleTrigger,
} from '@/components/ui/collapsible';
import { PractitionerService } from '@/lib/api/practitioners';

interface AssignedPractitionerBadgeProps {
  practitioners: Practitioner[];
  className?: string;
}

export function AssignedPractitionerBadge({ practitioners, className }: AssignedPractitionerBadgeProps) {
  const { t, currentLanguage } = useLanguage();
  const [isOpen, setIsOpen] = useState(false);

  // Get primary practitioner (first one, or doctor if available)
  const primaryPractitioner = practitioners.find(c => c.practitionerType === 'doctor') || practitioners[0];
  const hasMultiple = practitioners.length > 1;

  const practitionerTypologies = PractitionerService.getTypologies();

  const getPractitionerTypeLabel = (type: PractitionerType) => {
    return practitionerTypologies.find(t => t.code === type)?.names[currentLanguage] ?? type;
  };

  if (!primaryPractitioner) {
    return (
      <div className={cn(
        'flex items-center gap-2 rounded-lg bg-muted/50 px-3 py-2 text-sm',
        className
      )}>
        <User className="h-4 w-4 text-muted-foreground" />
        <span className="text-muted-foreground">
          {t('patient.practitioner.notAssigned')}
        </span>
      </div>
    );
  }

  // Simple view for single practitioner
  if (!hasMultiple) {
    return (
      <div className={cn(
        'flex items-center gap-2 rounded-lg bg-primary/5 border border-primary/10 px-3 py-2',
        className
      )}>
        <div className="flex h-8 w-8 items-center justify-center rounded-full bg-primary/10">
          <UserCheck className="h-4 w-4 text-primary" />
        </div>
        <div className="flex flex-col">
          <span className="text-xs text-muted-foreground">
            {t('patient.practitioner.label')}
          </span>
          <div className="flex items-center gap-1.5">
            <span className="font-medium text-foreground">
              {primaryPractitioner.name}
            </span>
            <span className="text-xs text-muted-foreground">
              ({primaryPractitioner.practitionerType})
            </span>
          </div>
        </div>
      </div>
    );
  }

  // Expandable view for multiple practitioners
  return (
    <Collapsible open={isOpen} onOpenChange={setIsOpen} className={className}>
      <div className="rounded-lg bg-primary/5 border border-primary/10">
        <CollapsibleTrigger className="w-full">
          <div className="flex items-center justify-between gap-2 px-3 py-2">
            <div className="flex items-center gap-2">
              <div className="flex h-7 w-7 items-center justify-center rounded-full bg-primary/10">
                <UserCheck className="h-3.5 w-3.5 text-primary" />
              </div>
              <div className="flex flex-col text-left">
                <span className="text-sm font-medium text-foreground">
                  {t('patient.practitioner.labelPlural')}
                </span>
              </div>
            </div>
            <ChevronDown 
              className={cn(
                "h-4 w-4 text-muted-foreground transition-transform duration-200",
                isOpen && "rotate-180"
              )} 
            />
          </div>
        </CollapsibleTrigger>
        
        <CollapsibleContent>
          <div className="border-t border-primary/10 px-3 py-2 space-y-1">
            {practitioners.map((practitioner) => (
              <div key={practitioner.id} className="flex items-center gap-2 py-1">
                <div className="flex h-7 w-7 items-center justify-center rounded-full bg-primary/10 shrink-0">
                  <UserCheck className="h-3.5 w-3.5 text-primary" />
                </div>
                <div className="flex items-center gap-1.5">
                  <span className="text-sm font-medium text-foreground">
                    {practitioner.name}
                  </span>
                  <span className="text-xs text-muted-foreground">
                    ({getPractitionerTypeLabel(practitioner.practitionerType)})
                  </span>
                </div>
              </div>
            ))}
          </div>
        </CollapsibleContent>
      </div>
    </Collapsible>
  );
}
