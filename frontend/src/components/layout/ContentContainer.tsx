import type { ReactNode } from 'react';
import { cn } from '../../utils/format';

export function ContentContainer({
  className,
  children,
}: {
  className?: string;
  children: ReactNode;
}) {
  return (
    <div
      className={cn(
        'mx-auto w-full max-w-[var(--gp-container-max)] px-4 sm:px-6 lg:px-8',
        className,
      )}
    >
      {children}
    </div>
  );
}
