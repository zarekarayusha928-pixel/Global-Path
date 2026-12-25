import { Link } from 'react-router-dom';
import { BrandMark } from './PublicHeader';
import { ContentContainer } from './ContentContainer';

export function Footer() {
  return (
    <footer className="mt-auto border-t border-line bg-surface">
      <ContentContainer className="py-10">
        <div className="grid gap-8 md:grid-cols-3">
          <div className="space-y-3">
            <BrandMark />
            <p className="max-w-xs text-sm text-ink-secondary">
              Free, transparent study-abroad planning grounded in official sources. Built to help
              students decide realistically — never with guarantees or commission bias.
            </p>
          </div>

          <div className="space-y-2.5 text-sm">
            <p className="font-semibold text-brand-900">Platform</p>
            <ul className="space-y-2 text-ink-secondary">
              <li>
                <Link to="/about" className="hover:text-brand-700 hover:underline">
                  About GlobalPath
                </Link>
              </li>
              <li>
                <Link to="/how-it-works" className="hover:text-brand-700 hover:underline">
                  How it works
                </Link>
              </li>
              <li>
                <Link to="/features" className="hover:text-brand-700 hover:underline">
                  Features & roadmap
                </Link>
              </li>
              <li>
                <Link to="/contact" className="hover:text-brand-700 hover:underline">
                  Contact & feedback
                </Link>
              </li>
              <li>
                <Link to="/design-system" className="hover:text-brand-700 hover:underline">
                  Design system showcase
                </Link>
              </li>
            </ul>
          </div>

          <div className="space-y-2.5 text-sm">
            <p className="font-semibold text-brand-900">Trust & policies</p>
            <ul className="space-y-2 text-ink-secondary">
              <li>
                <Link to="/sources-policy" className="hover:text-brand-700 hover:underline">
                  Source verification policy
                </Link>
              </li>
              <li>
                <Link to="/privacy" className="hover:text-brand-700 hover:underline">
                  Privacy policy
                </Link>
              </li>
              <li>
                <Link to="/terms" className="hover:text-brand-700 hover:underline">
                  Terms of use
                </Link>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-8 border-t border-line pt-6 text-xs leading-relaxed text-ink-secondary">
          <p>
            <strong>Source disclaimer:</strong> GlobalPath provides informational guidance only.
            Fees, entry rules, scholarships, and visa requirements change regularly — always confirm
            details on the linked official university or government website. GlobalPath never
            guarantees admission, scholarships, employment, or visa approval.
          </p>
        </div>
      </ContentContainer>
    </footer>
  );
}
