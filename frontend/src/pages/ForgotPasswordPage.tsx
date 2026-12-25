import { useState, type FormEvent } from 'react';
import { Link } from 'react-router-dom';
import { ApiError } from '../services/apiClient';
import { requestPasswordReset } from '../services/authApi';
import { PublicLayout } from '../components/layout';
import { Button, Card, InlineAlert, TextInput } from '../components/ui';

export function ForgotPasswordPage() {
  const [email, setEmail] = useState('');
  const [submittedMessage, setSubmittedMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    if (!email.trim()) {
      setError('Enter the email address linked to your account.');
      return;
    }

    setSubmitting(true);
    try {
      const res = await requestPasswordReset(email.trim());
      setSubmittedMessage(res.message);
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
      } else {
        setError('Unable to send reset request right now. Please try again.');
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
            <h1 className="text-2xl font-bold text-brand-900">Reset your password</h1>
            <p className="text-sm text-ink-secondary">
              Enter your email address and we&apos;ll send a single-use reset link if an account
              exists.
            </p>
          </div>

          {submittedMessage ? (
            <InlineAlert tone="success" title="Check your email">
              {submittedMessage}
            </InlineAlert>
          ) : (
            <form onSubmit={handleSubmit} noValidate className="space-y-4">
              {error && <InlineAlert tone="danger">{error}</InlineAlert>}
              <TextInput
                label="Email address"
                type="email"
                required
                autoComplete="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
              />
              <Button type="submit" fullWidth loading={submitting}>
                Send reset link
              </Button>
            </form>
          )}

          <p className="text-center text-xs text-ink-secondary">
            Remembered your password?{' '}
            <Link to="/sign-in" className="font-semibold text-brand-700 hover:underline">
              Back to sign in
            </Link>
          </p>
        </Card>
      </div>
    </PublicLayout>
  );
}
