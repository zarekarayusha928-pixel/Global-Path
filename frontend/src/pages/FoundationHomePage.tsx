import { Link } from 'react-router-dom';
import { ArrowRight, CheckCircle2, FileCheck2, Palette, ShieldCheck } from 'lucide-react';
import { ContentContainer, PublicLayout } from '../components/layout';
import { Button, Card, CardBody, InlineAlert, StatusBadge } from '../components/ui';
import { SystemStatusCheck } from '../components/SystemStatusCheck';

/**
 * Honest UI Foundation landing page (Phase 04 Design System only).
 * Business modules, real university catalogs, and authentication are NOT implemented yet.
 */
export function FoundationHomePage() {
  return (
    <PublicLayout>
      <section className="border-b border-line bg-surface py-12 md:py-20">
        <ContentContainer className="space-y-6">
          <div className="flex flex-wrap items-center gap-2">
            <StatusBadge status="in_progress" labelOverride="UI foundation phase" />
            <span className="text-xs text-ink-secondary">
              Free study-abroad planning platform — design system baseline
            </span>
          </div>

          <h1 className="gp-display max-w-3xl">
            Clear, honest study-abroad planning — built on official sources.
          </h1>

          <p className="gp-reading text-base text-ink-secondary md:text-lg">
            GlobalPath helps students understand realistic costs, proof-of-funds rules, exams,
            scholarships, applications, and visa readiness without paywalls, commission bias, or
            guarantees.
          </p>

          <div className="flex flex-wrap gap-3 pt-2">
            <Link to="/design-system">
              <Button size="lg" rightIcon={<ArrowRight className="h-4 w-4" />}>
                Open design system showcase
              </Button>
            </Link>
            <Link to="/dashboard">
              <Button variant="secondary" size="lg">
                Preview workspace shell
              </Button>
            </Link>
          </div>
        </ContentContainer>
      </section>

      <section className="py-10 md:py-16">
        <ContentContainer className="space-y-8">
          <InlineAlert tone="info" title="Design system build — features not connected yet">
            This repository currently implements the GlobalPath visual design system, reusable
            accessible components, and responsive navigation shells. Backend APIs, PostgreSQL data,
            authentication, university discovery, and AI guidance are scheduled in later phases —
            no fake university data or simulated admissions claims are shown here.
          </InlineAlert>

          <div className="grid gap-4 md:grid-cols-3 md:gap-6">
            <Card padding="md" className="space-y-2.5">
              <Palette className="h-6 w-6 text-brand-700" aria-hidden="true" />
              <h2 className="gp-h3">Documented tokens</h2>
              <p className="text-sm text-ink-secondary">
                Calm navy & teal palette, Inter typography, 4 px spacing scale, subtle borders, and
                light-mode-first surfaces matching the design specification.
              </p>
            </Card>
            <Card padding="md" className="space-y-2.5">
              <ShieldCheck className="h-6 w-6 text-success" aria-hidden="true" />
              <h2 className="gp-h3">Trust-first components</h2>
              <p className="text-sm text-ink-secondary">
                Standardized provenance badges, stale-data alerts, and icon+text status indicators
                so reliability is always visible and never relies on color alone.
              </p>
            </Card>
            <Card padding="md" className="space-y-2.5">
              <FileCheck2 className="h-6 w-6 text-info" aria-hidden="true" />
              <h2 className="gp-h3">Accessible & responsive</h2>
              <p className="text-sm text-ink-secondary">
                Built for small mobile through wide desktop with keyboard focus styles, labeled
                inputs, touch targets, reduced-motion support, and clean empty/error states.
              </p>
            </Card>
          </div>

          <SystemStatusCheck />

          <Card>
            <CardBody className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
              <div className="space-y-1">
                <p className="flex items-center gap-2 text-sm font-semibold text-brand-900">
                  <CheckCircle2 className="h-4 w-4 text-success" aria-hidden="true" />
                  <span>Verified non-negotiable product rules</span>
                </p>
                <p className="text-sm text-ink-secondary">
                  Core student features remain free. No guaranteed admission or visa claims. Source
                  links and last-checked dates appear on changing facts.
                </p>
              </div>
              <Link to="/design-system" className="shrink-0">
                <Button variant="secondary" size="sm">
                  Inspect components
                </Button>
              </Link>
            </CardBody>
          </Card>
        </ContentContainer>
      </section>
    </PublicLayout>
  );
}
