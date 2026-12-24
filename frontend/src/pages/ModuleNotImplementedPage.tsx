import { Link } from 'react-router-dom';
import { ArrowLeft, Wrench } from 'lucide-react';
import { DashboardLayout, PageHeader, PublicLayout } from '../components/layout';
import { Button, EmptyState, StatusBadge } from '../components/ui';

export interface ModuleNotImplementedPageProps {
  title: string;
  plannedPhase: string;
  description: string;
  layout?: 'public' | 'dashboard';
}

/**
 * Intentionally transparent route stub so navigation has zero dead links
 * without pretending unfinished business features exist.
 */
export function ModuleNotImplementedPage({
  title,
  plannedPhase,
  description,
  layout = 'dashboard',
}: ModuleNotImplementedPageProps) {
  const content = (
    <div className="space-y-6">
      <PageHeader
        title={title}
        description={description}
        breadcrumbs={[{ label: 'Home', to: '/' }, { label: title }]}
        actions={<StatusBadge status="draft" labelOverride={`Planned: ${plannedPhase}`} />}
      />

      <EmptyState
        icon={<Wrench className="h-6 w-6" aria-hidden="true" />}
        title="Module not implemented yet"
        description={`Only the GlobalPath design system and navigation shell exist in this phase. Full data, backend APIs, and verified official records for ${title} are scheduled for ${plannedPhase}.`}
        action={
          <div className="flex flex-wrap justify-center gap-2">
            <Link to="/design-system">
              <Button variant="primary" size="sm">
                Open design system showcase
              </Button>
            </Link>
            <Link to="/">
              <Button variant="secondary" size="sm" leftIcon={<ArrowLeft className="h-4 w-4" />}>
                Back to home
              </Button>
            </Link>
          </div>
        }
      />
    </div>
  );

  if (layout === 'public') {
    return (
      <PublicLayout>
        <div className="mx-auto w-full max-w-[var(--gp-container-max)] px-4 py-8 sm:px-6 lg:px-8">
          {content}
        </div>
      </PublicLayout>
    );
  }

  return <DashboardLayout>{content}</DashboardLayout>;
}
