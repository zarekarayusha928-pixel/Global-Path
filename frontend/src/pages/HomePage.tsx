import { Link } from 'react-router-dom';
import {
  ArrowRight,
  Award,
  BookOpenCheck,
  Calculator,
  CheckCircle2,
  ClipboardCheck,
  Compass,
  FileCheck2,
  GraduationCap,
  ShieldCheck,
  Users,
} from 'lucide-react';
import { ContentContainer, PublicLayout } from '../components/layout';
import { Button, Card, CardBody, StatusBadge } from '../components/ui';
import { SystemStatusCheck } from '../components/SystemStatusCheck';

const STEPS = [
  {
    step: '01',
    title: 'Create your private profile',
    description:
      'Add your education level, goals, preferred countries, and approximate budget — everything stays private by default.',
  },
  {
    step: '02',
    title: 'Compare sourced options',
    description:
      'Check universities, scholarships, exams, and visa portals linked directly to official government and university websites.',
  },
  {
    step: '03',
    title: 'Plan realistic finances',
    description:
      'Separate legal proof-of-funds minimums from realistic living and upfront costs in clear currency codes.',
  },
  {
    step: '04',
    title: 'Track deadlines calmly',
    description:
      'Keep SOPs, LORs, prerequisites, and checklists organized in one free workspace without spreadsheet chaos.',
  },
];

const FAQS = [
  {
    q: 'Is GlobalPath really free for students?',
    a: 'Yes. Core student-facing planning features are free with no paywalls, subscription gates, or commission-ranked recommendations.',
  },
  {
    q: 'Does GlobalPath guarantee admission, scholarships, or visas?',
    a: 'No. No platform can guarantee admissions or immigration outcomes. GlobalPath helps you plan realistically using transparent official sources.',
  },
  {
    q: 'Will my academic records or budget be shared with mentors or agencies?',
    a: 'Never by default. All academic, budget, application, and document records are private unless you explicitly opt in.',
  },
  {
    q: 'Where do official rules and requirements come from?',
    a: 'Every changing rule is linked directly to primary government immigration agencies, official exam boards, or university websites with review dates.',
  },
];

