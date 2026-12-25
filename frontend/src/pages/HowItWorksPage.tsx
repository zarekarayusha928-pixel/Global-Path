import { Link } from 'react-router-dom';
import { ContentContainer, PublicLayout } from '../components/layout';
import { Button, Card, InlineAlert, StatusBadge } from '../components/ui';

const WORKFLOW = [
  {
    n: '1',
    title: 'Register & set privacy defaults',
    body: 'Create a free account with an email address and confirm you are 18+. Every academic, budget, and application field defaults to private.',
  },
  {
    n: '2',
    title: 'Build your study baseline',
    body: 'Enter your current education level, qualifications, intended degree/course, preferred countries, approximate budget range, English exam status, and intake.',
  },
  {
    n: '3',
    title: 'Check official sources & review dates',
    body: 'GlobalPath links changing immigration, exam, scholarship, and tuition rules directly to primary official portals — flagging records when review is due.',
  },
  {
    n: '4',
    title: 'Track progress inside your dashboard',
    body: 'See real profile completion, saved items, upcoming deadlines, application progress, financial plan summaries, and recommended next steps.',
  },
];

export function HowItWorksPage() {
  return (
    <PublicLayout>
      <section className="border-b border-line bg-surface py-12 md:py-16">
        <ContentContainer className="max-w-3xl space-y-4">
          <h1 className="gp-display">How GlobalPath works</h1>
          <p className="text-base text-ink-secondary md:text-lg">
            Clear steps from early research to organized readiness — with source transparency at
            every point.
          </p>
        </ContentContainer>
      </section>

      <section className="py-12">
        <ContentContainer className="space-y-8">
          <div className="space-y-4">
            {WORKFLOW.map((item) => (
              <Card key={item.n} padding="md" className="flex items-start gap-4">
                <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-[var(--gp-radius-full)] bg-brand-900 text-sm font-bold text-white">
                  {item.n}
                </span>
                <div className="space-y-1">
                  <h2 className="gp-h3">{item.title}</h2>
                  <p className="text-sm text-ink-secondary">{item.body}</p>
                </div>
              </Card>
            ))}
          </div>

          <div className="space-y-3">
            <h2 className="gp-h2">Understanding our reliability labels</h2>
            <div className="flex flex-wrap gap-2">
              <StatusBadge status="official_source" />
              <StatusBadge status="verified" />
              <StatusBadge status="estimate" />
              <StatusBadge status="student_experience" />
              <StatusBadge status="needs_review" />
            </div>
            <InlineAlert tone="info" title="No fake verification badges">
              Database constraints enforce that a source cannot be marked verified unless an
              authorized reviewer records both their identity and last-checked date.
            </InlineAlert>
          </div>

          <div className="flex flex-wrap gap-3">
            <Link to="/sign-up">
              <Button>Create free account</Button>
            </Link>
            <Link to="/features">
              <Button variant="secondary">Explore features</Button>
            </Link>
          </div>
        </ContentContainer>
      </section>
    </PublicLayout>
  );
}
