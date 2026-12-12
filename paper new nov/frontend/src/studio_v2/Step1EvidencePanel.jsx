import React, { useMemo, useState } from 'react';
import { useLiveJson } from './library.js';
import { EmptyState, ErrorBanner, LoadingRow } from './LiveState.jsx';

// Step 1 evidence panel: coverage KPIs, filter chips and the per-unit table
// built from GET /api/v2/subjects/{slug}/step1/evidence (step1.evidence.v1).
// Every value is live; missing fields read as n/a instead of being invented.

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

function rowTitle(row, idx) {
  const topic = String(row.topic || '').trim();
  const subtopic = String(row.subtopic || '').trim();
  if (topic && subtopic) return `${topic} - ${subtopic}`;
  if (topic) return topic;
  if (subtopic) return subtopic;
  return row.unit_id || `unit ${idx + 1}`;
}

export default function Step1EvidencePanel({ subject, apiBase = '' }) {
  const [filter, setFilter] = useState('all');
  const path = subject
    ? `/api/v2/subjects/${encodeURIComponent(subject)}/step1/evidence`
    : null;
  const live = useLiveJson(apiBase, path);
  const data = live.data;

  const rows = useMemo(
    () =>
      Array.isArray(data?.coverage?.rows)
        ? data.coverage.rows.filter((r) => r && typeof r === 'object')
        : [],
    [data]
  );

  const counts = useMemo(() => {
    const out = { all: rows.length, covered: 0, partial: 0, gap: 0, ca: 0 };
    for (const row of rows) {
      const status = upper(row.status);
      if (status === 'COVERED') out.covered += 1;
      else if (status === 'PARTIAL') out.partial += 1;
      else if (status === 'GAP') out.gap += 1;
      if (row.ca_applicable === true) out.ca += 1;
    }
    return out;
  }, [rows]);

  const filteredRows = useMemo(() => {
    if (filter === 'covered') return rows.filter((r) => upper(r.status) === 'COVERED');
    if (filter === 'partial') return rows.filter((r) => upper(r.status) === 'PARTIAL');
    if (filter === 'gap') return rows.filter((r) => upper(r.status) === 'GAP');
    if (filter === 'ca') return rows.filter((r) => r.ca_applicable === true);
    return rows;
  }, [rows, filter]);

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
  const totals = coverage.totals && typeof coverage.totals === 'object' ? coverage.totals : {};
  const ca = data.ca_tagging && typeof data.ca_tagging === 'object' ? data.ca_tagging : {};
  const caTotals = ca.totals && typeof ca.totals === 'object' ? ca.totals : {};
  const caValue = ca.source === 'missing' ? 'n/a' : fmtCount(caTotals.ca_applicable);
  const books = Array.isArray(data.books) ? data.books.filter((b) => b && (b.title || b.book_id)) : [];

  return (
    <div className="space-y-2.5" aria-label={`Step 1 evidence for ${subject}`}>
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs font-bold text-[var(--text)]">Step 1 Evidence</span>
          {data.subject && <span className="badge">{data.subject}</span>}
          {data.acceptance_status && <span className="badge badge-warn">{data.acceptance_status}</span>}
        </div>
        <span className="text-[10px] text-[var(--muted-foreground)]">
          {data.generated_at ? `Generated ${data.generated_at}` : 'Generated at unknown time'}
        </span>
      </div>

      {books.length > 0 && (
        <div className="flex flex-wrap items-center gap-1" aria-label="Books">
          {books.map((book) => (
            <span key={book.book_id} className="badge text-[9px]">
              {book.title || book.book_id}
            </span>
          ))}
        </div>
      )}

      <div className="grid grid-cols-3 gap-1.5 sm:grid-cols-6" role="list" aria-label="Coverage summary">
        <Kpi label="Coverage" value={fmtPct(totals.topic_coverage_pct)} />
        <Kpi label="Covered" value={fmtCount(totals.covered_real)} />
        <Kpi label="Partial" value={fmtCount(totals.partial)} />
        <Kpi label="Gaps" value={fmtCount(totals.gap)} />
        <Kpi label="CA Applicable" value={caValue} />
        <Kpi label="Units" value={fmtCount(totals.units)} />
      </div>

      {coverage.source === 'missing' && (
        <p className="text-[10px] text-[var(--muted-foreground)]">
          coverage.json is missing for this book, so coverage figures read n/a.
        </p>
      )}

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
            {filteredRows.length === 0 ? (
              <tr>
                <td colSpan={4} className="px-2 py-3 text-[var(--muted-foreground)]">
                  No units match this filter.
                </td>
              </tr>
            ) : (
              filteredRows.map((row, idx) => (
                <tr key={row.unit_id || idx} className="border-t border-[var(--border)] align-top">
                  <td className="px-2 py-1.5 text-[var(--text)]">
                    <span className="break-words">{rowTitle(row, idx)}</span>
                    {row.unit_id && (
                      <div className="text-[10px] text-[var(--muted-foreground)]">{row.unit_id}</div>
                    )}
                  </td>
                  <td className="px-2 py-1.5">
                    <span className={statusTone(row.status)}>{row.status || 'UNKNOWN'}</span>
                    {row.verdict && row.verdict !== row.status && (
                      <div className="mt-0.5 text-[10px] text-[var(--muted-foreground)]">{row.verdict}</div>
                    )}
                  </td>
                  <td className="px-2 py-1.5 text-[var(--muted-foreground)]">
                    {row.matched_row_title || row.matched_row_id || 'no TOC match'}
                  </td>
                  <td className="px-2 py-1.5">
                    {row.ca_applicable === true ? (
                      <span className="badge badge-accent" title={row.ca_reason || undefined}>CA</span>
                    ) : (
                      <span className="text-[10px] text-[var(--muted-foreground)]">-</span>
                    )}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      {data.validation && data.validation.source !== 'missing' && (
        <p className="text-[10px] text-[var(--muted-foreground)]">
          Validation: {data.validation.passed || 0}/{data.validation.total || 0} checks passed
          {data.validation.acceptance_status ? ` - ${data.validation.acceptance_status}` : ''}
        </p>
      )}
    </div>
  );
}
