import { useEffect, useState, type FormEvent } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { ApiError } from '../services/apiClient';
import {
  DEGREE_LEVEL_OPTIONS,
  EDUCATION_LEVEL_OPTIONS,
  ENGLISH_EXAM_STATUS_OPTIONS,
  FALLBACK_COUNTRIES,
  INTAKE_TERM_OPTIONS,
  PROGRESS_STAGE_OPTIONS,
  fetchCountryOptions,
  fetchProfile,
  savePrivacySettings,
  saveProfile,
  type CountryOption,
  type PrivacySettings,
} from '../services/profileApi';
import { DashboardLayout, PageHeader } from '../components/layout';
import { CountryMultiSelect, PrivacyToggleGroup } from '../components/ProfileFormSections';
import { Button, Card, CurrencyInput, InlineAlert, Select, Skeleton, Tabs, TextInput, useToast } from '../components/ui';

export function ProfileEditPage() {
  const navigate = useNavigate();
  const { showToast } = useToast();

  const [tab, setTab] = useState<'details' | 'privacy'>('details');
  const [countries, setCountries] = useState<CountryOption[]>(FALLBACK_COUNTRIES);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [displayName, setDisplayName] = useState('');
  const [phoneNumber, setPhoneNumber] = useState('');
  const [currentEdu, setCurrentEdu] = useState('');
  const [intendedDegree, setIntendedDegree] = useState('');
  const [intendedCourse, setIntendedCourse] = useState('');
  const [preferredCountries, setPreferredCountries] = useState<string[]>([]);
  const [budgetMin, setBudgetMin] = useState('');
  const [budgetMax, setBudgetMax] = useState('');
  const [budgetCurrency, setBudgetCurrency] = useState('INR');
  const [intakeTerm, setIntakeTerm] = useState('');
  const [intakeYear, setIntakeYear] = useState('');
  const [englishStatus, setEnglishStatus] = useState('not_started');
  const [progressStage, setProgressStage] = useState('exploring');
  const [privacy, setPrivacy] = useState<PrivacySettings>({
    share_academics_by_default: false,
    share_budget_by_default: false,
    share_exam_scores_by_default: false,
    share_applications_by_default: false,
    share_documents_by_default: false,
    allow_mentor_messages: true,
  });

  useEffect(() => {
    Promise.all([
      fetchProfile(),
      fetchCountryOptions().catch(() => FALLBACK_COUNTRIES),
    ])
      .then(([profile, countryRows]) => {
        if (countryRows.length > 0) setCountries(countryRows);
        setDisplayName(profile.display_name || '');
        setPhoneNumber(profile.phone_number || '');
        setCurrentEdu(profile.current_education_level || '');
        setIntendedDegree(profile.intended_degree_level || '');
        setIntendedCourse(profile.intended_subject || '');
        setPreferredCountries(profile.preferred_country_codes);
        setBudgetMin(profile.approx_budget_amount || '');
        setBudgetMax(profile.approx_budget_max_amount || '');
        setBudgetCurrency(profile.approx_budget_currency || profile.preferred_currency || 'INR');
        setIntakeTerm(profile.target_intake_term || '');
        setIntakeYear(profile.target_intake_year ? String(profile.target_intake_year) : '');
        setEnglishStatus(profile.english_exam_status);
        setProgressStage(profile.application_progress_stage);
        setPrivacy(profile.privacy_settings);
      })
      .catch((err) => setError(err instanceof ApiError ? err.message : 'Could not load profile.'))
      .finally(() => setLoading(false));
  }, []);

  async function handleSaveDetails(event: FormEvent) {
    event.preventDefault();
    setError(null);
    if (budgetMin && budgetMax && Number(budgetMax) < Number(budgetMin)) {
      setError('Maximum budget must be greater than or equal to minimum budget.');
      return;
    }

    setSaving(true);
    try {
      await saveProfile({
        display_name: displayName.trim() || null,
        phone_number: phoneNumber.trim() || null,
        current_education_level: currentEdu || null,
        preferred_currency: budgetCurrency,
        intended_degree_level: intendedDegree || null,
        intended_subject: intendedCourse.trim() || null,
        target_intake_term: intakeTerm || null,
        target_intake_year: intakeYear ? Number(intakeYear) : null,
        approx_budget_amount: budgetMin ? Number(budgetMin) : null,
        approx_budget_max_amount: budgetMax ? Number(budgetMax) : null,
        approx_budget_currency: budgetMin || budgetMax ? budgetCurrency : null,
        english_exam_status: englishStatus,
        application_progress_stage: progressStage,
        preferred_country_codes: preferredCountries,
      });
      showToast({ title: 'Profile updated', tone: 'success' });
      navigate('/profile');
    } catch (err) {
      setError(err instanceof ApiError ? err.message : 'Could not save profile changes.');
    } finally {
      setSaving(false);
    }
  }

  async function handleSavePrivacy() {
    setError(null);
    setSaving(true);
    try {
      await savePrivacySettings(privacy);
      showToast({ title: 'Visibility settings updated', tone: 'success' });
    } catch (err) {
      setError(err instanceof ApiError ? err.message : 'Could not save privacy settings.');
    } finally {
      setSaving(false);
    }
  }

  return (
    <DashboardLayout>
      <div className="mx-auto max-w-3xl space-y-6">
        <PageHeader
          title="Edit profile"
          description="Keep your study plan accurate and control what stays private."
          actions={
            <Link to="/profile">
              <Button variant="secondary">Back to overview</Button>
            </Link>
          }
        />

        <Tabs
          ariaLabel="Profile editor sections"
          activeId={tab}
          onChange={(id) => setTab(id as 'details' | 'privacy')}
          items={[
            { id: 'details', label: 'Profile details' },
            { id: 'privacy', label: 'Visibility & privacy' },
          ]}
        />

        {loading ? (
          <Skeleton className="h-64 w-full" />
        ) : tab === 'details' ? (
          <Card className="p-6">
            <form onSubmit={handleSaveDetails} noValidate className="space-y-5">
              {error && <InlineAlert tone="danger">{error}</InlineAlert>}

              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <TextInput
                  label="Full name"
                  value={displayName}
                  onChange={(e) => setDisplayName(e.target.value)}
                />
                <TextInput
                  label="Contact number"
                  type="tel"
                  optional
                  value={phoneNumber}
                  onChange={(e) => setPhoneNumber(e.target.value)}
                />
              </div>

              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <Select
                  label="Current education level"
                  placeholder="Select level"
                  optional
                  value={currentEdu}
                  onChange={(e) => setCurrentEdu(e.target.value)}
                  options={EDUCATION_LEVEL_OPTIONS}
                />
                <Select
                  label="Intended degree"
                  placeholder="Select degree"
                  optional
                  value={intendedDegree}
                  onChange={(e) => setIntendedDegree(e.target.value)}
                  options={DEGREE_LEVEL_OPTIONS}
                />
              </div>

              <TextInput
                label="Intended course / field"
                optional
                value={intendedCourse}
                onChange={(e) => setIntendedCourse(e.target.value)}
              />

              <CountryMultiSelect
                countries={countries}
                selected={preferredCountries}
                onChange={setPreferredCountries}
              />

              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <CurrencyInput
                  label="Minimum budget"
                  optional
                  amount={budgetMin}
                  currency={budgetCurrency}
                  onAmountChange={setBudgetMin}
                  onCurrencyChange={setBudgetCurrency}
                />
                <CurrencyInput
                  label="Maximum budget"
                  optional
                  amount={budgetMax}
                  currency={budgetCurrency}
                  onAmountChange={setBudgetMax}
                  onCurrencyChange={setBudgetCurrency}
                />
              </div>

              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <Select
                  label="Intended intake term"
                  placeholder="Select term"
                  optional
                  value={intakeTerm}
                  onChange={(e) => setIntakeTerm(e.target.value)}
                  options={INTAKE_TERM_OPTIONS}
                />
                <TextInput
                  label="Intended intake year"
                  type="number"
                  optional
                  min="2024"
                  max="2100"
                  value={intakeYear}
                  onChange={(e) => setIntakeYear(e.target.value)}
                />
              </div>

              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <Select
                  label="English-language exam status"
                  value={englishStatus}
                  onChange={(e) => setEnglishStatus(e.target.value)}
                  options={ENGLISH_EXAM_STATUS_OPTIONS}
                />
                <Select
                  label="Application progress"
                  value={progressStage}
                  onChange={(e) => setProgressStage(e.target.value)}
                  options={PROGRESS_STAGE_OPTIONS}
                />
              </div>

              <div className="flex justify-end gap-2 border-t border-line pt-4">
                <Link to="/profile">
                  <Button variant="secondary" type="button">
                    Cancel
                  </Button>
                </Link>
                <Button type="submit" loading={saving}>
                  Save changes
                </Button>
              </div>
            </form>
          </Card>
        ) : (
          <Card className="space-y-5 p-6">
            {error && <InlineAlert tone="danger">{error}</InlineAlert>}
            <PrivacyToggleGroup value={privacy} onChange={setPrivacy} />
            <div className="flex justify-end border-t border-line pt-4">
              <Button loading={saving} onClick={() => void handleSavePrivacy()}>
                Save visibility settings
              </Button>
            </div>
          </Card>
        )}
      </div>
    </DashboardLayout>
  );
}
