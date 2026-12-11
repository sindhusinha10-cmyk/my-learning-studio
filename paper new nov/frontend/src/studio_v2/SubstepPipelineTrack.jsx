import React, { useMemo } from 'react';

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
  if (gate === 'pass') {
    return 'bg-emerald-100 text-emerald-800 border-emerald-300';
  }
  if (gate === 'fail') {
    return 'bg-red-100 text-red-800 border-red-300';
  }
  if (gate === 'warn' || gate === 'pending') {
    return 'bg-amber-100 text-amber-900 border-amber-300';
  }
  return 'bg-[#EFECE4] text-[#64748B] border-[#DDD6C7]';
}

function gateLabel(gate) {
  if (gate === 'pass') return 'PASS';
  if (gate === 'fail') return 'FAIL';
  if (gate === 'warn') return 'WARN';
  if (gate === 'pending') return 'GATE';
  return 'WAIT';
}

function nodeRingStyle(status) {
  if (status === 'complete') {
    return 'bg-emerald-700 text-white border-emerald-800';
  }
  if (status === 'active') {
    return 'bg-amber-600 text-white border-amber-700 ring-4 ring-amber-200';
  }
  if (status === 'failed') {
    return 'bg-red-700 text-white border-red-800';
  }
  return 'bg-[#F3EFE6] text-[#475569] border-[#CBD5E1]';
}

export default function SubstepPipelineTrack({
  substeps = DEFAULT_SUBSTEPS,
  activeStepFilter = null,
  selectedSubstepId = null,
  onSelectSubstep = null,
  reducedMotion = false,
}) {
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
    return {
      completed,
      failed,
      total: substeps.length,
      active,
    };
  }, [substeps]);

  return (
    <section
      aria-label="Substep Pipeline Track"
      className="w-full rounded-xl border border-[#E2DACB] bg-[#FAF8F5] px-4 py-3 text-[#1E293B] shadow-sm"
    >
      <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span className="text-xs font-semibold uppercase tracking-wider text-[#64748B]">
            Substep Rail (0A..5E + 2.5)
          </span>
          <span className="rounded-full border border-[#DDD6C7] bg-[#F3EFE6] px-2 py-0.5 text-[11px] font-medium text-[#334155]">
            {stats.completed}/{stats.total} Complete
          </span>
          {stats.active && (
            <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-300 bg-amber-50 px-2.5 py-0.5 text-[11px] font-semibold text-amber-900">
              <span
                className={`h-2 w-2 rounded-full bg-amber-600 ${
                  reducedMotion ? '' : 'animate-pulse'
                }`}
              />
              Active: {stats.active.id} {stats.active.label} ({stats.active.agent})
            </span>
          )}
          {stats.failed > 0 && (
            <span className="rounded-full border border-red-300 bg-red-50 px-2 py-0.5 text-[11px] font-semibold text-red-800">
              {stats.failed} Gate Fail
            </span>
          )}
        </div>
        <span className="text-[11px] text-[#64748B]">
          Click any node to inspect substep output
        </span>
      </div>

      <div className="overflow-x-auto pb-1">
        <ol className="flex min-w-max items-center gap-1.5">
          {visibleSubsteps.map((item, idx) => {
            const isSelected = selectedSubstepId === item.id;
            const isActive = item.status === 'active';
            return (
              <li key={item.id} className="flex items-center">
                <button
                  type="button"
                  onClick={() => onSelectSubstep && onSelectSubstep(item)}
                  className={`group flex flex-col items-start rounded-lg border px-2.5 py-1.5 text-left transition ${
                    isSelected
                      ? 'border-[#1E293B] bg-[#F1ECE1] shadow-sm'
                      : 'border-[#E6DFD2] bg-white/80 hover:border-[#B8AE9B] hover:bg-[#F7F3EB]'
                  }`}
                >
                  <div className="flex w-full items-center justify-between gap-2">
                    <span
                      className={`inline-flex h-6 min-w-[2.1rem] items-center justify-center rounded-md border px-1.5 font-mono text-[11px] font-bold ${nodeRingStyle(
                        item.status
                      )} ${isActive && !reducedMotion ? 'animate-pulse' : ''}`}
                    >
                      {item.id}
                    </span>
                    <span className="rounded bg-[#F3EFE6] px-1.5 py-0.5 font-mono text-[10px] text-[#475569]">
                      {item.duration}
                    </span>
                  </div>

                  <div className="mt-1 flex w-full items-center justify-between gap-2">
                    <span className="max-w-[6.2rem] truncate text-[11px] font-semibold text-[#1E293B]">
                      {item.label}
                    </span>
                    <span
                      className={`rounded border px-1 py-0.2 text-[9px] font-bold tracking-wide ${gateBadgeStyle(
                        item.gate
                      )}`}
                    >
                      {gateLabel(item.gate)}
                    </span>
                  </div>
                </button>

                {idx < visibleSubsteps.length - 1 && (
                  <div
                    aria-hidden="true"
                    className={`mx-0.5 h-0.5 w-3.5 rounded ${
                      item.status === 'complete' ? 'bg-emerald-600/70' : 'bg-[#D6CEBF]'
                    }`}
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
