import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { AuthProvider } from '../context/AuthContext';
import { ToastProvider } from '../components/ui';
import { ContactPage } from '../pages/ContactPage';
import { DashboardPage } from '../pages/DashboardPage';
import { HomePage } from '../pages/HomePage';

function renderApp(ui: React.ReactElement) {
  return render(
    <ToastProvider>
      <AuthProvider>
        <MemoryRouter>{ui}</MemoryRouter>
      </AuthProvider>
    </ToastProvider>,
  );
}

describe('Phase 08 public website & dashboard', () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('renders honest HomePage with reliability badges and CTAs', () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify({ error: { code: 'HTTP_401', message: 'Auth required' } }), {
        status: 401,
        headers: { 'content-type': 'application/json' },
      }),
    );

    renderApp(<HomePage />);
    expect(
      screen.getByRole('heading', {
        name: /Honest, source-cited study-abroad planning/i,
      }),
    ).toBeInTheDocument();
    expect(screen.getByText('Official source')).toBeInTheDocument();
    expect(screen.getByText('Estimate')).toBeInTheDocument();
    expect(screen.getByText('Student experience')).toBeInTheDocument();
  });

  it('validates and submits ContactPage feedback to backend API', async () => {
    const fetchMock = vi
      .spyOn(globalThis, 'fetch')
      .mockResolvedValueOnce(
        new Response(JSON.stringify({ error: { code: 'HTTP_401', message: 'Auth required' } }), {
          status: 401,
          headers: { 'content-type': 'application/json' },
        }),
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            id: '123',
            status: 'new',
            message: 'Thank you — your feedback has been saved for review.',
          }),
          { status: 201, headers: { 'content-type': 'application/json' } },
        ),
      );

    renderApp(<ContactPage />);
    fireEvent.change(screen.getByLabelText(/Your name/i), { target: { value: 'Rohan' } });
    fireEvent.change(screen.getByLabelText(/Email address/i), {
      target: { value: 'rohan@example.com' },
    });
    fireEvent.change(screen.getByLabelText(/Message/i), {
      target: { value: 'Please add a note about blocked account setup fees.' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Send feedback/i }));

    await waitFor(() => {
      expect(
        screen.getByText(/your feedback has been saved for review/i),
      ).toBeInTheDocument();
    });
    expect(fetchMock.mock.calls.some((call) => String(call[0]).endsWith('/feedback'))).toBe(true);
  });

  it('renders honest empty states on DashboardPage from real API summary', async () => {
    vi.spyOn(globalThis, 'fetch').mockImplementation((url) => {
      if (String(url).endsWith('/dashboard/summary')) {
        return Promise.resolve(
          new Response(
            JSON.stringify({
              user_name: 'Aarav',
              is_email_verified: false,
              profile_completion: {
                completed_fields: 1,
                total_fields: 10,
                percentage: 10,
                missing_items: [
                  { key: 'academic_record', label: 'At least one academic qualification', action_url: '/profile' },
                ],
              },
              saved_universities_count: 0,
              saved_scholarships_count: 0,
              upcoming_deadlines: [],
              application_progress: {
                stage: 'exploring',
                total_applications: 0,
                planning_count: 0,
                in_progress_count: 0,
                submitted_count: 0,
                offers_count: 0,
              },
              pending_documents_count: 0,
              financial_summary: {
                plan_count: 0,
                latest_plan_name: null,
                latest_plan_currency: null,
                approx_budget_min: null,
                approx_budget_max: null,
                approx_budget_currency: null,
              },
              recommended_next_steps: [
                {
                  key: 'verify_email',
                  title: 'Verify your email address',
                  description: 'Confirm your email to protect your account.',
                  action_label: 'Open profile',
                  action_url: '/profile',
                  priority: 'high',
                },
              ],
              generated_at: '2026-12-26T00:00:00Z',
            }),
            { status: 200, headers: { 'content-type': 'application/json' } },
          ),
        );
      }
      return Promise.resolve(
        new Response(
          JSON.stringify({
            user: {
              id: 'u1',
              email: 'aarav@example.com',
              full_name: 'Aarav',
              is_email_verified: false,
              roles: ['student'],
              onboarding_completed: false,
              created_at: '2026-12-26T00:00:00Z',
            },
            csrf_token: 'csrf',
            message: 'ok',
          }),
          { status: 200, headers: { 'content-type': 'application/json' } },
        ),
      );
    });

    renderApp(<DashboardPage />);
    expect(await screen.findByText(/Welcome back, Aarav/i)).toBeInTheDocument();
    expect(screen.getByText(/1 of 10 complete/i)).toBeInTheDocument();
    expect(screen.getByText(/No upcoming deadlines yet/i)).toBeInTheDocument();
    expect(screen.getByText(/No tracked applications yet/i)).toBeInTheDocument();
    expect(screen.getByText(/Not set yet/i)).toBeInTheDocument();
  });
});
