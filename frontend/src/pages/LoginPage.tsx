import { useState, type FormEvent } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { ApiError } from '../services/apiClient';
import { PublicLayout } from '../components/layout';
import { Button, Card, InlineAlert, PasswordInput, TextInput } from '../components/ui';

function safeNextPath(raw: string | null): string {
  if (!raw || !raw.startsWith('/') || raw.startsWith('//')) return '/profile';
  return raw;
}

export function LoginPage() {
  const navigate = useNavigate();
  const [params] = useSearchParams();
  const { signIn } = useAuth();

  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    if (!email.trim() || !password) {
      setError('Enter both your email address and password.');
      return;
    }

    setSubmitting(true);
    try {
      const signedInUser = await signIn({ email: email.trim(), password });
      const requested = safeNextPath(params.get('next'));
      if (!signedInUser.onboarding_completed && requested === '/profile') {
        navigate('/profile/setup', { replace: true });
      } else {
        navigate(requested, { replace: true });
      }
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
      } else {
        setError('We could not sign you in. Please try again.');
      }
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <PublicLayout>
      <div className="mx-auto max-w-md py-10 px-4">
        <Card className="space-y-6 p-6 sm:p-8">
          <div className="space-y-2 text-center">
            <h1 className="text-2xl font-bold text-brand-900">Sign in to GlobalPath</h1>
            <p className="text-sm text-ink-secondary">
              Access your private study-abroad profile, goals, and saved plans.
            </p>
          </div>

          {error && <InlineAlert tone="danger" title="Sign-in failed">{error}</InlineAlert>}

          <form onSubmit={handleSubmit} noValidate className="space-y-4">
            <TextInput
              label="Email address"
              type="email"
              required
              autoComplete="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
            <div className="space-y-1">
              <PasswordInput
                label="Password"
                required
                autoComplete="current-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
              <div className="flex justify-end">
                <Link
                  to="/forgot-password"
                  className="text-xs font-medium text-brand-700 hover:underline"
                >
                  Forgot password?
                </Link>
              </div>
            </div>

            <Button type="submit" fullWidth loading={submitting}>
              Sign in
            </Button>
          </form>

          <p className="text-center text-xs text-ink-secondary">
            New to GlobalPath?{' '}
            <Link to="/sign-up" className="font-semibold text-brand-700 hover:underline">
              Create free account
            </Link>
          </p>
        </Card>
      </div>
    </PublicLayout>
  );
}
