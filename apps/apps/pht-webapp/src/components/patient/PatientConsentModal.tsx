import { useState, useRef, useCallback } from 'react';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogDescription, DialogFooter } from '@/components/ui/dialog';
import { Button } from '@/components/ui/button';
import { FileText } from 'lucide-react';
import { useLanguage } from '@/hooks/useLanguage';

interface PatientConsentModalProps {
  open: boolean;
  onAccept: () => void;
  onDecline: () => void;
}

export function PatientConsentModal({ open, onAccept, onDecline }: PatientConsentModalProps) {
  const { t } = useLanguage();
  const [hasScrolledToBottom, setHasScrolledToBottom] = useState(false);
  const scrollContainerRef = useRef<HTMLDivElement>(null);

  const handleScroll = useCallback((e: React.UIEvent<HTMLDivElement>) => {
    const target = e.currentTarget;
    const isAtBottom = target.scrollHeight - target.scrollTop - target.clientHeight < 20;
    if (isAtBottom) {
      setHasScrolledToBottom(true);
    }
  }, []);

  return (
    <Dialog open={open} onOpenChange={() => {}}>
      <DialogContent
        className="max-w-2xl max-h-[90vh] flex flex-col"
        onPointerDownOutside={(e) => e.preventDefault()}
        onEscapeKeyDown={(e) => e.preventDefault()}
        // Hide the default close button
        onInteractOutside={(e) => e.preventDefault()}
      >
        {/* Hide default X button via CSS override */}
        <style>{`.patient-consent-modal [data-radix-dialog-close] { display: none !important; }`}</style>
        <div className="patient-consent-modal flex flex-col flex-1 min-h-0">
          <DialogHeader>
            <DialogTitle className="flex items-center gap-2 text-xl">
              <FileText className="h-5 w-5 text-primary" />
              {t('patientConsent.title')}
            </DialogTitle>
            <DialogDescription>
              {t('patientConsent.instruction')}
            </DialogDescription>
          </DialogHeader>

          {/* PDF-like scrollable content */}
          <div
            ref={scrollContainerRef}
            onScroll={handleScroll}
            className="flex-1 min-h-0 max-h-[50vh] overflow-y-auto border rounded-lg bg-muted/30 p-6 my-4"
          >
            <div className="space-y-6 text-sm text-foreground/80">
              <h2 className="text-lg font-semibold text-foreground">{t('patientConsent.docTitle')}</h2>

              <p>{t('patientConsent.docIntro')}</p>

              <h3 className="font-semibold text-foreground">{t('patientConsent.section1Title')}</h3>
              <p className="whitespace-pre-line">{t('patientConsent.section1Body')}</p>

              <h3 className="font-semibold text-foreground">{t('patientConsent.section2Title')}</h3>
              <p className="whitespace-pre-line">{t('patientConsent.section2Body')}</p>

              <h3 className="font-semibold text-foreground">{t('patientConsent.section3Title')}</h3>
              <p>{t('patientConsent.section3Body')}</p>

              <h3 className="font-semibold text-foreground">{t('patientConsent.section4Title')}</h3>
              <p className="whitespace-pre-line">{t('patientConsent.section4Body')}</p>

              <h3 className="font-semibold text-foreground">{t('patientConsent.section5Title')}</h3>
              <p className="whitespace-pre-line">{t('patientConsent.section5Body')}</p>

              <div className="pt-4 border-t">
                <h3 className="font-semibold text-foreground">{t('patientConsent.declarationTitle')}</h3>
                <p className="italic text-muted-foreground mt-1">{t('patientConsent.declarationBody')}</p>
              </div>
            </div>
          </div>

          {!hasScrolledToBottom && (
            <p className="text-xs text-muted-foreground text-center animate-pulse">
              {t('patientConsent.scrollHint')}
            </p>
          )}

          <DialogFooter className="flex-row gap-2 sm:justify-between mt-2">
            <Button variant="outline" onClick={onDecline}>
              {t('patientConsent.decline')}
            </Button>
            <Button
              onClick={onAccept}
              disabled={!hasScrolledToBottom}
              className="gradient-primary text-primary-foreground"
            >
              {t('patientConsent.accept')}
            </Button>
          </DialogFooter>
        </div>
      </DialogContent>
    </Dialog>
  );
}
