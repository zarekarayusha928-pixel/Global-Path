import { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { ApiError } from '../services/apiClient';
import { verifyEmail } from '../services/authApi';
import { useAuth } from '../context/AuthContext';
import { PublicLayout } from '../components/layout';
import { Button, Card, InlineAlert, Skeleton } from '../components/ui';

export function VerifyEmailPage() {
  const [params] = useSearchParams();
  const token = params.get('token') || '';
  const { refreshSession } = useAuth();

  const [status, setStatus] = useState<'loading' | 'success' | 'error'>(
    token ? 'loading' : 'error',
  );
  const [message, setMessage] = useState<string>(
    token ? '' : 'This verification link is missing a token.',
  );

  useEffect(() => {
    if (!token) return;
    let cancelled = false;
    verifyEmail(token)
      .then((res) => {
        if (cancelled) return;
        setStatus('success');
        setMessage(res.message);
        void refreshSession();
      })
      .catch((err) => {
        if (cancelled) return;
        setStatus('error');
        setMessage(
          err instanceof ApiError
            ? err.message
            : 'This verification link could not be processed.',
        );
      });
    return () => {
      cancelled = true;
    };
  }, [token, refreshSession]);

  return (
    <PublicLayout>
      <div className="mx-auto max-w-md py-10 px-4">
        <Card className="space-y-5 p-6 sm:p-8">
          <h1 className="text-center text-2xl font-bold text-brand-900">Email verification</h1>

          {status === 'loading' && (
            <div className="space-y-3" aria-busy="true">
              <Skeleton className="h-5 w-3/4 mx-auto" />
              <Skeleton className="h-10 w-full" />
            </div>
          )}

          {status === 'success' && (
            <>
              <InlineAlert tone="success" title="Verified">
                {message}
              </InlineAlert>
              <Link to="/profile" className="block">
                <Button fullWidth>Go to my profile</Button>
              </Link>
            </>
          )}

          {status === 'error' && (
            <>
              <InlineAlert tone="danger" title="Verification failed">
                {message}
              </InlineAlert>
              <Link to="/sign-in" className="block">
                <Button variant="secondary" fullWidth>
                  Return to sign in
                </Button>
              </Link>
            </>
          )}
        </Card>
      </div>
    </PublicLayout>
  );
}
