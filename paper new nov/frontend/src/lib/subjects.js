/**
 * Single subject authority for Home, the header badges and Step 0 to Step 5.
 *
 * Two backend surfaces exist and they do NOT agree, so this module is explicit
 * about which one it trusts:
 *
 *  1. /api/pipeline/status (server.py) reports subject buckets derived from path
 *     substrings and computes ONE global steps array. That global array is what
 *     previously leaked "Step 0 done" from Modern History into every other
 *     subject. It is NOT used to scope a subject here.
 *  2. step0/subject_pipeline.py defines the real per-subject contract:
 *     pipeline_status(runtime, books) returns every subject with its own
 *     steps[] (implementation, testing, validation per step) and gate{}.
 *     It is not exposed over HTTP yet. When GET /api/pipeline/subject-status
 *     lands, this module picks it up automatically and the per-subject strips
 *     become authoritative. Until then steps 1 to 5 are reported as
 *     NOT_TRACKED instead of borrowing another subject's state.
 *
 * No en dash or em dash is used in this file.
 */

export const REPORT_KINDS = [
  { id: 'implementation', label: 'Implementation Report' },
  { id: 'testing', label: 'Testing Report' },
  { id: 'validation', label: 'Validation Report' },
];

export const STEPS = [
  { id: 'step0', n: 0, short: 'S0', title: 'Intake and Extraction' },
  { id: 'step1', n: 1, short: 'S1', title: 'TOC and Skeleton' },
  { id: 'step2', n: 2, short: 'S2', title: 'Evidence and Placement' },
  { id: 'step3', n: 3, short: 'S3', title: 'Chapters and Checkers' },
  { id: 'step4', n: 4, short: 'S4', title: 'Assembly and Proof' },
  { id: 'step5', n: 5, short: 'S5', title: 'Release Gate' },
];

export function stepById(id) {
  return STEPS.find((s) => s.id === id) || null;
}

/**
 * The four stages every step runs inside, in order.
 *
 * The Owner gate is a real stage only where the Owner has something to accept:
 * Step 1 (accept_toc) and Step 5 (sign-off). The other steps show the three
 * report stages only, because they have no Owner gate to wait for.
 */
export const SUB_PIPELINE_STAGES = [
  { id: 'implementation', label: 'Implementation', hint: 'The step writes its artifacts' },
  { id: 'validation', label: 'Validation', hint: 'Checks read those artifacts on disk' },
  { id: 'testing', label: 'Testing and Allure', hint: 'The suite runs and writes the Allure report' },
  { id: 'owner_gate', label: 'Owner Gate', hint: 'The Owner reads the result and accepts it', ownerOnly: true },
];

export const OWNER_GATE_STEPS = ['step1', 'step5'];

export function ownerGateLabel(stepId) {
  if (stepId === 'step1') return 'Accept TOC';
  if (stepId === 'step5') return 'Sign off';
  return '';
}

export function subPipelineStages(stepId) {
  return SUB_PIPELINE_STAGES.filter((stage) => !stage.ownerOnly || OWNER_GATE_STEPS.includes(stepId));
}

function stageTone(status) {
  if (status === 'PASSED' || status === 'ACCEPTED') return 'done';
  if (status === 'FAILED') return 'failed';
  if (status === 'READY') return 'waiting';
  return 'idle';
}

/**
 * The nested stages of one step, read from that subject's own step view.
 * A stage without a report is idle, never green. The Owner gate is never shown
 * as accepted unless the step view says the Owner accepted it.
 */
export function subPipelineView(steps, stepId) {
  const current = (steps || [])[stepIndex(stepId)] || null;
  const reports = (current && current.reports) || {};
  return subPipelineStages(stepId).map((stage) => {
    if (stage.id === 'owner_gate') {
      const accepted = current ? current.accepted === true : false;
      return {
        ...stage,
        title: stage.label + ': ' + ownerGateLabel(stepId),
        status: accepted ? 'ACCEPTED' : 'HELD_FOR_OWNER',
        tone: accepted ? 'done' : 'waiting',
        detail: accepted
          ? 'Accepted by the Owner'
          : 'Waiting for the Owner. No agent can accept this gate.',
        counts: null,
      };
    }
    const report = reports[stage.id] || {};
    const status = String(report.status || 'NOT_TRACKED').toUpperCase();
    const counts = report.counts || null;
    // A report can be marked failed while every one of its checks passed, for
    // example when a staleness check moved it. The words must not read as a pass.
    let detail = 'No report yet';
    if (counts && counts.total) {
      detail = counts.passed + ' of ' + counts.total + ' checks passed';
      if (counts.failed > 0) detail += ', ' + counts.failed + ' failed';
      else if (status === 'FAILED') detail = 'Marked failed (' + counts.passed + ' of ' + counts.total + ' checks passed)';
    } else if (report.detail) {
      detail = String(report.detail);
    }
    return {
      ...stage,
      title: stage.label + ': ' + status,
      status,
      tone: stageTone(status),
      detail,
      counts,
    };
  });
}

