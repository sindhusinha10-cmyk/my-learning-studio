import React, { useMemo, useState } from 'react';
import { useLiveJson } from './library.js';
import { EmptyState, ErrorBanner, LoadingRow } from './LiveState.jsx';

// Step 1 evidence panel: coverage KPIs, filter chips and the per-unit table
// built from GET /api/v2/subjects/{slug}/step1/evidence. Every value is live;
// missing fields read as n/a instead of being invented.

const STATUS_TONE = {
  COVERED: 'badge badge-ok',
  PARTIAL: 'badge badge-warn',
  GAP: 'badge badge-danger',
};

function upper(value) {
  return String(value || '').toUpperCase();
}

function statusTone(status) {
  return STATUS_TONE[upper(status)] || 'badge';
}

function fmtCount(value) {
  if (value === null || value === undefined || value === '') return 'n/a';
  return String(value);
}

function fmtPct(value) {
  const n = Number(value);
  return Number.isFinite(n) ? `${Math.round(n)}%` : 'n/a';
}

function Kpi({ label, value, tone = '' }) {
  return (
    <div className="card-2 px-2.5 py-2">
      <div className="text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
        {label}
      </div>
      <div className={`mt-0.5 text-sm font-bold ${tone || 'text-[var(--text)]'}`}>{value}</div>
    </div>
  );
}

const FILTERS = [
  { id: 'all', label: 'All' },
  { id: 'covered', label: 'Covered' },
  { id: 'partial', label: 'Partial' },
  { id: 'gap', label: 'Gap' },
  { id: 'ca', label: 'CA Applicable' },
];

