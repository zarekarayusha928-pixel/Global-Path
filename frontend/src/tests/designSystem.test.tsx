import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it, vi } from 'vitest';
import { AuthProvider } from '../context/AuthContext';
import {
  Button,
  Checklist,
  ConfirmDialog,
  PasswordInput,
  StatusBadge,
  TextInput,
  ToastProvider,
} from '../components/ui';
import { PublicHeader } from '../components/layout';
import { DesignSystemPage } from '../pages/DesignSystemPage';
import { formatDate, formatMoney } from '../utils/format';

describe('format helpers', () => {
  it('formats currency with ISO code (INR lakh grouping and EUR)', () => {
    expect(formatMoney(120000, 'INR')).toBe('INR 1,20,000');
    expect(formatMoney(1200, 'EUR')).toBe('EUR 1,200');
  });

  it('formats unambiguous dates', () => {
    expect(formatDate('2026-12-24')).toBe('24 Dec 2026');
  });
});

describe('UI primitives', () => {
  it('disables Button and sets aria-busy when loading', () => {
    render(<Button loading>Saving</Button>);
    const btn = screen.getByRole('button', { name: /saving/i });
    expect(btn).toBeDisabled();
    expect(btn).toHaveAttribute('aria-busy', 'true');
  });

  it('renders StatusBadge with text label (never color alone)', () => {
    render(<StatusBadge status="official_source" />);
    expect(screen.getByText('Official source')).toBeInTheDocument();
  });

  it('wires accessible label, error alert, and aria-invalid on TextInput', () => {
    render(<TextInput label="Email address" error="Enter a valid email." />);
    const input = screen.getByLabelText('Email address');
    expect(input).toHaveAttribute('aria-invalid', 'true');
    expect(screen.getByRole('alert')).toHaveTextContent('Enter a valid email.');
  });

  it('toggles password visibility on PasswordInput', async () => {
    const user = userEvent.setup();
    render(<PasswordInput label="Password" defaultValue="secret123" />);
    const input = screen.getByLabelText('Password') as HTMLInputElement;
    expect(input.type).toBe('password');
    await user.click(screen.getByRole('button', { name: 'Show password' }));
    expect(input.type).toBe('text');
  });

  it('handles ConfirmDialog confirm and Escape close', async () => {
    const user = userEvent.setup();
    const onClose = vi.fn();
    const onConfirm = vi.fn();
    render(
      <ConfirmDialog
        open
        onClose={onClose}
        onConfirm={onConfirm}
        title="Delete item?"
        description="Cannot be undone."
        confirmLabel="Delete"
      />,
    );
    await user.click(screen.getByRole('button', { name: 'Delete' }));
    expect(onConfirm).toHaveBeenCalledTimes(1);
    await user.keyboard('{Escape}');
    expect(onClose).toHaveBeenCalledTimes(1);
  });

  it('toggles Checklist item state', async () => {
    const user = userEvent.setup();
    const onToggle = vi.fn();
    render(
      <Checklist
        items={[{ id: '1', title: 'Check official site', completed: false }]}
        onToggle={onToggle}
      />,
    );
    await user.click(screen.getByRole('button', { name: /check official site/i }));
    expect(onToggle).toHaveBeenCalledWith('1');
  });

  it('opens and closes PublicHeader mobile navigation drawer', async () => {
    const user = userEvent.setup();
    render(
      <AuthProvider>
        <MemoryRouter>
          <PublicHeader />
        </MemoryRouter>
      </AuthProvider>,
    );
    await user.click(screen.getByRole('button', { name: 'Open navigation menu' }));
    expect(screen.getByRole('dialog', { name: 'Navigation' })).toBeInTheDocument();
    await user.keyboard('{Escape}');
    expect(screen.queryByRole('dialog', { name: 'Navigation' })).not.toBeInTheDocument();
  });
});

describe('DesignSystemPage', () => {
  it('renders showcase and switches tabs', async () => {
    const user = userEvent.setup();
    render(
      <ToastProvider>
        <AuthProvider>
          <MemoryRouter>
            <DesignSystemPage />
          </MemoryRouter>
        </AuthProvider>
      </ToastProvider>,
    );
    expect(screen.getByRole('heading', { name: 'Design system showcase' })).toBeInTheDocument();
    await user.click(screen.getByRole('tab', { name: 'Buttons & forms' }));
    expect(screen.getByRole('heading', { name: 'Accessible form controls' })).toBeInTheDocument();
    await user.click(screen.getByRole('tab', { name: 'Domain cards' }));
    expect(screen.getByText('Sample University Name')).toBeInTheDocument();
  });
});