export function HomePage() {
  return (
    <PublicLayout>
      {/* Hero */}
      <section className="border-b border-line bg-surface py-12 md:py-20">
        <ContentContainer className="space-y-6">
          <div className="flex flex-wrap items-center gap-2">
            <StatusBadge status="official_source" labelOverride="Free & zero commission" />
            <span className="text-xs text-ink-secondary">
              Built for students planning higher education abroad
            </span>
          </div>

          <h1 className="gp-display max-w-3xl">
            Honest, source-cited study-abroad planning — completely free.
          </h1>

          <p className="gp-reading text-base text-ink-secondary md:text-lg">
            Plan realistic budgets, understand official proof-of-funds rules, organize exams and
            deadlines, and keep personal records private — without paywalls, spam leads, or fake
            guarantees.
          </p>

          <div className="flex flex-wrap gap-3 pt-2">
            <Link to="/sign-up">
              <Button size="lg" rightIcon={<ArrowRight className="h-4 w-4" />}>
                Create free account
              </Button>
            </Link>
            <Link to="/how-it-works">
              <Button variant="secondary" size="lg">
                How it works
              </Button>
            </Link>
          </div>
        </ContentContainer>
      </section>

      {/* 4-Step Process */}
      <section className="py-12 md:py-16">
        <ContentContainer className="space-y-8">
          <div className="max-w-2xl space-y-2">
            <h2 className="gp-h2">How GlobalPath helps you plan</h2>
            <p className="text-sm text-ink-secondary md:text-base">
              A calm, step-by-step workspace built around clarity rather than pressure.
            </p>
          </div>
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {STEPS.map((item) => (
              <Card key={item.step} padding="md" className="space-y-2.5">
                <span className="text-xs font-bold tracking-wider text-teal-700">{item.step}</span>
                <h3 className="gp-h3">{item.title}</h3>
                <p className="text-sm text-ink-secondary">{item.description}</p>
              </Card>
            ))}
          </div>
        </ContentContainer>
      </section>

      {/* Core Modules Preview */}
      <section className="border-y border-line bg-surface py-12 md:py-16">
        <ContentContainer className="space-y-8">
          <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
            <div className="max-w-2xl space-y-2">
              <h2 className="gp-h2">Everything in one structured platform</h2>
              <p className="text-sm text-ink-secondary">
                Core authentication, profile privacy, and dashboard are live now; discovery and
                planning modules roll out transparently phase by phase.
              </p>
            </div>
            <Link to="/features">
              <Button variant="secondary" size="sm">
                See module availability
              </Button>
            </Link>
          </div>

          <div className="grid gap-4 md:grid-cols-3">
            {[
              {
                icon: <GraduationCap className="h-5 w-5 text-brand-700" aria-hidden="true" />,
                title: 'University & Course Finder',
                desc: 'Compare courses, intakes, tuition, and sourced entry requirements without commission bias.',
              },
              {
                icon: <Calculator className="h-5 w-5 text-teal-700" aria-hidden="true" />,
                title: 'Financial & Proof-of-Funds Planner',
                desc: 'Keep official legal minimums separate from personal estimates and hidden upfront costs.',
              },
              {
                icon: <Award className="h-5 w-5 text-brand-700" aria-hidden="true" />,
                title: 'Potential Scholarship Matching',
                desc: 'See rule-by-rule eligibility hints linked directly to official scholarship portals.',
              },
              {
                icon: <BookOpenCheck className="h-5 w-5 text-info" aria-hidden="true" />,
                title: 'Exam Guidance',
                desc: 'Track English and admission exams with section-score context and official links.',
              },
              {
                icon: <ClipboardCheck className="h-5 w-5 text-brand-700" aria-hidden="true" />,
                title: 'Applications & Visa Checklists',
                desc: 'Track SOPs, LORs, deadlines, and lead-time-ordered country visa checklists privately.',
              },
              {
                icon: <Users className="h-5 w-5 text-teal-700" aria-hidden="true" />,
                title: 'Peer Mentorship (Opt-In)',
                desc: 'Connect with verified peers sharing lived experience clearly labeled as personal guidance.',
              },
            ].map((mod) => (
              <Card key={mod.title} padding="md" className="space-y-2">
                {mod.icon}
                <h3 className="gp-h3">{mod.title}</h3>
                <p className="text-sm text-ink-secondary">{mod.desc}</p>
              </Card>
            ))}
          </div>
        </ContentContainer>
      </section>

      {/* Trust & Data Reliability Taxonomy */}
      <section className="py-12 md:py-16">
        <ContentContainer className="space-y-6">
          <div className="max-w-2xl space-y-2">
            <h2 className="gp-h2">Every claim carries a reliability label</h2>
            <p className="text-sm text-ink-secondary">
              So you always know what comes from an official authority versus an estimate or peer
              story.
            </p>
          </div>
          <div className="flex flex-wrap gap-2.5">
            <StatusBadge status="official_source" />
            <StatusBadge status="verified" />
            <StatusBadge status="estimate" />
            <StatusBadge status="student_experience" />
            <StatusBadge status="needs_review" />
          </div>
          <div className="grid gap-4 pt-2 md:grid-cols-3">
            <Card padding="md" className="flex items-start gap-3">
              <ShieldCheck className="mt-0.5 h-5 w-5 shrink-0 text-success" aria-hidden="true" />
              <div className="space-y-1 text-sm">
                <p className="font-semibold text-brand-900">Private by default</p>
                <p className="text-ink-secondary">
                  Academic records, budgets, and plans stay hidden unless you choose to share.
                </p>
              </div>
            </Card>
            <Card padding="md" className="flex items-start gap-3">
              <FileCheck2 className="mt-0.5 h-5 w-5 shrink-0 text-info" aria-hidden="true" />
              <div className="space-y-1 text-sm">
                <p className="font-semibold text-brand-900">Zero fabricated facts</p>
                <p className="text-ink-secondary">
                  Unverified fees or deadlines are labeled honestly or linked to official portals.
                </p>
              </div>
            </Card>
            <Card padding="md" className="flex items-start gap-3">
              <Compass className="mt-0.5 h-5 w-5 shrink-0 text-teal-700" aria-hidden="true" />
              <div className="space-y-1 text-sm">
                <p className="font-semibold text-brand-900">No outcome guarantees</p>
                <p className="text-ink-secondary">
                  Guidance supports informed decisions — never fake admission or visa odds.
                </p>
              </div>
            </Card>
          </div>
        </ContentContainer>
      </section>

      {/* FAQ */}
      <section className="border-t border-line bg-surface py-12 md:py-16">
        <ContentContainer className="space-y-6">
          <h2 className="gp-h2">Frequently asked questions</h2>
          <div className="grid gap-4 md:grid-cols-2">
            {FAQS.map((faq) => (
              <Card key={faq.q} padding="md" className="space-y-1.5">
                <h3 className="text-sm font-semibold text-brand-900">{faq.q}</h3>
                <p className="text-sm text-ink-secondary">{faq.a}</p>
              </Card>
            ))}
          </div>

          <Card>
            <CardBody className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
              <div className="space-y-1">
                <p className="flex items-center gap-2 text-sm font-semibold text-brand-900">
                  <CheckCircle2 className="h-4 w-4 text-success" aria-hidden="true" />
                  Ready to set up your free profile?
                </p>
                <p className="text-sm text-ink-secondary">
                  Takes less than two minutes — skip optional fields anytime.
                </p>
              </div>
              <div className="flex flex-wrap gap-2">
                <Link to="/sign-up">
                  <Button size="sm">Create free account</Button>
                </Link>
                <Link to="/contact">
                  <Button variant="secondary" size="sm">
                    Send feedback
                  </Button>
                </Link>
              </div>
            </CardBody>
          </Card>

          <SystemStatusCheck />
        </ContentContainer>
      </section>
    </PublicLayout>
  );
}
