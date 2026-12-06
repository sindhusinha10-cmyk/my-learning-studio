import React, { useEffect, useState, useCallback } from 'react';
import { X, FileCheck2, RefreshCw, Download, CheckCircle, AlertTriangle } from 'lucide-react';
import { api } from '../lib/api.js';
import { subjectLabel } from '../lib/subjects.js';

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
              <pre style={{ flex: 1, overflow: 'auto', margin: '8px 0 0', fontSize: 11, lineHeight: 1.45 }}>
                {JSON.stringify(selected.data, null, 2)}
              </pre>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
