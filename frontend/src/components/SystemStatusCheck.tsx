import { useCallback, useState } from 'react';
import { CheckCircle2, RefreshCw, Server, XCircle } from 'lucide-react';
import { fetchApiHealth, type HealthStatus } from '../services/healthApi';
import { ApiError, API_BASE_URL } from '../services/apiClient';
import { Button, Card, CardBody } from './ui';

/**
 * Real diagnostic check calling GET /api/v1/health on demand (no fake mocked status).
 */
export function SystemStatusCheck() {
  const [state, setState] = useState<'idle' | 'loading' | 'ok' | 'error'>('idle');
  const [health, setHealth] = useState<HealthStatus | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const runCheck = useCallback(async () => {
    setState('loading');
    setErrorMsg(null);
    try {
      const result = await fetchApiHealth();
      setHealth(result);
      setState('ok');
    } catch (err) {
      setHealth(null);
      setErrorMsg(
        err instanceof ApiError
          ? err.message
          : 'Unable to reach the GlobalPath backend API.',
      );
      setState('error');
    }
  }, []);

  return (
    <Card>
      <CardBody className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div className="space-y-1.5">
          <div className="flex flex-wrap items-center gap-2">
            <Server className="h-4 w-4 text-brand-700" aria-hidden="true" />
            <p className="text-sm font-semibold text-brand-900">Backend API connection check</p>
            {state === 'ok' && (
              <span className="inline-flex items-center gap-1 rounded-[var(--gp-radius-full)] border border-success-border bg-success-bg px-2.5 py-0.5 text-xs font-medium text-success">
                <CheckCircle2 className="h-3.5 w-3.5" aria-hidden="true" />
                API reachable
              </span>
            )}
            {state === 'error' && (
              <span className="inline-flex items-center gap-1 rounded-[var(--gp-radius-full)] border border-danger-border bg-danger-bg px-2.5 py-0.5 text-xs font-medium text-danger">
                <XCircle className="h-3.5 w-3.5" aria-hidden="true" />
                API unreachable
              </span>
            )}
          </div>
          <p className="text-xs text-ink-secondary">
            Endpoint: <code>{API_BASE_URL}/health</code>
            {state === 'ok' && health ? ` · ${health.service} (${health.environment})` : ''}
            {state === 'error' && errorMsg ? ` · ${errorMsg}` : ''}
          </p>
        </div>
        <Button
          variant="secondary"
          size="sm"
          loading={state === 'loading'}
          leftIcon={<RefreshCw className="h-4 w-4" />}
          onClick={runCheck}
        >
          Test API connection
        </Button>
      </CardBody>
    </Card>
  );
}
