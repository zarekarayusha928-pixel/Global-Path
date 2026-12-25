import { apiRequest, setCsrfToken } from './apiClient';

export interface UserSummary {
  id: string;
  email: string;
  full_name: string | null;
  is_email_verified: boolean;
  roles: string[];
  onboarding_completed: boolean;
  created_at: string;
}

export interface AuthSessionResponse {
  user: UserSummary;
  csrf_token: string;
  message: string;
}

export interface RegisterPayload {
  email: string;
  password: string;
  full_name: string;
  age_confirmed_18_plus: boolean;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export async function registerStudent(payload: RegisterPayload): Promise<AuthSessionResponse> {
  const data = await apiRequest<AuthSessionResponse>('/auth/register', {
    method: 'POST',
    body: payload,
  });
  setCsrfToken(data.csrf_token);
  return data;
}

export async function loginStudent(payload: LoginPayload): Promise<AuthSessionResponse> {
  const data = await apiRequest<AuthSessionResponse>('/auth/login', {
    method: 'POST',
    body: payload,
  });
  setCsrfToken(data.csrf_token);
  return data;
}

export async function logoutStudent(): Promise<{ message: string }> {
  const data = await apiRequest<{ message: string }>('/auth/logout', { method: 'POST' });
  setCsrfToken(null);
  return data;
}

export async function fetchCurrentSession(): Promise<AuthSessionResponse> {
  const data = await apiRequest<AuthSessionResponse>('/auth/me');
  setCsrfToken(data.csrf_token);
  return data;
}

export async function verifyEmail(token: string): Promise<{ message: string }> {
  return apiRequest<{ message: string }>('/auth/verify-email', {
    method: 'POST',
    body: { token },
  });
}

export async function resendVerification(): Promise<{ message: string }> {
  return apiRequest<{ message: string }>('/auth/resend-verification', { method: 'POST' });
}

export async function requestPasswordReset(email: string): Promise<{ message: string }> {
  return apiRequest<{ message: string }>('/auth/forgot-password', {
    method: 'POST',
    body: { email },
  });
}

export async function resetPassword(
  token: string,
  new_password: string,
): Promise<{ message: string }> {
  return apiRequest<{ message: string }>('/auth/reset-password', {
    method: 'POST',
    body: { token, new_password },
  });
}
