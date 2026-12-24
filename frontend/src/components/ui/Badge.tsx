import type { ReactNode } from 'react';
import {
  AlertTriangle,
  Calculator,
  CheckCircle2,
  Clock,
  FileEdit,
  HelpCircle,
  Landmark,
  ShieldCheck,
  Users,
  XCircle,
} from 'lucide-react';
import { cn } from '../../utils/format';

export type ReliabilityBadgeType =
  | 'official_source'
  | 'verified'
  | 'estimate'
  | 'student_experience'
  | 'unverified'
  | 'needs_review';

export type TaskStatusBadgeType =
  | 'draft'
  | 'in_progress'
  | 'needs_review'
  | 'verified'
  | 'expired'
  | 'closed';

export type BadgeType = ReliabilityBadgeType | TaskStatusBadgeType;

interface BadgeConfig {
  label: string;
  className: string;
  icon: ReactNode;
}

const BADGE_CONFIG: Record<BadgeType, BadgeConfig> = {
  official_source: {
    label: 'Official source',
    className: 'bg-info-bg text-info border-info-border',
    icon: <Landmark className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  verified: {
    label: 'Verified by GlobalPath',
    className: 'bg-success-bg text-success border-success-border',
    icon: <ShieldCheck className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  estimate: {
    label: 'Estimate',
    className: 'bg-teal-50 text-teal-700 border-teal-600/30',
    icon: <Calculator className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  student_experience: {
    label: 'Student experience',
    className: 'bg-brand-50 text-brand-700 border-line-strong',
    icon: <Users className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  needs_review: {
    label: 'Needs review',
    className: 'bg-warning-bg text-warning-text border-warning-border',
    icon: <AlertTriangle className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  unverified: {
    label: 'Unverified',
    className: 'bg-warning-bg text-warning-text border-warning-border',
    icon: <HelpCircle className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  draft: {
    label: 'Draft',
    className: 'bg-surface-muted text-ink-secondary border-line',
    icon: <FileEdit className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  in_progress: {
    label: 'In progress',
    className: 'bg-info-bg text-info border-info-border',
    icon: <Clock className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  expired: {
    label: 'Expired',
    className: 'bg-danger-bg text-danger border-danger-border',
    icon: <XCircle className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
  closed: {
    label: 'Closed',
    className: 'bg-surface-muted text-ink-secondary border-line',
    icon: <CheckCircle2 className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />,
  },
};

export interface StatusBadgeProps {
  status: BadgeType;
  labelOverride?: string;
  className?: string;
}

/**
 * Always pairs an icon + text label with semantic tint so status is never communicated by color alone.
 * IMPORTANT: Never pass status="verified" unless backed by an actual documented review workflow.
 */
export function StatusBadge({ status, labelOverride, className }: StatusBadgeProps) {
  const config = BADGE_CONFIG[status];
  return (
    <span
      className={cn(
        'inline-flex items-center gap-1.5 rounded-[var(--gp-radius-full)] border px-2.5 py-0.5 text-xs font-medium leading-5',
        config.className,
        className,
      )}
    >
      {config.icon}
      <span>{labelOverride ?? config.label}</span>
    </span>
  );
}
