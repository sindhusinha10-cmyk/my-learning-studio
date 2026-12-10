import React, { useContext } from 'react';
import { Home, ChevronRight, Lock, ClipboardList, FlaskConical, ShieldCheck, CheckCircle, AlertTriangle, MinusCircle, BarChart2, AlertCircle, TrendingUp, FileCheck2 } from 'lucide-react';
import { ApiContext } from '../lib/api.js';
import { stepReportHref } from '../lib/reports.js';
import { REPORT_KINDS, STEPS, gateForStep, subjectLabel, stepIndex } from '../lib/subjects.js';
import { statusWord } from '../lib/checkPlainEnglish.js';
import StepSubPipeline from './StepSubPipeline.jsx';

const KIND_ICON = {
  implementation: ClipboardList,
  testing: FlaskConical,
  validation: ShieldCheck,
};

const STATUS_STYLE = {
  PASSED: { cls: 'badge-ok', Icon: CheckCircle },
  ACCEPTED: { cls: 'badge-ok', Icon: CheckCircle },
  FAILED: { cls: 'badge-danger', Icon: AlertTriangle },
  MISSING: { cls: 'badge-warn', Icon: MinusCircle },
  READY: { cls: 'badge-warn', Icon: MinusCircle },
  NOT_TRACKED: { cls: '', Icon: MinusCircle },
  LOCKED: { cls: '', Icon: Lock },
};

const PILLAR_INFO = {
  pillar1: { name: 'Data & Fact Checker', short: 'Data/Fact', icon: ShieldCheck },
  pillar2: { name: 'All-Books Coverage', short: 'Books Cov', icon: ClipboardList },
  pillar3: { name: 'Current Affairs & Subtopic', short: 'Curr Affairs', icon: TrendingUp },
  pillar4: { name: 'Storytelling & Teaching Style', short: 'Story/Style', icon: BarChart2 },
  pillar5: { name: 'SVG & Image Validation', short: 'SVG/Image', icon: BarChart2 },
  pillar6: { name: 'Technical, Zero-Dash & Print', short: 'Tech/Print', icon: AlertCircle },
};

function ReportBadge({ kind, report, onClick }) {
  const Icon = KIND_ICON[kind.id] || ClipboardList;
  const style = STATUS_STYLE[report?.status] || STATUS_STYLE.NOT_TRACKED;
  const StatusIcon = style.Icon;
  const statusText = statusWord(report?.status);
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
        statusText +
        (report?.recorded_at ? ' at ' + report.recorded_at : '') +
        (report?.reason ? ' - ' + report.reason : '') +
        '. Open the report list for this step.'
      }
      style={{ padding: '5px 10px', fontSize: 12, gap: 6 }}
    >
      <Icon size={13} />
      <span style={{ fontWeight: 600 }}>{kind.label.replace(' Report', '')}</span>
      <span className={'badge ' + style.cls} style={{ fontSize: 10 }}>
        <StatusIcon size={10} /> {statusText}{detail}
      </span>
    </button>
  );
}

function PillarBadge({ pillar, score, onClick }) {
  const info = PILLAR_INFO[pillar.id] || { name: pillar.id, short: pillar.id, icon: BarChart2 };
  const Icon = info.icon;
  const pct = typeof score === 'number' ? score : 0;
  const isPass = pct >= 90;
  const badgeCls = isPass ? 'badge-ok' : 'badge-danger';
  const badgeText = isPass ? 'Pass' : 'Fail';
  const BadgeIcon = isPass ? CheckCircle : AlertTriangle;

  return (
    <button
      type="button"
      className="btn"
      onClick={onClick}
      title={info.name + ': ' + pct.toFixed(1) + '% ' + badgeText}
      style={{ padding: '5px 10px', fontSize: 11, gap: 4 }}
    >
      <Icon size={12} />
      <span style={{ fontWeight: 600, fontSize: 11 }}>{info.short}</span>
      <span className={'badge ' + badgeCls} style={{ fontSize: 10 }}>
        <BadgeIcon size={10} /> {pct.toFixed(1)}%
      </span>
    </button>
  );
}

/**
 * Subject-scoped header for every Step view: breadcrumb, the three required
 * report badges, pillar scores (for step3), and the source of the per-subject step state.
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

  // Extract pillar scores from reports (available in step3 validation reports)
  const pillarScores = {};
  if (reports.validation && reports.validation.pillar_summary) {
    const ps = reports.validation.pillar_summary.pillar_scores || {};
    Object.keys(PILLAR_INFO).forEach(key => {
      if (ps[key] !== undefined) {
        pillarScores[key] = ps[key];
      }
    });
  }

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

        {/* Pillar scores for Step 3 */}
        {step === 'step3' && Object.keys(pillarScores).length > 0 && (
          <>
            <span style={{ fontSize: 11, color: 'var(--accent-2)', fontWeight: 600, marginRight: 8 }}>Validation Pillars:</span>
            {Object.entries(pillarScores).map(([pillarId, score]) => (
              <PillarBadge
                key={pillarId}
                pillar={{ id: pillarId }}
                score={score}
                onClick={() => openReports && openReports(step)}
              />
            ))}
          </>
        )}

        <a
          className="btn"
          href={stepReportHref(step, subjectId)}
          target="_blank"
          rel="noreferrer"
          style={{ padding: '4px 9px', fontSize: 11, textDecoration: 'none', marginLeft: 'auto' }}
          title={'Open the ' + subjectLabel(subjectId) + ' Allure HTML report for this step'}
          aria-label={'Open the ' + subjectLabel(subjectId) + ' Allure HTML report for this step'}
        >
          <FileCheck2 size={12} /> Allure HTML
        </a>

        <span className="muted" style={{ fontSize: 11 }}>
          {source === 'pipeline'
            ? 'Subject gate'
            : 'Scoped to ' + subjectLabel(subjectId) + '. The backend returned no per-subject step status, so only Step 0 is derived from this subject own books and steps 1 to 5 stay NOT TRACKED instead of borrowing another subject.'}
        </span>
      </div>

      {/* The nested stages of this step, so every view shows the same order. */}
      <StepSubPipeline step={step} />
    </div>
  );
}