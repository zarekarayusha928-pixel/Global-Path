import type { ReactNode } from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowRight,
  Award,
  BookOpenCheck,
  Calculator,
  CalendarClock,
  ClipboardCheck,
  FileCheck2,
  GraduationCap,
  MessageSquareText,
  ShieldCheck,
  UserCircle,
  Users,
} from 'lucide-react';
import type {
  ApplicationProgress,
  FinancialSummary,
  ProfileCompletion,
  RecommendedStep,
  UpcomingDeadline,
} from '../../services/dashboardApi';
import { Button, Card, EmptyState, ProgressBar, StatusBadge } from '../ui';

const STAGE_LABELS: Record<string, string> = {
  exploring: 'Exploring options',
  shortlisting: 'Shortlisting universities',
  preparing_exams: 'Preparing for exams',
  preparing_documents: 'Preparing SOP / LOR / documents',
  applying: 'Actively applying',
  awaiting_decisions: 'Awaiting decisions',
  admitted_visa_prep: 'Admitted — preparing visa',
};

export function StatSummaryCard({
  icon,
  label,
  value,
  hint,
  actionLabel,
  actionTo,
}: {
  icon: ReactNode;
  label: string;
  value: number;
  hint: string;
  actionLabel: string;
  actionTo: string;
}) {
  return (
    <Card padding="md" className="flex flex-col justify-between gap-3">
      <div className="space-y-1.5">
        <div className="flex items-center justify-between gap-2 text-ink-secondary">
          <span className="text-xs font-medium">{label}</span>
          {icon}
        </div>
        <p className="text-2xl font-bold text-brand-900 tabular-nums">{value}</p>
        <p className="text-xs text-ink-secondary">{hint}</p>
      </div>
      <Link
        to={actionTo}
        className="inline-flex items-center gap-1 text-xs font-semibold text-brand-700 hover:underline"
      >
        <span>{actionLabel}</span>
        <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
      </Link>
    </Card>
  );
}

