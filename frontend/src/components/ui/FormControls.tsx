import {
  useId,
  useState,
  type InputHTMLAttributes,
  type ReactNode,
  type SelectHTMLAttributes,
  type TextareaHTMLAttributes,
} from 'react';
import { AlertCircle, Eye, EyeOff, Upload } from 'lucide-react';
import { cn } from '../../utils/format';

export interface FormFieldProps {
  id: string;
  label: string;
  required?: boolean;
  optional?: boolean;
  hint?: string;
  error?: string;
  children: ReactNode;
  className?: string;
}

export function FormField({
  id,
  label,
  required,
  optional,
  hint,
  error,
  children,
  className,
}: FormFieldProps) {
  return (
    <div className={cn('space-y-1.5', className)}>
      <div className="flex items-baseline justify-between gap-2">
        <label htmlFor={id} className="block text-sm font-medium text-ink-primary">
          {label}
          {required && (
            <span className="ml-1 text-danger" aria-hidden="true">
              *
            </span>
          )}
        </label>
        {optional && <span className="text-xs text-ink-secondary">Optional</span>}
      </div>
      {children}
      {hint && !error && (
        <p id={`${id}-hint`} className="text-xs text-ink-secondary">
          {hint}
        </p>
      )}
      {error && (
        <p
          id={`${id}-error`}
          role="alert"
          className="flex items-start gap-1.5 text-xs font-medium text-danger"
        >
          <AlertCircle className="mt-0.5 h-3.5 w-3.5 shrink-0" aria-hidden="true" />
          <span>{error}</span>
        </p>
      )}
    </div>
  );
}

const INPUT_BASE =
  'block w-full min-h-[44px] rounded-[var(--gp-radius-control)] border bg-surface px-3.5 py-2.5 text-sm text-ink-primary placeholder:text-ink-secondary/75 transition-colors disabled:cursor-not-allowed disabled:bg-surface-muted disabled:text-ink-secondary';

export interface TextInputProps extends InputHTMLAttributes<HTMLInputElement> {
  label: string;
  hint?: string;
  error?: string;
  optional?: boolean;
}

export function TextInput({
  id: idProp,
  label,
  hint,
  error,
  required,
  optional,
  className,
  ...rest
}: TextInputProps) {
  const autoId = useId();
  const id = idProp ?? autoId;
  const describedBy = error ? `${id}-error` : hint ? `${id}-hint` : undefined;

  return (
    <FormField
      id={id}
      label={label}
      required={required}
      optional={optional}
      hint={hint}
      error={error}
    >
      <input
        id={id}
        required={required}
        aria-invalid={Boolean(error) || undefined}
        aria-describedby={describedBy}
        className={cn(
          INPUT_BASE,
          error ? 'border-danger focus-visible:outline-danger' : 'border-line hover:border-line-strong',
          className,
        )}
        {...rest}
      />
    </FormField>
  );
}

export function PasswordInput({
  id: idProp,
  label,
  hint,
  error,
  required,
  optional,
  className,
  ...rest
}: Omit<TextInputProps, 'type'>) {
  const autoId = useId();
  const id = idProp ?? autoId;
  const [visible, setVisible] = useState(false);
  const describedBy = error ? `${id}-error` : hint ? `${id}-hint` : undefined;

  return (
    <FormField
      id={id}
      label={label}
      required={required}
      optional={optional}
      hint={hint}
      error={error}
    >
      <div className="relative">
        <input
          id={id}
          type={visible ? 'text' : 'password'}
          required={required}
          aria-invalid={Boolean(error) || undefined}
          aria-describedby={describedBy}
          className={cn(
            INPUT_BASE,
            'pr-11',
            error ? 'border-danger focus-visible:outline-danger' : 'border-line hover:border-line-strong',
            className,
          )}
          {...rest}
        />
        <button
          type="button"
          onClick={() => setVisible((v) => !v)}
          aria-label={visible ? 'Hide password' : 'Show password'}
          className="absolute right-1 top-1/2 flex h-9 w-9 -translate-y-1/2 items-center justify-center rounded-[var(--gp-radius-control)] text-ink-secondary hover:bg-surface-muted cursor-pointer"
        >
          {visible ? (
            <EyeOff className="h-4 w-4" aria-hidden="true" />
          ) : (
            <Eye className="h-4 w-4" aria-hidden="true" />
          )}
        </button>
      </div>
    </FormField>
  );
}

export interface TextAreaProps extends TextareaHTMLAttributes<HTMLTextAreaElement> {
  label: string;
  hint?: string;
  error?: string;
  optional?: boolean;
}