export function stepIndex(id) {
  return STEPS.findIndex((s) => s.id === id);
}

/**
 * id      : id used by step0/subject_pipeline.py SubjectRegistry (DEFAULT_SUBJECTS)
 * key     : key used by step0/notes_ingest.py SUBJECTS for upload routing
 * label   : UI label
 * key null means the backend has no bucket for that subject yet.
 */
export const SUBJECT_BUCKETS = [
  { id: 'modern-history', key: 'modern', label: 'Modern History' },
  { id: 'medieval-history', key: 'medieval', label: 'Medieval History' },
  { id: 'ancient-history', key: 'ancient', label: 'Ancient History' },
  { id: 'polity', key: 'polity', label: 'Polity' },
  { id: 'economy', key: 'economy', label: 'Economy' },
  { id: 'geography', key: 'geography', label: 'Geography' },
  { id: 'mp-gk', key: null, label: 'MP GK' },
  { id: 'science', key: 'science', label: 'Science and Technology' },
  { id: 'language', key: 'language', label: 'Language' },
  { id: 'exam', key: 'exam', label: 'Exam and PYQ' },
  { id: 'other', key: 'other', label: 'Other' },
];

export function bucketById(id) {
  return SUBJECT_BUCKETS.find((b) => b.id === id) || null;
}

export function bucketByKey(key) {
  return SUBJECT_BUCKETS.find((b) => b.key === key) || null;
}

/**
 * Labels for subject ids that arrive from the backend registry rather than
 * from the static fallback list (for example a subject created at runtime).
 * Populated by summarizeSubjects so every screen agrees on one label.
 */
const KNOWN_LABELS = new Map();

function prettifyId(id) {
  return String(id || '')
    .split(/[-_\s]+/)
    .filter(Boolean)
    .map((part) => (part.length <= 3 ? part.toUpperCase() : part.charAt(0).toUpperCase() + part.slice(1)))
    .join(' ');
}

export function subjectLabel(id) {
  const known = KNOWN_LABELS.get(id);
  if (known) return known;
  const bucket = bucketById(id);
  return bucket ? bucket.label : prettifyId(id) || 'Other';
}

export const SUBJECT_ID_RE = /^[a-z][a-z0-9-]{1,47}$/;

/**
 * Mirror of SubjectRegistry.create() slug rules: lowercase, a-z 0-9 and
 * hyphens, starting with a letter, 2 to 48 characters.
 */
