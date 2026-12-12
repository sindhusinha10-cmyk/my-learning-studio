import React, { useState, useEffect, useMemo } from 'react';
import { useOnline } from './useOnline.js';

const STATUS_STYLES = {
  pass: 'btn-success',
  warn: 'btn-warn',
  fail: 'btn-danger',
  pending: 'btn-accent',
  idle: 'btn',
};

const DOT_STYLES = {
  pass: 'bg-[var(--success)]',
  warn: 'bg-[var(--accent)]',
  fail: 'bg-[var(--danger)]',
  pending: 'bg-[var(--accent)]',
  idle: 'bg-[var(--muted-foreground)]',
};

export default function StepReportBar({
  report = null,
  onOwnerGateClick = null,
  reducedMotion = false,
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
      className="card stagger-in panel-animate"
    >
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span className="text-xs font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
            Unified Step Report
          </span>
          <span className="badge">
            {report.stepLabel}
          </span>
        </div>

        <div className="flex flex-wrap items-center gap-2 stagger-in" style={{ animationDelay: '100ms' }}>
          {pillars.map((pillar, idx) => {
            const st = pillar.data?.status || 'idle';
            const isGatePending = pillar.key === 'ownerGate' && st === 'pending';
            const blockedOffline = isGatePending && !online;
            return (
              <button
                key={pillar.key}
                type="button"
                disabled={blockedOffline}
                title={blockedOffline ? 'Offline: reconnect to accept the Owner gate' : undefined}
                onClick={() => {
                  if (blockedOffline) return;
                  if (isGatePending && onOwnerGateClick) {
                    onOwnerGateClick(report);
                  } else {
                    setExpandedKey(expandedKey === pillar.key ? null : pillar.key);
                  }
                }}
                className={`btn ${STATUS_STYLES[st] || STATUS_STYLES.idle} stagger-in focus-ring max-md:min-h-[44px]`}
                style={{ animationDelay: `${150 + idx * 60}ms`, opacity: blockedOffline ? 0.5 : 1 }}
              >
                <span
                  className={`h-2 w-2 rounded-full ${DOT_STYLES[st] || DOT_STYLES.idle} transition-all duration-300 flex-shrink-0`}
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
        </div>
      </div>

      {activeDetail && (
        <div className="mt-2.5 panel-animate" role="dialog" aria-label={`${activeDetail.title} detail`}>
          <div className="card-2 flex flex-wrap items-center justify-between gap-2">
            <div>
              <span className="font-semibold text-[var(--text)]">{activeDetail.title}</span>
              <span className="mx-1.5 text-[var(--muted-foreground)]">-</span>
              <span className="text-[var(--muted-foreground)]">{activeDetail.data?.detail}</span>
            </div>
            <div className="flex items-center gap-2">
              <span className="badge">
                Owner/Agent: {activeDetail.data?.agent || 'Local Worker'}
              </span>
              <button
                type="button"
                onClick={() => setExpandedKey(null)}
                className="btn text-[11px]"
              >
                Close
              </button>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}