import { Link } from 'react-router-dom';
import { CheckCircle2, Globe2, Lock, Scale } from 'lucide-react';
import { ContentContainer, PublicLayout } from '../components/layout';
import { Button, Card } from '../components/ui';

const COMMITMENTS = [
  {
    icon: <Scale className="h-5 w-5 text-brand-700" aria-hidden="true" />,
    title: 'Zero commission bias',
    description:
      'Recommendations and guides are never paid placements or ranked by institutional commissions.',
  },
  {
    icon: <Lock className="h-5 w-5 text-teal-700" aria-hidden="true" />,
    title: 'Privacy & safety first',
    description:
      'Student records default to private. We never request banking passwords, OTPs, or online banking logins.',
  },
  {
    icon: <CheckCircle2 className="h-5 w-5 text-success" aria-hidden="true" />,
    title: 'Honest data boundaries',
    description:
      'Unverified or outdated items carry clear review warnings instead of masquerading as confirmed policy.',
  },
  {
    icon: <Globe2 className="h-5 w-5 text-info" aria-hidden="true" />,
    title: 'Focused initial coverage',
    description:
      'Built initially for students in India exploring Germany, UK, Canada, USA, Australia, and Ireland.',
  },
];

export function AboutPage() {
  return (
    <PublicLayout>
      <section className="border-b border-line bg-surface py-12 md:py-16">
        <ContentContainer className="max-w-3xl space-y-4">
          <h1 className="gp-display">About GlobalPath</h1>
          <p className="text-base text-ink-secondary md:text-lg">
            Every student exploring higher education abroad deserves honest, transparent,
            source-cited, and financially realistic guidance — free from paywalls, aggressive sales
            funnels, and misleading guarantees.
          </p>
        </ContentContainer>
      </section>

      <section className="py-12">
        <ContentContainer className="space-y-8">
          <div className="grid gap-4 md:grid-cols-2">
            {COMMITMENTS.map((item) => (
              <Card key={item.title} padding="md" className="space-y-2">
                {item.icon}
                <h2 className="gp-h3">{item.title}</h2>
                <p className="text-sm text-ink-secondary">{item.description}</p>
              </Card>
            ))}
          </div>

          <Card padding="md" className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
            <div className="space-y-1">
              <h2 className="gp-h3">Questions or spot something inaccurate?</h2>
              <p className="text-sm text-ink-secondary">
                Share feedback directly with the team to help improve source clarity.
              </p>
            </div>
            <Link to="/contact">
              <Button variant="secondary">Contact & feedback</Button>
            </Link>
          </Card>
        </ContentContainer>
      </section>
    </PublicLayout>
  );
}
