import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { AuthProvider } from '../context/AuthContext';
import { ToastProvider } from '../components/ui';
import { RegisterPage } from '../pages/RegisterPage';
import { ForgotPasswordPage } from '../pages/ForgotPasswordPage';
import { apiRequest, setCsrfToken } from '../services/apiClient';

function renderWithProviders(ui: React.ReactElement) {
  return render(
    <ToastProvider>
      <AuthProvider>
        <MemoryRouter>{ui}</MemoryRouter>
      </AuthProvider>
    </ToastProvider>,
  );
}

describe('Phase 07 auth & profile frontend', () => {
  afterEach(() => {
    vi.restoreAllMocks();
    setCsrfToken(null);
  });

  it('validates password strength and 18+ gate on registration form', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify({ error: { code: 'HTTP_401', message: 'Auth required' } }), {
        status: 401,
        headers: { 'content-type': 'application/json' },
      }),
    );

    renderWithProviders(<RegisterPage />);

    fireEvent.change(screen.getByLabelText(/Full name/i), { target: { value: 'Aarav' } });
    fireEvent.change(screen.getByLabelText(/Email address/i), {
      target: { value: 'aarav@example.com' },
    });
    fireEvent.change(screen.getByLabelText(/^Password/i), { target: { value: 'short' } });
    fireEvent.click(
      screen.getAllByRole('button', { name: /Create free account/i }).find(
        (el) => el.getAttribute('type') === 'submit',
      )!,
    );

    expect(
      await screen.findByText(/Use at least 10 characters with at least one letter/i),
    ).toBeInTheDocument();
    expect(screen.getByText(/Confirm you are 18 or older/i)).toBeInTheDocument();
  });

  it('shows non-enumerating success state on forgot password submit', async () => {
    vi.spyOn(globalThis, 'fetch')
      .mockResolvedValueOnce(
        new Response(JSON.stringify({ error: { code: 'HTTP_401', message: 'Auth required' } }), {
          status: 401,
          headers: { 'content-type': 'application/json' },
        }),
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            message: 'If an account exists for that email, we sent a password reset link.',
          }),
          { status: 200, headers: { 'content-type': 'application/json' } },
        ),
      );

    renderWithProviders(<ForgotPasswordPage />);

    fireEvent.change(screen.getByLabelText(/Email address/i), {
      target: { value: 'someone@example.com' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Send reset link/i }));

    await waitFor(() => {
      expect(
        screen.getByText(/If an account exists for that email, we sent a password reset link/i),
      ).toBeInTheDocument();
    });
  });

  it('attaches X-CSRF-Token header from memory on mutating requests', async () => {
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify({ message: 'ok' }), {
        status: 200,
        headers: { 'content-type': 'application/json' },
      }),
    );

    setCsrfToken('csrf_test_token_value');
    await apiRequest('/auth/logout', { method: 'POST' });

    const [, init] = fetchMock.mock.calls[0];
    expect((init?.headers as Record<string, string>)['X-CSRF-Token']).toBe('csrf_test_token_value');
  });
});
