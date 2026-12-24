import { Link } from 'react-router-dom';
import { ChevronLeft, ChevronRight, RotateCcw, Search } from 'lucide-react';
import { cn } from '../../utils/format';
import { Button } from './Button';

export interface BreadcrumbItem {
  label: string;
  to?: string;
}

export function Breadcrumbs({ items }: { items: BreadcrumbItem[] }) {
  return (
    <nav aria-label="Breadcrumb" className="text-xs text-ink-secondary">
      <ol className="flex flex-wrap items-center gap-1.5">
        {items.map((item, idx) => {
          const isLast = idx === items.length - 1;
          return (
            <li key={`${item.label}-${idx}`} className="inline-flex items-center gap-1.5">
              {item.to && !isLast ? (
                <Link
                  to={item.to}
                  className="hover:text-brand-700 hover:underline"
                >
                  {item.label}
                </Link>
              ) : (
                <span
                  aria-current={isLast ? 'page' : undefined}
                  className={cn(isLast && 'font-medium text-ink-primary')}
                >
                  {item.label}
                </span>
              )}
              {!isLast && <ChevronRight className="h-3.5 w-3.5 text-ink-secondary" aria-hidden="true" />}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}

export interface TabItem {
  id: string;
  label: string;
  count?: number;
}

export interface TabsProps {
  items: TabItem[];
  activeId: string;
  onChange: (id: string) => void;
  ariaLabel: string;
}

export function Tabs({ items, activeId, onChange, ariaLabel }: TabsProps) {
  return (
    <div
      role="tablist"
      aria-label={ariaLabel}
      className="flex gap-1 overflow-x-auto border-b border-line"
    >
      {items.map((item) => {
        const active = item.id === activeId;
        return (
          <button
            key={item.id}
            role="tab"
            type="button"
            aria-selected={active}
            onClick={() => onChange(item.id)}
            className={cn(
              'inline-flex min-h-[44px] shrink-0 items-center gap-2 border-b-2 px-4 py-2 text-sm font-medium transition-colors cursor-pointer whitespace-nowrap',
              active
                ? 'border-brand-700 text-brand-900'
                : 'border-transparent text-ink-secondary hover:border-line-strong hover:text-ink-primary',
            )}
          >
            <span>{item.label}</span>
            {typeof item.count === 'number' && (
              <span className="rounded-[var(--gp-radius-full)] bg-surface-muted px-2 py-0.5 text-xs text-ink-secondary">
                {item.count}
              </span>
            )}
          </button>
        );
      })}
    </div>
  );
}

export interface PaginationProps {
  page: number;
  totalPages: number;
  onPageChange: (page: number) => void;
}

export function Pagination({ page, totalPages, onPageChange }: PaginationProps) {
  if (totalPages <= 1) return null;

  return (
    <nav
      aria-label="Pagination"
      className="flex flex-wrap items-center justify-between gap-3 pt-4"
    >
      <p className="text-sm text-ink-secondary">
        Page <span className="font-semibold text-ink-primary">{page}</span> of{' '}
        <span className="font-semibold text-ink-primary">{totalPages}</span>
      </p>
      <div className="flex items-center gap-2">
        <Button
          variant="secondary"
          size="sm"
          disabled={page <= 1}
          leftIcon={<ChevronLeft className="h-4 w-4" />}
          onClick={() => onPageChange(page - 1)}
        >
          Previous
        </Button>
        <Button
          variant="secondary"
          size="sm"
          disabled={page >= totalPages}
          rightIcon={<ChevronRight className="h-4 w-4" />}
          onClick={() => onPageChange(page + 1)}
        >
          Next
        </Button>
      </div>
    </nav>
  );
}

export interface SearchFilterBarProps {
  query: string;
  onQueryChange: (value: string) => void;
  placeholder?: string;
  label?: string;
  hasActiveFilters?: boolean;
  onReset?: () => void;
  children?: React.ReactNode;
}

export function SearchFilterBar({
  query,
  onQueryChange,
  placeholder = 'Search…',
  label = 'Search',
  hasActiveFilters = false,
  onReset,
  children,
}: SearchFilterBarProps) {
  return (
    <div className="rounded-[var(--gp-radius-card)] border border-line bg-surface p-4">
      <div className="flex flex-col gap-3 md:flex-row md:items-end">
        <div className="flex-1 space-y-1.5">
          <label htmlFor="gp-search-input" className="block text-xs font-medium text-ink-secondary">
            {label}
          </label>
          <div className="relative">
            <Search
              className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-ink-secondary"
              aria-hidden="true"
            />
            <input
              id="gp-search-input"
              type="search"
              value={query}
              placeholder={placeholder}
              onChange={(e) => onQueryChange(e.target.value)}
              className="min-h-[44px] w-full rounded-[var(--gp-radius-control)] border border-line bg-surface pl-9 pr-3.5 text-sm text-ink-primary placeholder:text-ink-secondary/75 hover:border-line-strong"
            />
          </div>
        </div>
        {children}
        {onReset && (
          <Button
            variant="tertiary"
            size="md"
            disabled={!hasActiveFilters && !query}
            leftIcon={<RotateCcw className="h-4 w-4" />}
            onClick={onReset}
          >
            Reset filters
          </Button>
        )}
      </div>
    </div>
  );
}
