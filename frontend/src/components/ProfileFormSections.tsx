import { useState, type FormEvent } from 'react';
import { Trash2 } from 'lucide-react';
import {
  type AcademicRecord,
  type AcademicRecordInput,
  type CountryOption,
  type PrivacySettings,
} from '../services/profileApi';
import { Button, Card, Checkbox, InlineAlert, Select, TextInput } from './ui';

export function CountryMultiSelect({
  countries,
  selected,
  onChange,
}: {
  countries: CountryOption[];
  selected: string[];
  onChange: (next: string[]) => void;
}) {
  function toggle(code: string) {
    if (selected.includes(code)) {
      onChange(selected.filter((item) => item !== code));
    } else if (selected.length < 10) {
      onChange([...selected, code]);
    }
  }

  return (
    <fieldset className="space-y-2">
      <legend className="text-sm font-medium text-ink-primary">Preferred study countries</legend>
      <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
        {countries
          .filter((c) => c.code !== 'IN')
          .map((country) => (
            <label
              key={country.code}
              className="flex min-h-[44px] cursor-pointer items-center gap-2.5 rounded-[var(--gp-radius-control)] border border-line bg-surface px-3 py-2 text-sm hover:border-line-strong"
            >
              <input
                type="checkbox"
                checked={selected.includes(country.code)}
                onChange={() => toggle(country.code)}
                className="h-4 w-4 accent-brand-700"
              />
              <span className="font-medium text-ink-primary">{country.name}</span>
              <span className="ml-auto text-xs text-ink-secondary">{country.currency_code}</span>
            </label>
          ))}
      </div>
    </fieldset>
  );
}

export function PrivacyToggleGroup({
  value,
  onChange,
}: {
  value: PrivacySettings;
  onChange: (next: PrivacySettings) => void;
}) {
  return (
    <div className="space-y-3">
      <InlineAlert tone="info" title="Private by default">
        All academic, budget, exam, and application details remain hidden from mentors and other
        students unless you explicitly enable sharing or opt in inside a request.
      </InlineAlert>
      <Checkbox
        label="Share academic qualifications by default"
        checked={value.share_academics_by_default}
        onChange={(e) => onChange({ ...value, share_academics_by_default: e.target.checked })}
      />
      <Checkbox
        label="Share approximate budget range by default"
        checked={value.share_budget_by_default}
        onChange={(e) => onChange({ ...value, share_budget_by_default: e.target.checked })}
      />
      <Checkbox
        label="Share English-language exam status by default"
        checked={value.share_exam_scores_by_default}
        onChange={(e) => onChange({ ...value, share_exam_scores_by_default: e.target.checked })}
      />
      <Checkbox
        label="Share application progress stage by default"
        checked={value.share_applications_by_default}
        onChange={(e) => onChange({ ...value, share_applications_by_default: e.target.checked })}
      />
      <Checkbox
        label="Allow verified mentors to message me after I accept"
        checked={value.allow_mentor_messages}
        onChange={(e) => onChange({ ...value, allow_mentor_messages: e.target.checked })}
      />
    </div>
  );
}

