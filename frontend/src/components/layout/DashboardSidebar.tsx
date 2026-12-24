import type { ReactNode } from 'react';
import { NavLink } from 'react-router-dom';
import {
  Award,
  BookOpenCheck,
  Calculator,
  ClipboardCheck,
  FileCheck2,
  GraduationCap,
  LayoutDashboard,
  MessageSquareText,
  Palette,
  ShieldCheck,
  UserCircle,
  Users,
} from 'lucide-react';
import { cn } from '../../utils/format';

export interface SidebarNavItem {
  label: string;
  to: string;
  icon: ReactNode;
  badge?: string;
}

export const STUDENT_NAV_ITEMS: SidebarNavItem[] = [
  { label: 'Dashboard', to: '/dashboard', icon: <LayoutDashboard className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Universities', to: '/universities', icon: <GraduationCap className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Scholarships', to: '/scholarships', icon: <Award className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Exams', to: '/exams', icon: <BookOpenCheck className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Financial planner', to: '/finance', icon: <Calculator className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Reality checker', to: '/reality-check', icon: <ShieldCheck className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Applications', to: '/applications', icon: <ClipboardCheck className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Visa assistant', to: '/visa', icon: <FileCheck2 className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Community', to: '/community', icon: <Users className="h-5 w-5" aria-hidden="true" /> },
  { label: 'AI assistant', to: '/assistant', icon: <MessageSquareText className="h-5 w-5" aria-hidden="true" /> },
  { label: 'Profile & privacy', to: '/profile', icon: <UserCircle className="h-5 w-5" aria-hidden="true" /> },
];

export const DEV_NAV_ITEM: SidebarNavItem = {
  label: 'Design showcase',
  to: '/design-system',
  icon: <Palette className="h-5 w-5" aria-hidden="true" />,
  badge: 'UI',
};

export function SidebarNavList({
  items = [...STUDENT_NAV_ITEMS, DEV_NAV_ITEM],
  onNavigate,
}: {
  items?: SidebarNavItem[];
  onNavigate?: () => void;
}) {
  return (
    <nav aria-label="Workspace navigation" className="space-y-1">
      {items.map((item) => (
        <NavLink
          key={item.to}
          to={item.to}
          onClick={onNavigate}
          className={({ isActive }) =>
            cn(
              'flex min-h-[44px] items-center justify-between gap-3 rounded-[var(--gp-radius-control)] px-3 py-2 text-sm font-medium transition-colors',
              isActive
                ? 'bg-brand-50 text-brand-900'
                : 'text-ink-secondary hover:bg-surface-muted hover:text-ink-primary',
            )
          }
        >
          <span className="flex items-center gap-3 min-w-0">
            <span className="shrink-0">{item.icon}</span>
            <span className="truncate">{item.label}</span>
          </span>
          {item.badge && (
            <span className="rounded-[var(--gp-radius-full)] bg-surface-muted px-2 py-0.5 text-[11px] font-semibold text-ink-secondary">
              {item.badge}
            </span>
          )}
        </NavLink>
      ))}
    </nav>
  );
}
