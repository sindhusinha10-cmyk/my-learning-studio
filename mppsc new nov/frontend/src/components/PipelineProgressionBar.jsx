import React from 'react';
import { Check, Circle, Lock, AlertTriangle } from 'lucide-react';
import { STEPS, REPORT_KINDS, gateForStep, subjectLabel } from '../lib/subjects.js';

/**
 * The Step 0 to 5 progression strip.
 *
 * It reads one subject's own step list, passed in from App.jsx as
 * `subjects[selectedSubject].steps` (the per-subject gate from
 * GET /api/pipeline/subject-status). It never builds a global aggregate: a step
 * that another subject passed is not shown as passed here.
 *
 * A step is open only when the previous step of THIS subject is accepted and
 * its three reports are PASSED. The Owner gates (Step 1 accept_toc and Step 5
 * sign-off) are named as such and are never pressed from this bar.
 */

function dot(tone) {
  if (tone === 'passed') return { color: 'var(--success)', Icon: Check };
  if (tone === 'failed') return { color: 'var(--danger)', Icon: AlertTriangle };
  if (tone === 'locked') return { color: 'var(--muted)', Icon: Lock };
  return { color: 'var(--muted)', Icon: Circle };
}

export default function PipelineProgressionBar({ steps, activeTab, onNavigate, subjectId, source }) {
  const list = Array.isArray(steps) ? steps : [];
  if (!subjectId || list.length === 0) {
    return (
      <section
        aria-label="Pipeline progression"
        className="flex items-center gap-3 flex-wrap px-6 py-2 border-b"
        style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}
      >
        <span className="text-xs muted">Progression</span>
        <span className="text-xs muted">
          Pick a subject on Home to see its own Step 0 to 5 progression.
        </span>
      </section>
    );
  }

  return (
    <section
      aria-label="Pipeline progression"
      className="flex items-center gap-2 flex-wrap px-6 py-2 border-b"
      style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}
    >
      <span className="text-xs muted">Progression</span>
      <span className="text-xs" style={{ fontWeight: 600 }}>{subjectLabel(subjectId)}</span>

      {STEPS.map((definition) => {
        const view = list[definition.n] || {};
        const gate = gateForStep(list, definition.id);
        const locked = gate.locked;
        const status = String(view.status || 'NOT_TRACKED');
        const tone = status === 'PASSED' || status === 'ACCEPTED'
          ? 'passed'
          : status === 'FAILED'
            ? 'failed'
            : locked
              ? 'locked'
              : 'ready';
        const { color, Icon } = dot(tone);
        const passed = REPORT_KINDS.filter((kind) => (view.reports?.[kind.id]?.status || '') === 'PASSED').length;
        const isActive = activeTab === definition.id;
        return (
          <button
            key={definition.id}
            type="button"
            onClick={() => onNavigate && onNavigate(definition.id)}
            aria-current={isActive ? 'step' : undefined}
            title={
              definition.short + ' ' + definition.title + ': ' + status
              + ' (' + passed + ' of ' + REPORT_KINDS.length + ' reports passed)'
              + (locked ? '. ' + gate.reason : '')
            }
            className="flex items-center gap-1.5 px-2 py-1 rounded"
            style={{
              border: '1px solid ' + (isActive ? 'var(--accent)' : 'var(--border)'),
              background: isActive ? 'rgba(99,102,241,0.16)' : 'transparent',
              color: locked ? 'var(--muted)' : 'var(--text)',
              cursor: 'pointer',
              fontSize: 11,
              opacity: locked ? 0.7 : 1,
            }}
          >
            <Icon size={11} color={color} />
            <span style={{ fontWeight: 600 }}>{definition.short}</span>
            <span style={{ color, fontSize: 10 }}>{status === 'NOT_TRACKED' ? 'not tracked' : status.toLowerCase()}</span>
          </button>
        );
      })}

      <span className="text-xs muted" style={{ marginLeft: 'auto' }}>
        {source === 'pipeline'
          ? 'Per subject gate from /api/pipeline/subject-status'
          : 'No per-subject step status from the backend, so steps 1 to 5 are not tracked'}
      </span>
    </section>
  );
}
