import { useState } from 'react';
import { Bell, Plus, Trash2 } from 'lucide-react';
import { DashboardLayout, PageHeader } from '../components/layout';
import {
  ExamCard,
  MentorCard,
  ProvenanceBanner,
  ScholarshipCard,
  TaskCard,
  UniversityCard,
} from '../components/domain/DomainCards';
import {
  Button,
  Card,
  CardBody,
  CardHeader,
  CardSkeleton,
  Checkbox,
  Checklist,
  ConfirmDialog,
  CurrencyInput,
  DataTable,
  EmptyState,
  ErrorState,
  FileUploadControl,
  InlineAlert,
  Modal,
  Pagination,
  PasswordInput,
  ProgressBar,
  RadioGroup,
  SearchFilterBar,
  Select,
  StatusBadge,
  Stepper,
  SuccessState,
  Tabs,
  TextArea,
  TextInput,
  Timeline,
  useToast,
} from '../components/ui';

const COLOR_SWATCHES = [
  { name: 'brand-900', hex: '#123047', contrast: '13.64:1 on white' },
  { name: 'brand-700', hex: '#1D5572', contrast: '8.09:1 on white' },
  { name: 'brand-600', hex: '#26708D', contrast: '5.55:1 on white' },
  { name: 'teal-600 (UI/bar)', hex: '#168C83', contrast: '4.11:1 (UI/large)' },
  { name: 'teal-700 (text)', hex: '#116B64', contrast: '6.34:1 on white' },
  { name: 'background', hex: '#F7F9FB', contrast: 'App canvas' },
  { name: 'surface', hex: '#FFFFFF', contrast: 'Cards / forms' },
  { name: 'surface-muted', hex: '#EEF3F6', contrast: 'Muted panels' },
  { name: 'text-primary', hex: '#172B3A', contrast: '14.55:1 on white' },
  { name: 'text-secondary', hex: '#5E6F7D', contrast: '5.19:1 on white' },
  { name: 'border', hex: '#DCE5EA', contrast: 'Dividers' },
  { name: 'success', hex: '#237A57', contrast: '5.26:1 on white' },
  { name: 'warning', hex: '#A96716', contrast: '4.53:1 on white' },
  { name: 'warning-text', hex: '#8A530F', contrast: '6.32:1 on white' },
  { name: 'danger', hex: '#B54747', contrast: '5.31:1 on white' },
  { name: 'info', hex: '#286A9B', contrast: '5.79:1 on white' },
];

/**
 * Temporary development showcase to visually & interactively inspect all reusable components
 * across desktop, tablet, and mobile viewports. All domain card text is explicitly labeled
 * as non-factual UI specimen content.
 */
