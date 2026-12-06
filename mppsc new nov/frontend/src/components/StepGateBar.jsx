import React, { useContext } from 'react';
import { Home, ChevronRight, Lock, ClipboardList, FlaskConical, ShieldCheck, CheckCircle, AlertTriangle, MinusCircle } from 'lucide-react';
import { ApiContext } from '../lib/api.js';
import { REPORT_KINDS, STEPS, gateForStep, subjectLabel, stepIndex } from '../lib/subjects.js';

const KIND_ICON = {
  implementation: ClipboardList,
  testing: FlaskConical,
  validation: ShieldCheck,
};

const STATUS_STYLE = {
  PASSED: { cls: 'badge-ok', text: 'PASSED', Icon: CheckCircle },
  ACCEPTED: { cls: 'badge-ok', text: 'ACCEPTED', Icon: CheckCircle },
  FAILED: { cls: 'badge-danger', text: 'FAILED', Icon: AlertTriangle },
  MISSING: { cls: 'badge-warn', text: 'NOT RUN', Icon: MinusCircle },
  READY: { cls: 'badge-warn', text: 'AWAITING REPORTS', Icon: MinusCircle },
  NOT_TRACKED: { cls: '', text: 'NOT TRACKED', Icon: MinusCircle },
  LOCKED: { cls: '', text: 'LOCKED', Icon: Lock },
};

function ReportBadge({ kind, report, onClick }) {
  const Icon = KIND_ICON[kind.id] || ClipboardList;
  const style = STATUS_STYLE[report?.status] || STATUS_STYLE.NOT_TRACKED;
  const StatusIcon = style.Icon;
  const detail = report?.counts
    ? ' (' + (report.counts.passed || 0) + '/' + (report.counts.total || 0) + ')'
    : '';
  return (
    <button
      type="button"
      className="btn"
      onClick={onClick}
      title={
        (report?.label || kind.label) +
        ': ' +
        (report?.status || 'NOT_TRACKED') +
        (report?.recorded_at ? ' at ' + report.recorded_at : '') +
        (report?.reason ? ' - ' + report.reason : '') +
        '. Open the report list for this step.'
      }
      style={{ padding: '5px 10px', fontSize: 12, gap: 6 }}
    >
      <Icon size={13} />
      <span style={{ fontWeight: 600 }}>{kind.label.replace(' Report', '')}</span>
      <span className={'badge ' + style.cls} style={{ fontSize: 10 }}>
        <StatusIcon size={10} /> {style.text}{detail}
      </span>
    </button>
  );
}

/**
 * Subject-scoped header for every Step view: breadcrumb, the three required
 * report badges, and the source of the per-subject step state.
 */
export default function StepGateBar({ step }) {
  const ctx = useContext(ApiContext);
  const subjectId = ctx?.selectedSubject || null;
  const definition = STEPS[stepIndex(step)];
  const openReports = ctx?.openReports;
  const home = ctx?.goHome;

  if (!subjectId) {
    return (
      <div className="alert alert-warn" style={{ marginBottom: 14 }}>
        <AlertTriangle size={15} />
        <span>
          No subject selected. Pick a subject on Home so this step reads one subject's state instead of a global total.
          {home && (
            <button type="button" className="btn" style={{ marginLeft: 10, padding: '3px 9px', fontSize: 12 }} onClick={home}>
              Go to Home
            </button>
          )}
        </span>
      </div>
    );
  }

  const steps = ctx?.subjectSteps || [];
  const source = ctx?.subjectStepsSource || 'derived';
  const gate = gateForStep(steps, step);
  const current = gate.step;
  const reports = current?.reports || {};

  return (
    <div style={{ marginBottom: 14 }}>
      <nav aria-label="Breadcrumb" style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--muted)', marginBottom: 8, flexWrap: 'wrap' }}>
        <button
          type="button"
          onClick={home}
          style={{ background: 'none', border: 'none', color: 'var(--accent-2)', cursor: 'pointer', display: 'inline-flex', alignItems: 'center', gap: 4, padding: 0, fontSize: 12 }}
        >
          <Home size={12} /> Home
        </button>
        <ChevronRight size={12} />
        <span style={{ fontWeight: 600, color: 'var(--text)' }}>{subjectLabel(subjectId)}</span>
        <ChevronRight size={12} />
        <span>{definition ? definition.short + ' ' + definition.title : step}</span>
      </nav>

      <div className="card" style={{ padding: '10px 12px', display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
        {REPORT_KINDS.map((kind) => (
          <ReportBadge
            key={kind.id}
            kind={kind}
            report={reports[kind.id]}
            onClick={() => openReports && openReports(step)}
          />
        ))}
        <span className="muted" style={{ fontSize: 11, marginLeft: 'auto' }}>
          {source === 'pipeline'
            ? 'Per-subject gate from /api/pipeline/subject-status'
            : 'Scoped to ' + subjectLabel(subjectId) + '. The backend returned no per-subject step status, so only Step 0 is derived from this subject own books and steps 1 to 5 stay NOT TRACKED instead of borrowing another subject.'}
        </span>
      </div>
    </div>
  );
}
