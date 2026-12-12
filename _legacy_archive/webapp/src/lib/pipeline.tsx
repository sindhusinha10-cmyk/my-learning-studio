import { cn } from '@/lib/utils';

// Zero-Dash Invariant: no em-dash (U+2014) or en-dash (U+2013) in this file.

export type StepStatus =
  | 'pending'
  | 'execution'
  | 'tests'
  | 'independent_review'
  | 'owner_approval'
  | 'needs_user_input'
  | 'done'
  | 'blocked'
  | 'stale';

export interface SubStep {
  id: string;
  title: string;
  inputs: string[];
  outputs: string[];
  owner: string;
  dependencies: string[];
  validation: string;
  artifacts: string[];
  status: StepStatus;
  blockers: string[];
  userDecisionRequired?: string;
  evidenceRef?: string;
  testRef?: string;
  reportRef?: string;
}

export interface Stage {
  id: string;
  title: string;
  subSteps: SubStep[];
  status: StepStatus;
}

export interface SubjectPipeline {
  subjectSlug: string;
  subjectName: string;
  stages: Stage[];
  lastUpdated: string;
  revision: string;
}

export interface TocManifestEntry {
  topicId: string;
  title: string;
  sourceLocator: string;
  edition: string;
  hash: string;
  inCurriculum: boolean;
  mappedToStationId?: string;
}

export interface TocManifest {
  subjectSlug: string;
  revision: string;
  generatedAt: string;
  entries: TocManifestEntry[];
}

export interface CoverageFinding {
  topicId: string;
  forwardCovered: boolean;
  reverseCovered: boolean;
  gap: string;
  teachingRoute: 'direct' | 'supplementary' | 'deferred';
  evidence: string[];
}

export interface CoverageAndTeachingMap {
  subjectSlug: string;
  revision: string;
  generatedAt: string;
  findings: CoverageFinding[];
}

export interface Step1Pipeline extends SubjectPipeline {
  tocManifest?: TocManifest;
  coverageAndTeachingMap?: CoverageAndTeachingMap;
}

export interface IntakeItem {
  id: string;
  title: string;
  note: string;
  fileRef?: string;
  scopeChecked: boolean;
  rightsChecked: boolean;
  suggestedDestination: string;
  routed: boolean;
  reviewed: boolean;
  status: StepStatus;
}

export const STEP_STATUS_LABELS: Record<StepStatus, string> = {
  pending: 'Pending',
  execution: 'Execution',
  tests: 'Tests',
  independent_review: 'Independent Review',
  owner_approval: 'Owner Approval',
  needs_user_input: 'Needs Your Input',
  done: 'Done',
  blocked: 'Blocked',
  stale: 'Stale',
};

export const STEP_STATUS_COLORS: Record<StepStatus, string> = {
  pending: 'bg-parchment-300 text-ink-500',
  execution: 'bg-blue-100 text-blue-800',
  tests: 'bg-sage-100 text-sage-800',
  independent_review: 'bg-gold-100 text-gold-800',
  owner_approval: 'bg-purple-100 text-purple-800',
  needs_user_input: 'bg-amber-100 text-amber-800',
  done: 'bg-sage-100 text-sage-800',
  blocked: 'bg-crimson-100 text-crimson-800',
  stale: 'bg-gray-200 text-gray-600',
};

export function computeStageStatus(subSteps: SubStep[]): StepStatus {
  if (subSteps.length === 0) return 'pending';
  if (subSteps.some((s) => s.status === 'blocked')) return 'blocked';
  if (subSteps.some((s) => s.status === 'needs_user_input')) return 'needs_user_input';
  if (subSteps.every((s) => s.status === 'done')) return 'done';
  if (subSteps.every((s) => s.status !== 'pending')) return 'execution';
  return 'pending';
}

export function pipelineStatusBadge(status: StepStatus) {
  return (
    <span className={`px-2 py-0.5 rounded text-[10px] font-medium ${STEP_STATUS_COLORS[status]}`}>
      {STEP_STATUS_LABELS[status]}
    </span>
  );
}