export function slugifySubject(name) {
  const slug = String(name || '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 48)
    .replace(/-+$/g, '');
  if (!slug) return '';
  const safe = /^[a-z]/.test(slug) ? slug : 's-' + slug;
  return SUBJECT_ID_RE.test(safe) ? safe : '';
}

const MP_GK_RE = /(^|[^a-z])mp[ _-]?gk([^a-z]|$)/;

/**
 * Map a path, book id or free text to a subject bucket id.
 * Superset of the rules previously inlined in Step0View, so Step 0 counts no
 * longer disagree with the Home grid.
 */
export function subjectFromPath(text) {
  const rel = String(text || '').toLowerCase();
  if (!rel) return 'other';
  if (MP_GK_RE.test(rel)) return 'mp-gk';
  if (rel.includes('geograph')) return 'geography';
  if (rel.includes('medieval')) return 'medieval-history';
  if (rel.includes('ancient')) return 'ancient-history';
  if (rel.includes('modern')) return 'modern-history';
  if (rel.includes('polity')) return 'polity';
  if (rel.includes('econom')) return 'economy';
  if (rel.includes('science') || rel.includes('physics') || rel.includes('chemistry') || rel.includes('biology')) return 'science';
  if (rel.includes('language') || rel.includes('hindi') || rel.includes('english')) return 'language';
  if (rel.includes('exam') || rel.includes('pyq')) return 'exam';
  return 'other';
}

export function bookSubject(book) {
  const raw = book?.relative_path || book?.path || book?.id || '';
  return subjectFromPath(raw);
}

export function bookState(book) {
  const s = book?.latest?.status || '';
  if (s === 'QUEUED' || s === 'RUNNING') return 'in_progress';
  if (book?.md || book?.linked_md || s === 'COMPLETED') return 'completed';
  if (s === 'INTERRUPTED') return 'interrupted';
  if (s === 'ERROR') return 'error';
  if (s === 'INSPECTED' || book?.inspected) return 'inspected';
  return 'not_started';
}

export function isEncryptedBook(book) {
  const hasMd = Boolean(book?.md || book?.linked_md || book?.latest?.status === 'COMPLETED');
  if (hasMd) return false;
  return String(book?.latest?.error || '').toLowerCase().includes('encrypt');
}

const pct = (part, whole) => (whole > 0 ? Math.round((part / whole) * 1000) / 10 : 0);

/**
 * Rows for the subject grid and the header switcher. The backend registry in
 * GET /api/pipeline/subject-status is authoritative when it answers, so a
 * subject created through Smart Intake appears here without a client change.
 * Without that endpoint the static fallback list is used.
 */
export function registryRows(pipelinePayload) {
  const subjects = pipelinePayload && pipelinePayload.subjects;
  if (!subjects || typeof subjects !== 'object') return [];
  const order = Array.isArray(pipelinePayload.subject_order) && pipelinePayload.subject_order.length
    ? pipelinePayload.subject_order
    : Object.keys(subjects);
  const rows = [];
  for (const id of order) {
    const entry = subjects[id] || {};
    rows.push({ id, label: entry.label || subjectLabel(id), backendKey: bucketById(id) ? bucketById(id).key : null });
  }
  return rows;
}

const EMPTY_COUNTS = () => ({
  total: 0,
  eligible: 0,
  ready: 0,
  validated: 0,
  tested: 0,
  running: 0,
  queued: 0,
  error: 0,
  encrypted: 0,
  pendingIds: [],
});

/**
 * Per-subject book counts, mirroring SubjectPipeline.build() so the client and
 * step0/subject_pipeline.py cannot drift.
 */
export function summarizeSubjects(books, pipelinePayload) {
  // Until both steps below return, the earlier smoking gun was a step status
  // from one subject rendered on another. Rows always name their subject.
  const map = {};
  const rows = registryRows(pipelinePayload);
  const sourceRows = rows.length ? rows : SUBJECT_BUCKETS.map((b) => ({ id: b.id, label: b.label, backendKey: b.key }));
  for (const bucket of sourceRows) {
    KNOWN_LABELS.set(bucket.id, bucket.label);
    map[bucket.id] = {
      id: bucket.id,
      label: bucket.label,
      backendKey: bucket.backendKey,
      ...EMPTY_COUNTS(),
    };
  }
  for (const book of books || []) {
    const id = bookSubject(book);
    if (!map[id]) {
      // A book routed to a subject the registry did not list (for example a
      // folder named MP GK). It gets its own honest row instead of being
      // folded into Other, which would hide it.
      map[id] = { id, label: subjectLabel(id), backendKey: bucketById(id) ? bucketById(id).key : null, ...EMPTY_COUNTS() };
    }
    const entry = map[id];
    const state = bookState(book);
    const encrypted = isEncryptedBook(book);
    entry.total += 1;
    if (encrypted) entry.encrypted += 1;
    else entry.eligible += 1;
    if (state === 'completed') entry.ready += 1;
    else if (!encrypted) entry.pendingIds.push(book?.id);
    if (book?.validation?.ok) entry.validated += 1;
    if (book?.testing?.ok) entry.tested += 1;
    if (state === 'in_progress') {
      if ((book?.latest?.status || '') === 'RUNNING') entry.running += 1;
      else entry.queued += 1;
    }
    if (state === 'error') entry.error += 1;
  }
  return sourceRows.concat(Object.values(map).filter((entry) => !sourceRows.some((row) => row.id === entry.id))).map((bucket) => {
    const entry = map[bucket.id];
    const percent = pct(entry.ready, entry.eligible);
    const valPercent = pct(entry.validated, entry.eligible);
    const testPercent = pct(entry.tested, entry.eligible);
    const accepted90 = entry.eligible > 0 && percent >= 90 && valPercent >= 90 && testPercent >= 90;
    return { ...entry, percent, valPercent, testPercent, accepted90 };
  });
}

function notTrackedStep(step) {
  const reports = {};
  for (const kind of REPORT_KINDS) {
    reports[kind.id] = { kind: kind.id, label: kind.label, status: 'NOT_TRACKED', ok: false };
  }
  return {
    step: step.id,
    label: step.title,
    status: 'NOT_TRACKED',
    locked: step.n > 0,
    accepted: false,
    blocked_by: step.n > 0 ? STEPS[step.n - 1].id : null,
    reports,
  };
}

/**
 * Steps for one subject.
 * source 'pipeline' : authoritative per-subject gate from the backend contract.
 * source 'derived'  : only Step 0 is real (from book counts); 1 to 5 are
 *                     NOT_TRACKED because the backend does not scope them.
 */
export function subjectSteps(summary, pipelinePayload) {
  const contract = pipelinePayload?.subjects?.[summary?.id];
  if (contract && Array.isArray(contract.steps) && contract.steps.length) {
    return { source: 'pipeline', steps: contract.steps, gate: contract.gate || null };
  }
  const steps = STEPS.map((step) => {
    if (step.n !== 0) return notTrackedStep(step);
    const accepted = Boolean(summary?.accepted90);
    return {
      step: step.id,
      label: step.title,
      status: accepted ? 'ACCEPTED' : summary?.eligible > 0 ? 'IN_PROGRESS' : 'EMPTY',
      locked: false,
      accepted,
      blocked_by: null,
      reports: {
        implementation: { kind: 'implementation', label: 'Implementation Report', status: 'NOT_TRACKED', ok: false },
        testing: { kind: 'testing', label: 'Testing Report', status: 'NOT_TRACKED', ok: false },
        validation: { kind: 'validation', label: 'Validation Report', status: 'NOT_TRACKED', ok: false },
      },
    };
  });
  return { source: 'derived', steps, gate: null };
}

/**
 * Gate for one step of one subject. Fails closed: anything that is not a
 * per-subject PASSED report keeps the next step locked.
 */
export function gateForStep(steps, stepId) {
  // The four nested stages of this step are built by subPipelineView above, so
  // the gate bar and the top bar read one subject's step view and nothing else.
  const index = stepIndex(stepId);
  const current = steps[index];
  if (!current) return { locked: true, reason: 'No per-subject status for this step.', missing: [], step: current };
  if (stepId === 'step0') {
    return { locked: false, reason: '', missing: [], step: current };
  }
  // Entering step N depends on step N-1 for THIS subject, so the reports that
  // matter are the previous step's. The ledger's own locked flag and the
  // previous step's accepted flag must both agree before the step opens.
  const previous = steps[index - 1];
  const previousMissing = REPORT_KINDS.filter(
    (kind) => (previous?.reports?.[kind.id]?.status || 'NOT_TRACKED') !== 'PASSED',
  );
  const locked = current.locked === true || previous?.accepted !== true || previousMissing.length > 0;
  const reason = locked
    ? 'LOCKED: Pass Implementation + Testing + Validation in Step ' + (index - 1) + ' first'
    : '';
  return { locked, reason, missing: locked ? previousMissing : [], step: current, previous };
}

/**
 * Count subjects whose Step 0 is accepted, for the Home summary line.
 */
export function acceptedSubjectIds(summaries) {
  return (summaries || []).filter((s) => s.accepted90).map((s) => s.id);
}

export function totalsFrom(summaries) {
  return (summaries || []).reduce((acc, s) => ({
    total: acc.total + s.total,
    eligible: acc.eligible + s.eligible,
    ready: acc.ready + s.ready,
    validated: acc.validated + s.validated,
    tested: acc.tested + s.tested,
    running: acc.running + s.running,
    queued: acc.queued + s.queued,
    encrypted: acc.encrypted + s.encrypted,
    error: acc.error + s.error,
  }), { total: 0, eligible: 0, ready: 0, validated: 0, tested: 0, running: 0, queued: 0, encrypted: 0, error: 0 });
}

/**
 * Subject id for a name typed into Create New Subject. POST /api/intake/assign
 * creates the registry entry when subject_id is unknown and label is present,
 * so the slug produced here is the id the backend would create.
 */
export function newSubjectId(name) {
  const slug = slugifySubject(name);
  if (slug) return slug;
  const derived = subjectFromPath(name);
  return bucketById(derived) ? derived : 'other';
}
