import React, { useMemo, useEffect, useState } from 'react';
import { Check } from 'lucide-react';
import { EmptyState, ErrorBanner, LoadingRow } from './LiveState.jsx';
import SubstepReportCard from './SubstepReportCard.jsx';
import { useLiveJson } from './library.js';

// Unified sub-step rail. Every stop's sub-steps (0A-0D, 1A-1F, 2A-2D,
// 2.5A-2.5C, 3A-3E + 4A-4C, 5A-5D) come from the backend ledger at
// /api/v2/subjects/{slug}/substeps. Nothing is derived here: the statuses,
// bullets and Allure links are exactly what the backend reports, and a
// missing subject shows an empty state instead of invented nodes.

const STATE_LABEL = {
  PASS: 'PASS',
  LIVE: 'LIVE',
  FAIL: 'FAIL',
  PAUSED: 'PAUSED',
  STALE: 'STALE',
  PARTIAL: 'PARTIAL',
  WAITING_OWNER: 'WAITING_OWNER',
  IDLE: 'IDLE',
};

const TONE_BY_STATE = {
  PASS: 'pass',
  LIVE: 'live',
  FAIL: 'fail',
  PAUSED: 'paused',
  STALE: 'paused',
  PARTIAL: 'paused',
  WAITING_OWNER: 'waiting',
  IDLE: 'idle',
};

function usePrefersReducedMotion() {
  const [prefers, setPrefers] = useState(false);
  useEffect(() => {
    if (typeof window === 'undefined' || !window.matchMedia) return undefined;
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    setPrefers(Boolean(mq.matches));
    const onChange = (event) => setPrefers(Boolean(event.matches));
    if (mq.addEventListener) mq.addEventListener('change', onChange);
    else if (mq.addListener) mq.addListener(onChange);
    return () => {
      if (mq.removeEventListener) mq.removeEventListener('change', onChange);
      else if (mq.removeListener) mq.removeListener(onChange);
    };
  }, []);
  return prefers;
}

function StatusBadge({ state, reduced }) {
  if (state === 'PASS') {
    return (
      <span className="badge badge-ok inline-flex items-center gap-1">
        <Check size={10} aria-hidden="true" />
        PASS
      </span>
    );
  }
  if (state === 'LIVE') {
    return (
      <span className="substep-badge--live">
        <span
          aria-hidden="true"
          className={`h-1.5 w-1.5 rounded-full bg-[var(--live-teal)] ${reduced ? '' : 'animate-pulse'}`}
        />
        LIVE
      </span>
    );
  }
  // PARTIAL, STALE and PAUSED all mean "not finished, not healthy yet": amber.
  if (state === 'FAIL') return <span className="badge badge-danger">FAIL</span>;
  if (state === 'PARTIAL' || state === 'STALE' || state === 'PAUSED') {
    return <span className="badge badge-warn">{state}</span>;
  }
  if (state === 'WAITING_OWNER') return <span className="substep-badge--waiting">WAITING_OWNER</span>;
  return <span className="badge">IDLE</span>;
}

function nodeClass(state, selected) {
  if (selected) {
    return 'border-[var(--primary)] bg-[var(--muted-bg)] shadow-sm ring-2 ring-[var(--ring)]/20';
  }
  if (state === 'LIVE') return 'border-[var(--accent)] bg-[var(--accent)]/5 shadow-sm';
  if (state === 'PASS') return 'border-[var(--success)]/40 bg-[var(--success)]/5 hover:bg-[var(--success)]/10';
  if (state === 'FAIL') return 'border-[var(--danger)]/50 bg-[var(--danger)]/5';
  if (state === 'PARTIAL' || state === 'STALE' || state === 'PAUSED') {
    return 'border-[var(--accent)]/50 bg-[var(--accent)]/5 hover:bg-[var(--accent)]/10';
  }
  return 'border-[var(--border)] bg-[var(--surface)] hover:border-[var(--accent-2)] hover:bg-[var(--muted-bg)]';
}

// A connector is filled only after a node that actually passed.
const connectorStyle = (status) =>
  status === 'PASS' ? 'bg-[var(--success)]/70' : 'bg-[var(--border)]';

