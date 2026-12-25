import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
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
import { Button, Card, CurrencyInput, InlineAlert, Select, Stepper, TextInput, useToast } from '../components/ui';

export function ProfileSetupWizardPage() {
  const navigate = useNavigate();
  const { refreshSession } = useAuth();
  const { showToast } = useToast();

  const [step, setStep] = useState(0);
  const [countries, setCountries] = useState<CountryOption[]>(FALLBACK_COUNTRIES);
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
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    fetchCountryOptions()
      .then((rows) => {
        if (rows.length > 0) setCountries(rows);
      })
      .catch(() => undefined);

    fetchProfile()
      .then((profile) => {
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
      .catch(() => undefined);
  }, []);

  async function finishWizard(skip = false) {
    setError(null);
    if (!skip && budgetMin && budgetMax && Number(budgetMax) < Number(budgetMin)) {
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
        complete_onboarding: true,
      });
      if (!skip) {
        await savePrivacySettings(privacy);
      }
      await refreshSession();
      showToast({
        title: skip ? 'Setup skipped for now' : 'Profile setup saved',
        description: 'You can update any detail or privacy setting anytime.',
        tone: 'success',
      });
      navigate('/profile', { replace: true });
    } catch (err) {
      setError(err instanceof ApiError ? err.message : 'Could not save your profile right now.');
    } finally {
      setSaving(false);
    }
  }

  return (
    <DashboardLayout>
      <div className="mx-auto max-w-3xl space-y-6">
        <PageHeader
          title="Set up your student profile"
          description="Only enter what you are comfortable sharing — everything stays private by default and can be skipped or updated later."
          actions={
            <Button variant="tertiary" onClick={() => void finishWizard(true)} disabled={saving}>
              Skip for now
            </Button>
          }
        />

        <Stepper
          steps={[
            {
              label: 'Basics & education',
              status: step === 0 ? 'current' : step > 0 ? 'complete' : 'upcoming',
            },
            {
              label: 'Goals & budget',
              status: step === 1 ? 'current' : step > 1 ? 'complete' : 'upcoming',
            },
            {
              label: 'Exams & privacy',
              status: step === 2 ? 'current' : 'upcoming',
            },
          ]}
        />

        <Card className="space-y-6 p-6">
          {error && <InlineAlert tone="danger">{error}</InlineAlert>}

          {step === 0 && (
            <div className="space-y-4">
              <TextInput
                label="Full name"
                value={displayName}
                onChange={(e) => setDisplayName(e.target.value)}
                optional
              />
              <TextInput
                label="Contact number"
                type="tel"
                value={phoneNumber}
                onChange={(e) => setPhoneNumber(e.target.value)}
                hint="Stored privately; never shown publicly or shared with agencies."
                optional
              />
              <Select
                label="Current education level"
                placeholder="Select current level"
                value={currentEdu}
                onChange={(e) => setCurrentEdu(e.target.value)}
                options={EDUCATION_LEVEL_OPTIONS}
                optional
              />
              <Select
                label="Intended degree"
                placeholder="Select degree"
                value={intendedDegree}
                onChange={(e) => setIntendedDegree(e.target.value)}
                options={DEGREE_LEVEL_OPTIONS}
                optional
              />
              <TextInput
                label="Intended course / field of study"
                placeholder="e.g. Data Science, Computer Science, Management"
                value={intendedCourse}
                onChange={(e) => setIntendedCourse(e.target.value)}
                optional
              />
            </div>
          )}

          {step === 1 && (
            <div className="space-y-5">
              <CountryMultiSelect
                countries={countries}
                selected={preferredCountries}
                onChange={setPreferredCountries}
              />
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <CurrencyInput
                  label="Minimum approximate budget"
                  amount={budgetMin}
                  currency={budgetCurrency}
                  onAmountChange={setBudgetMin}
                  onCurrencyChange={setBudgetCurrency}
                  optional
                />
                <CurrencyInput
                  label="Maximum approximate budget"
                  amount={budgetMax}
                  currency={budgetCurrency}
                  onAmountChange={setBudgetMax}
                  onCurrencyChange={setBudgetCurrency}
                  optional
                />
              </div>
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                <Select
                  label="Intended intake term"
                  placeholder="Select term"
                  value={intakeTerm}
                  onChange={(e) => setIntakeTerm(e.target.value)}
                  options={INTAKE_TERM_OPTIONS}
                  optional
                />
                <TextInput
                  label="Intended intake year"
                  type="number"
                  min="2024"
                  max="2100"
                  placeholder="2027"
                  value={intakeYear}
                  onChange={(e) => setIntakeYear(e.target.value)}
                  optional
                />
              </div>
            </div>
          )}

          {step === 2 && (
            <div className="space-y-5">
              <Select
                label="English-language exam status"
                value={englishStatus}
                onChange={(e) => setEnglishStatus(e.target.value)}
                options={ENGLISH_EXAM_STATUS_OPTIONS}
              />
              <Select
                label="Current application progress"
                value={progressStage}
                onChange={(e) => setProgressStage(e.target.value)}
                options={PROGRESS_STAGE_OPTIONS}
              />
              <PrivacyToggleGroup value={privacy} onChange={setPrivacy} />
            </div>
          )}

          <div className="flex flex-wrap items-center justify-between gap-3 border-t border-line pt-4">
            <Button
              variant="secondary"
              disabled={step === 0 || saving}
              onClick={() => setStep((s) => Math.max(0, s - 1))}
            >
              Back
            </Button>
            {step < 2 ? (
              <Button onClick={() => setStep((s) => Math.min(2, s + 1))}>Next step</Button>
            ) : (
              <Button loading={saving} onClick={() => void finishWizard(false)}>
                Save and view profile
              </Button>
            )}
          </div>
        </Card>
      </div>
    </DashboardLayout>
  );
}
