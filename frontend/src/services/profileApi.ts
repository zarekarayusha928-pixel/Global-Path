import { apiRequest } from './apiClient';

export interface PrivacySettings {
  share_academics_by_default: boolean;
  share_budget_by_default: boolean;
  share_exam_scores_by_default: boolean;
  share_applications_by_default: boolean;
  share_documents_by_default: boolean;
  allow_mentor_messages: boolean;
}

export interface NotificationPreferences {
  in_app_deadlines: boolean;
  in_app_stale_sources: boolean;
  in_app_mentorship: boolean;
  email_deadlines: boolean;
  email_stale_sources: boolean;
  email_mentorship: boolean;
}

export interface AcademicRecord {
  id: string;
  record_type: 'secondary' | 'undergraduate' | 'postgraduate' | 'diploma' | 'other';
  degree_name: string;
  institution_name: string | null;
  field_of_study: string | null;
  country_code: string | null;
  duration_years: string | null;
  completion_year: number | null;
  grading_scale: string | null;
  score_value: string | null;
  score_max: string | null;
  backlogs_count: number | null;
  is_primary: boolean;
  is_private: boolean;
}

export interface AcademicRecordInput {
  record_type: AcademicRecord['record_type'];
  degree_name: string;
  institution_name?: string | null;
  field_of_study?: string | null;
  country_code?: string | null;
  duration_years?: number | null;
  completion_year?: number | null;
  grading_scale?: string | null;
  score_value?: number | null;
  score_max?: number | null;
  backlogs_count?: number | null;
  is_primary?: boolean;
  is_private?: boolean;
}

export interface CountryOption {
  code: string;
  name: string;
  currency_code: string;
  is_active_mvp: boolean;
}

export interface StudentProfile {
  user_id: string;
  email: string;
  is_email_verified: boolean;
  roles: string[];
  display_name: string | null;
  phone_number: string | null;
  current_education_level: string | null;
  preferred_currency: string;
  home_country_code: string | null;
  intended_degree_level: string | null;
  intended_subject: string | null;
  target_intake_term: string | null;
  target_intake_year: number | null;
  approx_budget_amount: string | null;
  approx_budget_max_amount: string | null;
  approx_budget_currency: string | null;
  english_exam_status: string;
  application_progress_stage: string;
  preferred_country_codes: string[];
  privacy_settings: PrivacySettings;
  notification_preferences: NotificationPreferences;
  academic_records: AcademicRecord[];
  onboarding_completed_at: string | null;
  updated_at: string;
}

export interface ProfileUpdatePayload {
  display_name?: string | null;
  phone_number?: string | null;
  current_education_level?: string | null;
  preferred_currency: string;
  home_country_code?: string | null;
  intended_degree_level?: string | null;
  intended_subject?: string | null;
  target_intake_term?: string | null;
  target_intake_year?: number | null;
  approx_budget_amount?: number | null;
  approx_budget_max_amount?: number | null;
  approx_budget_currency?: string | null;
  english_exam_status: string;
  application_progress_stage: string;
  preferred_country_codes: string[];
  complete_onboarding?: boolean;
}

export const DEGREE_LEVEL_OPTIONS = [
  { value: 'bachelors', label: "Bachelor's degree" },
  { value: 'masters', label: "Master's degree" },
  { value: 'phd', label: 'PhD / Doctorate' },
  { value: 'diploma', label: 'Postgraduate diploma' },
  { value: 'certificate', label: 'Certificate program' },
];

export const INTAKE_TERM_OPTIONS = [
  { value: 'fall', label: 'Fall / Autumn' },
  { value: 'winter', label: 'Winter' },
  { value: 'spring', label: 'Spring' },
  { value: 'summer', label: 'Summer' },
  { value: 'rolling', label: 'Rolling / Flexible' },
  { value: 'other', label: 'Other / Undecided' },
];

export const ENGLISH_EXAM_STATUS_OPTIONS = [
  { value: 'not_started', label: 'Not started yet' },
  { value: 'preparing', label: 'Preparing' },
  { value: 'booked', label: 'Exam booked' },
  { value: 'taken', label: 'Already taken' },
  { value: 'exempt_unsure', label: 'Exempt / unsure' },
];

export const PROGRESS_STAGE_OPTIONS = [
  { value: 'exploring', label: 'Exploring options' },
  { value: 'shortlisting', label: 'Shortlisting universities' },
  { value: 'preparing_exams', label: 'Preparing for exams' },
  { value: 'preparing_documents', label: 'Preparing SOP / LOR / documents' },
  { value: 'applying', label: 'Actively applying' },
  { value: 'awaiting_decisions', label: 'Awaiting decisions' },
  { value: 'admitted_visa_prep', label: 'Admitted — preparing visa' },
];

export const EDUCATION_LEVEL_OPTIONS = [
  { value: 'high_school', label: 'High school / Class 12' },
  { value: 'undergraduate_student', label: 'Undergraduate student' },
  { value: 'undergraduate_graduate', label: 'Undergraduate graduate' },
  { value: 'postgraduate_student', label: 'Postgraduate student' },
  { value: 'postgraduate_graduate', label: 'Postgraduate graduate' },
  { value: 'working_professional', label: 'Working professional' },
];

export const FALLBACK_COUNTRIES: CountryOption[] = [
  { code: 'DE', name: 'Germany', currency_code: 'EUR', is_active_mvp: true },
  { code: 'GB', name: 'United Kingdom', currency_code: 'GBP', is_active_mvp: true },
  { code: 'CA', name: 'Canada', currency_code: 'CAD', is_active_mvp: true },
  { code: 'US', name: 'United States', currency_code: 'USD', is_active_mvp: true },
  { code: 'AU', name: 'Australia', currency_code: 'AUD', is_active_mvp: true },
  { code: 'IE', name: 'Ireland', currency_code: 'EUR', is_active_mvp: true },
  { code: 'IN', name: 'India', currency_code: 'INR', is_active_mvp: false },
];

export async function fetchProfile(): Promise<StudentProfile> {
  return apiRequest<StudentProfile>('/profile');
}

export async function saveProfile(payload: ProfileUpdatePayload): Promise<StudentProfile> {
  return apiRequest<StudentProfile>('/profile', { method: 'PUT', body: payload });
}

export async function savePrivacySettings(payload: PrivacySettings): Promise<PrivacySettings> {
  return apiRequest<PrivacySettings>('/profile/privacy', { method: 'PATCH', body: payload });
}

export async function createAcademicRecord(payload: AcademicRecordInput): Promise<AcademicRecord> {
  return apiRequest<AcademicRecord>('/profile/academics', { method: 'POST', body: payload });
}

export async function deleteAcademicRecord(recordId: string): Promise<void> {
  await apiRequest<void>(`/profile/academics/${recordId}`, { method: 'DELETE' });
}

export async function fetchCountryOptions(): Promise<CountryOption[]> {
  return apiRequest<CountryOption[]>('/profile/countries');
}
