import { apiRequest } from './apiClient';

export interface MissingProfileItem {
  key: string;
  label: string;
  action_url: string;
}

export interface ProfileCompletion {
  completed_fields: number;
  total_fields: number;
  percentage: number;
  missing_items: MissingProfileItem[];
}

export interface UpcomingDeadline {
  id: string;
  title: string;
  category: string;
  due_date: string;
  source_type: 'task' | 'application';
}

export interface ApplicationProgress {
  stage: string;
  total_applications: number;
  planning_count: number;
  in_progress_count: number;
  submitted_count: number;
  offers_count: number;
}

export interface FinancialSummary {
  plan_count: number;
  latest_plan_name: string | null;
  latest_plan_currency: string | null;
  approx_budget_min: string | null;
  approx_budget_max: string | null;
  approx_budget_currency: string | null;
}

export interface RecommendedStep {
  key: string;
  title: string;
  description: string;
  action_label: string;
  action_url: string;
  priority: 'high' | 'medium' | 'low';
}

export interface DashboardSummary {
  user_name: string | null;
  is_email_verified: boolean;
  profile_completion: ProfileCompletion;
  saved_universities_count: number;
  saved_scholarships_count: number;
  upcoming_deadlines: UpcomingDeadline[];
  application_progress: ApplicationProgress;
  pending_documents_count: number;
  financial_summary: FinancialSummary;
  recommended_next_steps: RecommendedStep[];
  generated_at: string;
}

export type FeedbackCategory =
  | 'general'
  | 'bug_report'
  | 'data_correction'
  | 'feature_idea'
  | 'privacy';

export interface FeedbackPayload {
  name: string;
  email: string;
  category: FeedbackCategory;
  message: string;
}

export async function fetchDashboardSummary(): Promise<DashboardSummary> {
  return apiRequest<DashboardSummary>('/dashboard/summary');
}

export async function submitFeedback(
  payload: FeedbackPayload,
): Promise<{ id: string; message: string; status: string }> {
  return apiRequest<{ id: string; message: string; status: string }>('/feedback', {
    method: 'POST',
    body: payload,
  });
}
