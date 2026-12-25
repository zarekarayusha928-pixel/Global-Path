/**
 * Centralized HTTP client for GlobalPath FastAPI backend (/api/v1).
 * - Never embeds API secrets in frontend bundles.
 * - Uses credentials: 'include' for cookie-based auth in upcoming Auth phase.
 * - Normalizes FastAPI error envelopes cleanly without leaking internals.
 */

export const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'
).replace(/\/+$/, '');

export interface ApiErrorPayload {
  code: string;
  message: string;
  request_id?: string | null;
  field_errors?: Record<string, string>;
}

export class ApiError extends Error {
  readonly status: number;
  readonly code: string;
  readonly requestId?: string | null;
  readonly fieldErrors?: Record<string, string>;

  constructor(status: number, payload: ApiErrorPayload) {
    super(payload.message);
    this.name = 'ApiError';
    this.status = status;
    this.code = payload.code;
    this.requestId = payload.request_id;
    this.fieldErrors = payload.field_errors;
  }
}

let inMemoryCsrfToken: string | null = null;

export function setCsrfToken(token: string | null): void {
  inMemoryCsrfToken = token;
}

export function getCsrfToken(): string | null {
  return inMemoryCsrfToken;
}

export interface RequestOptions extends Omit<RequestInit, 'body'> {
  body?: unknown;
  timeoutMs?: number;
}

export async function apiRequest<T>(path: string, options: RequestOptions = {}): Promise<T> {
  const { body, timeoutMs = 10000, headers, ...rest } = options;
  const controller = new AbortController();
  const timeout = window.setTimeout(() => controller.abort(), timeoutMs);

  const method = (rest.method || 'GET').toUpperCase();
  const needsCsrf = ['POST', 'PUT', 'PATCH', 'DELETE'].includes(method);

  const url = `${API_BASE_URL}${path.startsWith('/') ? path : `/${path}`}`;
  const isFormData = typeof FormData !== 'undefined' && body instanceof FormData;

  try {
    const response = await fetch(url, {
      ...rest,
      credentials: 'include',
      signal: controller.signal,
      headers: {
        Accept: 'application/json',
        ...(!isFormData && body !== undefined ? { 'Content-Type': 'application/json' } : {}),
        ...(needsCsrf && inMemoryCsrfToken ? { 'X-CSRF-Token': inMemoryCsrfToken } : {}),
        ...headers,
      },
      body:
        body === undefined
          ? undefined
          : isFormData
            ? (body as FormData)
            : JSON.stringify(body),
    });

    if (response.status === 204) {
      return undefined as T;
    }

    const contentType = response.headers.get('content-type') || '';
    const data = contentType.includes('application/json') ? await response.json() : null;

    if (!response.ok) {
      const errorObj = (data && typeof data === 'object' && 'error' in data
        ? (data as { error: ApiErrorPayload }).error
        : null) ?? {
        code: `HTTP_${response.status}`,
        message: 'We could not complete this request. Please try again.',
      };
      throw new ApiError(response.status, errorObj);
    }

    return data as T;
  } catch (err) {
    if (err instanceof ApiError) throw err;
    if (err instanceof DOMException && err.name === 'AbortError') {
      throw new ApiError(408, {
        code: 'TIMEOUT',
        message: 'The request timed out. Please check if the backend server is running and try again.',
      });
    }
    throw new ApiError(0, {
      code: 'NETWORK_ERROR',
      message: "We couldn't reach the GlobalPath API. Check your connection and try again.",
    });
  } finally {
    window.clearTimeout(timeout);
  }
}