export function DesignSystemPage() {
  const { showToast } = useToast();
  const [activeTab, setActiveTab] = useState('tokens');
  const [searchQuery, setSearchQuery] = useState('');
  const [country, setCountry] = useState('de');
  const [currency, setCurrency] = useState('INR');
  const [amount, setAmount] = useState('1200000');
  const [degreeMode, setDegreeMode] = useState('masters');
  const [optInShare, setOptInShare] = useState(false);
  const [selectedFile, setSelectedFile] = useState<string | undefined>();
  const [savedSample, setSavedSample] = useState(false);
  const [modalOpen, setModalOpen] = useState(false);
  const [confirmOpen, setConfirmOpen] = useState(false);
  const [page, setPage] = useState(1);
  const [checklist, setChecklist] = useState([
    { id: 'c1', title: 'Review official source link & last-checked date', meta: 'UI specimen item', completed: true },
    { id: 'c2', title: 'Separate official proof-of-funds from personal estimate', meta: 'UI specimen item', completed: false },
    { id: 'c3', title: 'Confirm exam section-score requirements', meta: 'UI specimen item', completed: false },
  ]);

  const toggleChecklist = (id: string) => {
    setChecklist((prev) =>
      prev.map((item) => (item.id === id ? { ...item, completed: !item.completed } : item)),
    );
  };

  return (
    <DashboardLayout>
      <div className="space-y-8">
        <PageHeader
          title="Design system showcase"
          description="Interactive component gallery for GlobalPath Phase 04. Temporary reference page — all domain card text below is UI specimen data only."
          breadcrumbs={[{ label: 'Home', to: '/' }, { label: 'Design system showcase' }]}
          actions={
            <Button
              variant="secondary"
              size="sm"
              leftIcon={<Bell className="h-4 w-4" />}
              onClick={() =>
                showToast({
                  tone: 'success',
                  title: 'Toast notification working',
                  description: 'Screen readers receive polite live-region announcements.',
                })
              }
            >
              Test toast
            </Button>
          }
        />

        <InlineAlert tone="warning" title="Temporary UI showcase — specimen text only">
          Sample labels inside cards and tables below demonstrate layout and visual hierarchy only.
          They are <strong>not</strong> verified university fees, deadlines, scholarships, or real
          student records.
        </InlineAlert>

        <Tabs
          ariaLabel="Design system sections"
          activeId={activeTab}
          onChange={setActiveTab}
          items={[
            { id: 'tokens', label: 'Tokens & type' },
            { id: 'controls', label: 'Buttons & forms' },
            { id: 'badges', label: 'Badges & states' },
            { id: 'cards', label: 'Domain cards' },
            { id: 'data', label: 'Tables & progress' },
          ]}
        />

        {activeTab === 'tokens' && (
          <div className="space-y-8">
            <section className="space-y-4">
              <h2 className="gp-h2">Color tokens (02_VISUAL_DESIGN_SYSTEM.md)</h2>
              <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
                {COLOR_SWATCHES.map((swatch) => (
                  <Card key={swatch.name} padding="sm" className="space-y-2">
                    <div
                      className="h-14 w-full rounded-[var(--gp-radius-control)] border border-line"
                      style={{ backgroundColor: swatch.hex }}
                      aria-hidden="true"
                    />
                    <div>
                      <p className="text-sm font-semibold text-brand-900">{swatch.name}</p>
                      <p className="text-xs text-ink-secondary">
                        {swatch.hex} · {swatch.contrast}
                      </p>
                    </div>
                  </Card>
                ))}
              </div>
            </section>

            <section className="space-y-4">
              <h2 className="gp-h2">Typography scale (Inter)</h2>
              <Card padding="md" className="space-y-4">
                <div>
                  <p className="gp-caption">Display (40–48 px, marketing only)</p>
                  <p className="gp-display">Plan realistically with official facts</p>
                </div>
                <div>
                  <p className="gp-caption">H1 (32 px / 1.2)</p>
                  <p className="gp-h1">Financial and proof-of-funds planner</p>
                </div>
                <div>
                  <p className="gp-caption">H2 (24 px / 1.3)</p>
                  <p className="gp-h2">Official requirements vs. personal estimates</p>
                </div>
                <div>
                  <p className="gp-caption">H3 (20 px / 1.35)</p>
                  <p className="gp-h3">Document checklist progress</p>
                </div>
                <div>
                  <p className="gp-caption">Body (16 px / 1.5)</p>
                  <p className="gp-body gp-reading">
                    Keep long-form reading lines comfortably constrained around 680–760 px so dense
                    immigration and funding guidance stays calm and scannable on desktop.
                  </p>
                </div>
                <div>
                  <p className="gp-caption">Small (14 px / 1.45)</p>
                  <p className="gp-small">Supporting description and metadata helper text.</p>
                </div>
              </Card>
            </section>
          </div>
        )}

        {activeTab === 'controls' && (
          <div className="space-y-8">
            <section className="space-y-4">
              <h2 className="gp-h2">Buttons & dialogs</h2>
              <Card padding="md" className="space-y-4">
                <div className="flex flex-wrap gap-3">
                  <Button variant="primary" leftIcon={<Plus className="h-4 w-4" />}>
                    Primary action
                  </Button>
                  <Button variant="secondary">Secondary</Button>
                  <Button variant="tertiary">Tertiary</Button>
                  <Button
                    variant="destructive"
                    leftIcon={<Trash2 className="h-4 w-4" />}
                    onClick={() => setConfirmOpen(true)}
                  >
                    Destructive (confirm)
                  </Button>
                  <Button loading>Saving…</Button>
                  <Button disabled>Disabled</Button>
                </div>
                <div className="flex flex-wrap gap-3 border-t border-line pt-4">
                  <Button variant="secondary" size="sm" onClick={() => setModalOpen(true)}>
                    Open sample modal
                  </Button>
                </div>
              </Card>
            </section>

            <section className="space-y-4">
              <h2 className="gp-h2">Accessible form controls</h2>
              <Card padding="md">
                <form
                  className="grid gap-5 md:grid-cols-2"
                  onSubmit={(e) => {
                    e.preventDefault();
                    showToast({
                      tone: 'info',
                      title: 'Sample form submitted',
                      description: 'No data was sent to a server in this showcase.',
                    });
                  }}
                >
                  <TextInput
                    label="Full name"
                    required
                    placeholder="e.g., Aarav Sharma"
                    hint="Visible labels are always required — placeholders never replace labels."
                  />
                  <TextInput
                    label="Email address"
                    type="email"
                    required
                    defaultValue="invalid-email"
                    error="Enter a valid email address, such as name@example.com."
                  />
                  <PasswordInput
                    label="Password"
                    required
                    hint="Use the toggle button to show or hide your password."
                  />
                  <Select
                    label="Preferred destination"
                    value={country}
                    onChange={(e) => setCountry(e.target.value)}
                    options={[
                      { value: 'de', label: 'Germany' },
                      { value: 'gb', label: 'United Kingdom' },
                      { value: 'ca', label: 'Canada' },
                      { value: 'us', label: 'United States' },
                    ]}
                  />
                  <CurrencyInput
                    label="Estimated available funding"
                    amount={amount}
                    currency={currency}
                    onAmountChange={setAmount}
                    onCurrencyChange={setCurrency}
                    hint="Always display ISO currency code. Never ask for bank passwords or OTPs."
                  />
                  <RadioGroup
                    name="degree"
                    legend="Intended degree level"
                    value={degreeMode}
                    onChange={setDegreeMode}
                    options={[
                      { value: 'masters', label: "Master's / Postgraduate" },
                      { value: 'bachelors', label: "Bachelor's / Undergraduate" },
                    ]}
                  />
                  <div className="md:col-span-2">
                    <TextArea
                      label="Study goal notes"
                      optional
                      placeholder="Briefly note your subjects or questions…"
                    />
                  </div>
                  <div className="md:col-span-2">
                    <FileUploadControl
                      label="Sample document upload control"
                      acceptLabel="PDF, DOCX, PNG, JPG"
                      maxSizeLabel="10 MB"
                      selectedFileName={selectedFile}
                      onFileSelect={(file) => setSelectedFile(file?.name)}
                    />
                  </div>
                  <div className="md:col-span-2">
                    <Checkbox
                      checked={optInShare}
                      onChange={(e) => setOptInShare(e.target.checked)}
                      label="Explicitly share my target country with this mentor"
                      description="Off by default. Private academic and financial profile fields stay hidden unless opted in."
                    />
                  </div>
                  <div className="md:col-span-2 flex flex-wrap gap-2">
                    <Button type="submit">Preview submit</Button>
                    <Button type="reset" variant="secondary">
                      Reset fields
                    </Button>
                  </div>
                </form>
              </Card>
            </section>
          </div>
        )}

        {activeTab === 'badges' && (
          <div className="space-y-8">
            <section className="space-y-4">
              <h2 className="gp-h2">Trust & status badges (icon + text)</h2>
              <Card padding="md" className="flex flex-wrap gap-2.5">
                <StatusBadge status="official_source" />
                <StatusBadge status="verified" />
                <StatusBadge status="estimate" />
                <StatusBadge status="student_experience" />
                <StatusBadge status="needs_review" />
                <StatusBadge status="unverified" />
                <StatusBadge status="draft" />
                <StatusBadge status="in_progress" />
                <StatusBadge status="expired" />
                <StatusBadge status="closed" />
              </Card>
            </section>

            <section className="space-y-4">
              <h2 className="gp-h2">Provenance banners & inline alerts</h2>
              <div className="space-y-3">
                <ProvenanceBanner
                  status="official_source"
                  country="Specimen"
                  intake="2026-27"
                  lastCheckedAt="2026-12-24"
                  sourceTitle="Example official source link"
                  sourceUrl="https://example.org"
                />
                <ProvenanceBanner
                  status="needs_review"
                  lastCheckedAt="2026-08-01"
                  sourceTitle="Check official source"
                  sourceUrl="https://example.org"
                />
                <InlineAlert tone="info" title="Informational notice">
                  General guidance only. Confirm admission and immigration details on official sites.
                </InlineAlert>
                <InlineAlert tone="success" title="Saved to your plan">
                  You can review or edit this item anytime from your workspace.
                </InlineAlert>
                <InlineAlert tone="danger" title="Action could not be completed">
                  We couldn't save your change. Your entered text is still preserved below.
                </InlineAlert>
              </div>
            </section>

            <section className="space-y-4">
              <h2 className="gp-h2">Loading, empty, error & success states</h2>
              <div className="grid gap-4 md:grid-cols-2">
                <CardSkeleton />
                <EmptyState
                  title="No saved universities yet"
                  description="You haven't saved any universities yet. Explore courses and save options you want to compare."
                  action={<Button size="sm">Explore universities</Button>}
                />
                <ErrorState
                  onRetry={() =>
                    showToast({ tone: 'info', title: 'Retry handler triggered' })
                  }
                />
                <SuccessState
                  title="Checklist updated"
                  description="Your readiness progress has been updated in this preview."
                />
              </div>
            </section>
          </div>
        )}

        {activeTab === 'cards' && (
          <div className="space-y-6">
            <SearchFilterBar
              query={searchQuery}
              onQueryChange={setSearchQuery}
              label="Sample search & filter bar"
              placeholder="Search specimen cards…"
              hasActiveFilters={Boolean(searchQuery)}
              onReset={() => setSearchQuery('')}
            />
            <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
              <UniversityCard
                name="Sample University Name"
                location="City, Country (Specimen)"
                courseContext="MSc Example Programme · 2 years (not real listing)"
                costAmount={1200}
                costCurrency="EUR"
                costPeriod="year"
                sourceStatus="estimate"
                lastCheckedAt="2026-12-24"
                saved={savedSample}
                onSave={() => setSavedSample((s) => !s)}
                onCompare={() => showToast({ tone: 'info', title: 'Compare action clicked' })}
                onView={() => showToast({ tone: 'info', title: 'View details action clicked' })}
              />
              <ScholarshipCard
                title="Sample Scholarship Card"
                awardType="Tuition / Partial"
                coverageSummary="UI layout specimen — not a real award"
                eligibilitySummary="Appears to match profile criteria; confirm remaining conditions officially."
                sourceStatus="needs_review"
                onView={() => showToast({ tone: 'info', title: 'Review eligibility clicked' })}
              />
              <ExamCard
                name="Sample Exam Card"
                purpose="English language proficiency"
                format="Reading, Listening, Speaking, Writing"
                officialUrl="https://www.ielts.org/"
              />
              <MentorCard
                displayName="Sample Mentor Profile"
                country="Country (Specimen)"
                institution="Institution (Specimen)"
                programme="Example Programme"
                studyPeriod="2025–2027 (specimen)"
                verified
                onRequest={() =>
                  showToast({ tone: 'info', title: 'Opt-in mentorship request opened' })
                }
              />
            </div>
            <TaskCard
              title="Prepare official proof-of-funds document checklist"
              dueDate="2027-01-15"
              status="in_progress"
              nextActionLabel="Open checklist"
              onAction={() => showToast({ tone: 'info', title: 'Task action triggered' })}
            />
          </div>
        )}

        {activeTab === 'data' && (
          <div className="space-y-8">
            <Card>
              <CardHeader>
                <h2 className="gp-h3">Stepper & progress bar</h2>
              </CardHeader>
              <CardBody className="space-y-6">
                <Stepper
                  steps={[
                    { label: 'Explore', description: 'Compare programs', status: 'complete' },
                    { label: 'Check reality', description: 'Costs & rules', status: 'current' },
                    { label: 'Apply', description: 'SOPs & deadlines', status: 'upcoming' },
                    { label: 'Visa prep', description: 'Official checklist', status: 'upcoming' },
                  ]}
                />
                <ProgressBar label="Sample checklist readiness" value={33} />
              </CardBody>
            </Card>

            <div className="grid gap-6 lg:grid-cols-2">
              <div className="space-y-3">
                <h2 className="gp-h3">Interactive checklist</h2>
                <Checklist items={checklist} onToggle={toggleChecklist} />
              </div>
              <Card padding="md" className="space-y-4">
                <h2 className="gp-h3">Timeline</h2>
                <Timeline
                  events={[
                    { id: 't1', date: '24 Dec 2026', title: 'Review official requirements', detail: 'Specimen milestone', tone: 'success' },
                    { id: 't2', date: '15 Jan 2027', title: 'Complete financial estimate', detail: 'Specimen milestone', tone: 'warning' },
                    { id: 't3', date: '1 Mar 2027', title: 'Target application window', detail: 'Specimen milestone' },
                  ]}
                />
              </Card>
            </div>

            <div className="space-y-3">
              <h2 className="gp-h3">Accessible comparison / data table</h2>
              <DataTable
                caption="UI specimen table showing column alignment and currency code formatting"
                rowKey={(r) => r.id}
                rows={[
                  { id: '1', item: 'Sample item A (Estimate)', amount: 'INR 1,20,000', period: 'One-time', status: 'estimate' as const },
                  { id: '2', item: 'Sample item B (Official)', amount: 'EUR 1,200', period: 'Per year', status: 'official_source' as const },
                  { id: '3', item: 'Sample item C (Stale)', amount: 'Check official site', period: '—', status: 'needs_review' as const },
                ]}
                columns={[
                  { key: 'item', header: 'Cost category', render: (r) => r.item },
                  { key: 'amount', header: 'Amount', align: 'right', render: (r) => r.amount },
                  { key: 'period', header: 'Period', render: (r) => r.period },
                  { key: 'status', header: 'Reliability', render: (r) => <StatusBadge status={r.status} /> },
                ]}
              />
              <Pagination page={page} totalPages={4} onPageChange={setPage} />
            </div>
          </div>
        )}
      </div>

      <Modal
        open={modalOpen}
        onClose={() => setModalOpen(false)}
        title="Sample modal dialog"
        description="Press Escape or click outside to close. Focus returns to the trigger button."
        footer={
          <>
            <Button variant="secondary" onClick={() => setModalOpen(false)}>
              Cancel
            </Button>
            <Button onClick={() => setModalOpen(false)}>Done</Button>
          </>
        }
      >
        <p className="text-sm text-ink-primary">
          Modals are reserved for short focused tasks and scroll safely on small mobile screens.
        </p>
      </Modal>

      <ConfirmDialog
        open={confirmOpen}
        onClose={() => setConfirmOpen(false)}
        onConfirm={() => {
          setConfirmOpen(false);
          showToast({ tone: 'danger', title: 'Confirmed destructive sample action' });
        }}
        title="Confirm sample deletion?"
        description="Irreversible actions always require explicit user confirmation before executing."
        confirmLabel="Delete sample"
      />
    </DashboardLayout>
  );
}
