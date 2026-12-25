import { useState, type FormEvent } from 'react';
import { ApiError } from '../services/apiClient';
import { submitFeedback, type FeedbackCategory } from '../services/dashboardApi';
import { ContentContainer, PublicLayout } from '../components/layout';
import { Button, Card, InlineAlert, Select, TextArea, TextInput } from '../components/ui';

export function ContactPage() {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [category, setCategory] = useState<FeedbackCategory>('general');
  const [message, setMessage] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [fieldErrors, setFieldErrors] = useState<Record<string, string>>({});
  const [successMessage, setSuccessMessage] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setError(null);
    setFieldErrors({});
    setSuccessMessage(null);

    const local: Record<string, string> = {};
    if (!name.trim()) local.name = 'Enter your name.';
    if (!email.trim()) local.email = 'Enter a valid email address.';
    if (message.trim().length < 10) {
      local.message = 'Please include at least 10 characters in your message.';
    }
    if (Object.keys(local).length > 0) {
      setFieldErrors(local);
      return;
    }

    setSubmitting(true);
    try {
      const res = await submitFeedback({
        name: name.trim(),
        email: email.trim(),
        category,
        message: message.trim(),
      });
      setSuccessMessage(res.message);
      setMessage('');
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.message);
        if (err.fieldErrors) setFieldErrors(err.fieldErrors);
      } else {
        setError('Could not send your message right now. Please try again.');
      }
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <PublicLayout>
      <section className="py-12">
        <ContentContainer className="mx-auto max-w-xl space-y-6">
          <div className="space-y-2 text-center">
            <h1 className="gp-display">Contact & feedback</h1>
            <p className="text-sm text-ink-secondary md:text-base">
              Report an outdated source, flag a bug, or share ideas to make GlobalPath more useful.
              Never include passwords, OTPs, or sensitive financial documents here.
            </p>
          </div>

          <Card padding="md" className="space-y-5">
            {successMessage && (
              <InlineAlert tone="success" title="Feedback saved">
                {successMessage}
              </InlineAlert>
            )}
            {error && (
              <InlineAlert tone="danger" title="Could not submit">
                {error}
              </InlineAlert>
            )}

            <form onSubmit={handleSubmit} noValidate className="space-y-4">
              <TextInput
                label="Your name"
                required
                value={name}
                onChange={(e) => setName(e.target.value)}
                error={fieldErrors.name}
              />
              <TextInput
                label="Email address"
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                error={fieldErrors.email}
              />
              <Select
                label="Topic"
                value={category}
                onChange={(e) => setCategory(e.target.value as FeedbackCategory)}
                options={[
                  { value: 'general', label: 'General feedback' },
                  { value: 'data_correction', label: 'Data or source correction' },
                  { value: 'bug_report', label: 'Bug report' },
                  { value: 'feature_idea', label: 'Feature suggestion' },
                  { value: 'privacy', label: 'Privacy question' },
                ]}
              />
              <TextArea
                label="Message"
                required
                rows={5}
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                hint="Minimum 10 characters. Do not share bank details, passwords, or IDs."
                error={fieldErrors.message}
              />
              <Button type="submit" fullWidth loading={submitting}>
                Send feedback
              </Button>
            </form>
          </Card>
        </ContentContainer>
      </section>
    </PublicLayout>
  );
}