export function TextArea({
  id: idProp,
  label,
  hint,
  error,
  required,
  optional,
  className,
  rows = 4,
  ...rest
}: TextAreaProps) {
  const autoId = useId();
  const id = idProp ?? autoId;
  const describedBy = error ? `${id}-error` : hint ? `${id}-hint` : undefined;

  return (
    <FormField
      id={id}
      label={label}
      required={required}
      optional={optional}
      hint={hint}
      error={error}
    >
      <textarea
        id={id}
        rows={rows}
        required={required}
        aria-invalid={Boolean(error) || undefined}
        aria-describedby={describedBy}
        className={cn(
          INPUT_BASE,
          'resize-y',
          error ? 'border-danger focus-visible:outline-danger' : 'border-line hover:border-line-strong',
          className,
        )}
        {...rest}
      />
    </FormField>
  );
}

export interface SelectOption {
  value: string;
  label: string;
  disabled?: boolean;
}

export interface SelectProps extends SelectHTMLAttributes<HTMLSelectElement> {
  label: string;
  options: SelectOption[];
  placeholder?: string;
  hint?: string;
  error?: string;
  optional?: boolean;
}

export function Select({
  id: idProp,
  label,
  options,
  placeholder,
  hint,
  error,
  required,
  optional,
  className,
  ...rest
}: SelectProps) {
  const autoId = useId();
  const id = idProp ?? autoId;
  const describedBy = error ? `${id}-error` : hint ? `${id}-hint` : undefined;

  return (
    <FormField
      id={id}
      label={label}
      required={required}
      optional={optional}
      hint={hint}
      error={error}
    >
      <select
        id={id}
        required={required}
        aria-invalid={Boolean(error) || undefined}
        aria-describedby={describedBy}
        className={cn(
          INPUT_BASE,
          error ? 'border-danger focus-visible:outline-danger' : 'border-line hover:border-line-strong',
          className,
        )}
        {...rest}
      >
        {placeholder && (
          <option value="" disabled={required}>
            {placeholder}
          </option>
        )}
        {options.map((opt) => (
          <option key={opt.value} value={opt.value} disabled={opt.disabled}>
            {opt.label}
          </option>
        ))}
      </select>
    </FormField>
  );
}

export interface CurrencyInputProps {
  id?: string;
  label: string;
  amount: string;
  currency: string;
  currencies?: string[];
  onAmountChange: (value: string) => void;
  onCurrencyChange: (value: string) => void;
  hint?: string;
  error?: string;
  required?: boolean;
  optional?: boolean;
  placeholder?: string;
  disabled?: boolean;
}

export function CurrencyInput({
  id: idProp,
  label,
  amount,
  currency,
  currencies = ['INR', 'USD', 'GBP', 'EUR', 'CAD', 'AUD'],
  onAmountChange,
  onCurrencyChange,
  hint,
  error,
  required,
  optional,
  placeholder = '0',
  disabled,
}: CurrencyInputProps) {
  const autoId = useId();
  const id = idProp ?? autoId;
  const describedBy = error ? `${id}-error` : hint ? `${id}-hint` : undefined;

  return (
    <FormField
      id={id}
      label={label}
      required={required}
      optional={optional}
      hint={hint}
      error={error}
    >
      <div className="flex gap-2">
        <select
          aria-label={`${label} currency code`}
          value={currency}
          disabled={disabled}
          onChange={(e) => onCurrencyChange(e.target.value)}
          className={cn(
            'min-h-[44px] w-24 shrink-0 rounded-[var(--gp-radius-control)] border border-line bg-surface-muted px-2.5 py-2 text-sm font-semibold text-brand-900',
            'disabled:cursor-not-allowed disabled:text-ink-secondary',
          )}
        >
          {currencies.map((code) => (
            <option key={code} value={code}>
              {code}
            </option>
          ))}
        </select>
        <input
          id={id}
          type="number"
          inputMode="decimal"
          min="0"
          step="any"
          value={amount}
          disabled={disabled}
          required={required}
          placeholder={placeholder}
          aria-invalid={Boolean(error) || undefined}
          aria-describedby={describedBy}
          onChange={(e) => onAmountChange(e.target.value)}
          className={cn(
            INPUT_BASE,
            'flex-1',
            error ? 'border-danger focus-visible:outline-danger' : 'border-line hover:border-line-strong',
          )}
        />
      </div>
    </FormField>
  );
}

