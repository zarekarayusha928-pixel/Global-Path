import { useState, type FormEvent } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { ApiError } from '../services/apiClient';
import { PublicLayout } from '../components/layout';
import { Button, Card, Checkbox, InlineAlert, PasswordInput, TextInput } from '../components/ui';

export function RegisterPage() {
  const navigate = useNavigate();
  const { signUp } = useAuth();

  const [fullName, setFullName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [ageConfirmed, setAgeConfirmed] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [fieldErrors, setFieldErrors] = useState<Record<string, string>>({});
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    setFieldErrors({});

    const localErrors: Record<string, string> = {};
    if (!fullName.trim()) localErrors.full_name = 'Enter your name.';
    if (!email.trim()) localErrors.email = 'Enter a valid email address.';
    if (password.length < 10 || !/[A-Za-z]/.test(password) || !/\d/.test(password)) {
      localErrors.password =
        'Use at least 10 characters with at least one letter and one number.';
    }
    if (!ageConfirmed) {
      localErrors.age_confirmed_18_plus =
        'Confirm you are 18 or older to create a free account.';
    }
    if (Object.keys(localErrors).length > 0) {
      setFieldErrors(localErrors);
      return;
    }

    setSubmitting(true);
    try {
      await signUp({
        full_name: fullName.trim(),
        email: email.trim(),
        password,
        age_confirmed_18_plus: ageConfirmed,
      });
      navigate('/profile/setup', { replace: true });
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
        if (err.fieldErrors) setFieldErrors(err.fieldErrors);
      } else {
        setError('We could not create your account right now. Please try again.');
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
            <h1 className="text-2xl font-bold text-brand-900">Create your free account</h1>
            <p className="text-sm text-ink-secondary">
              Free core planning tools, private by default, with zero commission bias.
            </p>
          </div>

          {error && <InlineAlert tone="danger" title="Could not register">{error}</InlineAlert>}

          <form onSubmit={handleSubmit} noValidate className="space-y-4">
            <TextInput
              label="Full name"
              required
              autoComplete="name"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              error={fieldErrors.full_name}
              placeholder="Aarav Sharma"
            />
            <TextInput
              label="Email address"
              type="email"
              required
              autoComplete="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              error={fieldErrors.email}
              placeholder="you@example.com"
            />
            <PasswordInput
              label="Password"
              required
              autoComplete="new-password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              hint="Minimum 10 characters, including a letter and a number."
              error={fieldErrors.password}
            />

            <div className="space-y-1">
              <Checkbox
                label="I confirm that I am 18 years or older"
                description="MVP accounts are currently for learners aged 18+."
                checked={ageConfirmed}
                onChange={(e) => setAgeConfirmed(e.target.checked)}
              />
              {fieldErrors.age_confirmed_18_plus && (
                <p role="alert" className="text-xs font-medium text-danger">
                  {fieldErrors.age_confirmed_18_plus}
                </p>
              )}
            </div>

            <Button type="submit" fullWidth loading={submitting}>
              Create free account
            </Button>
          </form>

          <p className="text-center text-xs text-ink-secondary">
            Already have an account?{' '}
            <Link to="/sign-in" className="font-semibold text-brand-700 hover:underline">
              Sign in
            </Link>
          </p>
        </Card>
      </div>
    </PublicLayout>
  );
}
