import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Award, ClipboardList, GraduationCap, UserCog } from 'lucide-react';
import { ApiError } from '../services/apiClient';
import { fetchDashboardSummary, type DashboardSummary } from '../services/dashboardApi';
import { DashboardLayout, PageHeader } from '../components/layout';
import {
  ApplicationProgressWidget,
  FinancialSummaryWidget,
  ProfileCompletionWidget,
  QuickModuleLinksWidget,
  RecommendedStepsWidget,
  StatSummaryCard,
  UpcomingDeadlinesWidget,
} from '../components/dashboard/DashboardWidgets';
import { Button, ErrorState, InlineAlert, Skeleton } from '../components/ui';

export function DashboardPage() {
  const [summary, setSummary] = useState<DashboardSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  async function load() {
    setLoading(true);
    setError(null);
    try {
      setSummary(await fetchDashboardSummary());
    } catch (err) {
      setError(
        err instanceof ApiError ? err.message : 'We could not load your dashboard right now.',
      );
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void load();
  }, []);

  return (
    <DashboardLayout>
      <div className="space-y-6">
        <PageHeader
          title={summary?.user_name ? `Welcome back, ${summary.user_name}` : 'Student dashboard'}
          description="Your real profile, saved counts, deadlines, and recommended next steps."
          actions={
            <Link to="/profile/edit">
              <Button variant="secondary" leftIcon={<UserCog className="h-4 w-4" />}>
                Edit profile
              </Button>
            </Link>
          }
        />

        {loading && (
          <div className="space-y-4" aria-busy="true" aria-label="Loading dashboard">
            <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
              <Skeleton className="h-28 w-full" />
              <Skeleton className="h-28 w-full" />
              <Skeleton className="h-28 w-full" />
              <Skeleton className="h-28 w-full" />
            </div>
            <Skeleton className="h-40 w-full" />
            <Skeleton className="h-48 w-full" />
          </div>
        )}

        {error && !loading && (
          <ErrorState title="Could not load dashboard" description={error} onRetry={load} />
        )}

        {summary && !loading && (
          <div className="space-y-6">
            {!summary.is_email_verified && (
              <InlineAlert
                tone="warning"
                title="Verify your email address"
                action={
                  <Link to="/profile">
                    <Button size="sm" variant="secondary">
                      Manage email
                    </Button>
                  </Link>
                }
              >
                Unverified accounts cannot access sensitive document or mentorship actions once
                enabled.
              </InlineAlert>
            )}

            <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
              <StatSummaryCard
                label="Saved universities"
                value={summary.saved_universities_count}
                hint={
                  summary.saved_universities_count === 0
                    ? 'Nothing saved yet'
                    : 'Saved to your plan'
                }
                icon={<GraduationCap className="h-4 w-4 text-brand-700" aria-hidden="true" />}
                actionLabel="Universities"
                actionTo="/universities"
              />
              <StatSummaryCard
                label="Saved scholarships"
                value={summary.saved_scholarships_count}
                hint={
                  summary.saved_scholarships_count === 0
                    ? 'Nothing saved yet'
                    : 'Saved to your plan'
                }
                icon={<Award className="h-4 w-4 text-teal-700" aria-hidden="true" />}
                actionLabel="Scholarships"
                actionTo="/scholarships"
              />
              <StatSummaryCard
                label="Pending documents"
                value={summary.pending_documents_count}
                hint={
                  summary.pending_documents_count === 0
                    ? 'No pending document tasks'
                    : 'Open checklist tasks'
                }
                icon={<ClipboardList className="h-4 w-4 text-info" aria-hidden="true" />}
                actionLabel="Applications"
                actionTo="/applications"
              />
              <StatSummaryCard
                label="Upcoming deadlines"
                value={summary.upcoming_deadlines.length}
                hint={
                  summary.upcoming_deadlines.length === 0
                    ? 'No deadlines recorded'
                    : 'Next scheduled items'
                }
                icon={<UserCog className="h-4 w-4 text-brand-700" aria-hidden="true" />}
                actionLabel="Update profile"
                actionTo="/profile/edit"
              />
            </div>

            <ProfileCompletionWidget data={summary.profile_completion} />

            <div className="grid gap-4 lg:grid-cols-2">
              <UpcomingDeadlinesWidget items={summary.upcoming_deadlines} />
              <FinancialSummaryWidget data={summary.financial_summary} />
            </div>

            <ApplicationProgressWidget data={summary.application_progress} />
            <RecommendedStepsWidget steps={summary.recommended_next_steps} />
            <QuickModuleLinksWidget />
          </div>
        )}
      </div>
    </DashboardLayout>
  );
}
