import React, { useMemo, useEffect, useState } from 'react';
import { Check } from 'lucide-react';
import { EmptyState } from './LiveState.jsx';
import SubstepReportCard from './SubstepReportCard.jsx';

// Fixed Step 1 sub-pipeline. The backend gate ledger carries a single step1
// entry (from /api/subjects steps), so per-substep states are derived from
// that one gate status and never from invented timings or pass counts.
const STEP1_SUBSTEPS = [
  { id: '1A', label: 'Source Linking' },
  { id: '1B', label: 'TOC Extraction' },
  { id: '1C', label: 'Consolidate & Clean' },
  { id: '1D', label: 'Coverage Analysis' },
  { id: '1E', label: 'Semantic Validation' },
  { id: '1F', label: 'Owner TOC Gate' },
];

const STATE_LABEL = {
  PASS: 'PASS',
  LIVE: 'LIVE',
  FAIL: 'FAIL',
  PAUSED: 'PAUSED',
  WAITING_OWNER: 'WAITING_OWNER',
};

const TONE_BY_STATE = {
  PASS: 'pass',
  LIVE: 'live',
  FAIL: 'fail',
  PAUSED: 'paused',
  WAITING_OWNER: 'waiting',
};

const ITEM_STATUS_BY_STATE = {
  PASS: 'complete',
  LIVE: 'active',
  FAIL: 'failed',
  PAUSED: 'idle',
  WAITING_OWNER: 'idle',
};

function stateFromItem(item) {
  if (item.status === 'complete') return 'PASS';
  if (item.status === 'active') return 'LIVE';
  if (item.status === 'failed') return 'FAIL';
  if (item.status === 'paused') return 'PAUSED';
  return 'WAITING_OWNER';
}

function isStep1Item(item) {
  const hay = `${item.id || ''} ${item.label || ''}`.toLowerCase();
  return String(item.step) === '1' || hay.includes('step1') || hay.includes('step 1');
}

function deriveStep1States(entry) {
  const states = STEP1_SUBSTEPS.map(() => 'WAITING_OWNER');
  if (!entry) return { states, mode: 'unknown' };
  if (entry.gate === 'fail' || entry.status === 'failed') {
    states[0] = 'FAIL';
    return { states, mode: 'failed' };
  }
  if (entry.gate === 'pass') {
    const accepted = /accept/i.test(String(entry.agent || ''));
    for (let i = 0; i < STEP1_SUBSTEPS.length - 1; i += 1) states[i] = 'PASS';
    states[STEP1_SUBSTEPS.length - 1] = accepted ? 'PASS' : 'WAITING_OWNER';
    return { states, mode: accepted ? 'accepted' : 'passed' };
  }
  states[0] = 'LIVE';
  return { states, mode: 'pending' };
}

function step1Caption(mode) {
  const base = 'Per-substep states follow the Step 1 gate ledger.';
  if (mode === 'unknown') return `${base} No Step 1 entry is in the ledger yet.`;
  if (mode === 'pending') return `${base} Step 1 is pending, so 1A is live and later substeps wait.`;
  if (mode === 'passed') return `${base} The gate passed; 1F waits for the Owner to accept the TOC.`;
  if (mode === 'accepted') return `${base} The gate passed and the Owner accepted the TOC.`;
  return `${base} The gate failed; 1A is flagged because the ledger does not name the failing substep.`;
}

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
  if (state === 'FAIL') return <span className="badge badge-danger">FAIL</span>;
  if (state === 'PAUSED') return <span className="badge badge-warn">PAUSED</span>;
  return <span className="substep-badge--waiting">WAITING_OWNER</span>;
}

function nodeClass(state, selected) {
  if (selected) {
    return 'border-[var(--primary)] bg-[var(--muted-bg)] shadow-sm ring-2 ring-[var(--ring)]/20';
  }
  if (state === 'LIVE') return 'border-[var(--accent)] bg-[var(--accent)]/5 shadow-sm';
  if (state === 'PASS') return 'border-[var(--success)]/40 bg-[var(--success)]/5 hover:bg-[var(--success)]/10';
  if (state === 'FAIL') return 'border-[var(--danger)]/50 bg-[var(--danger)]/5';
  return 'border-[var(--border)] bg-[var(--surface)] hover:border-[var(--accent-2)] hover:bg-[var(--muted-bg)]';
}

const connectorStyle = (status) =>
  status === 'complete' ? 'bg-[var(--success)]/70' : 'bg-[var(--border)]';

