/**
 * Utility helpers for presentation formatting ONLY (zero business logic).
 * Conventions follow 07_CONTENT_AND_MICROCOPY.md:
 *   - Always show ISO currency codes, e.g., EUR 1,200 or INR 1,20,000.
 *   - Always show unambiguous dates, e.g., 24 Dec 2026.
 */

export function cn(...classes: Array<string | false | null | undefined>): string {
  return classes.filter(Boolean).join(' ');
}

export function formatMoney(
  amount: number | string,
  currencyCode: string,
  locale?: string,
): string {
  const numeric = typeof amount === 'string' ? Number(amount) : amount;
  if (!Number.isFinite(numeric)) {
    return `${currencyCode.toUpperCase()} —`;
  }
  const code = currencyCode.toUpperCase();
  const resolvedLocale = locale ?? (code === 'INR' ? 'en-IN' : 'en-GB');
  const formatted = new Intl.NumberFormat(resolvedLocale, {
    maximumFractionDigits: numeric % 1 === 0 ? 0 : 2,
  }).format(numeric);
  return `${code} ${formatted}`;
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

export function formatDate(isoDate: string): string {
  const parts = isoDate.split('T')[0].split('-');
  if (parts.length !== 3) return isoDate;
  const [year, month, day] = parts.map(Number);
  if (!year || !month || !day || month < 1 || month > 12) return isoDate;
  return `${day} ${MONTHS[month - 1]} ${year}`;
}
