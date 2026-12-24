import type { ReactNode } from 'react';
import { Check, CheckCircle2, Circle } from 'lucide-react';
import { cn } from '../../utils/format';

export interface TableColumn<T> {
  key: string;
  header: string;
  render: (row: T) => ReactNode;
  align?: 'left' | 'right';
}

export interface DataTableProps<T> {
  caption: string;
  columns: TableColumn<T>[];
  rows: T[];
  rowKey: (row: T) => string;
  emptyMessage?: string;
}

export function DataTable<T>({
  caption,
  columns,
  rows,
  rowKey,
  emptyMessage = 'No records to display.',
}: DataTableProps<T>) {
  return (
    <div className="overflow-x-auto rounded-[var(--gp-radius-card)] border border-line bg-surface">
      <table className="w-full min-w-[560px] border-collapse text-left text-sm">
        <caption className="sr-only">{caption}</caption>
        <thead className="border-b border-line bg-surface-muted text-xs font-semibold text-brand-900">
          <tr>
            {columns.map((col) => (
              <th
                key={col.key}
                scope="col"
                className={cn(
                  'px-4 py-3 whitespace-nowrap',
                  col.align === 'right' && 'text-right',
                )}
              >
                {col.header}
              </th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-line">
          {rows.length === 0 ? (
            <tr>
              <td colSpan={columns.length} className="px-4 py-8 text-center text-ink-secondary">
                {emptyMessage}
              </td>
            </tr>
          ) : (
            rows.map((row) => (
              <tr key={rowKey(row)} className="hover:bg-canvas/70">
                {columns.map((col) => (
                  <td
                    key={col.key}
                    className={cn(
                      'px-4 py-3.5 align-top text-ink-primary',
                      col.align === 'right' && 'text-right tabular-nums',
                    )}
                  >
                    {col.render(row)}
                  </td>
                ))}
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}

export interface ProgressBarProps {
  label: string;
  value: number;
  max?: number;
  showText?: boolean;
}

export function ProgressBar({ label, value, max = 100, showText = true }: ProgressBarProps) {
  const safeMax = max <= 0 ? 100 : max;
  const pct = Math.max(0, Math.min(100, Math.round((value / safeMax) * 100)));

  return (
    <div className="space-y-1.5">
      <div className="flex items-center justify-between gap-2 text-xs">
        <span className="font-medium text-ink-primary">{label}</span>
        {showText && <span className="text-ink-secondary tabular-nums">{pct}%</span>}
      </div>
      <div
        role="progressbar"
        aria-label={label}
        aria-valuenow={pct}
        aria-valuemin={0}
        aria-valuemax={100}
        className="h-2.5 w-full overflow-hidden rounded-[var(--gp-radius-full)] bg-surface-muted"
      >
        <div
          className="h-full rounded-[var(--gp-radius-full)] bg-teal-600 transition-all"
          style={{ width: `${pct}%` }}
        />
      </div>
    </div>
  );
}

export interface StepItem {
  label: string;
  description?: string;
  status: 'complete' | 'current' | 'upcoming';
}

export function Stepper({ steps }: { steps: StepItem[] }) {
  return (
    <ol className="flex flex-col gap-3 md:flex-row md:items-start md:gap-4">
      {steps.map((step, idx) => (
        <li
          key={step.label}
          aria-current={step.status === 'current' ? 'step' : undefined}
          className="flex flex-1 items-start gap-3"
        >
          <span
            className={cn(
              'flex h-7 w-7 shrink-0 items-center justify-center rounded-[var(--gp-radius-full)] border text-xs font-semibold',
              step.status === 'complete' && 'border-success bg-success text-white',
              step.status === 'current' && 'border-brand-700 bg-brand-700 text-white',
              step.status === 'upcoming' && 'border-line-strong bg-surface text-ink-secondary',
            )}
          >
            {step.status === 'complete' ? (
              <Check className="h-4 w-4" aria-hidden="true" />
            ) : (
              idx + 1
            )}
          </span>
          <div className="min-w-0">
            <p
              className={cn(
                'text-sm font-semibold',
                step.status === 'upcoming' ? 'text-ink-secondary' : 'text-brand-900',
              )}
            >
              {step.label}
            </p>
            {step.description && (
              <p className="mt-0.5 text-xs text-ink-secondary">{step.description}</p>
            )}
          </div>
        </li>
      ))}
    </ol>
  );
}

export interface ChecklistItem {
  id: string;
  title: string;
  meta?: string;
  completed: boolean;
}

export function Checklist({
  items,
  onToggle,
}: {
  items: ChecklistItem[];
  onToggle?: (id: string) => void;
}) {
  return (
    <ul className="divide-y divide-line rounded-[var(--gp-radius-card)] border border-line bg-surface">
      {items.map((item) => (
        <li key={item.id}>
          <button
            type="button"
            onClick={() => onToggle?.(item.id)}
            aria-pressed={item.completed}
            className="flex min-h-[48px] w-full items-start gap-3 px-4 py-3 text-left transition-colors hover:bg-surface-muted/60 cursor-pointer"
          >
            {item.completed ? (
              <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-success" aria-hidden="true" />
            ) : (
              <Circle className="mt-0.5 h-5 w-5 shrink-0 text-line-strong" aria-hidden="true" />
            )}
            <span className="min-w-0 flex-1">
              <span
                className={cn(
                  'block text-sm font-medium',
                  item.completed ? 'text-ink-secondary line-through' : 'text-ink-primary',
                )}
              >
                {item.title}
              </span>
              {item.meta && <span className="mt-0.5 block text-xs text-ink-secondary">{item.meta}</span>}
            </span>
          </button>
        </li>
      ))}
    </ul>
  );
}

export interface TimelineEvent {
  id: string;
  date: string;
  title: string;
  detail?: string;
  tone?: 'default' | 'warning' | 'success';
}

export function Timeline({ events }: { events: TimelineEvent[] }) {
  return (
    <ol className="relative space-y-5 border-l-2 border-line pl-5">
      {events.map((event) => (
        <li key={event.id} className="relative">
          <span
            aria-hidden="true"
            className={cn(
              'absolute -left-[27px] top-1 h-3 w-3 rounded-[var(--gp-radius-full)] border-2 border-surface',
              event.tone === 'success' && 'bg-success',
              event.tone === 'warning' && 'bg-warning',
              (!event.tone || event.tone === 'default') && 'bg-brand-700',
            )}
          />
          <p className="text-xs font-medium text-ink-secondary">{event.date}</p>
          <p className="text-sm font-semibold text-brand-900">{event.title}</p>
          {event.detail && <p className="mt-0.5 text-xs text-ink-secondary">{event.detail}</p>}
        </li>
      ))}
    </ol>
  );
}
