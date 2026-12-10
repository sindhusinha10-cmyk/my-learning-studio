import React, { useContext } from 'react';
import { CheckCircle, Circle, AlertTriangle, ChevronRight, Lock, FlaskConical } from 'lucide-react';
import { ApiContext } from '../lib/api.js';
import { stepReportHref } from '../lib/reports.js';
import { subPipelineView, ownerGateLabel, OWNER_GATE_STEPS } from '../lib/subjects.js';
import { statusWord } from '../lib/checkPlainEnglish.js';

/**
 * The four stages a step runs inside, drawn as a nested pipeline:
 *
 *   Implementation -> Validation -> Testing and Allure -> Owner Gate
 *
 * The last stage appears only for Step 1 (accept_toc) and Step 5 (sign-off),
 * which are the two steps where the Owner decides. Every stage reads the
 * selected subject's own step view, so nothing is borrowed from another
 * subject and an empty stage is never drawn green.
 */
const TONE = {
  done: { border: 'var(--success)', color: 'var(--success)', Icon: CheckCircle },
  failed: { border: 'var(--danger)', color: 'var(--danger)', Icon: AlertTriangle },
  waiting: { border: 'var(--warn)', color: 'var(--warn)', Icon: Circle },
  idle: { border: 'var(--border)', color: 'var(--muted)', Icon: Circle },
};

export default function StepSubPipeline({ step }) {
  const ctx = useContext(ApiContext);
  const subjectId = ctx?.selectedSubject || '';
  const stages = subPipelineView(ctx?.subjectSteps || [], step);
  const hasOwnerGate = OWNER_GATE_STEPS.includes(step);

  return (
    <div
      role="list"
      aria-label={'Nested sub pipeline of ' + step}
      style={{ display: 'flex', alignItems: 'stretch', gap: 6, flexWrap: 'wrap', marginBottom: 14 }}
    >
      {stages.map((stage, index) => {
        const tone = TONE[stage.tone] || TONE.idle;
        const Icon = stage.id === 'testing' ? FlaskConical : (stage.id === 'owner_gate' ? Lock : tone.Icon);
        const isOwner = stage.id === 'owner_gate';
        const accepted = stage.status === 'ACCEPTED';
        return (
          <React.Fragment key={stage.id}>
            {index > 0 && (
              <span aria-hidden="true" style={{ display: 'flex', alignItems: 'center', color: 'var(--muted)' }}>
                <ChevronRight size={14} />
              </span>
            )}
            <div
              role="listitem"
              className="card-2"
              title={stage.title + '. ' + stage.hint + '. ' + stage.detail}
              style={{
                flex: '1 1 180px',
                minWidth: 170,
                padding: '8px 10px',
                borderLeft: '3px solid ' + tone.border,
                display: 'flex',
                flexDirection: 'column',
                gap: 2,
              }}
            >
              <span style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, fontWeight: 700 }}>
                <Icon size={13} color={tone.color} />
                <span>{index + 1}. {stage.label}</span>
              </span>
              <span style={{ fontSize: 11, color: 'var(--muted)' }}>{stage.hint}</span>
              <span style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
                <span className={'badge ' + (stage.tone === 'done' ? 'badge-ok' : stage.tone === 'failed' ? 'badge-danger' : '')} style={{ fontSize: 10 }}>
                  {isOwner && !accepted ? 'Held for the Owner' : statusWord(stage.status)}
                </span>
                {stage.counts && stage.counts.total > 0 && (
                  <span style={{ fontSize: 10, color: 'var(--muted)' }}>{stage.detail}</span>
                )}
              </span>
              {stage.id === 'testing' && subjectId && (
                <a
                  href={stepReportHref(step, subjectId)}
                  target="_blank"
                  rel="noreferrer"
                  style={{ fontSize: 10, color: 'var(--accent-2)', textDecoration: 'none' }}
                  title={'Open the Allure HTML report for this subject and step'}
                >
                  Open Allure HTML
                </a>
              )}
              {isOwner && (
                <span style={{ fontSize: 10, color: accepted ? 'var(--success)' : 'var(--warn)' }}>
                  {accepted
                    ? 'Accepted by the Owner'
                    : ownerGateLabel(step) + ': the Owner decides in this screen. No agent may press it.'}
                </span>
              )}
            </div>
          </React.Fragment>
        );
      })}
      {!hasOwnerGate && (
        <span style={{ fontSize: 11, color: 'var(--muted)', alignSelf: 'center' }}>
          This step has no Owner gate.
        </span>
      )}
    </div>
  );
}
