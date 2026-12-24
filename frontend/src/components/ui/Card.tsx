import type { HTMLAttributes, ReactNode } from 'react';
import { cn } from '../../utils/format';

export interface CardProps extends HTMLAttributes<HTMLDivElement> {
  variant?: 'default' | 'muted' | 'elevated';
  padding?: 'none' | 'sm' | 'md';
  children: ReactNode;
}

export function Card({
  variant = 'default',
  padding = 'none',
  className,
  children,
  ...rest
}: CardProps) {
  return (
    <div
      className={cn(
        'rounded-[var(--gp-radius-card)] border',
        variant === 'default' && 'bg-surface border-line',
        variant === 'muted' && 'bg-surface-muted border-line',
        variant === 'elevated' && 'bg-surface border-line shadow-[var(--gp-shadow-popover)]',
        padding === 'sm' && 'p-4',
        padding === 'md' && 'p-4 md:p-6',
        className,
      )}
      {...rest}
    >
      {children}
    </div>
  );
}

export function CardHeader({ className, children, ...rest }: HTMLAttributes<HTMLDivElement>) {
  return (
    <div className={cn('px-4 pt-4 md:px-6 md:pt-6', className)} {...rest}>
      {children}
    </div>
  );
}

export function CardBody({ className, children, ...rest }: HTMLAttributes<HTMLDivElement>) {
  return (
    <div className={cn('px-4 py-4 md:px-6 md:py-5', className)} {...rest}>
      {children}
    </div>
  );
}

export function CardFooter({ className, children, ...rest }: HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn(
        'flex flex-wrap items-center gap-2 border-t border-line px-4 py-3 md:px-6 md:py-4',
        className,
      )}
      {...rest}
    >
      {children}
    </div>
  );
}