export default function Step1EvidencePanel({ subject, apiBase = '' }) {
  const [filter, setFilter] = useState('all');
  const path = subject
    ? `/api/v2/subjects/${encodeURIComponent(subject)}/step1/evidence`
    : null;
  const live = useLiveJson(apiBase, path);
  const data = live.data;

  const units = useMemo(
    () => (Array.isArray(data?.units) ? data.units.filter((u) => u && typeof u === 'object') : []),
    [data]
  );

  const counts = useMemo(() => {
    const out = { all: units.length, covered: 0, partial: 0, gap: 0, ca: 0 };
    for (const unit of units) {
      const status = upper(unit.status);
      if (status === 'COVERED') out.covered += 1;
      else if (status === 'PARTIAL') out.partial += 1;
      else if (status === 'GAP') out.gap += 1;
      if (unit.ca_applicable === true) out.ca += 1;
    }
    return out;
  }, [units]);

  const filteredUnits = useMemo(() => {
    if (filter === 'covered') return units.filter((u) => upper(u.status) === 'COVERED');
    if (filter === 'partial') return units.filter((u) => upper(u.status) === 'PARTIAL');
    if (filter === 'gap') return units.filter((u) => upper(u.status) === 'GAP');
    if (filter === 'ca') return units.filter((u) => u.ca_applicable === true);
    return units;
  }, [units, filter]);

  if (!subject) {
    return <EmptyState title="Pick a book" detail="Step 1 evidence is reported per book. Select one above." />;
  }
  if (live.loading && !data) return <LoadingRow label="Loading Step 1 evidence..." />;
  if (live.error) return <ErrorBanner message={live.error} onRetry={live.reload} />;
  if (!data) return <EmptyState title="No evidence yet" detail="The backend returned no Step 1 evidence for this book." />;
  if (data.ok === false) {
    return (
      <ErrorBanner
        message={data.error || 'the Step 1 evidence endpoint reported a failure'}
        onRetry={live.reload}
      />
    );
  }

  const coverage = data.coverage && typeof data.coverage === 'object' ? data.coverage : {};
  const notes = Array.isArray(data.notes) ? data.notes.filter((n) => typeof n === 'string' && n.trim()) : [];

  return (
    <div className="space-y-2.5" aria-label={`Step 1 evidence for ${subject}`}>
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span className="text-xs font-bold text-[var(--text)]">Step 1 Evidence</span>
          {data.subject && <span className="badge">{data.subject}</span>}
        </div>
        <span className="text-[10px] text-[var(--muted-foreground)]">
          {data.generated_at ? `Generated ${data.generated_at}` : 'Generated at unknown time'}
        </span>
      </div>

      <div className="grid grid-cols-3 gap-1.5 sm:grid-cols-6" role="group" aria-label="Coverage summary">
        <Kpi label="Coverage" value={fmtPct(coverage.coverage_pct)} />
        <Kpi label="Covered" value={fmtCount(coverage.covered_real)} />
        <Kpi label="Partial" value={fmtCount(coverage.partial)} />
        <Kpi label="Gaps" value={fmtCount(coverage.gaps)} />
        <Kpi label="CA Applicable" value={fmtCount(coverage.ca_applicable_count)} />
        <Kpi label="Units" value={fmtCount(coverage.units ?? units.length)} />
      </div>

      <div className="flex flex-wrap gap-1.5" role="group" aria-label="Filter units">
        {FILTERS.map((f) => {
          const active = filter === f.id;
          return (
            <button
              key={f.id}
              type="button"
              aria-pressed={active}
              onClick={() => setFilter(f.id)}
              className={`badge cursor-pointer ${active ? 'badge-accent' : ''}`}
            >
              {f.label} <span className="ml-1 opacity-80">{counts[f.id]}</span>
            </button>
          );
        })}
      </div>

      <div className="table-wrapper max-h-80 overflow-y-auto rounded-lg border border-[var(--border)]">
        <table className="w-full text-left text-xs" aria-label="Unit coverage">
          <thead className="sticky top-0 bg-[var(--surface-2)] text-[10px] uppercase tracking-wider text-[var(--muted-foreground)]">
            <tr>
              <th scope="col" className="px-2 py-1.5 font-semibold">Unit</th>
              <th scope="col" className="px-2 py-1.5 font-semibold">Status</th>
              <th scope="col" className="px-2 py-1.5 font-semibold">TOC Match</th>
              <th scope="col" className="px-2 py-1.5 font-semibold">CA</th>
            </tr>
          </thead>
          <tbody>
            {filteredUnits.length === 0 ? (
              <tr>
                <td colSpan={4} className="px-2 py-3 text-[var(--muted-foreground)]">
                  No units match this filter.
                </td>
              </tr>
            ) : (
              filteredUnits.map((unit, idx) => {
                const matched = Array.isArray(unit.matched_toc_nodes)
                  ? unit.matched_toc_nodes
                      .map((n) => (n && (n.title || n.id)) || '')
                      .filter(Boolean)
                  : [];
                return (
                  <tr
                    key={unit.unit_id || idx}
                    className="border-t border-[var(--border)] align-top"
                  >
                    <td className="px-2 py-1.5 text-[var(--text)]">
                      {unit.title || unit.unit_id || `unit ${idx + 1}`}
                      {unit.unit_id && unit.title && (
                        <div className="text-[10px] text-[var(--muted-foreground)]">{unit.unit_id}</div>
                      )}
                    </td>
                    <td className="px-2 py-1.5">
                      <span className={statusTone(unit.status)}>{unit.status || 'UNKNOWN'}</span>
                    </td>
                    <td className="px-2 py-1.5 text-[var(--muted-foreground)]">
                      {matched.length ? matched.join(', ') : 'no TOC match'}
                    </td>
                    <td className="px-2 py-1.5">
                      {unit.ca_applicable === true ? (
                        <span className="badge badge-accent">CA</span>
                      ) : (
                        <span className="text-[10px] text-[var(--muted-foreground)]">-</span>
                      )}
                    </td>
                  </tr>
                );
              })
            )}
          </tbody>
        </table>
      </div>

      {notes.length > 0 && (
        <ul className="space-y-0.5" aria-label="Evidence notes">
          {notes.map((note, idx) => (
            <li key={idx} className="text-[10px] text-[var(--muted-foreground)]">
              {note}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
