import type { ReactNode } from 'react';
import { AlertCircle, AlertTriangle, CheckCircle2, Info, X } from 'lucide-react';
import { cn } from '../../utils/format';

export type AlertTone = 'info' | 'success' | 'warning' | 'danger';

const TONE_MAP: Record<
  AlertTone,
  { container: string; icon: ReactNode; titleColor: string }
> = {
  info: {
    container: 'bg-info-bg border-info-border text-ink-primary',
    icon: <Info className="h-5 w-5 shrink-0 text-info" aria-hidden="true" />,
    titleColor: 'text-brand-900',
  },
  success: {
    container: 'bg-success-bg border-success-border text-ink-primary',
    icon: <CheckCircle2 className="h-5 w-5 shrink-0 text-success" aria-hidden="true" />,
    titleColor: 'text-success',
  },
  warning: {
    container: 'bg-warning-bg border-warning-border text-ink-primary',
    icon: <AlertTriangle className="h-5 w-5 shrink-0 text-warning-text" aria-hidden="true" />,
    titleColor: 'text-warning-text',
  },
  danger: {
    container: 'bg-danger-bg border-danger-border text-ink-primary',
    icon: <AlertCircle className="h-5 w-5 shrink-0 text-danger" aria-hidden="true" />,
    titleColor: 'text-danger',
  },
};

export interface InlineAlertProps {
  tone?: AlertTone;
  title?: string;
  children: ReactNode;
  action?: ReactNode;
  onDismiss?: () => void;
  className?: string;
}

export function InlineAlert({
  tone = 'info',
  title,
  children,
  action,
  onDismiss,
  className,
}: InlineAlertProps) {
  const styles = TONE_MAP[tone];
  const role = tone === 'danger' ? 'alert' : 'status';

  return (
    <div
      role={role}
      className={cn(
        'flex items-start gap-3 rounded-[var(--gp-radius-card)] border p-4 text-sm leading-relaxed',
        styles.container,
        className,
      )}
    >
      <div className="mt-0.5">{styles.icon}</div>
      <div className="min-w-0 flex-1 space-y-1">
        {title && <p className={cn('font-semibold', styles.titleColor)}>{title}</p>}
        <div className="text-ink-primary">{children}</div>
        {action && <div className="pt-2">{action}</div>}
      </div>
      {onDismiss && (
        <button
          type="button"
          onClick={onDismiss}
          aria-label="Dismiss message"
          className="inline-flex h-8 w-8 shrink-0 items-center justify-center rounded-[var(--gp-radius-control)] text-ink-secondary hover:bg-black/5 cursor-pointer"
        >
          <X className="h-4 w-4" aria-hidden="true" />
        </button>
      )}
    </div>
  );
}
