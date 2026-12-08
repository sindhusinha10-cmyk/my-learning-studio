'use client';

import { useState, useEffect } from 'react';
import {
  ChevronDown,
  ChevronRight,
  FileText,
  GitBranch,
  Eye,
  AlertTriangle,
  CheckCircle2,
  Clock,
  Link as LinkIcon,
} from 'lucide-react';
import { cn } from '@/lib/utils';
import {
  Stage,
  SubStep,
  StepStatus,
  pipelineStatusBadge,
  STEP_STATUS_LABELS,
  STEP_STATUS_COLORS,
  computeStageStatus,
} from '@/lib/pipeline';
import { getSubjectPipeline } from '@/lib/subjectPipelines';

interface SubjectPipelineViewProps {
  subjectSlug: string;
  subjectName: string;
  stages: Stage[];
  onUpdate?: (stages: Stage[]) => void;
}

const parseHashSubject = (): string => {
  if (typeof window === 'undefined') return '';
  try {
    const hash = window.location.hash.replace(/^#\/?/, '');
    if (!hash) return '';
    const [, query] = hash.split('?');
    return new URLSearchParams(query || '').get('subject') || '';
  } catch {
    return '';
  }
};

function StepStatusBadge({ status }: { status: StepStatus }) {
  return pipelineStatusBadge(status);
}

function SubStepRow({ step }: { step: SubStep }) {
  const [expanded, setExpanded] = useState(false);
  const done = step.status === 'done';
  return (
    <div className="border border-parchment-200 rounded-lg overflow-hidden">
      <div
        className={cn(
          'flex items-center justify-between p-3 cursor-pointer hover:bg-parchment-50 transition-colors',
          done && 'bg-sage/50',
        )}
        onClick={() => setExpanded(!expanded)}
      >
        <div className="flex items-center gap-2 flex-1 min-w-0">
          <button
            onClick={(e) => {
              e.stopPropagation();
              setExpanded(!expanded);
            }}
            className="p-1 rounded hover:bg-parchment-200"
          >
            {expanded ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
          </button>
          <span className="font-medium text-ink-800 truncate">{step.title}</span>
        </div>
        <StepStatusBadge status={step.status} />
      </div>
      {expanded && (
        <div className="p-3 space-y-3 bg-parchment-50/50 border-t border-parchment-200">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-[11px]">
            <div className="flex items-center gap-1.5">
              <span className="text-ink-500">Owner:</span>
              <span className="font-mono text-ink-700 truncate">{step.owner}</span>
            </div>
            <div className="flex items-center gap-1.5">
              <span className="text-ink-500">Deps:</span>
              <span className="font-mono text-ink-500 truncate">
                {step.dependencies.join(', ') || '(none)'}
              </span>
            </div>
            <div className="flex items-center gap-1.5 col-span-2">
              <span className="text-ink-500">Validation:</span>
              <span className="text-ink-700 truncate">{step.validation}</span>
            </div>
          </div>
          <div className="space-y-1 text-[11px]">
            <div className="flex items-center gap-1.5 mb-1">
              <FileText className="w-3 h-3 text-ink-500" />
              <span className="font-medium text-ink-700">Artifacts</span>
            </div>
            <ul className="list-disc list-inside text-ink-600 space-y-0.5">
              {step.artifacts.map((a, i) => (
                <li key={i} className="truncate">
                  {a}
                </li>
              ))}
              {step.artifacts.length === 0 && (
                <li className="text-ink-400 italic">(none declared)</li>
              )}
            </ul>
          </div>
          {step.blockers.length > 0 && (
            <div className="p-2 rounded bg-crimson/50 border border-crimson/100">
              <div className="flex items-center gap-1.5 mb-1 text-[11px]">
                <AlertTriangle className="w-3 h-3 text-crimson-700" />
                <span className="font-medium text-crimson-800">Blockers</span>
              </div>
              <ul className="list-disc list-inside text-crimson-700 text-xs space-y-0.5">
                {step.blockers.map((b, i) => (
                  <li key={i}>{b}</li>
                ))}
              </ul>
            </div>
          )}
          {step.userDecisionRequired && (
            <div className="p-2 rounded bg-amber/50 border border-amber-100">
              <div className="flex items-center gap-1.5 mb-1 text-[11px]">
                <Clock className="w-3 h-3 text-amber-700" />
                <span className="font-medium text-amber-800">Your input needed</span>
              </div>
              <p className="text-amber-800 text-xs">{step.userDecisionRequired}</p>
            </div>
          )}
          <div className="flex items-center gap-2 pt-2 border-t border-parchment-200">
            {step.evidenceRef && (
              <a
                href={step.evidenceRef}
                target="_blank"
                rel="noopener noreferrer"
                className="text-xs text-blue-600 hover:underline flex items-center gap-1"
              >
                <Eye className="w-3 h-3" /> Evidence
              </a>
            )}
            {step.testRef && (
              <a
                href={step.testRef}
                target="_blank"
                rel="noopener noreferrer"
                className="text-xs text-blue-600 hover:underline flex items-center gap-1"
              >
                <LinkIcon className="w-3 h-3" /> Tests
              </a>
            )}
            {step.reportRef && (
              <a
                href={step.reportRef}
                target="_blank"
                rel="noopener noreferrer"
                className="text-xs text-blue-600 hover:underline flex items-center gap-1"
              >
                <FileText className="w-3 h-3" /> Report
              </a>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

function StageCard({ stage }: { stage: Stage }) {
  const [expanded, setExpanded] = useState(false);
  return (
    <div className="border border-parchment-200 rounded-lg overflow-hidden animate-fade-in">
      <div
        className={cn(
          'flex items-center justify-between p-3 cursor-pointer hover:bg-parchment-50 transition-colors',
          stage.status === 'done' && 'bg-sage/50',
        )}
        onClick={() => setExpanded(!expanded)}
      >
        <div className="flex items-center gap-2">
          <button
            onClick={(e) => {
              e.stopPropagation();
              setExpanded(!expanded);
            }}
            className="p-1 rounded hover:bg-parchment-200"
          >
            {expanded ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
          </button>
          <div>
            <div className="font-bold text-ink-900">{stage.title}</div>
            <div className="text-[11px] text-ink-500">{stage.subSteps.length} sub-steps</div>
          </div>
        </div>
        <StepStatusBadge status={stage.status} />
      </div>
      {expanded && (
        <div className="p-3 space-y-3">
          {stage.subSteps.map((step) => (
            <SubStepRow key={step.id} step={step} />
          ))}
        </div>
      )}
    </div>
  );
}

export default function SubjectPipelineView({
  subjectSlug,
  subjectName,
  stages: propStages,
  onUpdate,
}: SubjectPipelineViewProps) {
  const hashSubject = parseHashSubject();
  const effectiveSlug = hashSubject || subjectSlug;
  const resolved = getSubjectPipeline(effectiveSlug);
  const stages = resolved ? resolved.stages : propStages;
  const effectiveName = resolved ? resolved.subjectName : subjectName;

  const stageStatuses = stages.map((s) => computeStageStatus(s.subSteps));
  const doneStages = stages.filter((s) => computeStageStatus(s.subSteps) === 'done').length;

  return (
    <section className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-ink-900">{effectiveName} Pipeline</h2>
          <p className="text-ink-600 mt-1">
            Expandable stages with nested sub-pipelines. Each sub-step links to evidence, tests, report, blockers, and the input or decision needed from you.
          </p>
        </div>
        <div
          className={cn(
            'px-3 py-1 rounded-full text-xs font-semibold border',
            doneStages === stages.length && stages.length > 0
              ? 'bg-sage/10 text-sage-800 border-sage/30'
              : 'bg-blue/10 text-blue-800 border-blue/30',
          )}
        >
          {doneStages} of {stages.length} stages complete
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-1 gap-4">
        {stages.map((stage) => (
          <StageCard key={stage.id} stage={stage} />
        ))}
      </div>

      <div className="mt-4 p-4 rounded-lg bg-parchment-50 border border-parchment-200 text-xs text-ink-500">
        <p className="font-medium mb-1">Status states (distinct, not "green = promoted"):</p>
        <div className="flex flex-wrap gap-3">
          {Object.keys(STEP_STATUS_LABELS).map((status) => {
            const s = status as StepStatus;
            return (
              <span key={s} className="flex items-center gap-1.5">
                <span className={`w-2 h-2 rounded-full ${STEP_STATUS_COLORS[s]}`} />
                {STEP_STATUS_LABELS[s]}
              </span>
            );
          })}
        </div>
      </div>
    </section>
  );
}
