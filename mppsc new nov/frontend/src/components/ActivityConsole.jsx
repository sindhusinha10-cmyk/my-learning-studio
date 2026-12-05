import React, { useEffect, useState, useCallback } from 'react';
import { Terminal, RefreshCw, ChevronDown, ChevronUp, Cpu, AlertTriangle, CheckCircle, Loader2 } from 'lucide-react';
import { api } from '../lib/api.js';

const STATUS_STYLE = {
  RUNNING: { bg: 'rgba(99,102,241,0.18)', color: 'var(--accent-2)' },
  PASS: { bg: 'rgba(34,197,94,0.16)', color: 'var(--success)' },
  OK: { bg: 'rgba(34,197,94,0.16)', color: 'var(--success)' },
  FAIL: { bg: 'rgba(239,68,68,0.16)', color: 'var(--danger)' },
  ERROR: { bg: 'rgba(239,68,68,0.16)', color: 'var(--danger)' },
  WARN: { bg: 'rgba(245,158,11,0.16)', color: 'var(--warn)' },
};

export default function ActivityConsole({ open, onToggle, aiStatus }) {
  const [logs, setLogs] = useState([]);
  const [filter, setFilter] = useState('all');
  const [autoRefresh, setAutoRefresh] = useState(true);
  const [loading, setLoading] = useState(false);

  const isRunning = aiStatus?.status === 'running';

  const fetchLogs = useCallback(async () => {
    setLoading(true);
    try {
      const res = await api.get('/api/logs/recent?limit=120');
      setLogs(Array.isArray(res?.logs) ? res.logs : []);
    } catch {
      // Keep last known logs if server is temporarily busy
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (!open && !isRunning) return;
    fetchLogs();
    if (!autoRefresh && !isRunning) return;
    const ms = isRunning ? 1200 : 3500;
    const iv = setInterval(fetchLogs, ms);
    return () => clearInterval(iv);
  }, [open, isRunning, autoRefresh, fetchLogs]);

  const filteredLogs = logs.filter((entry) => {
    const cat = String(entry.category || '').toLowerCase();
    const st = String(entry.status || '').toUpperCase();
    if (filter === 'ai') return cat.includes('ai') || Boolean(entry.detail?.provider || entry.detail?.model);
    if (filter === 'step0') return cat.includes('step0');
    if (filter === 'steps15') return /step[1-5]/.test(cat) || /step[1-5]/.test(String(entry.detail?.step || ''));
    if (filter === 'errors') return st === 'FAIL' || st === 'ERROR' || st === 'WARN';
    return true;
  });

  const formatDetail = (detail) => {
    if (!detail || typeof detail !== 'object') return '';
    const parts = [];
    if (detail.provider || detail.model) {
      parts.push([detail.provider, detail.model].filter(Boolean).join(' / '));
    }
    if (detail.summary) parts.push(detail.summary);
    if (detail.reason) parts.push(`Reason: ${detail.reason}`);
    if (Array.isArray(detail.reasons) && detail.reasons.length) {
      parts.push(`Reasons: ${detail.reasons.join('; ')}`);
    }
    if (detail.passed !== undefined && detail.total !== undefined) {
      parts.push(`${detail.passed}/${detail.total} passed (${detail.percent ?? 0}%)`);
    }
    if (!parts.length) {
      const rest = Object.entries(detail)
        .filter(([k]) => k !== 'book_id')
        .map(([k, v]) => `${k}=${typeof v === 'string' ? v : JSON.stringify(v)}`);
      return rest.join(' · ');
    }
    return parts.join(' · ');
  };

  return (
    <section
      aria-label="Live AI and Pipeline Activity"
      className="border-t"
      style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}
    >
      <div className="flex items-center justify-between gap-3 flex-wrap px-6 py-2">
        <button
          type="button"
          onClick={onToggle}
          className="flex items-center gap-2 text-xs font-semibold"
          style={{ background: 'none', border: 'none', color: 'var(--text)', cursor: 'pointer', padding: 0 }}
        >
          <Terminal size={14} color="var(--accent-2)" />
          <span>Live AI &amp; Pipeline Activity</span>
          {isRunning && (
            <span className="badge badge-accent" style={{ fontSize: 10 }}>
              <Loader2 size={11} className="animate-spin" style={{ display: 'inline', marginRight: 4 }} />
              {aiStatus.model || 'AI'}: {aiStatus.task || 'Running...'}
            </span>
          )}
          <span className="muted" style={{ fontWeight: 400 }}>
            ({filteredLogs.length} events)
          </span>
          {open ? <ChevronDown size={14} /> : <ChevronUp size={14} />}
        </button>

        {open && (
          <div className="flex items-center gap-1.5 flex-wrap">
            {[
              ['all', 'All'],
              ['ai', 'AI / Models'],
              ['step0', 'Step 0'],
              ['steps15', 'Steps 1-5'],
              ['errors', 'Errors'],
            ].map(([id, label]) => (
              <button
                key={id}
                type="button"
                onClick={() => setFilter(id)}
                className="btn"
                style={{
                  padding: '2px 8px',
                  fontSize: 11,
                  background: filter === id ? 'var(--accent)' : 'transparent',
                  color: filter === id ? '#fff' : 'var(--muted)',
                }}
              >
                {label}
              </button>
            ))}
            <label className="flex items-center gap-1 text-xs muted" style={{ marginLeft: 6, cursor: 'pointer' }}>
              <input
                type="checkbox"
                checked={autoRefresh}
                onChange={(e) => setAutoRefresh(e.target.checked)}
              />
              Auto-poll
            </label>
            <button
              type="button"
              onClick={fetchLogs}
              className="btn"
              style={{ padding: '2px 8px', fontSize: 11 }}
              title="Refresh activity log"
            >
              <RefreshCw size={12} className={loading ? 'animate-spin' : ''} /> Refresh
            </button>
          </div>
        )}
      </div>

      {open && (
        <div
          style={{
            maxHeight: 240,
            overflowY: 'auto',
            borderTop: '1px solid var(--border)',
            padding: '8px 24px 12px',
            fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace',
            fontSize: 11.5,
            lineHeight: 1.5,
            background: 'var(--bg)',
          }}
        >
          {filteredLogs.length === 0 ? (
            <div className="muted" style={{ padding: '12px 0' }}>
              No live activity logged yet for this filter. Click Validate (Det + AI), Run Batch, or any Step 1-5 AI action to watch progress here.
            </div>
          ) : (
            filteredLogs.map((entry, idx) => {
              const st = String(entry.status || 'INFO').toUpperCase();
              const badge = STATUS_STYLE[st] || { bg: 'rgba(148,163,184,0.16)', color: 'var(--muted)' };
              const ts = String(entry.ts || '').replace('T', ' ').replace('+00:00', 'Z');
              const detailText = formatDetail(entry.detail);
              return (
                <div
                  key={`${entry.ts}-${entry.action}-${idx}`}
                  style={{
                    display: 'flex',
                    alignItems: 'flex-start',
                    gap: 8,
                    padding: '4px 0',
                    borderBottom: '1px dashed rgba(148,163,184,0.14)',
                  }}
                >
                  <span className="muted" style={{ flexShrink: 0, minWidth: 138 }}>{ts}</span>
                  <span
                    style={{
                      flexShrink: 0,
                      padding: '0 6px',
                      borderRadius: 4,
                      fontSize: 10,
                      fontWeight: 700,
                      background: badge.bg,
                      color: badge.color,
                      minWidth: 62,
                      textAlign: 'center',
                    }}
                  >
                    {st === 'RUNNING' && <Cpu size={10} style={{ display: 'inline', marginRight: 3 }} />}
                    {st === 'PASS' || st === 'OK' ? <CheckCircle size={10} style={{ display: 'inline', marginRight: 3 }} /> : null}
                    {st === 'FAIL' || st === 'ERROR' || st === 'WARN' ? <AlertTriangle size={10} style={{ display: 'inline', marginRight: 3 }} /> : null}
                    {st}
                  </span>
                  <span style={{ flexShrink: 0, color: 'var(--accent-2)', minWidth: 110 }}>
                    [{entry.category}]
                  </span>
                  <span style={{ fontWeight: 600, color: 'var(--text)' }}>{entry.action}</span>
                  {entry.duration_ms !== undefined && (
                    <span className="muted" style={{ flexShrink: 0 }}>({entry.duration_ms} ms)</span>
                  )}
                  {detailText && (
                    <span className="muted" style={{ wordBreak: 'break-word' }}>- {detailText}</span>
                  )}
                </div>
              );
            })
          )}
        </div>
      )}
    </section>
  );
}
