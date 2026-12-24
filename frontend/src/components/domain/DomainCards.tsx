import { Bookmark, ExternalLink, GitCompare, MapPin, Calendar, GraduationCap, ShieldCheck } from 'lucide-react';
import { formatDate, formatMoney } from '../../utils/format';
import { BadgeType, StatusBadge } from '../ui/Badge';
import { Button } from '../ui/Button';
import { Card, CardBody, CardFooter, CardHeader } from '../ui/Card';
import { InlineAlert } from '../ui/Alert';

export interface ProvenanceBannerProps {
  status: 'official_source' | 'verified' | 'estimate' | 'student_experience' | 'needs_review' | 'unverified';
  sourceTitle?: string;
  sourceUrl?: string;
  country?: string;
  intake?: string;
  lastCheckedAt?: string;
}

export function ProvenanceBanner({
  status,
  sourceTitle,
  sourceUrl,
  country,
  intake,
  lastCheckedAt,
}: ProvenanceBannerProps) {
  const needsCaution = status === 'needs_review' || status === 'unverified';

  if (needsCaution) {
    return (
      <InlineAlert tone="warning" title="This information may have changed">
        <p>
          Check the official source before making a decision.
          {lastCheckedAt ? ` Last checked: ${formatDate(lastCheckedAt)}.` : ''}
        </p>
        {sourceUrl && (
          <a
            href={sourceUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="mt-1 inline-flex items-center gap-1 font-semibold text-warning-text underline"
          >
            {sourceTitle ?? 'Open official source'}
            <ExternalLink className="h-3.5 w-3.5" aria-hidden="true" />
          </a>
        )}
      </InlineAlert>
    );
  }

  return (
    <div className="flex flex-wrap items-center gap-x-3 gap-y-2 rounded-[var(--gp-radius-card)] border border-line bg-surface-muted/70 px-4 py-3 text-xs text-ink-secondary">
      <StatusBadge status={status} />
      {country && <span>Country: {country}</span>}
      {intake && <span>Intake: {intake}</span>}
      {lastCheckedAt && <span>Last checked: {formatDate(lastCheckedAt)}</span>}
      {sourceUrl && (
        <a
          href={sourceUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="ml-auto inline-flex items-center gap-1 font-medium text-brand-700 hover:underline"
        >
          {sourceTitle ?? 'Official source'}
          <ExternalLink className="h-3.5 w-3.5" aria-hidden="true" />
        </a>
      )}
    </div>
  );
}

export interface UniversityCardProps {
  name: string;
  location: string;
  courseContext: string;
  costAmount?: number;
  costCurrency?: string;
  costPeriod?: string;
  sourceStatus: BadgeType;
  lastCheckedAt?: string;
  saved?: boolean;
  onSave?: () => void;
  onCompare?: () => void;
  onView?: () => void;
}

export function UniversityCard({
  name,
  location,
  courseContext,
  costAmount,
  costCurrency,
  costPeriod,
  sourceStatus,
  lastCheckedAt,
  saved,
  onSave,
  onCompare,
  onView,
}: UniversityCardProps) {
  return (
    <Card className="flex h-full flex-col">
      <CardHeader className="space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <StatusBadge status={sourceStatus} />
          {lastCheckedAt && (
            <span className="text-xs text-ink-secondary">Checked {formatDate(lastCheckedAt)}</span>
          )}
        </div>
        <h3 className="text-lg font-semibold text-brand-900">{name}</h3>
        <p className="flex items-center gap-1.5 text-sm text-ink-secondary">
          <MapPin className="h-4 w-4 shrink-0" aria-hidden="true" />
          <span>{location}</span>
        </p>
      </CardHeader>
      <CardBody className="flex-1 space-y-3">
        <p className="text-sm text-ink-primary">{courseContext}</p>
        <div className="rounded-[var(--gp-radius-control)] bg-surface-muted px-3 py-2">
          <p className="text-xs text-ink-secondary">Tuition / cost context</p>
          <p className="text-sm font-semibold text-brand-900">
            {typeof costAmount === 'number' && costCurrency
              ? `${formatMoney(costAmount, costCurrency)}${costPeriod ? ` / ${costPeriod}` : ''}`
              : 'Check official website'}
          </p>
        </div>
      </CardBody>
      <CardFooter>
        {onView && (
          <Button variant="primary" size="sm" onClick={onView}>
            View details
          </Button>
        )}
        {onSave && (
          <Button
            variant="secondary"
            size="sm"
            leftIcon={<Bookmark className="h-4 w-4" />}
            aria-pressed={saved}
            onClick={onSave}
          >
            {saved ? 'Saved' : 'Save'}
          </Button>
        )}
        {onCompare && (
          <Button
            variant="tertiary"
            size="sm"
            leftIcon={<GitCompare className="h-4 w-4" />}
            onClick={onCompare}
          >
            Compare
          </Button>
        )}
      </CardFooter>
    </Card>
  );
}

export interface ScholarshipCardProps {
  title: string;
  awardType: string;
  coverageSummary: string;
  eligibilitySummary: string;
  deadline?: string;
  sourceStatus: BadgeType;
  lastCheckedAt?: string;
  onView?: () => void;
}

export function ScholarshipCard({
  title,
  awardType,
  coverageSummary,
  eligibilitySummary,
  deadline,
  sourceStatus,
  lastCheckedAt,
  onView,
}: ScholarshipCardProps) {
  return (
    <Card className="flex h-full flex-col">
      <CardHeader className="space-y-2">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <StatusBadge status={sourceStatus} />
          <span className="text-xs font-medium text-ink-secondary">{awardType}</span>
        </div>
        <h3 className="text-lg font-semibold text-brand-900">{title}</h3>
      </CardHeader>
      <CardBody className="flex-1 space-y-2 text-sm">
        <p className="font-medium text-ink-primary">{coverageSummary}</p>
        <p className="text-ink-secondary">{eligibilitySummary}</p>
        <p className="flex items-center gap-1.5 text-xs text-ink-secondary">
          <Calendar className="h-3.5 w-3.5 shrink-0" aria-hidden="true" />
          <span>
            {deadline ? `Deadline: ${formatDate(deadline)}` : 'Deadline: Check official page'}
            {lastCheckedAt ? ` · Verified ${formatDate(lastCheckedAt)}` : ''}
          </span>
        </p>
      </CardBody>
      {onView && (
        <CardFooter>
          <Button variant="primary" size="sm" onClick={onView}>
            Review eligibility
          </Button>
        </CardFooter>
      )}
    </Card>
  );
}

export interface ExamCardProps {
  name: string;
  purpose: string;
  format: string;
  feeDisplay?: string;
  officialUrl: string;
}

export function ExamCard({ name, purpose, format, feeDisplay, officialUrl }: ExamCardProps) {
  return (
    <Card className="flex h-full flex-col">
      <CardHeader className="space-y-1">
        <h3 className="text-lg font-semibold text-brand-900">{name}</h3>
        <p className="text-sm text-ink-secondary">{purpose}</p>
      </CardHeader>
      <CardBody className="flex-1 space-y-2 text-sm">
        <p className="text-ink-primary">
          <span className="font-medium">Format:</span> {format}
        </p>
        <p className="text-ink-secondary">
          <span className="font-medium text-ink-primary">Fee:</span>{' '}
          {feeDisplay ?? 'Check official website'}
        </p>
      </CardBody>
      <CardFooter>
        <a
          href={officialUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex min-h-[36px] items-center gap-1.5 rounded-[var(--gp-radius-control)] border border-line bg-surface px-3 py-1.5 text-sm font-semibold text-brand-700 hover:bg-surface-muted"
        >
          Official site
          <ExternalLink className="h-3.5 w-3.5" aria-hidden="true" />
        </a>
      </CardFooter>
    </Card>
  );
}

export interface MentorCardProps {
  displayName: string;
  country: string;
  institution: string;
  programme: string;
  studyPeriod: string;
  verified: boolean;
  onRequest?: () => void;
}

export function MentorCard({
  displayName,
  country,
  institution,
  programme,
  studyPeriod,
  verified,
  onRequest,
}: MentorCardProps) {
  return (
    <Card className="flex h-full flex-col">
      <CardHeader className="space-y-2">
        <div className="flex flex-wrap items-center gap-2">
          <StatusBadge status="student_experience" />
          {verified && (
            <span className="inline-flex items-center gap-1 text-xs font-medium text-success">
              <ShieldCheck className="h-3.5 w-3.5" aria-hidden="true" />
              Enrollment checked
            </span>
          )}
        </div>
        <h3 className="text-lg font-semibold text-brand-900">{displayName}</h3>
      </CardHeader>
      <CardBody className="flex-1 space-y-1.5 text-sm">
        <p className="flex items-center gap-1.5 text-ink-primary">
          <GraduationCap className="h-4 w-4 shrink-0 text-brand-700" aria-hidden="true" />
          <span>{programme}</span>
        </p>
        <p className="text-ink-secondary">
          {institution} · {country}
        </p>
        <p className="text-xs text-ink-secondary">{studyPeriod}</p>
      </CardBody>
      {onRequest && (
        <CardFooter>
          <Button variant="secondary" size="sm" onClick={onRequest}>
            Request mentorship
          </Button>
        </CardFooter>
      )}
    </Card>
  );
}

export interface TaskCardProps {
  title: string;
  dueDate?: string;
  status: BadgeType;
  nextActionLabel?: string;
  onAction?: () => void;
}

export function TaskCard({ title, dueDate, status, nextActionLabel, onAction }: TaskCardProps) {
  return (
    <Card padding="sm" className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
      <div className="min-w-0 space-y-1">
        <div className="flex flex-wrap items-center gap-2">
          <StatusBadge status={status} />
          {dueDate && <span className="text-xs text-ink-secondary">Due {formatDate(dueDate)}</span>}
        </div>
        <p className="text-sm font-semibold text-brand-900">{title}</p>
      </div>
      {onAction && nextActionLabel && (
        <Button variant="secondary" size="sm" onClick={onAction}>
          {nextActionLabel}
        </Button>
      )}
    </Card>
  );
}
