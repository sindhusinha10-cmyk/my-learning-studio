import React, { useMemo, useEffect, useState } from 'react';

export const DEFAULT_SUBSTEPS = [
  { id: '0A', step: '0', label: 'Ingest', status: 'complete', duration: '4s', gate: 'pass', agent: 'Local Worker' },
  { id: '0B', step: '0', label: 'OCR Parse', status: 'complete', duration: '18s', gate: 'pass', agent: 'Local Worker' },
  { id: '0C', step: '0', label: 'OCR Gate', status: 'complete', duration: '2s', gate: 'pass', agent: 'Kilo' },
  { id: '0D', step: '0', label: 'Quarantine', status: 'complete', duration: '3s', gate: 'pass', agent: 'Kilo' },
  { id: '1A', step: '1', label: 'Story Draft', status: 'complete', duration: '24s', gate: 'pass', agent: 'Researcher 2' },
  { id: '1B', step: '1', label: 'TOC Skeleton', status: 'complete', duration: '11s', gate: 'pass', agent: 'Aniket' },
  { id: '1C', step: '1', label: 'Scope Audit', status: 'complete', duration: '9s', gate: 'pass', agent: 'Qoder' },
  { id: '1D', step: '1', label: 'TOC Diff', status: 'complete', duration: '5s', gate: 'pass', agent: 'Kilo' },
  { id: '1E', step: '1', label: 'Gap Audit', status: 'complete', duration: '14s', gate: 'warn', agent: 'Researcher 2' },
  { id: '1F', step: '1', label: 'TOC Freeze', status: 'complete', duration: '1s', gate: 'pass', agent: 'Owner' },
  { id: '2A', step: '2', label: 'Claim Extract', status: 'complete', duration: '32s', gate: 'pass', agent: 'Researcher 2' },
  { id: '2B', step: '2', label: 'Orphan Cluster', status: 'complete', duration: '16s', gate: 'pass', agent: 'Aniket' },
  { id: '2C', step: '2', label: 'CA Bindings', status: 'complete', duration: '12s', gate: 'pass', agent: 'Qoder' },
  { id: '2D', step: '2', label: 'Claim Gate', status: 'complete', duration: '6s', gate: 'pass', agent: 'Kilo' },
  { id: '2.5', step: '2.5', label: 'Pilot Lab', status: 'complete', duration: '41s', gate: 'pass', agent: 'Aniket' },
  { id: '3A', step: '3-4', label: 'Twin Draft', status: 'complete', duration: '54s', gate: 'pass', agent: 'Kilo' },
  { id: '3B', step: '3-4', label: 'Exam Comp.', status: 'complete', duration: '29s', gate: 'pass', agent: 'Researcher 2' },
  { id: '3C', step: '3-4', label: 'Editorial Pass', status: 'complete', duration: '22s', gate: 'pass', agent: 'Aniket' },
  { id: '3D', step: '3-4', label: 'Citation Lock', status: 'complete', duration: '8s', gate: 'pass', agent: 'Qoder' },
  { id: '4A', step: '3-4', label: 'Visual Plan', status: 'complete', duration: '15s', gate: 'pass', agent: 'Kilo' },
  { id: '4B', step: '3-4', label: 'Provenance', status: 'active', duration: '19s', gate: 'pending', agent: 'Researcher 2' },
  { id: '4C', step: '3-4', label: 'Map Labels', status: 'idle', duration: '-', gate: 'idle', agent: 'Aniket' },
  { id: '4D', step: '3-4', label: 'Layout Compose', status: 'idle', duration: '-', gate: 'idle', agent: 'Local Worker' },
  { id: '4E', step: '3-4', label: 'AI Judge/P11', status: 'idle', duration: '-', gate: 'idle', agent: 'Qoder' },
  { id: '5A', step: '5', label: 'Split-Proof', status: 'idle', duration: '-', gate: 'idle', agent: 'Local Worker' },
  { id: '5B', step: '5', label: 'Preflight', status: 'idle', duration: '-', gate: 'idle', agent: 'Qoder' },
  { id: '5C', step: '5', label: 'SHA-256', status: 'idle', duration: '-', gate: 'idle', agent: 'Local Worker' },
  { id: '5D', step: '5', label: 'Owner Sign-Off', status: 'idle', duration: '-', gate: 'idle', agent: 'Owner' },
  { id: '5E', step: '5', label: 'Release/P15', status: 'idle', duration: '-', gate: 'idle', agent: 'Kilo' },
];

function gateBadgeStyle(gate) {
  if (gate === 'pass') return 'badge-ok';
  if (gate === 'fail') return 'badge-danger';
  if (gate === 'warn' || gate === 'pending') return 'badge-warn';
  return 'badge';
}

function gateLabel(gate) {
  if (gate === 'pass') return 'PASS';
  if (gate === 'fail') return 'FAIL';
  if (gate === 'warn') return 'WARN';
  if (gate === 'pending') return 'GATE';
  return 'WAIT';
}

function nodeRingStyle(status) {
  if (status === 'complete') return 'badge-ok';
  if (status === 'active') return 'badge-warn';
  if (status === 'failed') return 'badge-danger';
  return 'badge';
}

const connectorStyle = (status) =>
  status === 'complete' ? 'bg-[var(--success)]/70' : 'bg-[var(--border)]';