function SubstepNode({ item, selected, onSelect, reduced }) {
  const state = item.status || 'IDLE';
  return (
    <button
      type="button"
      onClick={() => onSelect(item)}
      aria-label={`${item.id} ${item.label} - ${STATE_LABEL[state] || state}`}
      aria-current={selected ? 'step' : undefined}
      className={`group flex w-44 flex-col items-start rounded-lg border px-2.5 py-1.5 text-left transition-all duration-200 ease-out focus-ring ${nodeClass(
        state,
        selected
      )}`}
    >
      <span className="flex w-full items-center justify-between gap-1.5">
        <span className="inline-flex h-6 min-w-[2.1rem] items-center justify-center rounded-md border border-[var(--border)] px-1.5 text-[11px] font-bold text-[var(--text)]">
          {item.id}
        </span>
        <StatusBadge state={state} reduced={reduced} />
      </span>
      <span className="mt-1 block w-full break-words whitespace-normal text-[11px] font-semibold leading-snug text-[var(--text)]">
        {item.label}
      </span>
    </button>
  );
}

export default function SubstepPipelineTrack({
  apiBase = '',
  subject = '',
  activeStepFilter = null,
  selectedSubstepId = null,
  onSelectSubstep = null,
  onOpenReports = null,
  reducedMotion = false,
}) {
  const [openReport, setOpenReport] = useState(null);
  const prefersReduced = usePrefersReducedMotion();
  const reduced = Boolean(reducedMotion) || prefersReduced;

  const ledger = useLiveJson(
    apiBase,
    subject ? `/api/v2/subjects/${encodeURIComponent(subject)}/substeps` : null
  );

  // The ledger is a snapshot: refresh it when the workspace changes and when
  // the tab becomes visible again, so a step that finished elsewhere shows
  // up without a manual reload.
  const reloadLedger = ledger.reload;
  useEffect(() => {
    if (!subject) return undefined;
    reloadLedger();
    function onVisible() {
      if (document.visibilityState === 'visible') reloadLedger();
    }
    document.addEventListener('visibilitychange', onVisible);
    return () => document.removeEventListener('visibilitychange', onVisible);
  }, [subject, reloadLedger]);

  const data = ledger.data;
  const allStops = useMemo(() => (Array.isArray(data?.stops) ? data.stops : []), [data]);

  // The active stop is exactly the stepper stop id the backend uses
  // ('0', '1', '2', '2.5', '3-4', '5'). Step 2.5 is a real stop in that list,
  // so it no longer needs the old null-filter workaround.
  const visibleStops = useMemo(() => {
    if (activeStepFilter && activeStepFilter !== 'home') {
      return allStops.filter((s) => String(s.stop) === String(activeStepFilter));
    }
    return allStops;
  }, [allStops, activeStepFilter]);

  const flat = useMemo(() => visibleStops.flatMap((s) => s.substeps || []), [visibleStops]);
  const passed = flat.filter((s) => s.status === 'PASS').length;
  const percent = flat.length > 0 ? Math.round((passed / flat.length) * 100) : 0;
  const hasLive = flat.some((s) => s.status === 'LIVE');
  // Counts for the nodes on screen, in the same honest vocabulary as the
  // backend ladder (a partial count is never folded into PASS).
  const counts = useMemo(() => {
    const out = {};
    for (const s of flat) out[s.status] = (out[s.status] || 0) + 1;
    return out;
  }, [flat]);

  // ESC closes the report card.
  useEffect(() => {
    function handleKeyDown(e) {
      if (e.key === 'Escape' && openReport) setOpenReport(null);
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [openReport]);

  const selectItem = (item) => {
    if (onSelectSubstep) onSelectSubstep(item);
    setOpenReport((prev) => (prev && prev.item.id === item.id ? null : { item }));
  };

  const isSelected = (id) => selectedSubstepId === id || (openReport && openReport.item.id === id);

  const currentStopLabel =
    visibleStops.length === 1 ? visibleStops[0].label : 'All Steps';

  const reportCard = openReport ? (
    <SubstepReportCard
      title={openReport.item.label}
      code={openReport.item.id}
      badge={STATE_LABEL[openReport.item.status] || openReport.item.status}
      badgeTone={TONE_BY_STATE[openReport.item.status] || 'idle'}
      bullets={openReport.item.bullets || null}
      traceHref={openReport.item.allure_url || ''}
      traceLabel="Open Detailed Allure Report"
      onOpenTrace={onOpenReports}
      onClose={() => setOpenReport(null)}
    />
  ) : null;

  return (
    <section
      aria-label="Substep Pipeline Track"
      className="w-full rounded-xl border border-[var(--border)] bg-[var(--surface)] px-4 py-3 shadow-sm stagger-in"
      style={{ animationDelay: reduced ? '0ms' : undefined }}
    >
      <div className="mb-2 flex flex-wrap items-center justify-between gap-2 panel-animate">
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
            Sub-Step Rail
          </span>
          <span className="badge">{currentStopLabel}</span>
          {counts && (
            <>
              <span className="badge badge-ok">{counts.PASS || 0} Pass</span>
              {(counts.PARTIAL || 0) > 0 && <span className="badge badge-warn">{counts.PARTIAL} Partial</span>}
              {(counts.STALE || 0) > 0 && <span className="badge badge-warn">{counts.STALE} Stale</span>}
              {(counts.FAIL || 0) > 0 && <span className="badge badge-danger">{counts.FAIL} Fail</span>}
              {(counts.LIVE || 0) > 0 && (
                <span className="substep-badge--live">
                  <span
                    aria-hidden="true"
                    className={`h-1.5 w-1.5 rounded-full bg-[var(--live-teal)] ${reduced ? '' : 'animate-pulse'}`}
                  />
                  {counts.LIVE} Live
                </span>
              )}
              {(counts.WAITING_OWNER || 0) > 0 && (
                <span className="substep-badge--waiting">{counts.WAITING_OWNER} Waiting Owner</span>
              )}
            </>
          )}
        </div>
        <span className="text-[11px] text-[var(--muted-foreground)]">
          Click any sub-step to inspect it - ESC to close
        </span>
      </div>

      {ledger.loading && <LoadingRow label="Loading sub-step ledger..." />}
      {ledger.error && <ErrorBanner message={ledger.error} onRetry={ledger.reload} />}

      {!ledger.loading && !ledger.error && !subject && (
        <EmptyState
          title="No subject selected"
          detail="Open a book to see its sub-step ledger."
        />
      )}

      {!ledger.loading && !ledger.error && subject && visibleStops.length === 0 && (
        <EmptyState
          title="No sub-steps to show"
          detail="The backend ledger has no sub-steps for this workspace yet."
        />
      )}

      {!ledger.loading && !ledger.error && visibleStops.length > 0 && (
        <div className="space-y-2.5">
          <div>
            <div
              className="substep-progress"
              role="progressbar"
              aria-label={`${currentStopLabel} sub-step progress`}
              aria-valuemin={0}
              aria-valuemax={flat.length}
              aria-valuenow={passed}
            >
              <div
                className={`substep-progress__fill ${hasLive && !reduced ? 'substep-progress__fill--live' : ''}`}
                style={{ width: `${percent}%`, transition: reduced ? 'none' : undefined }}
              />
            </div>
            <div className="mt-1 flex flex-wrap items-center justify-between gap-1">
              <span className="text-[11px] font-semibold text-[var(--text)]">
                {passed}/{flat.length} - {percent}%
              </span>
              <span className="text-[10px] text-[var(--muted-foreground)]">
                Statuses come from the backend ledger; a partial count is never shown as PASS.
              </span>
            </div>
          </div>

          {visibleStops.map((stop) => (
            <div key={stop.stop}>
              {visibleStops.length > 1 && (
                <p className="mb-1 text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
                  {stop.label}
                </p>
              )}
              <div className="overflow-x-auto pb-1">
                <ol className="flex min-w-max items-center gap-1.5 stagger-in">
                  {(stop.substeps || []).map((item, idx, list) => {
                    const delay = reduced ? 0 : idx * 40;
                    return (
                      <li key={item.id} className="flex items-center" style={{ animationDelay: `${delay}ms` }}>
                        <SubstepNode
                          item={item}
                          selected={isSelected(item.id)}
                          onSelect={selectItem}
                          reduced={reduced}
                        />
                        {idx < list.length - 1 && (
                          <div
                            aria-hidden="true"
                            className={`mx-0.5 h-0.5 w-3.5 rounded transition-colors duration-300 ${connectorStyle(item.status)}`}
                            style={{ opacity: item.status === 'PASS' ? 1 : 0.5 }}
                          />
                        )}
                      </li>
                    );
                  })}
                </ol>
              </div>
            </div>
          ))}
        </div>
      )}

      {reportCard && <div className="mt-3">{reportCard}</div>}
    </section>
  );
}
