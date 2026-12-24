import { useState, type ReactNode } from 'react';
import { Menu } from 'lucide-react';
import { Drawer } from '../ui/Dialog';
import { BrandMark, PublicHeader } from './PublicHeader';
import { SidebarNavList } from './DashboardSidebar';
import { Footer } from './Footer';

export function PublicLayout({ children }: { children: ReactNode }) {
  return (
    <div className="flex min-h-screen flex-col bg-canvas">
      <a href="#main-content" className="gp-skip-link">
        Skip to main content
      </a>
      <PublicHeader />
      <main id="main-content" className="flex-1">
        {children}
      </main>
      <Footer />
    </div>
  );
}

export function DashboardLayout({ children }: { children: ReactNode }) {
  const [mobileNavOpen, setMobileNavOpen] = useState(false);

  return (
    <div className="flex min-h-screen flex-col bg-canvas lg:flex-row">
      <a href="#main-content" className="gp-skip-link">
        Skip to main content
      </a>

      {/* Stable desktop sidebar */}
      <aside
        aria-label="Student sidebar"
        className="hidden w-[var(--gp-sidebar-width)] shrink-0 border-r border-line bg-surface lg:flex lg:flex-col"
      >
        <div className="flex h-16 items-center border-b border-line px-4">
          <BrandMark />
        </div>
        <div className="flex-1 overflow-y-auto p-3">
          <SidebarNavList />
        </div>
        <div className="border-t border-line p-4 text-xs text-ink-secondary">
          Core student features are free. Private documents stay private by default.
        </div>
      </aside>

      {/* Compact mobile / tablet top bar */}
      <header className="sticky top-0 z-30 flex h-16 items-center justify-between border-b border-line bg-surface px-4 lg:hidden">
        <BrandMark />
        <button
          type="button"
          onClick={() => setMobileNavOpen(true)}
          aria-label="Open workspace menu"
          aria-expanded={mobileNavOpen}
          className="inline-flex h-11 w-11 items-center justify-center rounded-[var(--gp-radius-control)] border border-line text-ink-primary hover:bg-surface-muted cursor-pointer"
        >
          <Menu className="h-5 w-5" aria-hidden="true" />
        </button>
      </header>

      <Drawer
        open={mobileNavOpen}
        onClose={() => setMobileNavOpen(false)}
        title="Workspace"
        side="left"
      >
        <SidebarNavList onNavigate={() => setMobileNavOpen(false)} />
      </Drawer>

      <div className="flex min-w-0 flex-1 flex-col">
        <main id="main-content" className="flex-1 px-4 py-6 sm:px-6 lg:px-8 lg:py-8">
          <div className="mx-auto w-full max-w-[var(--gp-container-max)]">{children}</div>
        </main>
        <Footer />
      </div>
    </div>
  );
}
