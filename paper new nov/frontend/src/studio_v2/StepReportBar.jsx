import React, { useState, useEffect, useMemo } from 'react';
import { useOnline } from './useOnline.js';
import SubstepReportCard from './SubstepReportCard.jsx';

// Status-driven tone for pillars that carry no pass/fail counts
// (Implementation, Owner Gate) and for summaries without a ratio.
const STATUS_TONE = {
  pass: 'success',
  warn: 'warn',
  fail: 'danger',
  pending: 'accent',
  idle: 'neutral',
};

const TONE_CLASS = {
  success: 'btn-success',
  warn: 'btn-warn',
  danger: 'btn-danger',
  accent: 'btn-accent',
  neutral: 'btn',
};

const TONE_DOT = {
  success: 'bg-[var(--success)]',
  warn: 'bg-[var(--accent)]',
  danger: 'bg-[var(--danger)]',
  accent: 'bg-[var(--accent)]',
  neutral: 'bg-[var(--muted-foreground)]',
};

const BADGE_TONE = {
  pass: 'pass',
  fail: 'fail',
  warn: 'paused',
  pending: 'waiting',
  idle: 'idle',
};

// Parse "12/14 passed, 2 failed" (or "14/14 passed") into counts. Returns
// null when the summary has no ratio, e.g. "ok", "failed" or "No report".
export function parseCounts(summary) {
  if (!summary) return null;
  const text = String(summary);
  const ratio = text.match(/(\d+)\s*\/\s*(\d+)/);
  if (!ratio) return null;
  const passed = Number(ratio[1]);
  const total = Number(ratio[2]);
  const failedMatch = text.match(/(\d+)\s+failed/);
  const failed = failedMatch ? Number(failedMatch[1]) : Math.max(total - passed, 0);
  return { summary: text, passed, total, failed };
}

// Every counted pillar is colored from its own pass counts, never from the
// step's rolled-up status: all passing is GREEN, mixed results are AMBER,
// and everything failing is CRIMSON. A stale or tampered report is never
// green, and a partial count (some passed, some pending) is amber even when
// nothing failed. Pillars without a ratio fall back to their own status tone.
function toneFor(pillar) {
  const status = pillar.data?.status || 'idle';
  if (status === 'fail') return 'danger';
  if (pillar.data?.stale || pillar.data?.tampered) return 'warn';
  const counts = parseCounts(pillar.data?.summary);
  if (counts && counts.total > 0) {
    if (counts.failed >= counts.total || counts.passed === 0) return 'danger';
    if (counts.failed > 0 || counts.passed < counts.total) return 'warn';
    return 'success';
  }
  return STATUS_TONE[status] || STATUS_TONE.idle;
}

