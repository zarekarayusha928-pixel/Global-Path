import { useState } from 'react';
import { Link, NavLink } from 'react-router-dom';
import { Compass, Menu } from 'lucide-react';
import { useAuth } from '../../context/AuthContext';
import { cn } from '../../utils/format';
import { Drawer } from '../ui/Dialog';
import { Button } from '../ui/Button';
import { ContentContainer } from './ContentContainer';

const PUBLIC_NAV_ITEMS = [
  { label: 'How it works', to: '/how-it-works' },
  { label: 'Features', to: '/features' },
  { label: 'About', to: '/about' },
  { label: 'Contact', to: '/contact' },
];

export function BrandMark() {
  return (
    <Link
      to="/"
      className="inline-flex items-center gap-2 rounded-[var(--gp-radius-control)] py-1 text-brand-900 no-underline"
    >
      <span className="flex h-8 w-8 items-center justify-center rounded-[var(--gp-radius-control)] bg-brand-900 text-white">
        <Compass className="h-5 w-5" aria-hidden="true" />
      </span>
      <span className="text-lg font-bold tracking-tight">GlobalPath</span>
    </Link>
  );
}

export function PublicHeader() {
  const [menuOpen, setMenuOpen] = useState(false);
  const { user } = useAuth();

  return (
    <header className="sticky top-0 z-30 border-b border-line bg-surface">
      <ContentContainer className="flex h-16 items-center justify-between gap-4">
        <BrandMark />

        <nav aria-label="Main navigation" className="hidden items-center gap-1 lg:flex">
          {PUBLIC_NAV_ITEMS.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              className={({ isActive }) =>
                cn(
                  'rounded-[var(--gp-radius-control)] px-3 py-2 text-sm font-medium transition-colors whitespace-nowrap',
                  isActive
                    ? 'bg-brand-50 text-brand-900'
                    : 'text-ink-secondary hover:bg-surface-muted hover:text-ink-primary',
                )
              }
            >
              {item.label}
            </NavLink>
          ))}
        </nav>

        <div className="hidden items-center gap-2 lg:flex">
          {user ? (
            <>
              <Link to="/profile">
                <Button variant="tertiary" size="sm">
                  My profile
                </Button>
              </Link>
              <Link to="/dashboard">
                <Button variant="primary" size="sm">
                  Dashboard
                </Button>
              </Link>
            </>
          ) : (
            <>
              <Link to="/sign-in">
                <Button variant="tertiary" size="sm">
                  Sign in
                </Button>
              </Link>
              <Link to="/sign-up">
                <Button variant="primary" size="sm">
                  Create free account
                </Button>
              </Link>
            </>
          )}
        </div>

        <button
          type="button"
          onClick={() => setMenuOpen(true)}
          aria-label="Open navigation menu"
          aria-expanded={menuOpen}
          className="inline-flex h-11 w-11 items-center justify-center rounded-[var(--gp-radius-control)] border border-line text-ink-primary hover:bg-surface-muted lg:hidden cursor-pointer"
        >
          <Menu className="h-5 w-5" aria-hidden="true" />
        </button>
      </ContentContainer>

      <Drawer open={menuOpen} onClose={() => setMenuOpen(false)} title="Navigation" side="right">
        <nav aria-label="Mobile navigation" className="flex flex-col gap-1">
          <NavLink
            to="/"
            end
            onClick={() => setMenuOpen(false)}
            className={({ isActive }) =>
              cn(
                'min-h-[44px] flex items-center rounded-[var(--gp-radius-control)] px-3 text-sm font-medium',
                isActive ? 'bg-brand-50 text-brand-900' : 'text-ink-primary hover:bg-surface-muted',
              )
            }
          >
            Home
          </NavLink>
          {PUBLIC_NAV_ITEMS.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              onClick={() => setMenuOpen(false)}
              className={({ isActive }) =>
                cn(
                  'min-h-[44px] flex items-center rounded-[var(--gp-radius-control)] px-3 text-sm font-medium',
                  isActive ? 'bg-brand-50 text-brand-900' : 'text-ink-primary hover:bg-surface-muted',
                )
              }
            >
              {item.label}
            </NavLink>
          ))}
          <NavLink
            to="/design-system"
            onClick={() => setMenuOpen(false)}
            className={({ isActive }) =>
              cn(
                'min-h-[44px] flex items-center rounded-[var(--gp-radius-control)] px-3 text-sm font-medium',
                isActive ? 'bg-brand-50 text-brand-900' : 'text-ink-secondary hover:bg-surface-muted',
              )
            }
          >
            Design system showcase
          </NavLink>
          <div className="mt-4 flex flex-col gap-2 border-t border-line pt-4">
            {user ? (
              <>
                <Link to="/profile" onClick={() => setMenuOpen(false)}>
                  <Button variant="secondary" fullWidth>
                    My profile
                  </Button>
                </Link>
                <Link to="/dashboard" onClick={() => setMenuOpen(false)}>
                  <Button variant="primary" fullWidth>
                    Dashboard
                  </Button>
                </Link>
              </>
            ) : (
              <>
                <Link to="/sign-in" onClick={() => setMenuOpen(false)}>
                  <Button variant="secondary" fullWidth>
                    Sign in
                  </Button>
                </Link>
                <Link to="/sign-up" onClick={() => setMenuOpen(false)}>
                  <Button variant="primary" fullWidth>
                    Create free account
                  </Button>
                </Link>
              </>
            )}
          </div>
        </nav>
      </Drawer>
    </header>
  );
}