export function AcademicRecordsManager({
  records,
  onAdd,
  onDelete,
}: {
  records: AcademicRecord[];
  onAdd: (payload: AcademicRecordInput) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
}) {
  const [recordType, setRecordType] = useState<AcademicRecord['record_type']>('undergraduate');
  const [degreeName, setDegreeName] = useState('');
  const [institution, setInstitution] = useState('');
  const [fieldOfStudy, setFieldOfStudy] = useState('');
  const [gradingScale, setGradingScale] = useState('CGPA / 10');
  const [scoreValue, setScoreValue] = useState('');
  const [scoreMax, setScoreMax] = useState('10');
  const [completionYear, setCompletionYear] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  async function handleAdd(event: FormEvent) {
    event.preventDefault();
    setError(null);
    if (!degreeName.trim()) {
      setError('Enter a degree or qualification name.');
      return;
    }
    setSaving(true);
    try {
      await onAdd({
        record_type: recordType,
        degree_name: degreeName.trim(),
        institution_name: institution.trim() || null,
        field_of_study: fieldOfStudy.trim() || null,
        grading_scale: gradingScale.trim() || null,
        score_value: scoreValue ? Number(scoreValue) : null,
        score_max: scoreMax ? Number(scoreMax) : null,
        completion_year: completionYear ? Number(completionYear) : null,
        is_private: true,
      });
      setDegreeName('');
      setInstitution('');
      setFieldOfStudy('');
      setScoreValue('');
      setCompletionYear('');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not add qualification.');
    } finally {
      setSaving(false);
    }
  }

  return (
    <div className="space-y-4">
      {records.length === 0 ? (
        <p className="text-sm text-ink-secondary">
          No academic qualifications added yet. Add your latest degree or school record below.
        </p>
      ) : (
        <ul className="space-y-2">
          {records.map((rec) => (
            <li
              key={rec.id}
              className="flex flex-wrap items-start justify-between gap-3 rounded-[var(--gp-radius-control)] border border-line bg-canvas p-3.5"
            >
              <div className="space-y-0.5 text-sm">
                <p className="font-semibold text-brand-900">{rec.degree_name}</p>
                <p className="text-xs text-ink-secondary">
                  {[
                    rec.institution_name,
                    rec.field_of_study,
                    rec.completion_year ? `Class of ${rec.completion_year}` : null,
                    rec.score_value
                      ? `${rec.score_value}${rec.score_max ? ` / ${rec.score_max}` : ''}${rec.grading_scale ? ` (${rec.grading_scale})` : ''}`
                      : null,
                  ]
                    .filter(Boolean)
                    .join(' · ') || rec.record_type}
                </p>
              </div>
              <Button
                type="button"
                variant="tertiary"
                size="sm"
                leftIcon={<Trash2 className="h-4 w-4" />}
                onClick={() => void onDelete(rec.id)}
              >
                Remove
              </Button>
            </li>
          ))}
        </ul>
      )}

      <Card className="p-4 space-y-3 bg-canvas/60">
        <h3 className="text-sm font-semibold text-brand-900">Add academic qualification</h3>
        {error && <InlineAlert tone="danger">{error}</InlineAlert>}
        <form onSubmit={handleAdd} className="grid grid-cols-1 gap-3 sm:grid-cols-2">
          <Select
            label="Qualification type"
            value={recordType}
            onChange={(e) => setRecordType(e.target.value as AcademicRecord['record_type'])}
            options={[
              { value: 'secondary', label: 'Secondary / Class 12' },
              { value: 'undergraduate', label: 'Undergraduate degree' },
              { value: 'postgraduate', label: 'Postgraduate degree' },
              { value: 'diploma', label: 'Diploma' },
              { value: 'other', label: 'Other' },
            ]}
          />
          <TextInput
            label="Degree / qualification name"
            required
            placeholder="B.Tech Computer Science"
            value={degreeName}
            onChange={(e) => setDegreeName(e.target.value)}
          />
          <TextInput
            label="Institution"
            optional
            value={institution}
            onChange={(e) => setInstitution(e.target.value)}
          />
          <TextInput
            label="Major / field of study"
            optional
            value={fieldOfStudy}
            onChange={(e) => setFieldOfStudy(e.target.value)}
          />
          <TextInput
            label="Grading scale"
            optional
            placeholder="CGPA / 10 or Percentage"
            value={gradingScale}
            onChange={(e) => setGradingScale(e.target.value)}
          />
          <div className="grid grid-cols-2 gap-2">
            <TextInput
              label="Grade / CGPA"
              optional
              type="number"
              step="0.01"
              min="0"
              value={scoreValue}
              onChange={(e) => setScoreValue(e.target.value)}
            />
            <TextInput
              label="Out of"
              optional
              type="number"
              step="0.01"
              min="0"
              value={scoreMax}
              onChange={(e) => setScoreMax(e.target.value)}
            />
          </div>
          <TextInput
            label="Completion year"
            optional
            type="number"
            min="1970"
            max="2050"
            value={completionYear}
            onChange={(e) => setCompletionYear(e.target.value)}
          />
          <div className="flex items-end">
            <Button type="submit" variant="secondary" loading={saving}>
              Add qualification
            </Button>
          </div>
        </form>
      </Card>
    </div>
  );
}