export default function StepReportBar({
  report = null,
  onOwnerGateClick = null,
  onOpenReports = null,
  reducedMotion = false,
  subject = '',
  step = 'step1',
}) {
  const [expandedKey, setExpandedKey] = useState(null);
  const online = useOnline();

  const pillars = useMemo(() => (report ? [
    { key: 'implementation', title: 'Implementation', data: report.implementation },
    { key: 'testing', title: 'Testing', data: report.testing },
    { key: 'validation', title: 'Validation', data: report.validation },
    { key: 'ownerGate', title: 'Owner Gate', data: report.ownerGate },
  ] : []), [report]);

  const activeDetail = pillars.find((p) => p.key === expandedKey);

  const reportsHref = useMemo(() => {
    const params = [];
    if (subject) params.push(`subject=${encodeURIComponent(subject)}`);
    params.push(`step=${encodeURIComponent(step)}`);
    return `#/reports?${params.join('&')}`;
  }, [subject, step]);

  // ESC key to close expanded detail
  useEffect(() => {
    function handleEscape(e) {
      if (e.key === 'Escape' && expandedKey) {
        setExpandedKey(null);
      }
    }
    window.addEventListener('keydown', handleEscape);
    return () => window.removeEventListener('keydown', handleEscape);
  }, [expandedKey]);

  if (!report) {
    return null;
  }

  return (
    <section
      aria-label="Step Report Bar"
      className={`card ${reducedMotion ? '' : 'stagger-in panel-animate'}`}
    >
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
            Unified Step Report
          </span>
          <span className="badge">
            {report.stepLabel}
          </span>
        </div>

        <div
          className={`flex flex-wrap items-center gap-2 ${reducedMotion ? '' : 'stagger-in'}`}
          style={reducedMotion ? undefined : { animationDelay: '100ms' }}
        >
          {pillars.map((pillar, idx) => {
            const status = pillar.data?.status || 'idle';
            const tone = toneFor(pillar);
            const isGatePending = pillar.key === 'ownerGate' && status === 'pending';
            const blockedOffline = isGatePending && !online;
            return (
              <button
                key={pillar.key}
                type="button"
                disabled={blockedOffline}
                title={blockedOffline ? 'Offline: reconnect to accept the Owner gate' : undefined}
                aria-expanded={expandedKey === pillar.key}
                data-state={status}
                onClick={() => {
                  if (blockedOffline) return;
                  if (isGatePending && onOwnerGateClick) {
                    onOwnerGateClick(report);
                  } else {
                    setExpandedKey(expandedKey === pillar.key ? null : pillar.key);
                  }
                }}
                className={`btn ${TONE_CLASS[tone] || TONE_CLASS.neutral} ${reducedMotion ? '' : 'stagger-in'} focus-ring max-md:min-h-[44px]`}
                style={{
                  animationDelay: reducedMotion ? undefined : `${150 + idx * 60}ms`,
                  opacity: blockedOffline ? 0.5 : 1,
                }}
              >
                <span
                  className={`h-2 w-2 rounded-full ${TONE_DOT[tone] || TONE_DOT.neutral} flex-shrink-0 ${reducedMotion ? '' : 'transition-all duration-300'}`}
                  style={{
                    transform: expandedKey === pillar.key ? 'scale(1.2)' : 'scale(1)',
                    boxShadow: expandedKey === pillar.key ? '0 0 0 3px color-mix(in srgb, var(--ring) 30%, transparent)' : 'none',
                  }}
                />
                <span className="font-semibold">{pillar.title}:</span>
                <span>{pillar.data?.summary || 'Idle'}</span>
              </button>
            );
          })}
          <a
            href={reportsHref}
            onClick={onOpenReports ? (event) => { event.preventDefault(); onOpenReports(reportsHref); } : undefined}
            className="btn text-[11px]"
            aria-label={`Open detailed Allure report for ${subject || 'the current subject'} ${step}`}
          >
            Open Detailed Allure Report -&gt;
          </a>
        </div>
      </div>

      {activeDetail && (
        <div className={`mt-2.5 ${reducedMotion ? '' : 'panel-animate'}`}>
          <SubstepReportCard
            title={activeDetail.data?.title || activeDetail.title}
            code={report.stepLabel || ''}
            badge={String(activeDetail.data?.status || 'idle').toUpperCase()}
            badgeTone={BADGE_TONE[activeDetail.data?.status] || 'idle'}
            testing={
              activeDetail.key === 'testing' || activeDetail.key === 'validation'
                ? parseCounts(activeDetail.data?.summary)
                : null
            }
            checks={Array.isArray(activeDetail.data?.checks) ? activeDetail.data.checks : []}
            found={[
              activeDetail.data?.summary,
              activeDetail.data?.agent ? `Recorded by ${activeDetail.data.agent}` : '',
            ].filter(Boolean)}
            left={
              activeDetail.data?.status !== 'pass'
                ? [activeDetail.data?.detail].filter(Boolean)
                : []
            }
            traceHref={reportsHref}
            traceLabel="Open Allure Report"
            onClose={() => setExpandedKey(null)}
          />
        </div>
      )}
    </section>
  );
}
