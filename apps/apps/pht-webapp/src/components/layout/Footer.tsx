import { useLanguage } from '@/hooks/useLanguage';

const FOOTER_LOGOS = [
  { src: '/logos/funded_by_the_european_union__nextgenerationeu.png', alt: 'Funded by the European Union - NextGenerationEU' },
  { src: '/logos/prtr.png', alt: 'Plan de Recuperación, Transformación y Resiliencia' },
  { src: '/logos/generalitat_de_catalunya.png', alt: 'Generalitat de Catalunya' },
  { src: '/logos/generalitat_de_catalunya__departament_dempresa_i_treball.png', alt: "Generalitat de Catalunya - Departament d'Empresa i Treball" },
] as const;

export function Footer() {
  const { t } = useLanguage();

  return (
    <footer className="border-t border-border/40 py-6">
      <div className="container flex flex-col items-center gap-4 px-4">
        <p className="text-xs text-center text-muted-foreground">
          {t('footer.fundingNotice')}
        </p>
        <div className="flex flex-wrap items-center justify-center gap-6">
          {FOOTER_LOGOS.map((logo) => (
            <img
              key={logo.src}
              src={logo.src}
              alt={logo.alt}
              className="h-10 w-auto object-contain"
            />
          ))}
        </div>
        <span className="text-xs text-muted-foreground/60">
          {t('common.version')} {import.meta.env.VITE_VERSION || '0.0.0'}
        </span>
      </div>
    </footer>
  );
}
