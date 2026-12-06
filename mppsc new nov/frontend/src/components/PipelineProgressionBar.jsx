import React from 'react';
import { Check, Circle, Lock } from 'lucide-react';

const STEP_LABELS = {
  step0: 'Step 0',
  step1: 'Step 1',
  step2: 'Step 2',
  step3: 'Step 3',
  step4: 'Step 4',
  step5: 'Step 5',
};

function Chip({ label, ok, status }) {
  const color = ok ? 'var(--success)' : status === 'FAILED' ? 'var(--danger)' : 'var(--muted)';
  return (
    <span className="flex items-center gap-1" style={{ fontSize: 10, color }} title={label + ': ' + (status || 'NOT_RUN')}>
      {ok ? <Check size={10} /> : <Circle size={10} />}
      <span>{label}</span>
    </span>
  );
}

export default function PipelineProgressionBar({
  subjects, selectedSlug, onSelectSubject, activeTab, onNavigate,
}) {
  const list = Array.isArray(subjects) ? subjects : [];
  const current = list.find((s) => s.subject_slug === selectedSlug) || list[0];
  if (!current) return null;
  const gates = current.step_gates || {};
  const steps = ['step0', 'step1', 'step2', 'step3', 'step4'];

  return (
    <section
      aria-label="Pipeline progression"
      className="flex items-center gap-3 flex-wrap px-6 py-2 border-b"
      style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}
    >
      <span className="text-xs muted">Progression</span>
      {list.length > 1 && (
        <select
          aria-label="Subject"
          className="input"
          style={{ fontSize: 12, padding: '4px 8px' }}
          value={current.subject_slug}
          onChange={(e) => onSelectSubject && onSelectSubject(e.target.value)}
        >
          {list.map((s) => (
            <option key={s.subject_slug} value={s.subject_slug}>{s.subject}</option>
          ))}
        </select>
      )}
      <div className="flex items-center gap-2 flex-wrap">
        {steps.map((step, index) => {
          const gate = gates[step] || {};
          const previous = index === 0 ? { ok: true } : (gates[steps[index - 1]] || {});
          const locked = !previous.ok;
          return (
            <button
              key={step}
              type="button"
              disabled={locked}
              onClick={() => onNavigate && onNavigate(step)}
              title={locked
                ? 'Waiting for ' + STEP_LABELS[steps[index - 1]] + ' validation and testing to PASS'
                : STEP_LABELS[step] + ': validation ' + (gate.validation || 'NOT_RUN') + ', testing ' + (gate.testing || 'NOT_RUN')}
              className="flex items-center gap-2 px-2 py-1 rounded"
              style={{
                border: '1px solid ' + (activeTab === step ? 'var(--accent)' : 'var(--border)'),
                background: activeTab === step ? 'rgba(99,102,241,0.16)' : 'transparent',
                color: locked ? 'var(--muted)' : 'var(--text)',
                cursor: locked ? 'not-allowed' : 'pointer',
                opacity: locked ? 0.6 : 1,
              }}
            >
              {locked ? <Lock size={11} /> : <span style={{ fontSize: 11, fontWeight: 600 }}>{STEP_LABELS[step]}</span>}
              {!locked && (
                <span className="flex items-center gap-2">
                  <Chip label="Val" ok={gate.validation === 'PASSED'} status={gate.validation} />
                  <Chip label="Test" ok={gate.testing === 'PASSED'} status={gate.testing} />
                </span>
              )}
            </button>
          );
        })}
        <button
          type="button"
          onClick={() => onNavigate && onNavigate('step5')}
          title={'Step 5 acceptance gate: ' + (current.gate_ok ? 'subject reports passed' : 'blocked until Step 4 reports pass')}
          className="flex items-center gap-2 px-2 py-1 rounded"
          style={{
            border: '1px solid ' + (activeTab === 'step5' ? 'var(--accent)' : 'var(--border)'),
            background: activeTab === 'step5' ? 'rgba(99,102,241,0.16)' : 'transparent',
            cursor: 'pointer',
          }}
        >
          <span style={{ fontSize: 11, fontWeight: 600 }}>Step 5</span>
          <Chip label="Gate" ok={Boolean(current.gate_ok)} status={current.gate_ok ? 'PASSED' : 'BLOCKED'} />
        </button>
      </div>
      <span className="text-xs muted" style={{ marginLeft: 'auto' }}>
        {current.gate_ok ? 'All subject reports passed' : 'Next: ' + (current.next_blocking_step || 'step0')}
      </span>
    </section>
  );
}