export default function SubstepPipelineTrack({
  substeps = DEFAULT_SUBSTEPS,
  activeStepFilter = null,
  selectedSubstepId = null,
  onSelectSubstep = null,
  reducedMotion = false,
}) {
  const [expandedSubstepId, setExpandedSubstepId] = useState(null);

  const visibleSubsteps = useMemo(() => {
    if (!activeStepFilter || activeStepFilter === 'home') {
      return substeps;
    }
    return substeps.filter((item) => item.step === activeStepFilter);
  }, [substeps, activeStepFilter]);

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

  // ESC to close expanded substep
  useEffect(() => {
    function handleKeyDown(e) {
      if (e.key === 'Escape' && expandedSubstepId) {
        setExpandedSubstepId(null);
      }
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [expandedSubstepId]);

  const toggleExpand = (id) => {
    setExpandedSubstepId((prev) => (prev === id ? null : id));
  };

  return (
    <section
      aria-label="Substep Pipeline Track"
      className="w-full rounded-xl border border-[var(--border)] bg-[var(--surface)] px-4 py-3 shadow-sm stagger-in"
      style={{ animationDelay: reducedMotion ? '0ms' : undefined }}
    >
      <div className="mb-2 flex flex-wrap items-center justify-between gap-2 panel-animate">
        <div className="flex items-center gap-2">
          <span className="text-xs font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
            Substep Rail (0A..5E + 2.5)
          </span>
          <span className="badge">
            {stats.completed}/{stats.total} Complete
          </span>
          {stats.active && (
            <span className="badge badge-warn inline-flex items-center gap-1.5">
              <span
                className={`h-2 w-2 rounded-full bg-[var(--accent)] ${
                  reducedMotion ? '' : 'animate-pulse'
                }`}
              />
              Active: {stats.active.id} {stats.active.label} ({stats.active.agent})
            </span>
          )}
          {stats.failed > 0 && (
            <span className="badge badge-danger">
              {stats.failed} Gate Fail
            </span>
          )}
        </div>
        <span className="text-[11px] text-[var(--muted-foreground)]">
          Click any node to inspect substep output &middot; ESC to close
        </span>
      </div>

      <div className="overflow-x-auto pb-1">
        <ol className="flex min-w-max items-center gap-1.5 stagger-in">
          {visibleSubsteps.map((item, idx) => {
            const isSelected = selectedSubstepId === item.id;
            const isExpanded = expandedSubstepId === item.id;
            const isActive = item.status === 'active';
            const isComplete = item.status === 'complete';
            const isIdle = item.status === 'idle';
            const delay = reducedMotion ? 0 : idx * 60;

            // Distinct node status animation / style classes
            const statusIndicatorClass = isActive
              ? 'animate-bounce text-[var(--accent)]'
              : isComplete
              ? 'transition-transform duration-300 hover:scale-110 text-[var(--success)]'
              : isIdle
              ? 'opacity-60 grayscale'
              : '';

            return (
              <li key={item.id} className="flex items-center" style={{ animationDelay: `${delay}ms` }}>
                <button
                  type="button"
                  onClick={() => {
                    onSelectSubstep && onSelectSubstep(item);
                    toggleExpand(item.id);
                  }}
                  className={`group flex flex-col items-start rounded-lg border px-2.5 py-1.5 text-left transition-all duration-200 ease-out ${
                    isSelected
                      ? 'border-[var(--primary)] bg-[var(--muted-bg)] shadow-sm ring-2 ring-[var(--ring)]/20 scale-[1.02]'
                      : isActive
                      ? 'border-[var(--accent)] bg-[var(--accent)]/5 shadow-md animate-pulse'
                      : isComplete
                      ? 'border-[var(--success)]/40 bg-[var(--success)]/5 hover:bg-[var(--success)]/10'
                      : 'border-[var(--border)] bg-[var(--surface)] hover:border-[var(--accent-2)] hover:bg-[var(--muted-bg)]'
                  } focus-ring`}
                >
                  <div className="flex w-full items-center justify-between gap-2">
                    <span
                      className={`inline-flex h-6 min-w-[2.1rem] items-center justify-center rounded-md border px-1.5 font-mono text-[11px] font-bold ${nodeRingStyle(
                        item.status
                      )} ${statusIndicatorClass}`}
                    >
                      {item.id}
                    </span>
                    <span className="badge badge">
                      {item.duration}
                    </span>
                  </div>

                  <div className="mt-1 flex w-full items-center justify-between gap-2">
                    <span className="max-w-[6.2rem] truncate text-[11px] font-semibold text-[var(--text)]">
                      {item.label}
                    </span>
                    <span className={`badge ${gateBadgeStyle(item.gate)}`}>
                      {gateLabel(item.gate)}
                    </span>
                  </div>
                </button>

                {/* Expandable detail panel */}
                {isExpanded && (
                  <div
                    className="ml-2 flex-1 min-w-[220px] rounded-lg border border-[var(--border)] bg-[var(--surface)] p-3 text-[11px] text-[var(--muted-foreground)] panel-animate"
                    role="region"
                    aria-label={`${item.id} details`}
                  >
                    <div className="grid grid-cols-2 gap-1.5 font-mono">
                      <div><span className="text-[var(--text)]">Step:</span> {item.step}</div>
                      <div><span className="text-[var(--text)]">Agent:</span> {item.agent}</div>
                      <div><span className="text-[var(--text)]">Duration:</span> {item.duration}</div>
                      <div><span className="text-[var(--text)]">Gate:</span> {gateLabel(item.gate)}</div>
                    </div>
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation();
                        toggleExpand(item.id);
                      }}
                      className="mt-2 btn btn-primary text-[10px]"
                    >
                      Collapse Details
                    </button>
                  </div>
                )}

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
    </section>
  );
}