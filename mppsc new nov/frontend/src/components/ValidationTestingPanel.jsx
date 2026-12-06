import React, { useEffect, useRef, useState } from 'react';
import { CheckCircle2, XCircle, Play, RefreshCw, FileJson, Bot, Clock } from 'lucide-react';
import { api } from '../lib/api.js';
import ModelPickerModal from './ModelPickerModal.jsx';

const STATUS_COLOR = {
  PASSED: 'var(--success)',
  FAILED: 'var(--danger)',
  BLOCKED: 'var(--warn)',
  RUNNING: 'var(--accent-2)',
  NOT_RUN: 'var(--muted)',
};

function StatusBadge({ status }) {
  const value = status || 'NOT_RUN';
  return (
    <span
      className="badge"
      style={{
        background: 'rgba(255,255,255,0.06)',
        color: STATUS_COLOR[value] || 'var(--muted)',
        border: '1px solid ' + (STATUS_COLOR[value] || 'var(--border)'),
        fontSize: 11,
      }}
      title={'Status: ' + value}
    >
      {value.replace('_', ' ')}
    </span>
  );
}

function when(value) {
  if (!value) return '';
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  return date.toLocaleString();
}

export default function ValidationTestingPanel({ step, subjectSlug, subjectDisplay, gate, onRefresh }) {
  const [busy, setBusy] = useState('');
  const [message, setMessage] = useState('');
  const [job, setJob] = useState(null);
  const [pickerOpen, setPickerOpen] = useState(false);
  const [report, setReport] = useState(null);
  const [reportTitle, setReportTitle] = useState('');
  const pollRef = useRef(null);

  useEffect(() => () => { if (pollRef.current) clearInterval(pollRef.current); }, []);

  const stopPolling = () => {
    if (pollRef.current) {
      clearInterval(pollRef.current);
      pollRef.current = null;
    }
  };

  const pollJob = (jobId) => {
    stopPolling();
    pollRef.current = setInterval(async () => {
      try {
        const data = await api.get('/api/' + step + '/job/' + jobId);
        setJob(data);
        if (data.status !== 'RUNNING') {
          stopPolling();
          setBusy('');
          setMessage('AI advisory job ' + data.status + (data.error ? ': ' + data.error : ''));
          if (onRefresh) onRefresh();
        }
      } catch (e) {
        stopPolling();
        setBusy('');
        setMessage(e.message || 'Job polling failed');
      }
    }, 1500);
  };

  const run = async (kind, body) => {
    setBusy(kind);
    setMessage('');
    setJob(null);
    try {
      const data = await api.post('/api/' + step + '/' + kind + '-subject', {
        subject_slug: subjectSlug,
        ...body,
      });
      if (data && data.job_id) {
        setJob(data);
        setMessage('AI advisory job running. Deterministic checks already recorded.');
        pollJob(data.job_id);
      } else {
        setMessage(kind === 'validate' ? 'Validation finished: ' + (data.status || 'unknown') : 'Testing finished: ' + (data.status || 'unknown'));
      }
      if (onRefresh) onRefresh();
    } catch (e) {
      setMessage(e.message || 'Request failed');
    } finally {
      if (!job && !pollRef.current) setBusy('');
    }
  };

  const viewReport = async (kind) => {
    setReportTitle(step + ' ' + kind);
    setReport({ loading: true });
    try {
      const data = await api.get('/api/reports/' + kind + '/' + step + '/' + subjectSlug);
      setReport(data);
    } catch (e) {
      setReport({ error: e.message || 'Report not available yet' });
    }
  };

  const gates = gate || {};
  const validationStatus = gates.validation || 'NOT_RUN';
  const testingStatus = gates.testing || 'NOT_RUN';
  const ran = validationStatus !== 'NOT_RUN' || testingStatus !== 'NOT_RUN';
  const running = busy || (job && job.status === 'RUNNING');

  return (
    <section
      className="card mb-4"
      style={{ padding: 14, border: '1px solid var(--border)', background: 'var(--surface)' }}
      aria-label={'Validation and testing for ' + (subjectDisplay || subjectSlug)}
    >
      <div className="flex items-center justify-between gap-3 flex-wrap mb-2">
        <div>
          <div className="text-sm font-semibold">Validation and testing</div>
          <div className="muted" style={{ fontSize: 12 }}>
            {subjectDisplay || subjectSlug} · {step} · deterministic checks decide the gate
          </div>
        </div>
        <div className="flex items-center gap-2 flex-wrap">
          <span className="text-xs muted">Validation</span>
          <StatusBadge status={validationStatus} />
          <span className="text-xs muted">Testing</span>
          <StatusBadge status={testingStatus} />
          {gates.ok && (
            <span className="badge badge-ok" style={{ fontSize: 11 }}>
              <CheckCircle2 size={11} style={{ marginRight: 4 }} /> Gate open
            </span>
          )}
        </div>
      </div>

      {(gates.validation_at || gates.testing_at) && (
        <div className="text-xs muted mb-2 flex items-center gap-2 flex-wrap">
          <Clock size={12} />
          <span>Validation: {when(gates.validation_at) || 'not run'}</span>
          <span>Testing: {when(gates.testing_at) || 'not run'}</span>
        </div>
      )}

      <div className="flex items-center gap-2 flex-wrap">
        <button
          type="button"
          className="btn"
          style={{ fontSize: 12 }}
          disabled={Boolean(running)}
          onClick={() => run('validate', { mode: 'deterministic' })}
        >
          {running ? <RefreshCw size={13} className="spin" /> : <Play size={13} />}
          <span>{ran ? 'Re-run validation' : 'Run validation'}</span>
        </button>
        <button
          type="button"
          className="btn"
          style={{ fontSize: 12 }}
          disabled={Boolean(running)}
          onClick={() => setPickerOpen(true)}
        >
          <Bot size={13} />
          <span>AI advisory</span>
        </button>
        <button
          type="button"
          className="btn"
          style={{ fontSize: 12 }}
          disabled={Boolean(running)}
          onClick={() => run('test', {})}
        >
          <Play size={13} />
          <span>{testingStatus !== 'NOT_RUN' ? 'Re-run testing' : 'Run testing'}</span>
        </button>
        <button type="button" className="btn" style={{ fontSize: 12 }} onClick={() => viewReport('validation')}>
          <FileJson size={13} />
          <span>View validation report</span>
        </button>
        <button type="button" className="btn" style={{ fontSize: 12 }} onClick={() => viewReport('testing')}>
          <FileJson size={13} />
          <span>View testing report</span>
        </button>
      </div>

      {(message || (job && job.status === 'RUNNING')) && (
        <div className="text-xs mt-2" style={{ color: job && job.status === 'RUNNING' ? 'var(--accent-2)' : 'var(--muted)' }}>
          {job && job.status === 'RUNNING'
            ? 'Job ' + job.job_id + ' running for ' + (job.subject || subjectSlug) + (job.mode ? ' (' + job.mode + ')' : '')
            : message}
        </div>
      )}

      <ModelPickerModal
        open={pickerOpen}
        step={step}
        subjectDisplay={subjectDisplay}
        onClose={() => setPickerOpen(false)}
        onConfirm={(choice) => {
          setPickerOpen(false);
          run('validate', { mode: choice.mode, model: choice.model });
        }}
      />

      {report && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={reportTitle}
          style={{
            position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.55)',
            display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 65,
          }}
          onClick={() => setReport(null)}
        >
          <div
            className="card"
            style={{ width: 760, maxWidth: '94vw', maxHeight: '86vh', display: 'flex', flexDirection: 'column', background: 'var(--surface)' }}
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between mb-2">
              <strong className="text-sm">{reportTitle} report</strong>
              <button type="button" className="btn" onClick={() => setReport(null)}>
                <XCircle size={14} />
              </button>
            </div>
            {report.error ? (
              <p className="text-sm" style={{ color: 'var(--warn)' }}>{report.error}</p>
            ) : (
              <pre style={{ overflow: 'auto', fontSize: 11, margin: 0, maxHeight: '68vh' }}>
                {report.loading ? 'Loading...' : JSON.stringify(report, null, 2)}
              </pre>
            )}
          </div>
        </div>
      )}
    </section>
  );
}