export interface CheckboxProps extends Omit<InputHTMLAttributes<HTMLInputElement>, 'type'> {
  label: string;
  description?: string;
}

export function Checkbox({ id: idProp, label, description, className, ...rest }: CheckboxProps) {
  const autoId = useId();
  const id = idProp ?? autoId;

  return (
    <label
      htmlFor={id}
      className={cn(
        'flex min-h-[44px] cursor-pointer items-start gap-3 rounded-[var(--gp-radius-control)] py-2',
        rest.disabled && 'cursor-not-allowed opacity-65',
        className,
      )}
    >
      <input
        id={id}
        type="checkbox"
        className="mt-0.5 h-4 w-4 shrink-0 rounded border-line-strong accent-brand-700"
        {...rest}
      />
      <span className="min-w-0 space-y-0.5">
        <span className="block text-sm font-medium text-ink-primary">{label}</span>
        {description && <span className="block text-xs text-ink-secondary">{description}</span>}
      </span>
    </label>
  );
}

export interface RadioGroupProps {
  name: string;
  legend: string;
  options: Array<{ value: string; label: string; description?: string }>;
  value: string;
  onChange: (value: string) => void;
  error?: string;
  hint?: string;
}

export function RadioGroup({
  name,
  legend,
  options,
  value,
  onChange,
  error,
  hint,
}: RadioGroupProps) {
  return (
    <fieldset className="space-y-2">
      <legend className="text-sm font-medium text-ink-primary">{legend}</legend>
      {hint && !error && <p className="text-xs text-ink-secondary">{hint}</p>}
      <div className="space-y-1">
        {options.map((opt) => (
          <label
            key={opt.value}
            className={cn(
              'flex min-h-[44px] cursor-pointer items-start gap-3 rounded-[var(--gp-radius-control)] border px-3.5 py-2.5 transition-colors',
              value === opt.value
                ? 'border-brand-700 bg-brand-50'
                : 'border-line bg-surface hover:border-line-strong',
            )}
          >
            <input
              type="radio"
              name={name}
              value={opt.value}
              checked={value === opt.value}
              onChange={() => onChange(opt.value)}
              className="mt-0.5 h-4 w-4 shrink-0 accent-brand-700"
            />
            <span className="min-w-0 space-y-0.5">
              <span className="block text-sm font-medium text-ink-primary">{opt.label}</span>
              {opt.description && (
                <span className="block text-xs text-ink-secondary">{opt.description}</span>
              )}
            </span>
          </label>
        ))}
      </div>
      {error && (
        <p role="alert" className="text-xs font-medium text-danger">
          {error}
        </p>
      )}
    </fieldset>
  );
}

export interface FileUploadControlProps {
  id?: string;
  label: string;
  acceptLabel: string;
  maxSizeLabel: string;
  accept?: string;
  error?: string;
  selectedFileName?: string;
  onFileSelect?: (file: File | null) => void;
  privacyNote?: string;
}

export function FileUploadControl({
  id: idProp,
  label,
  acceptLabel,
  maxSizeLabel,
  accept = '.pdf,.docx,.png,.jpg,.jpeg',
  error,
  selectedFileName,
  onFileSelect,
  privacyNote = 'Files are kept private and are never publicly accessible. Never upload banking passwords or OTP screenshots.',
}: FileUploadControlProps) {
  const autoId = useId();
  const id = idProp ?? autoId;

  return (
    <FormField
      id={id}
      label={label}
      hint={`${acceptLabel} · Max ${maxSizeLabel}. ${privacyNote}`}
      error={error}
    >
      <label
        htmlFor={id}
        className={cn(
          'flex min-h-[104px] cursor-pointer flex-col items-center justify-center rounded-[var(--gp-radius-card)] border border-dashed bg-surface px-4 py-5 text-center transition-colors hover:bg-surface-muted',
          error ? 'border-danger bg-danger-bg/40' : 'border-line-strong',
        )}
      >
        <Upload className="mb-2 h-5 w-5 text-brand-700" aria-hidden="true" />
        <span className="text-sm font-semibold text-brand-700">
          {selectedFileName ? selectedFileName : 'Choose a file to upload'}
        </span>
        <span className="mt-0.5 text-xs text-ink-secondary">
          {acceptLabel} (up to {maxSizeLabel})
        </span>
        <input
          id={id}
          type="file"
          accept={accept}
          className="sr-only"
          onChange={(e) => onFileSelect?.(e.target.files?.[0] ?? null)}
        />
      </label>
    </FormField>
  );
}
