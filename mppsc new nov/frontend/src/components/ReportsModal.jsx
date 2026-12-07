import React, { useEffect, useState, useCallback } from 'react';
import { X, FileCheck2, RefreshCw, Download, CheckCircle, AlertTriangle, ListChecks, AlertCircle, BarChart2, ShieldCheck, ClipboardList, TrendingUp } from 'lucide-react';
import { api } from '../lib/api.js';
import { subjectLabel } from '../lib/subjects.js';

const PILLAR_INFO = {
  pillar1: { name: 'Data & Fact Checker (MPPSC/UPSC/State PSC)', short: 'Data/Fact', icon: ShieldCheck },
  pillar2: { name: 'All-Books Coverage Checker', short: 'Books Cov', icon: ClipboardList },
  pillar3: { name: 'Current Affairs & Subtopic Coverage', short: 'Curr Affairs', icon: TrendingUp },
  pillar4: { name: 'Storytelling & Teaching-Style Checker', short: 'Story/Style', icon: BarChart2 },
  pillar5: { name: 'Independent SVG & Image Validation', short: 'SVG/Image', icon: BarChart2 },
  pillar6: { name: 'Technical, Zero-Dash & Print/Accessibility', short: 'Tech/Print', icon: AlertCircle },
};

export default function ReportsModal({ open, onClose, initialStep, subject }) {
  const [reports, setReports] = useState([]);
  const [stepFilter, setStepFilter] = useState('all');
  const [selected, setSelected] = useState(null);
  const [loading, setLoading] = useState(false);

  const loadReports = useCallback(async () => {
    setLoading(true);
    try {
      const q = stepFilter === 'all' ? '' : `?step=${encodeURIComponent(stepFilter)}`;
      const res = await api.get(`/api/reports${q}`);
      setReports(Array.isArray(res?.reports) ? res.reports : []);
    } catch {
      setReports([]);
    } finally {
      setLoading(false);
    }
  }, [stepFilter]);

  useEffect(() => {
    if (!open) return;
    setStepFilter(initialStep || 'all');
    setSelected(null);
  }, [open, initialStep]);

  useEffect(() => {
    if (open) loadReports();
  }, [open, loadReports]);

  const inspectReport = async (id) => {
    try {
      const res = await api.get(`/api/reports/get?id=${encodeURIComponent(id)}`);
      setSelected({ id, data: res.report });
    } catch (e) {
      setSelected({ id, data: { error: e.message || String(e) } });
    }
  };

  const downloadReport = (id, data) => {
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${id}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const renderPillarDetails = (data) => {
    if (!data?.pillar_summary?.pillar_scores) return null;

    const scores = data.pillar_summary.pillar_scores;
    const details = data.pillar_summary.pillar_details || {};
    const allPass = data.pillar_summary.all_pillars_ok;
    const minScore = data.pillar_summary.min_pillar_score;

    return (
      <div style={{ flex: 1, overflow: 'auto', padding: '8px 0' }}>
        <div style={{ marginBottom: 12 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
            <h4 style={{ margin: 0, fontSize: 14 }}>
              <ListChecks size={14} style={{ verticalAlign: 'middle', marginRight: 6 }} />Six Validation Pillars
            </h4>
            <span className={`badge ${allPass ? 'badge-ok' : 'badge-danger'}`}>
              {allPass ? 'ALL PASSED' : 'FAILED'} (Min: {minScore.toFixed(1)}%)
            </span>
          </div>
          <div className="muted" style={{ fontSize: 11 }}>Each pillar requires ≥90% to pass. Mandatory redo loop triggers on failure.</div>
        </div>
        <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))' }}>
          {Object.entries(scores).map(([pillar, score]) => {
            const info = PILLAR_INFO[pillar] || { name: pillar, short: pillar, icon: BarChart2 };
            const Icon = info.icon;
            const pct = typeof score === 'number' ? score : 0;
            const isPass = pct >= 90;
            const pillarDetail = details[pillar] || {};
            const componentChecks = pillarDetail.component_checks || {};
            const failedChecks = Object.entries(componentChecks)
              .filter(([, v]) => v === false)
              .map(([k]) => k);

            return (
              <div key={pillar} style={{ padding: 12, borderLeft: `4px solid ${isPass ? 'var(--success)' : 'var(--danger)'}`, background: isPass ? 'rgba(34,197,94,0.05)' : 'rgba(239,68,68,0.05)', borderRadius: '0 8px 8px 0', border: '1px solid var(--border)', borderLeftWidth: 4 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                    <Icon size={14} style={{ color: isPass ? 'var(--success)' : 'var(--danger)' }} />
                    <span style={{ fontWeight: 600, fontSize: 13 }}>{info.name}</span>
                  </div>
                  <span className={`badge ${isPass ? 'badge-ok' : 'badge-danger'}`}>
                    {isPass ? <CheckCircle size={10} style={{ display: 'inline', marginRight: 3 }} /> : <AlertCircle size={10} style={{ display: 'inline', marginRight: 3 }} />}
                    {pct.toFixed(1)}%
                  </span>
                </div>
                {failedChecks.length > 0 && (
                  <div style={{ fontSize: 11, color: 'var(--danger)', marginBottom: 6 }}>
                    <strong>Failed checks:</strong>
                    <ul style={{ margin: '4px 0 0', paddingLeft: 16 }}>
                      {failedChecks.map((d, i) => <li key={i}>{d}</li>)}
                    </ul>
                  </div>
                )}
                {failedChecks.length === 0 && (
                  <div className="muted" style={{ fontSize: 11 }}>All component checks passed.</div>
                )}
              </div>
            );
          })}
        </div>
      </div>
    );
  };

  if (!open) return null;

  return (
    <div
      role="dialog"
      aria-label="Durable Pipeline Reports"
      style={{
        position: 'fixed', inset: 0, zIndex: 60,
        background: 'rgba(0,0,0,0.65)', display: 'flex', justifyContent: 'center', alignItems: 'center', padding: 16,
      }}
    >
      <div
        className="card"
        style={{
          width: 'min(960px, 96vw)', maxHeight: '88vh', display: 'flex', flexDirection: 'column',
          padding: 18, background: 'var(--surface)', border: '1px solid var(--border)',
        }}
      >
        <div className="flex items-center justify-between gap-3 pb-3 border-b" style={{ borderColor: 'var(--border)' }}>
          <div className="flex items-center gap-2">
            <FileCheck2 size={18} color="var(--accent-2)" />
            <h2 style={{ margin: 0, fontSize: 17, fontWeight: 700 }}>Durable Pipeline Reports (Steps 0-5)</h2>
          </div>
          <div className="flex items-center gap-2">
            <button type="button" className="btn" onClick={loadReports} disabled={loading} style={{ padding: '4px 10px', fontSize: 12 }}>
              <RefreshCw size={13} className={loading ? 'animate-spin' : ''} /> Refresh
            </button>
            <button type="button" className="btn" onClick={onClose} style={{ padding: '4px 8px' }} aria-label="Close reports">
              <X size={15} />
            </button>
          </div>
        </div>

        <div className="flex gap-1.5 flex-wrap py-2.5">
          {['all', 'step0', 'step1', 'step2', 'step3', 'step4', 'step5'].map((s) => (
            <button
              key={s}
              type="button"
              className="btn"
              onClick={() => setStepFilter(s)}
              style={{
                padding: '3px 10px',
                fontSize: 11,
                background: stepFilter === s ? 'var(--accent)' : 'transparent',
                color: stepFilter === s ? '#fff' : 'var(--muted)',
              }}
            >
              {s === 'all' ? 'All Steps' : s.toUpperCase()}
            </button>
          ))}
        </div>

        <p className="muted" style={{ fontSize: 11, margin: '0 0 8px' }}>
          Stored report entries carry step, kind, timestamp and SHA-256 only. They contain no subject field, so a report listed here is run-wide evidence, not proof for {subject ? subjectLabel(subject) : 'a single subject'}. The authoritative per-subject status is the report ledger behind /api/pipeline/subject-status, which is what the step badges above the views read.
        </p>

        <div style={{ display: 'grid', gridTemplateColumns: selected ? '1fr 1.2fr' : '1fr', gap: 12, flex: 1, minHeight: 0 }}>
          <div style={{ overflowY: 'auto', border: '1px solid var(--border)', borderRadius: 8, padding: 8, maxHeight: '60vh' }}>
            {reports.length === 0 ? (
              <div className="muted" style={{ padding: 16, fontSize: 12 }}>
                No durable reports saved yet. Run Validate or Test in any Step 0-5 tab to persist a SHA-256-bound report here.
              </div>
            ) : (
              reports.map((r) => (
                <div
                  key={r.id}
                  onClick={() => inspectReport(r.id)}
                  style={{
                    padding: '8px 10px',
                    borderRadius: 6,
                    cursor: 'pointer',
                    marginBottom: 6,
                    border: selected?.id === r.id ? '1px solid var(--accent)' : '1px solid var(--border)',
                    background: selected?.id === r.id ? 'rgba(99,102,241,0.12)' : 'var(--bg)',
                  }}
                >
                  <div className="flex items-center justify-between gap-2">
                    <span style={{ fontWeight: 700, fontSize: 12 }}>
                      [{String(r.step || '').toUpperCase()}] {r.kind}
                      <span className="badge" style={{ fontSize: 9, marginLeft: 6 }}>
                        {r.subject_id ? subjectLabel(r.subject_id) : 'run-wide' }
                      </span>
                    </span>
                    <span className={`badge ${r.ok ? 'badge-ok' : 'badge-warn'}`} style={{ fontSize: 10 }}>
                      {r.ok ? <CheckCircle size={10} style={{ display: 'inline', marginRight: 3 }} /> : <AlertTriangle size={10} style={{ display: 'inline', marginRight: 3 }} />}
                      {r.ok ? 'PASS' : 'WARN/FAIL'}
                    </span>
                  </div>
                  <div className="flex items-center justify-between gap-2" style={{ marginTop: 4 }}>
                    <span className="muted" style={{ fontSize: 11 }}>
                      {r.ts} · sha256:{String(r.sha256 || '').slice(0, 12)} · {r.bytes || 0} B
                    </span>
                    <a
                      href={`/api/reports/html?id=${encodeURIComponent(r.id)}${r.step ? `&step=${encodeURIComponent(r.step)}` : ''}${r.subject_id ? `&subject=${encodeURIComponent(r.subject_id)}` : ''}`}
                      target="_blank"
                      rel="noreferrer"
                      className="btn"
                      onClick={(e) => e.stopPropagation()}
                      style={{ padding: '2px 7px', fontSize: 10, textDecoration: 'none' }}
                    >
                      Open Allure HTML
                    </a>
                  </div>
                </div>
              ))
            )}
          </div>

          {selected && (
            <div style={{ display: 'flex', flexDirection: 'column', border: '1px solid var(--border)', borderRadius: 8, padding: 10, maxHeight: '60vh', background: 'var(--bg)' }}>
              <div className="flex items-center justify-between gap-2 pb-2 border-b" style={{ borderColor: 'var(--border)' }}>
                <span style={{ fontSize: 12, fontWeight: 700 }}>{selected.id}</span>
                <div className="flex items-center gap-1.5">
                  <a
                    href={`/api/reports/html?id=${encodeURIComponent(selected.id)}${selected.step ? `&step=${encodeURIComponent(selected.step)}` : ''}${selected.subject_id ? `&subject=${encodeURIComponent(selected.subject_id)}` : ''}`}
                    target="_blank"
                    rel="noreferrer"
                    className="btn"
                    style={{ padding: '3px 8px', fontSize: 11, textDecoration: 'none' }}
                  >
                    Open Allure HTML
                  </a>
                  <button
                    type="button"
                    className="btn"
                    style={{ padding: '3px 8px', fontSize: 11 }}
                    onClick={() => downloadReport(selected.id, selected.data)}
                  >
                    <Download size={12} /> Download JSON
                  </button>
                </div>
              </div>
              {selected.step === 'step5' && selected.kind === 'final_review' && selected.data?.pillars ? (
                <div style={{ flex: 1, overflow: 'auto', padding: '8px 0' }}>
                  <div style={{ marginBottom: 12 }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                      <h4 style={{ margin: 0, fontSize: 14 }}><ListChecks size={14} style={{ verticalAlign: 'middle', marginRight: 6 }} />Final Independent Validation Review</h4>
                      <span className={`badge ${selected.data.overall?.ok ? 'badge-ok' : 'badge-danger'}`}>
                        {selected.data.overall?.ok ? 'PASSED' : 'FAILED'} (Score: {selected.data.overall?.score}%)
                      </span>
                    </div>
                    <div className="muted" style={{ fontSize: 11 }}>Book SHA-256: {selected.data.book_sha256?.slice(0, 16)}... &middot; Reviewed: {selected.data.reviewed_at}</div>
                  </div>
                  <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))' }}>
                    {Object.entries(selected.data.pillars).map(([pillar, result]) => (
                      <div key={pillar} style={{ padding: 12, borderLeft: `4px solid ${result.ok ? 'var(--success)' : 'var(--danger)'}` }}>
                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                          <span style={{ fontWeight: 600, fontSize: 13, textTransform: 'capitalize' }}>{pillar.replace(/_/g, ' ')}</span>
                          <span className={`badge ${result.ok ? 'badge-ok' : 'badge-danger'}`}>
                            {result.ok ? <CheckCircle size={10} style={{ display: 'inline', marginRight: 3 }} /> : <AlertCircle size={10} style={{ display: 'inline', marginRight: 3 }} />}
                            {result.ok ? 'PASS' : 'FAIL'} ({result.score}%)
                          </span>
                        </div>
                        {result.defects.length > 0 && (
                          <div style={{ fontSize: 11, color: 'var(--danger)', marginBottom: 6 }}>
                            <strong>Defects:</strong>
                            <ul style={{ margin: '4px 0 0', paddingLeft: 16 }}>
                              {result.defects.map((d, i) => <li key={i}>{d}</li>)}
                            </ul>
                          </div>
                        )}
                        {result.suggestions.length > 0 && (
                          <div style={{ fontSize: 11, color: 'var(--warning)' }}>
                            <strong>Suggestions:</strong>
                            <ul style={{ margin: '4px 0 0', paddingLeft: 16 }}>
                              {result.suggestions.map((s, i) => <li key={i}>{s}</li>)}
                            </ul>
                          </div>
                        )}
                        {result.defects.length === 0 && result.suggestions.length === 0 && (
                          <div className="muted" style={{ fontSize: 11 }}>No defects or suggestions.</div>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              ) : selected.step === 'step3' && selected.data?.pillar_summary ? (
                renderPillarDetails(selected.data)
              ) : (
                <pre style={{ flex: 1, overflow: 'auto', margin: '8px 0 0', fontSize: 11, lineHeight: 1.45 }}>
                  {JSON.stringify(selected.data, null, 2)}
                </pre>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}