export function ProfileCompletionWidget({ data }: { data: ProfileCompletion }) {
  return (
    <Card padding="md" className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="gp-h3">Profile completion</h2>
        <span className="text-xs font-medium text-ink-secondary tabular-nums">
          {data.completed_fields} of {data.total_fields} complete
        </span>
      </div>
      <ProgressBar label="Profile details" value={data.percentage} />
      {data.missing_items.length === 0 ? (
        <p className="text-sm text-success">
          Your core profile foundation is complete. You can update details anytime.
        </p>
      ) : (
        <div className="space-y-2">
          <p className="text-xs font-medium text-ink-secondary">Still missing:</p>
          <ul className="flex flex-wrap gap-2">
            {data.missing_items.slice(0, 5).map((item) => (
              <li key={item.key}>
                <Link
                  to={item.action_url}
                  className="inline-flex items-center rounded-[var(--gp-radius-full)] border border-line bg-canvas px-3 py-1 text-xs font-medium text-ink-primary hover:border-brand-700 hover:text-brand-700"
                >
                  {item.label}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      )}
    </Card>
  );
}

export function UpcomingDeadlinesWidget({ items }: { items: UpcomingDeadline[] }) {
  return (
    <Card padding="md" className="space-y-3">
      <div className="flex items-center justify-between gap-2">
        <h2 className="gp-h3">Upcoming deadlines</h2>
        <CalendarClock className="h-4 w-4 text-ink-secondary" aria-hidden="true" />
      </div>
      {items.length === 0 ? (
        <EmptyState
          title="No upcoming deadlines yet"
          description="Deadlines will appear here once you add application tasks or scholarship milestones."
          action={
            <Link to="/applications">
              <Button variant="secondary" size="sm">
                View applications
              </Button>
            </Link>
          }
        />
      ) : (
        <ul className="divide-y divide-line">
          {items.map((dl) => (
            <li key={dl.id} className="flex items-center justify-between gap-3 py-2.5 text-sm">
              <div className="min-w-0">
                <p className="truncate font-medium text-ink-primary">{dl.title}</p>
                <p className="text-xs text-ink-secondary capitalize">{dl.category}</p>
              </div>
              <span className="shrink-0 text-xs font-semibold text-brand-900 tabular-nums">
                {dl.due_date}
              </span>
            </li>
          ))}
        </ul>
      )}
    </Card>
  );
}

export function ApplicationProgressWidget({ data }: { data: ApplicationProgress }) {
  return (
    <Card padding="md" className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="gp-h3">Application progress</h2>
        <span className="text-xs font-medium text-teal-700">
          {STAGE_LABELS[data.stage] ?? data.stage}
        </span>
      </div>
      {data.total_applications === 0 ? (
        <EmptyState
          title="No tracked applications yet"
          description="Your self-reported progress stage is saved above. Individual applications appear here once Phase 13 launches."
          action={
            <Link to="/profile/edit">
              <Button variant="secondary" size="sm">
                Update stage
              </Button>
            </Link>
          }
        />
      ) : (
        <dl className="grid grid-cols-2 gap-3 sm:grid-cols-4 text-center">
          {[
            { label: 'Planning', count: data.planning_count },
            { label: 'In progress', count: data.in_progress_count },
            { label: 'Submitted*', count: data.submitted_count },
            { label: 'Offers*', count: data.offers_count },
          ].map((item) => (
            <div
              key={item.label}
              className="rounded-[var(--gp-radius-control)] border border-line bg-canvas p-3"
            >
              <dt className="text-xs text-ink-secondary">{item.label}</dt>
              <dd className="text-xl font-bold text-brand-900 tabular-nums">{item.count}</dd>
            </div>
          ))}
        </dl>
      )}
      {data.total_applications > 0 && (
        <p className="text-[11px] text-ink-secondary">*User-entered status only.</p>
      )}
    </Card>
  );
}

export function FinancialSummaryWidget({ data }: { data: FinancialSummary }) {
  const hasBudget = data.approx_budget_min !== null || data.approx_budget_max !== null;
  return (
    <Card padding="md" className="space-y-3">
      <div className="flex items-center justify-between gap-2">
        <h2 className="gp-h3">Financial planning summary</h2>
        <Calculator className="h-4 w-4 text-teal-700" aria-hidden="true" />
      </div>
      <dl className="space-y-2 text-sm">
        <div className="flex items-center justify-between gap-2">
          <dt className="text-ink-secondary">Saved financial plans</dt>
          <dd className="font-semibold text-brand-900 tabular-nums">{data.plan_count}</dd>
        </div>
        {data.latest_plan_name && (
          <div className="flex items-center justify-between gap-2">
            <dt className="text-ink-secondary">Latest plan</dt>
            <dd className="truncate font-medium text-ink-primary">{data.latest_plan_name}</dd>
          </div>
        )}
        <div className="flex items-center justify-between gap-2">
          <dt className="text-ink-secondary">Profile budget range</dt>
          <dd className="font-medium text-ink-primary tabular-nums">
            {hasBudget
              ? `${data.approx_budget_currency || 'INR'} ${data.approx_budget_min ?? '0'} – ${data.approx_budget_max ?? 'flexible'}`
              : 'Not set yet'}
          </dd>
        </div>
      </dl>
      <div className="pt-1 flex flex-wrap gap-2">
        <Link to="/profile/edit">
          <Button variant="secondary" size="sm">
            {hasBudget ? 'Update budget range' : 'Set budget range'}
          </Button>
        </Link>
        <Link to="/finance">
          <Button variant="tertiary" size="sm">
            Financial planner
          </Button>
        </Link>
      </div>
    </Card>
  );
}

export function RecommendedStepsWidget({ steps }: { steps: RecommendedStep[] }) {
  return (
    <Card padding="md" className="space-y-3">
      <h2 className="gp-h3">Recommended next steps</h2>
      <ul className="space-y-2.5">
        {steps.map((step) => (
          <li
            key={step.key}
            className="flex flex-col gap-2 rounded-[var(--gp-radius-control)] border border-line bg-canvas p-3.5 sm:flex-row sm:items-center sm:justify-between"
          >
            <div className="space-y-0.5 min-w-0">
              <div className="flex flex-wrap items-center gap-2">
                <p className="text-sm font-semibold text-brand-900">{step.title}</p>
                {step.priority === 'high' && (
                  <StatusBadge status="needs_review" labelOverride="Suggested first" />
                )}
              </div>
              <p className="text-xs text-ink-secondary">{step.description}</p>
            </div>
            <Link to={step.action_url} className="shrink-0">
              <Button variant="secondary" size="sm">
                {step.action_label}
              </Button>
            </Link>
          </li>
        ))}
      </ul>
    </Card>
  );
}

const MODULE_LINKS = [
  { label: 'Profile & privacy', to: '/profile', icon: <UserCircle className="h-4 w-4" />, status: 'Live' },
  { label: 'Universities', to: '/universities', icon: <GraduationCap className="h-4 w-4" />, status: 'Phase 9' },
  { label: 'Scholarships', to: '/scholarships', icon: <Award className="h-4 w-4" />, status: 'Phase 10' },
  { label: 'Exam guide', to: '/exams', icon: <BookOpenCheck className="h-4 w-4" />, status: 'Phase 11' },
  { label: 'Financial planner', to: '/finance', icon: <Calculator className="h-4 w-4" />, status: 'Phase 12' },
  { label: 'Reality checker', to: '/reality-check', icon: <ShieldCheck className="h-4 w-4" />, status: 'Phase 12+' },
  { label: 'Applications', to: '/applications', icon: <ClipboardCheck className="h-4 w-4" />, status: 'Phase 13' },
  { label: 'Visa assistant', to: '/visa', icon: <FileCheck2 className="h-4 w-4" />, status: 'Phase 14' },
  { label: 'Community', to: '/community', icon: <Users className="h-4 w-4" />, status: 'Phase 15' },
  { label: 'AI assistant', to: '/assistant', icon: <MessageSquareText className="h-4 w-4" />, status: 'Phase 16' },
];

export function QuickModuleLinksWidget() {
  return (
    <Card padding="md" className="space-y-3">
      <h2 className="gp-h3">Explore modules</h2>
      <div className="grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-5">
        {MODULE_LINKS.map((item) => (
          <Link
            key={item.to}
            to={item.to}
            className="flex min-h-[44px] flex-col justify-between gap-1 rounded-[var(--gp-radius-control)] border border-line bg-canvas p-3 text-left transition-colors hover:border-brand-700"
          >
            <span className="flex items-center gap-1.5 text-xs font-semibold text-brand-900">
              {item.icon}
              <span className="truncate">{item.label}</span>
            </span>
            <span className="text-[11px] text-ink-secondary">{item.status}</span>
          </Link>
        ))}
      </div>
    </Card>
  );
}
