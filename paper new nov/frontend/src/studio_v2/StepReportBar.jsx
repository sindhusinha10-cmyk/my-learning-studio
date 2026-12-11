import React, { useState } from 'react';

const STATUS_STYLES = {
  pass: 'border-emerald-300 bg-emerald-50 text-emerald-900',
  warn: 'border-amber-300 bg-amber-50 text-amber-900',
  fail: 'border-red-300 bg-red-50 text-red-900',
  pending: 'border-amber-400 bg-amber-100/80 text-amber-950',
  idle: 'border-[#DDD6C7] bg-[#F3EFE6] text-[#475569]',
};

const DOT_STYLES = {
  pass: 'bg-emerald-600',
  warn: 'bg-amber-500',
  fail: 'bg-red-600',
  pending: 'bg-amber-600',
  idle: 'bg-slate-400',
};

export const DEFAULT_REPORT = {
  stepLabel: 'Steps 3-4 Editorial & Visuals',
  implementation: {
    status: 'pass',
    summary: '14/14 chapters drafted',
    agent: 'Kilo + Aniket',
    detail: 'Twin HTML and Exam Companion rendered cleanly by Kilo and Aniket.',
  },
  testing: {
    status: 'pass',
    summary: '42/42 checks green',
    agent: 'Qoder + Local Worker',
    detail: 'DOM integrity, citation anchor resolution, and SVG lint passed.',
  },
  validation: {
    status: 'warn',
    summary: '96.4% grounded (2 flags)',
    agent: 'Researcher 2 + Qoder',
    detail: 'Two claims in Ch.06 need archival citation lock or X-Ray edit.',
  },
  ownerGate: {
    status: 'pending',
    summary: 'Review & Decide',
    agent: 'Owner',
    detail: 'Manual Owner approval required before advancing to Step 5 Release.',
  },
};

export default function StepReportBar({
  report = DEFAULT_REPORT,
  onOwnerGateClick = null,
  reducedMotion = false,
}) {
  const [expandedKey, setExpandedKey] = useState(null);

  const pillars = [
    { key: 'implementation', title: 'Implementation', data: report.implementation },
    { key: 'testing', title: 'Testing', data: report.testing },
    { key: 'validation', title: 'Validation', data: report.validation },
    { key: 'ownerGate', title: 'Owner Gate', data: report.ownerGate },
  ];

  const activeDetail = pillars.find((p) => p.key === expandedKey);

  return (
    <section
      aria-label="Step Report Bar"
      className="rounded-xl border border-[#E2DACB] bg-[#FAF8F5] px-4 py-3 text-[#1E293B] shadow-sm"
    >
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span className="text-xs font-semibold uppercase tracking-wider text-[#64748B]">
            Unified Step Report
          </span>
          <span className="rounded bg-[#EFECE4] px-2 py-0.5 text-xs font-medium text-[#1E293B]">
            {report.stepLabel}
          </span>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {pillars.map((pillar) => {
            const st = pillar.data?.status || 'idle';
            const isGatePending = pillar.key === 'ownerGate' && st === 'pending';
            return (
              <button
                key={pillar.key}
                type="button"
                onClick={() => {
                  if (isGatePending && onOwnerGateClick) {
                    onOwnerGateClick(report);
                  } else {
                    setExpandedKey(expandedKey === pillar.key ? null : pillar.key);
                  }
                }}
                className={`inline-flex items-center gap-2 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                  STATUS_STYLES[st] || STATUS_STYLES.idle
                } ${isGatePending && !reducedMotion ? 'animate-pulse' : ''}`}
              >
                <span className={`h-2 w-2 rounded-full ${DOT_STYLES[st] || DOT_STYLES.idle}`} />
                <span className="font-semibold">{pillar.title}:</span>
                <span>{pillar.data?.summary || 'Idle'}</span>
              </button>
            );
          })}
        </div>
      </div>

      {activeDetail && (
        <div className="mt-2.5 flex flex-wrap items-center justify-between gap-2 rounded-lg border border-[#E2DACB] bg-white px-3 py-2 text-xs text-[#334155]">
          <div>
            <span className="font-semibold text-[#1E293B]">{activeDetail.title}</span>
            <span className="mx-1.5 text-[#94A3B8]">-</span>
            <span>{activeDetail.data?.detail}</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="rounded bg-[#F3EFE6] px-2 py-0.5 font-mono text-[11px] text-[#475569]">
              Owner/Agent: {activeDetail.data?.agent || 'Local Worker'}
            </span>
            <button
              type="button"
              onClick={() => setExpandedKey(null)}
              className="rounded border border-[#DDD6C7] px-2 py-0.5 text-[11px] text-[#475569] hover:bg-[#F3EFE6]"
            >
              Close
            </button>
          </div>
        </div>
      )}
    </section>
  );
}
