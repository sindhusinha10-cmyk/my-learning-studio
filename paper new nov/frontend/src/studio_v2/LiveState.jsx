import React from 'react';

// Shared honest states: an explicit error banner with retry, a loading row, and
// an empty state. Used everywhere the Studio would previously have shown demo
// data, so a backend failure is always visible instead of being masked.
export function ErrorBanner({ message, onRetry }) {
  return (
    <div
      role="alert"
      className="flex flex-wrap items-center justify-between gap-2 rounded-lg border px-3 py-2 text-xs"
      style={{ borderColor: 'var(--danger)', backgroundColor: 'color-mix(in srgb, var(--danger) 8%, var(--surface))', color: 'var(--danger)' }}
    >
      <span>
        <strong>Backend error:</strong> {message || 'request failed'}. No demo data is shown in its place.
      </span>
      {onRetry && (
        <button type="button" onClick={onRetry} className="btn btn-danger text-[11px]">
          Retry
        </button>
      )}
    </div>
  );
}

export function LoadingRow({ label = 'Loading live data...' }) {
  return (
    <div className="rounded-lg border border-dashed border-[var(--border)] bg-[var(--muted-bg)] px-3 py-2 text-xs text-[var(--muted-foreground)]">
      {label}
    </div>
  );
}

export function EmptyState({ title, detail }) {
  return (
    <div className="rounded-lg border border-dashed border-[var(--border)] bg-[var(--muted-bg)] px-3 py-3 text-xs text-[var(--muted-foreground)]">
      <div className="font-semibold text-[var(--text)]">{title}</div>
      {detail && <p className="mt-1">{detail}</p>}
    </div>
  );
}
