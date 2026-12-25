import { Link } from 'react-router-dom';
import { ContentContainer, PublicLayout } from '../components/layout';
import { Button, Card, StatusBadge } from '../components/ui';

const FEATURES = [
  {
    name: 'Authentication & Private Profile',
    status: 'live' as const,
    label: 'Live now',
    detail:
      'Registration, cookie + CSRF login, password reset, email verification, academic qualifications, budget range, and private-by-default visibility controls.',
    to: '/profile',
  },
  {
    name: 'Student Dashboard',
    status: 'live' as const,
    label: 'Live now',
    detail:
      'Backend-connected overview displaying real profile completion, saved counts, deadlines, application progress, financial summary, and next steps.',
    to: '/dashboard',
  },
  {
    name: 'Public Website & Feedback',
    status: 'live' as const,
    label: 'Live now',
    detail:
      'Home, About, How It Works, Features, and Contact/Feedback form persisted securely in PostgreSQL.',
    to: '/contact',
  },
  {
    name: 'University & Course Discovery',
    status: 'planned' as const,
    label: 'Planned (Phase 9)',
    detail: 'Search, filter, save, and compare sourced programs with official links.',
    to: '/universities',
  },
  {
    name: 'Scholarships & Potential Matching',
    status: 'planned' as const,
    label: 'Planned (Phase 10)',
    detail: 'Rule-based eligibility matching without guaranteed-award language.',
    to: '/scholarships',
  },
  {
    name: 'Exam Guidance',
    status: 'planned' as const,
    label: 'Planned (Phase 11)',
    detail: 'IELTS, TOEFL, PTE, DET, GRE, GMAT, and SAT overviews with sourced cutoffs.',
    to: '/exams',
  },
  {
    name: 'Financial Planner & Reality Checker',
    status: 'planned' as const,
    label: 'Planned (Phase 12)',
    detail: 'Decimal-safe cost modeling separating proof-of-funds rules from estimates.',
    to: '/finance',
  },
  {
    name: 'Applications & Private Document Vault',
    status: 'planned' as const,
    label: 'Planned (Phase 13)',
    detail: 'Checklists, SOP/LOR trackers, deadlines, and encrypted private file storage.',
    to: '/applications',
  },
  {
    name: 'Visa Assistant, Community & AI Assistant',
    status: 'planned' as const,
    label: 'Planned (Phases 14–16)',
    detail: 'Country visa checklists, opt-in verified mentorship, and source-grounded RAG chat.',
    to: '/visa',
  },
];

export function FeaturesPage() {
  return (
    <PublicLayout>
      <section className="border-b border-line bg-surface py-12 md:py-16">
        <ContentContainer className="max-w-3xl space-y-4">
          <h1 className="gp-display">Platform features & roadmap</h1>
          <p className="text-base text-ink-secondary md:text-lg">
            Transparent status for every module — we clearly distinguish working features from
            upcoming phases.
          </p>
        </ContentContainer>
      </section>

      <section className="py-12">
        <ContentContainer className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {FEATURES.map((feat) => (
            <Card key={feat.name} padding="md" className="flex flex-col justify-between gap-4">
              <div className="space-y-2.5">
                <StatusBadge
                  status={feat.status === 'live' ? 'verified' : 'draft'}
                  labelOverride={feat.label}
                />
                <h2 className="gp-h3">{feat.name}</h2>
                <p className="text-sm text-ink-secondary">{feat.detail}</p>
              </div>
              <div>
                <Link to={feat.to}>
                  <Button variant="secondary" size="sm">
                    {feat.status === 'live' ? 'Open module' : 'View preview status'}
                  </Button>
                </Link>
              </div>
            </Card>
          ))}
        </ContentContainer>
      </section>
    </PublicLayout>
  );
}
