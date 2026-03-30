import { Shield, Lock } from 'lucide-react';
import { cn } from '@/lib/utils';
interface SecureBadgeProps {
  variant?: 'default' | 'compact';
  className?: string;
}
export function SecureBadge({
  variant = 'default',
  className
}: SecureBadgeProps) {
  if (variant === 'compact') {
    return;
  }
  return <div className={cn('inline-flex items-center gap-2 rounded-lg border border-success/20 bg-success/5 px-3 py-1.5', className)}>
      <div className="flex items-center gap-1">
        <Shield className="h-4 w-4 text-success" />
        <Lock className="h-3 w-3 text-success" />
      </div>
      <div className="flex flex-col">
        <span className="text-xs font-semibold text-success">Secure by Design</span>
        <span className="text-[10px] text-muted-foreground">HIPAA Compliant</span>
      </div>
    </div>;
}