function buildReport(item, state, subject) {
  const gate = item.gate || 'pending';
  const found = [
    `Gate state: ${item.duration || 'PENDING'}`,
    `Actor: ${item.agent || 'System'}`,
  ];
  if (item.step) found.push(`Step: ${item.step}`);
  const left = [];
  if (gate === 'pending') left.push('Owner decision pending on the TOC gate');
  if (gate === 'fail') left.push('Gate failed - see the report for the failing checks');
  if (state === 'LIVE') left.push('Substep is running');
  const stepParam = item.step === '1' ? 'step1' : `step${item.step || '1'}`;
  // The app has no #/reports route: the reports hub is an in-shell view, so a
  // bare hash would silently re-route to the legacy step0 view. Keep the scope
  // on the hash and let the shell open its reports view when onOpenReports is
  // provided; traceHref stays for hosts that do have a reports route.
  const traceHref = subject
    ? `#/books/${encodeURIComponent(subject)}/1?report=${stepParam}`
    : '';
  return {
    title: item.label,
    code: item.id,
    badge: STATE_LABEL[state] || state,
    badgeTone: TONE_BY_STATE[state] || 'idle',
    testing: null,
    found,
    left,
    traceHref,
    traceLabel: item.step === '1' ? 'View Step 1 Report & Trace' : 'View Report & Trace',
  };
}

