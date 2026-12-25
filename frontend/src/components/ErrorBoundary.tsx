import { Component, type ErrorInfo, type ReactNode } from 'react';
import { Button, ErrorState } from './ui';

interface ErrorBoundaryProps {
  children: ReactNode;
}

interface ErrorBoundaryState {
  hasError: boolean;
}

/**
 * Top-level React error boundary preventing blank screens on unexpected UI errors.
 * Never exposes raw stack traces or sensitive runtime details to students.
 */
export class ErrorBoundary extends Component<ErrorBoundaryProps, ErrorBoundaryState> {
  state: ErrorBoundaryState = { hasError: false };

  static getDerivedStateFromError(): ErrorBoundaryState {
    return { hasError: true };
  }

  componentDidCatch(_error: Error, _info: ErrorInfo) {
    // Hook for future sanitized error reporting (no PII or secrets).
  }

  handleReload = () => {
    window.location.reload();
  };

  render() {
    if (this.state.hasError) {
      return (
        <main className="flex min-h-screen items-center justify-center bg-canvas px-4 py-12">
          <div className="w-full max-w-lg">
            <ErrorState
              title="Something went wrong"
              description="An unexpected display error occurred. Reload the page to continue."
              onRetry={this.handleReload}
              retryLabel="Reload page"
            />
            <div className="mt-4 text-center">
              <Button
                variant="tertiary"
                size="sm"
                onClick={() => {
                  window.location.href = '/';
                }}
              >
                Go back home
              </Button>
            </div>
          </div>
        </main>
      );
    }
    return this.props.children;
  }
}
