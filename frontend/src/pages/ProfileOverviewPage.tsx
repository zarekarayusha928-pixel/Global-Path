import { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { LogOut, Pencil, ShieldCheck } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { ApiError } from '../services/apiClient';
import { resendVerification } from '../services/authApi';
import {
  ENGLISH_EXAM_STATUS_OPTIONS,
  PROGRESS_STAGE_OPTIONS,
  createAcademicRecord,
  deleteAcademicRecord,
  fetchProfile,
  type AcademicRecordInput,
  type StudentProfile,
} from '../services/profileApi';
import { DashboardLayout, PageHeader } from '../components/layout';
import { AcademicRecordsManager } from '../components/ProfileFormSections';
import { Button, Card, ErrorState, InlineAlert, Skeleton, useToast } from '../components/ui';

function labelFor(options: { value: string; label: string }[], value: string | null): string {
  if (!value) return 'Not set';
  return options.find((o) => o.value === value)?.label ?? value;
}

export function ProfileOverviewPage() {
  const navigate = useNavigate();
  const { signOut } = useAuth();
  const { showToast } = useToast();

  const [profile, setProfile] = useState<StudentProfile | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [resending, setResending] = useState(false);

  async function load() {
    setLoading(true);
    setError(null);
    try {
      setProfile(await fetchProfile());
    } catch (err) {
      setError(err instanceof ApiError ? err.message : 'Could not load your profile.');
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void load();
  }, []);

  async function handleResend() {
    setResending(true);
    try {
      const res = await resendVerification();
      showToast({ title: 'Verification email', description: res.message, tone: 'info' });
    } catch (err) {
      showToast({
        title: 'Could not resend',
        description: err instanceof ApiError ? err.message : 'Try again shortly.',
        tone: 'danger',
      });
    } finally {
      setResending(false);
    }
  }

  async function handleAddAcademic(payload: AcademicRecordInput) {
    const added = await createAcademicRecord(payload);
    setProfile((prev) =>
      prev ? { ...prev, academic_records: [added, ...prev.academic_records] } : prev,
    );
    showToast({ title: 'Qualification added', tone: 'success' });
  }

  async function handleDeleteAcademic(id: string) {
    await deleteAcademicRecord(id);
    setProfile((prev) =>
      prev
        ? { ...prev, academic_records: prev.academic_records.filter((r) => r.id !== id) }
        : prev,
    );
    showToast({ title: 'Qualification removed', tone: 'info' });
  }

  async function handleSignOut() {
    await signOut();
    navigate('/sign-in', { replace: true });
  }

  return (
    <DashboardLayout>
      <div className="space-y-6">
        <PageHeader
          title="My profile & privacy"
          description="Manage your study goals, qualifications, and private-by-default visibility controls."
          actions={
            <div className="flex flex-wrap gap-2">
              <Link to="/profile/edit">
                <Button variant="secondary" leftIcon={<Pencil className="h-4 w-4" />}>
                  Edit profile
                </Button>
              </Link>
              <Button
                variant="tertiary"
                leftIcon={<LogOut className="h-4 w-4" />}
                onClick={() => void handleSignOut()}
              >
                Sign out
              </Button>
            </div>
          }
        />

        {loading && (
          <div className="space-y-4" aria-busy="true">
            <Skeleton className="h-24 w-full" />
            <Skeleton className="h-44 w-full" />
          </div>
        )}

        {error && !loading && (
          <ErrorState title="Unable to load profile" description={error} onRetry={load} />
        )}

        {profile && !loading && (
          <div className="space-y-6">
            {!profile.is_email_verified && (
              <InlineAlert
                tone="warning"
                title="Verify your email address"
                action={
                  <Button
                    size="sm"
                    variant="secondary"
                    loading={resending}
                    onClick={() => void handleResend()}
                  >
                    Resend link
                  </Button>
                }
              >
                Please confirm your email address ({profile.email}) to unlock sensitive account
                actions.
              </InlineAlert>
            )}

            <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
              <Card className="space-y-3 p-5">
                <div className="flex items-center justify-between gap-2">
                  <h2 className="text-base font-semibold text-brand-900">Contact & account</h2>
                  <span
                    className={
                      profile.is_email_verified
                        ? 'inline-flex items-center rounded-[var(--gp-radius-full)] border border-success-border bg-success-bg px-2.5 py-0.5 text-xs font-semibold text-success'
                        : 'inline-flex items-center rounded-[var(--gp-radius-full)] border border-warning-border bg-warning-bg px-2.5 py-0.5 text-xs font-semibold text-warning-text'
                    }
                  >
                    {profile.is_email_verified ? 'Email verified' : 'Email unverified'}
                  </span>
                </div>
                <dl className="grid grid-cols-1 gap-2 text-sm sm:grid-cols-2">
                  <div>
                    <dt className="text-xs text-ink-secondary">Name</dt>
                    <dd className="font-medium text-ink-primary">
                      {profile.display_name || 'Not set'}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">Email</dt>
                    <dd className="font-medium text-ink-primary break-all">{profile.email}</dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">Contact number</dt>
                    <dd className="font-medium text-ink-primary">
                      {profile.phone_number || 'Not provided'}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">Current education level</dt>
                    <dd className="font-medium text-ink-primary">
                      {profile.current_education_level || 'Not set'}
                    </dd>
                  </div>
                </dl>
              </Card>

              <Card className="space-y-3 p-5">
                <h2 className="text-base font-semibold text-brand-900">Study goals & progress</h2>
                <dl className="grid grid-cols-1 gap-2 text-sm sm:grid-cols-2">
                  <div>
                    <dt className="text-xs text-ink-secondary">Intended degree & course</dt>
                    <dd className="font-medium text-ink-primary">
                      {[profile.intended_degree_level, profile.intended_subject]
                        .filter(Boolean)
                        .join(' · ') || 'Not set'}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">Preferred countries</dt>
                    <dd className="font-medium text-ink-primary">
                      {profile.preferred_country_codes.length > 0
                        ? profile.preferred_country_codes.join(', ')
                        : 'Not selected'}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">Approximate budget range</dt>
                    <dd className="font-medium text-ink-primary tabular-nums">
                      {profile.approx_budget_amount || profile.approx_budget_max_amount
                        ? `${profile.approx_budget_currency || profile.preferred_currency} ${profile.approx_budget_amount ?? '0'} – ${profile.approx_budget_max_amount ?? 'flexible'}`
                        : 'Not set'}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">Intended intake</dt>
                    <dd className="font-medium text-ink-primary">
                      {[profile.target_intake_term, profile.target_intake_year]
                        .filter(Boolean)
                        .join(' ') || 'Not set'}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">English exam status</dt>
                    <dd className="font-medium text-ink-primary">
                      {labelFor(ENGLISH_EXAM_STATUS_OPTIONS, profile.english_exam_status)}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs text-ink-secondary">Application progress</dt>
                    <dd className="font-medium text-ink-primary">
                      {labelFor(PROGRESS_STAGE_OPTIONS, profile.application_progress_stage)}
                    </dd>
                  </div>
                </dl>
              </Card>
            </div>

            <Card className="space-y-4 p-5">
              <div className="flex items-center justify-between gap-2">
                <h2 className="text-base font-semibold text-brand-900">Academic qualifications</h2>
                <span className="inline-flex items-center gap-1 text-xs font-medium text-teal-700">
                  <ShieldCheck className="h-4 w-4" aria-hidden="true" />
                  {profile.privacy_settings.share_academics_by_default
                    ? 'Sharing enabled'
                    : 'Private'}
                </span>
              </div>
              <AcademicRecordsManager
                records={profile.academic_records}
                onAdd={handleAddAcademic}
                onDelete={handleDeleteAcademic}
              />
            </Card>
          </div>
        )}
      </div>
    </DashboardLayout>
  );
}