// Substep rail fed by the gate ledger (see substepsFromGates in library.js).
// There are no default demo substeps: an empty rail says so instead of
// inventing nodes, durations or agents.
export default function SubstepPipelineTrack({
  substeps = [],
  activeStepFilter = null,
  selectedSubstepId = null,
  onSelectSubstep = null,
  onOpenReports = null,
  reducedMotion = false,
  subject = '',
}) {
  const [openReport, setOpenReport] = useState(null);
  const prefersReduced = usePrefersReducedMotion();
  const reduced = Boolean(reducedMotion) || prefersReduced;

  const visibleSubsteps = useMemo(() => {
    if (!activeStepFilter || activeStepFilter === 'home') {
      return substeps;
    }
    return substeps.filter((item) => String(item.step) === String(activeStepFilter));
  }, [substeps, activeStepFilter]);

  const step1Entry = useMemo(
    () => substeps.find((item) => isStep1Item(item)) || null,
    [substeps]
  );

  const isStep1View = useMemo(() => {
    if (String(activeStepFilter) === '1') return true;
    return visibleSubsteps.length > 0 && visibleSubsteps.every((item) => isStep1Item(item));
  }, [activeStepFilter, visibleSubsteps]);

  const step1 = useMemo(() => {
    const derived = deriveStep1States(step1Entry);
    const items = STEP1_SUBSTEPS.map((def, idx) => {
      const state = derived.states[idx];
      let gate = 'pending';
      if (state === 'PASS') gate = 'pass';
      if (state === 'FAIL') gate = 'fail';
      if (def.id === '1F') gate = state === 'PASS' ? 'pass' : 'pending';
      return {
        id: def.id,
        step: '1',
        label: def.label,
        status: ITEM_STATUS_BY_STATE[state] || 'idle',
        gate,
        agent: step1Entry ? step1Entry.agent || 'System' : 'System',
        duration: STATE_LABEL[state] || state,
        state,
      };
    });
    const completed = items.filter((item) => item.state === 'PASS').length;
    const total = items.length;
    const percent = total > 0 ? Math.round((completed / total) * 100) : 0;
    return { items, completed, total, percent, mode: derived.mode, hasLive: items.some((item) => item.state === 'LIVE') };
  }, [step1Entry]);

  const stats = useMemo(() => {
    let completed = 0;
    let failed = 0;
    let active = null;
    for (const s of substeps) {
      if (s.status === 'complete') completed += 1;
      if (s.status === 'failed' || s.gate === 'fail') failed += 1;
      if (s.status === 'active') active = s;
    }
    return { completed, failed, total: substeps.length, active };
  }, [substeps]);

  // ESC closes the report card.
  useEffect(() => {
    function handleKeyDown(e) {
      if (e.key === 'Escape' && openReport) setOpenReport(null);
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [openReport]);

  const selectItem = (item, state) => {
    if (onSelectSubstep) onSelectSubstep(item);
    setOpenReport((prev) => (prev && prev.item.id === item.id ? null : { item, state }));
  };

  const isSelected = (id) => selectedSubstepId === id || (openReport && openReport.item.id === id);

  const reportCard = openReport ? (
    <SubstepReportCard
      {...buildReport(openReport.item, openReport.state, subject)}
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
            {isStep1View ? 'Step 1 Sub-Pipeline' : 'Gate Rail'}
          </span>
          {!isStep1View && stats.total > 0 && (
            <span className="badge">
              {stats.completed}/{stats.total} Passed
            </span>
          )}
          {!isStep1View && stats.active && (
            <span className="badge badge-warn inline-flex items-center gap-1.5">
              <span
                className={`h-2 w-2 rounded-full bg-[var(--accent)] ${reduced ? '' : 'animate-pulse'}`}
              />
              Active: {stats.active.id} {stats.active.label}
            </span>
          )}
          {!isStep1View && stats.failed > 0 && (
            <span className="badge badge-danger">{stats.failed} Gate Fail</span>
          )}
        </div>
        <span className="text-[11px] text-[var(--muted-foreground)]">
          Click any node to inspect the gate step - ESC to close
        </span>
      </div>

      {isStep1View ? (
        <div>
          <div className="mb-2">
            <div
              className="substep-progress"
              role="progressbar"
              aria-label="Step 1 progress"
              aria-valuemin={0}
              aria-valuemax={step1.total}
              aria-valuenow={step1.completed}
            >
              <div
                className={`substep-progress__fill ${step1.hasLive && !reduced ? 'substep-progress__fill--live' : ''}`}
                style={{ width: `${step1.percent}%`, transition: reduced ? 'none' : undefined }}
              />
            </div>
            <div className="mt-1 flex flex-wrap items-center justify-between gap-1">
              <span className="text-[11px] font-semibold text-[var(--text)]">
                {step1.completed}/{step1.total} - {step1.percent}%
              </span>
              <span className="text-[10px] text-[var(--muted-foreground)]">{step1Caption(step1.mode)}</span>
            </div>
          </div>

          <ol className="grid grid-cols-2 gap-1.5 sm:grid-cols-3 lg:grid-cols-6">
            {step1.items.map((item) => {
              const selected = isSelected(item.id);
              return (
                <li key={item.id}>
                  <button
                    type="button"
                    onClick={() => selectItem(item, item.state)}
                    aria-label={`${item.id} ${item.label} - ${STATE_LABEL[item.state]}`}
                    aria-current={selected ? 'step' : undefined}
                    className={`flex w-full flex-col rounded-lg border px-2.5 py-1.5 text-left transition-all duration-200 ease-out focus-ring ${nodeClass(
                      item.state,
                      selected
                    )}`}
                  >
                    <span className="flex w-full items-center justify-between gap-1.5">
                      <span className="inline-flex h-6 min-w-[2.1rem] items-center justify-center rounded-md border border-[var(--border)] px-1.5 text-[11px] font-bold text-[var(--text)]">
                        {item.id}
                      </span>
                      <StatusBadge state={item.state} reduced={reduced} />
                    </span>
                    <span className="mt-1 block break-words text-[11px] font-semibold leading-snug text-[var(--text)]">
                      {item.label}
                    </span>
                  </button>
                </li>
              );
            })}
          </ol>
        </div>
      ) : visibleSubsteps.length === 0 ? (
        <EmptyState
          title="No gate steps to show"
          detail="The backend gate ledger for this book has no steps for this workspace yet."
        />
      ) : (
        <div className="overflow-x-auto pb-1">
          <ol className="flex min-w-max items-center gap-1.5 stagger-in">
            {visibleSubsteps.map((item, idx) => {
              const state = stateFromItem(item);
              const selected = isSelected(item.id);
              const delay = reduced ? 0 : idx * 60;
              return (
                <li key={item.id} className="flex items-center" style={{ animationDelay: `${delay}ms` }}>
                  <button
                    type="button"
                    onClick={() => selectItem(item, state)}
                    aria-label={`${item.id} ${item.label} - ${STATE_LABEL[state]}`}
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

                  {idx < visibleSubsteps.length - 1 && (
                    <div
                      aria-hidden="true"
                      className={`mx-0.5 h-0.5 w-3.5 rounded transition-colors duration-300 ${connectorStyle(item.status)}`}
                      style={{ opacity: item.status === 'complete' ? 1 : 0.5 }}
                    />
                  )}
                </li>
              );
            })}
          </ol>
        </div>
      )}

      {reportCard && <div className="mt-3">{reportCard}</div>}
    </section>
  );
}
