import { useState, type FormEvent } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { ApiError } from '../services/apiClient';
import { resetPassword } from '../services/authApi';
import { PublicLayout } from '../components/layout';
import { Button, Card, InlineAlert, PasswordInput } from '../components/ui';

export function ResetPasswordPage() {
  const [params] = useSearchParams();
  const token = params.get('token') || '';

  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [doneMessage, setDoneMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setError(null);

    if (!token) {
      setError('This reset link is missing a token. Request a new password reset email.');
      return;
    }
    if (newPassword.length < 10 || !/[A-Za-z]/.test(newPassword) || !/\d/.test(newPassword)) {
      setError('Use at least 10 characters with at least one letter and one number.');
      return;
    }
    if (newPassword !== confirmPassword) {
      setError('Passwords do not match.');
      return;
    }

    setSubmitting(true);
    try {
      const res = await resetPassword(token, newPassword);
      setDoneMessage(res.message);
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
      } else {
        setError('Could not reset password. Please try again.');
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
            <h1 className="text-2xl font-bold text-brand-900">Choose a new password</h1>
            <p className="text-sm text-ink-secondary">
              Updating your password signs out all existing sessions for security.
            </p>
          </div>

          {doneMessage ? (
            <div className="space-y-4">
              <InlineAlert tone="success" title="Password updated">
                {doneMessage}
              </InlineAlert>
              <Link to="/sign-in" className="block">
                <Button fullWidth>Sign in with new password</Button>
              </Link>
            </div>
          ) : (
            <form onSubmit={handleSubmit} noValidate className="space-y-4">
              {error && <InlineAlert tone="danger">{error}</InlineAlert>}
              <PasswordInput
                label="New password"
                required
                autoComplete="new-password"
                value={newPassword}
                onChange={(e) => setNewPassword(e.target.value)}
                hint="Minimum 10 characters, including a letter and a number."
              />
              <PasswordInput
                label="Confirm new password"
                required
                autoComplete="new-password"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
              />
              <Button type="submit" fullWidth loading={submitting}>
                Update password
              </Button>
            </form>
          )}
        </Card>
      </div>
    </PublicLayout>
  );
}
