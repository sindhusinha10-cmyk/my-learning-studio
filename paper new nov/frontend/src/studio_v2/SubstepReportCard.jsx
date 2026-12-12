import React from 'react';

// Shared 4-section report card for one substep or one report pillar.
// Every value is passed in by the caller: nothing here is invented when the
// backend has no data, and an empty section says so in words.

const TONE_BADGE = {
  pass: 'badge badge-ok',
  fail: 'badge badge-danger',
  paused: 'badge badge-warn',
  live: 'badge substep-badge--live',
  waiting: 'badge substep-badge--waiting',
  idle: 'badge',
};

function BulletList({ items, empty }) {
  if (!items || items.length === 0) {
    return <p className="text-[11px] text-[var(--muted-foreground)]">{empty}</p>;
  }
  return (
    <ul className="space-y-1">
      {items.map((item, idx) => (
        <li key={idx} className="flex gap-1.5 text-[11px] leading-snug text-[var(--text)]">
          <span aria-hidden="true" className="mt-[3px] h-1 w-1 flex-shrink-0 rounded-full bg-[var(--muted-foreground)]" />
          <span>{item}</span>
        </li>
      ))}
    </ul>
  );
}

const BULLET_SECTIONS = [
  ['Found', 'found'],
  ['Passed', 'passed'],
  ['Failed', 'failed'],
  ['Next', 'next'],
];

function bulletTone(key, text) {
  if (key !== 'failed') return 'text-[var(--text)]';
  const value = String(text || '');
  // "0 failures", "no failures", "none" are good news; anything else is red.
  return /^\s*(0|none|no)\b/i.test(value) ? 'text-[var(--muted-foreground)]' : 'text-[var(--danger)]';
}

export default function SubstepReportCard({
  title,
  code = '',
  badge = '',
  badgeTone = 'idle',
  testing = null,
  checks = [],
  found = [],
  left = [],
  bullets = null,
  traceHref = '',
  traceLabel = 'View Full Allure & Trace Report',
  onOpenTrace = null,
  onClose = null,
}) {
  return (
    <div
      className="card-2 panel-animate space-y-2.5"
      role="dialog"
      aria-label={`${code ? `${code} ` : ''}${title || 'Substep'} report`}
    >
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          {code && <span className="badge font-bold">{code}</span>}
          <span className="text-xs font-bold text-[var(--text)]">{title || 'Substep'}</span>
          {badge && <span className={TONE_BADGE[badgeTone] || TONE_BADGE.idle}>{badge}</span>}
        </div>
        {onClose && (
          <button type="button" onClick={onClose} className="btn text-[11px]">
            Close
          </button>
        )}
      </div>

      <div>
        <p className="text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
          Testing &amp; Validation
        </p>
        {testing ? (
          <p className="mt-0.5 text-[11px] text-[var(--text)]">
            {testing.summary || `${testing.passed ?? 0}/${testing.total ?? 0} checks passed`}
            {testing.failed ? ` | ${testing.failed} failing` : ' | nothing failing'}
          </p>
        ) : (
          <p className="mt-0.5 text-[11px] text-[var(--muted-foreground)]">
            No testing or validation counts recorded for this substep yet.
          </p>
        )}
      </div>

      {checks.length > 0 && (
        <div>
          <p className="text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
            Check Breakdown
          </p>
          <ul className="mt-0.5 space-y-0.5">
            {checks.map((check, idx) => (
              <li key={idx} className="flex flex-wrap items-baseline gap-1.5 text-[11px]">
                <span
                  className={
                    check.ok === true
                      ? 'badge badge-ok text-[9px]'
                      : check.ok === false
                        ? 'badge badge-danger text-[9px]'
                        : 'badge text-[9px]'
                  }
                >
                  {check.ok === true ? 'PASS' : check.ok === false ? 'FAIL' : 'NOT RUN'}
                </span>
                <span className="font-medium text-[var(--text)]">{check.name}</span>
                {check.detail && (
                  <span className="text-[10px] text-[var(--muted-foreground)]">{check.detail}</span>
                )}
              </li>
            ))}
          </ul>
        </div>
      )}

      {bullets ? (
        BULLET_SECTIONS.map(([label, key]) => (
          <div key={key}>
            <p className="text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
              {label}
            </p>
            <p className={`mt-0.5 text-[11px] leading-snug ${bulletTone(key, bullets[key])}`}>
              {bullets[key] || 'Nothing recorded.'}
            </p>
          </div>
        ))
      ) : (
        <div>
          <p className="text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
            What It Found
          </p>
          <div className="mt-0.5">
            <BulletList items={found} empty="Nothing recorded yet." />
          </div>
        </div>
      )}

      {!bullets && (
        <div>
          <p className="text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
            What Is Left / Blocked
          </p>
          <div className="mt-0.5">
            <BulletList items={left} empty="Nothing left or blocked." />
          </div>
        </div>
      )}

      <div className="border-t border-[var(--border)] pt-2">
        {traceHref ? (
          <a
            href={traceHref}
            onClick={onOpenTrace ? (event) => { event.preventDefault(); onOpenTrace(traceHref); } : undefined}
            className="btn btn-primary text-[11px]"
          >
            {traceLabel} -&gt;
          </a>
        ) : (
          <span className="text-[11px] text-[var(--muted-foreground)]">
            No Allure or trace report is available for this substep yet.
          </span>
        )}
      </div>
    </div>
  );
}
