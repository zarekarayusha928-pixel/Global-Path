import type { ReactNode } from 'react';
import { AlertCircle, CheckCircle2, Inbox, RefreshCw } from 'lucide-react';
import { cn } from '../../utils/format';
import { Button } from './Button';

export function Skeleton({ className }: { className?: string }) {
  return (
    <div
      aria-hidden="true"
      className={cn('animate-pulse rounded-[var(--gp-radius-control)] bg-surface-muted', className)}
    />
  );
}

export function CardSkeleton() {
  return (
    <div
      role="status"
      aria-label="Loading content"
      className="rounded-[var(--gp-radius-card)] border border-line bg-surface p-4 md:p-6"
    >
      <div className="space-y-3">
        <Skeleton className="h-4 w-24" />
        <Skeleton className="h-6 w-3/4" />
        <Skeleton className="h-4 w-1/2" />
        <div className="pt-2 flex gap-2">
          <Skeleton className="h-9 w-28" />
          <Skeleton className="h-9 w-24" />
        </div>
      </div>
      <span className="sr-only">Finding relevant options…</span>
    </div>
  );
}

export interface StateBlockProps {
  icon?: ReactNode;
  title: string;
  description: string;
  action?: ReactNode;
  className?: string;
}

export function EmptyState({ icon, title, description, action, className }: StateBlockProps) {
  return (
    <div
      className={cn(
        'flex flex-col items-center justify-center rounded-[var(--gp-radius-card)] border border-dashed border-line-strong bg-surface px-6 py-10 text-center',
        className,
      )}
    >
      <div className="mb-3 flex h-12 w-12 items-center justify-center rounded-[var(--gp-radius-full)] bg-surface-muted text-brand-700">
        {icon ?? <Inbox className="h-6 w-6" aria-hidden="true" />}
      </div>
      <h3 className="text-base font-semibold text-brand-900">{title}</h3>
      <p className="mt-1.5 max-w-md text-sm text-ink-secondary">{description}</p>
      {action && <div className="mt-5">{action}</div>}
    </div>
  );
}

export interface ErrorStateProps {
  title?: string;
  description?: string;
  onRetry?: () => void;
  retryLabel?: string;
  className?: string;
}

export function ErrorState({
  title = "We couldn't load this information",
  description = 'Check your connection and try again.',
  onRetry,
  retryLabel = 'Try again',
  className,
}: ErrorStateProps) {
  return (
    <div
      role="alert"
      className={cn(
        'flex flex-col items-center justify-center rounded-[var(--gp-radius-card)] border border-danger-border bg-danger-bg px-6 py-10 text-center',
        className,
      )}
    >
      <div className="mb-3 flex h-12 w-12 items-center justify-center rounded-[var(--gp-radius-full)] bg-surface text-danger">
        <AlertCircle className="h-6 w-6" aria-hidden="true" />
      </div>
      <h3 className="text-base font-semibold text-danger">{title}</h3>
      <p className="mt-1.5 max-w-md text-sm text-ink-primary">{description}</p>
      {onRetry && (
        <div className="mt-5">
          <Button
            variant="secondary"
            leftIcon={<RefreshCw className="h-4 w-4" />}
            onClick={onRetry}
          >
            {retryLabel}
          </Button>
        </div>
      )}
    </div>
  );
}

export function SuccessState({ icon, title, description, action, className }: StateBlockProps) {
  return (
    <div
      role="status"
      className={cn(
        'flex flex-col items-center justify-center rounded-[var(--gp-radius-card)] border border-success-border bg-success-bg px-6 py-10 text-center',
        className,
      )}
    >
      <div className="mb-3 flex h-12 w-12 items-center justify-center rounded-[var(--gp-radius-full)] bg-surface text-success">
        {icon ?? <CheckCircle2 className="h-6 w-6" aria-hidden="true" />}
      </div>
      <h3 className="text-base font-semibold text-success">{title}</h3>
      <p className="mt-1.5 max-w-md text-sm text-ink-primary">{description}</p>
      {action && <div className="mt-5">{action}</div>}
    </div>
  );
}
