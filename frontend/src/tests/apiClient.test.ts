import { describe, expect, it, vi, afterEach } from 'vitest';
import { ApiError, apiRequest } from '../services/apiClient';
import { fetchApiHealth } from '../services/healthApi';

afterEach(() => {
  vi.restoreAllMocks();
});

describe('apiClient & healthApi', () => {
  it('parses JSON response from /health', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue({
        ok: true,
        headers: new Headers({ 'content-type': 'application/json' }),
        json: async () => ({
          status: 'ok',
          service: 'GlobalPath API',
          environment: 'test',
          timestamp: '2026-12-24T00:00:00+00:00',
        }),
      }),
    );

    const res = await fetchApiHealth();
    expect(res.status).toBe('ok');
    expect(res.service).toBe('GlobalPath API');
  });

  it('normalizes backend error envelope into ApiError', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn().mockResolvedValue({
        ok: false,
        status: 422,
        headers: new Headers({ 'content-type': 'application/json' }),
        json: async () => ({
          error: {
            code: 'VALIDATION_ERROR',
            message: 'Invalid input.',
            request_id: 'req_test',
          },
        }),
      }),
    );

    await expect(apiRequest('/health')).rejects.toMatchObject({
      name: 'ApiError',
      status: 422,
      code: 'VALIDATION_ERROR',
      message: 'Invalid input.',
      requestId: 'req_test',
    });
  });

  it('wraps network failures into safe ApiError', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError('Failed to fetch')));
    try {
      await apiRequest('/health');
      expect.unreachable('should have thrown');
    } catch (err) {
      expect(err).toBeInstanceOf(ApiError);
      expect((err as ApiError).code).toBe('NETWORK_ERROR');
    }
  });
});
