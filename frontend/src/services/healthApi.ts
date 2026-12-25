import { apiRequest } from './apiClient';

export interface HealthStatus {
  status: string;
  service: string;
  environment: string;
  timestamp: string;
}

export interface ReadinessStatus {
  status: string;
  database: string;
  timestamp: string;
}

export function fetchApiHealth(): Promise<HealthStatus> {
  return apiRequest<HealthStatus>('/health');
}

export function fetchApiReadiness(): Promise<ReadinessStatus> {
  return apiRequest<ReadinessStatus>('/ready');
}
