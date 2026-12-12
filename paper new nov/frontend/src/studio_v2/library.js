// Live library helpers for the two-level Studio UI.
// Every number shown in the Studio comes from the backend: /api/subjects for
// the subject list and gate states, /api/step1/acceptance-status for the Owner
// TOC gate, and /api/pipeline/gates for the per-step ledger. There is no demo
// data and no silent fallback in this module.
// In production the page is served from 127.0.0.1:8089 (same origin); under the
// Vite dev server the /api proxy forwards to 127.0.0.1:8089.
import { useCallback, useEffect, useState } from 'react';

const STOP_BY_STEP = {
  step0: '0',
  step1: '1',
  step2: '2',
  step3: '3-4',
  step4: '3-4',
  step5: '5',
};

// Fetch JSON from the backend. Errors are returned to the caller, never
// swallowed into a demo fallback.
export function useLiveJson(apiBase, path) {
  const [state, setState] = useState({ data: null, error: null, loading: Boolean(path) });
  const load = useCallback(async () => {
    if (!path) {
      setState({ data: null, error: null, loading: false });
      return;
    }
    setState((prev) => ({ ...prev, loading: true, error: null }));
    try {
      const res = await fetch(`${apiBase}${path}`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      setState({ data, error: null, loading: false });
    } catch (err) {
      setState({ data: null, error: (err && err.message) || 'Request failed', loading: false });
    }
  }, [apiBase, path]);
  useEffect(() => {
    load();
  }, [load]);
  return { ...state, reload: load };
}

export async function fetchSubjects(apiBase = '') {
  const res = await fetch(`${apiBase}/api/subjects`);
  if (!res.ok) throw new Error(`HTTP ${res.status} from /api/subjects`);
  const data = await res.json();
  return Array.isArray(data.subjects) ? data.subjects : [];
}

export async function fetchAcceptance(apiBase, slug) {
  if (!slug) return null;
  try {
    const res = await fetch(
      `${apiBase}/api/step1/acceptance-status?subject=${encodeURIComponent(slug)}`
    );
    if (!res.ok) return null;
    const data = await res.json();
    return {
      isAccepted: data.is_accepted === true,
      status: data.acceptance_status || 'UNKNOWN',
    };
  } catch (_err) {
    return null;
  }
}

// Map one /api/subjects entry to the shape the Library cards render.
export function bookFromSubject(subject) {
  return {
    slug: subject.subject_id,
    title: subject.label || subject.subject_id,
    description: subject.description || '',
    profile: 'general',
    booksTotal: Number(subject.books_total || 0),
    mdReady: Number(subject.books_with_md || 0),
    running: Number(subject.running_count || 0),
    queued: Number(subject.queued_count || 0),
    errors: Number(subject.error_count || 0),
    encrypted: Number(subject.encrypted_count || 0),
    steps: Array.isArray(subject.steps) ? subject.steps : [],
    // The registry's domain_profile decides which Library shelf the book sits
    // on and which pipeline the Level 2 stepper shows. Unknown reads general.
    domainProfile: subject.domain_profile || 'general',
    // Living spine fields, computed by the backend from the gate ledger:
    // progress_pct drives the spine height, health_state its color and motion.
    progressPct: Number(subject.progress_pct || 0),
    healthState: (subject.steps || []).some(s => s.status === 'FAILED') || (subject.quarantine_count || 0) > 0
      ? 'error'
      : (subject.needs_owner || !subject.is_accepted_toc)
      ? 'owner'
      : (subject.running_count || 0) > 0
      ? 'running'
      : 'healthy',
    needsOwner: Boolean(subject.needs_owner),
    quarantineCount: Number(subject.quarantine_count || 0),
    sourcesCount: Number(subject.sources_count || 0),
  };
}

export function stepRollup(subject) {
  const steps = Array.isArray(subject?.steps) ? subject.steps : [];
  if (steps.some((s) => s.status === 'FAILED')) return { label: 'FAILED', tone: 'badge-danger' };
  if (steps.length && steps.every((s) => s.status === 'PASSED')) {
    return { label: 'COMPLETE', tone: 'badge-ok' };
  }
  return { label: 'IN PROGRESS', tone: 'badge-warn' };
}

// Progress counts only gate steps the backend reports as PASSED.
// 0% when no source has MD text yet; capped below 20% until the Owner accepts
// the Step 1 TOC (is_accepted_toc true), so the number can never outrun a
// pending manual gate.
export function computeBookProgress(subject, acceptance) {
  const steps = Array.isArray(subject?.steps) ? subject.steps : [];
  // Accepts the raw /api/subjects entry (books_with_md) or the mapped
  // Library card shape from bookFromSubject (mdReady).
  const mdCount = Number(subject?.books_with_md ?? subject?.mdReady ?? 0);
  const tocAccepted = Boolean(acceptance && acceptance.isAccepted === true);
  const rollup = stepRollup(subject);

  if (mdCount <= 0) {
    return {
      percent: 0,
      rawPercent: 0,
      stage: 'Step 0: Sources',
      stageId: '0',
      capped: false,
      tocAccepted,
      rollup,
    };
  }

  const total = steps.length || 6;
  const passed = steps.filter((s) => s.status === 'PASSED').length;
  const rawPercent = Math.round((passed / total) * 100);
  const current = steps.find((s) => s.status !== 'PASSED') || null;

  let stage = 'Step 0: Sources';
  let stageId = '0';
  if (steps.length && !current) {
    stage = 'All gates passed';
    stageId = '5';
  } else if (current) {
    stage = current.label || 'Step 0: Sources';
    stageId = STOP_BY_STEP[current.step] || '0';
    if (current.step === 'step1' && !tocAccepted) {
      stage =
        current.status === 'FAILED'
          ? 'Step 1: Awaiting TOC Approval (gate failed)'
          : 'Step 1: Awaiting TOC Approval';
    }
  }

  const capped = !tocAccepted && rawPercent >= 20;
  const percent = tocAccepted ? rawPercent : Math.min(rawPercent, 19);

  return { percent, rawPercent, stage, stageId, capped, tocAccepted, rollup };
}

// Stepper statuses derived from the gate ledger, never from static labels.
// A stop is complete when every gate step behind it passed, failed when one
// failed, active when it is the first pending stop, idle afterwards. While the
// Step 1 TOC is not accepted, nothing past stop 1 can be active or complete.
const STOP_STEPS = {
  home: [],
  0: ['step0'],
  1: ['step1'],
  2: ['step2'],
  '2.5': [],
  '3-4': ['step3', 'step4'],
  5: ['step5'],
};

export function stepperFromGates(stops, gateSteps, tocAccepted) {
  const byStep = {};
  for (const s of gateSteps || []) byStep[s.step] = s;
  let firstPending = null;
  const withStatus = stops.map((stop) => {
    const mapped = STOP_STEPS[stop.id] || [];
    if (!mapped.length) {
      return { ...stop, status: stop.id === 'home' ? 'complete' : null };
    }
    const views = mapped.map((name) => byStep[name]).filter(Boolean);
    let status = null;
    if (views.length && views.every((v) => v.status === 'PASSED')) status = 'complete';
    else if (views.some((v) => v.status === 'FAILED')) status = 'failed';
    else status = 'pending';
    return { ...stop, status };
  });
  for (const stop of withStatus) {
    if (stop.status === 'pending' || stop.status === null) {
      if (!firstPending) firstPending = stop.id;
      stop.status = stop.id === firstPending ? 'active' : 'idle';
    }
  }
  if (!tocAccepted) {
    let pastToc = false;
    for (const stop of withStatus) {
      if (stop.id === '1') pastToc = true;
      if (pastToc && stop.id !== '1' && stop.status === 'complete') stop.status = 'idle';
      if (pastToc && stop.id !== '1' && stop.status === 'active') stop.status = 'idle';
    }
    const tocStop = withStatus.find((s) => s.id === '1');
    if (tocStop && tocStop.status !== 'failed') {
      tocStop.status = 'active';
      tocStop.label = 'Awaiting TOC Approval';
    }
  }
  return withStatus;
}

export function formatBytes(bytes) {
  const n = Number(bytes || 0);
  if (n >= 1048576) return `${(n / 1048576).toFixed(1)} MB`;
  if (n >= 1024) return `${(n / 1024).toFixed(1)} KB`;
  return `${n} B`;
}

function csrfToken() {
  if (typeof document !== 'undefined') {
    const meta = document.querySelector('meta[name="csrf-token"]');
    if (meta && meta.content) return meta.content;
  }
  if (typeof window !== 'undefined' && window.__STEP0_CSRF__) return String(window.__STEP0_CSRF__);
  return '';
}

// POST JSON with the same CSRF header the legacy views use. Non-2xx responses
// throw with the backend's own error text so the UI can show it verbatim.
export async function postJson(apiBase, path, body) {
  const headers = { 'Content-Type': 'application/json' };
  const csrf = csrfToken();
  if (csrf) headers['X-Step0-Token'] = csrf;
  const res = await fetch(`${apiBase}${path}`, {
    method: 'POST',
    headers,
    body: JSON.stringify(body || {}),
  });
  const text = await res.text();
  let data = {};
  try {
    data = text ? JSON.parse(text) : {};
  } catch (_err) {
    data = { raw: text };
  }
  if (!res.ok) {
    const detail = data && (data.error || data.detail || data.message);
    throw new Error(typeof detail === 'string' ? detail : `HTTP ${res.status}`);
  }
  return data;
}

// PUT JSON with the same CSRF header as postJson, for settings and registry
// saves. Non-2xx throws with the backend's own error text.
export async function putJson(apiBase, path, body) {
  const headers = { 'Content-Type': 'application/json' };
  const csrf = csrfToken();
  if (csrf) headers['X-Step0-Token'] = csrf;
  const res = await fetch(`${apiBase}${path}`, {
    method: 'PUT',
    headers,
    body: JSON.stringify(body || {}),
  });
  const text = await res.text();
  let data = {};
  try {
    data = text ? JSON.parse(text) : {};
  } catch (_err) {
    data = { raw: text };
  }
  if (!res.ok) {
    const detail = data && (data.error || data.detail || data.message);
    throw new Error(typeof detail === 'string' ? detail : `HTTP ${res.status}`);
  }
  return data;
}

export async function downloadFile(apiBase, path) {
  const res = await fetch(`${apiBase}${path}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.blob();
}

export async function postForm(apiBase, path, formData) {
  const headers = {};
  const csrf = csrfToken();
  if (csrf) headers['X-Step0-Token'] = csrf;
  const res = await fetch(`${apiBase}${path}`, { method: 'POST', headers, body: formData });
  const text = await res.text();
  let data = {};
  try {
    data = text ? JSON.parse(text) : {};
  } catch (_err) {
    data = { raw: text };
  }
  if (!res.ok) {
    const detail = data && (data.error || data.detail || data.message);
    throw new Error(typeof detail === 'string' ? detail : `HTTP ${res.status}`);
  }
  return data;
}

export function subjectFromManifest(manifest) {
  if (manifest && Array.isArray(manifest.subjects) && manifest.subjects.length) {
    return manifest.subjects[0].subject_id;
  }
  return null;
}

// Find one gate step in the /api/pipeline/gates payload (or in a subject entry
// from /api/subjects, which carries the same step objects).
export function gateReport(gateData, step) {
  const steps = Array.isArray(gateData?.steps) ? gateData.steps : [];
  return steps.find((s) => s.step === step) || null;
}

const REPORT_STATUS = { PASSED: 'pass', FAILED: 'fail', MISSING: 'pending' };

// Build the Step Report Bar from the real gate ledger instead of static text.
export function deriveReportFromGates(gateData) {
  if (!gateData || !Array.isArray(gateData.steps)) return null;
  // A step whose reports are all stale is not finished, even when its status
  // says PASSED, so it stays the current step until fresh reports land.
  const current =
    gateData.steps.find(
      (s) =>
        s.status !== 'PASSED' ||
        Object.values(s.reports || {}).some((r) => r && (r.stale || r.tampered))
    ) || null;
  const step = current || gateData.steps[gateData.steps.length - 1];
  if (!step) return null;
  const reports = step.reports || {};
  const pillar = (kind, title) => {
    const r = reports[kind];
    if (!r) {
      return { title, status: 'idle', summary: 'No report', agent: '', counts: null, checks: [], detail: 'The backend has no recorded report for this pillar yet.' };
    }
    const counts = r.counts || {};
    const hasCounts = counts.total !== undefined && counts.total !== null;
    const summary = hasCounts
      ? `${counts.passed ?? 0}/${counts.total} passed${counts.failed ? `, ${counts.failed} failed` : ''}`
      : (r.ok ? 'ok' : 'failed');
    return {
      title,
      status: r.tampered ? 'fail' : REPORT_STATUS[r.status] || 'pending',
      summary,
      // A stale report is shown as stale, never folded into a green PASS.
      stale: Boolean(r.stale),
      tampered: Boolean(r.tampered),
      counts: hasCounts ? counts : null,
      // Per-check rows for the inline breakdown; empty when the report shape
      // carries none, so the bar never shows an invented checklist.
      checks: Array.isArray(r.checks)
        ? r.checks.map((c) => ({
            name: c.check || c.name || 'check',
            ok: c.ok === true ? true : c.ok === false ? false : null,
            detail: c.detail || '',
          }))
        : [],
      agent: r.report_id || '',
      detail: `${r.label || title}: ${r.status}${r.stale ? ' (stale)' : ''}${r.tampered ? ' (tampered)' : ''} recorded ${r.recorded_at || 'unknown'}. sha256 ${String(r.sha256 || '').slice(0, 16)}`,
    };
  };
  const locked = step.locked === true;
  const gateAccepted = step.accepted === true;
  return {
    stepLabel: step.label || step.step,
    implementation: pillar('implementation', 'Implementation'),
    testing: pillar('testing', 'Testing'),
    validation: pillar('validation', 'Validation'),
    ownerGate: {
      title: 'Owner Gate',
      status: gateAccepted ? 'pass' : locked ? 'warn' : step.status === 'FAILED' ? 'fail' : 'pending',
      summary: gateAccepted ? 'Accepted' : locked ? 'Locked (Owner only)' : step.status === 'FAILED' ? 'Blocked by failed report' : 'Review and decide',
      counts: null,
      checks: [],
      agent: 'Owner',
      detail: `Gate status ${step.status || 'UNKNOWN'}. ${step.detail || ''} Manual Owner gates are never auto-signed.`,
    },
  };
}

// Status of one stepper stop for a given subject entry: PASSED, FAILED,
// PENDING or LOCKED, aggregated over the steps behind that stop.
export function stageStatusFor(subject, stopId) {
  const steps = Array.isArray(subject?.steps) ? subject.steps : [];
  const mapped = STOP_STEPS[stopId] || [];
  if (!mapped.length) return stopId === 'home' ? 'PASSED' : 'PENDING';
  const views = mapped.map((name) => steps.find((s) => s.step === name)).filter(Boolean);
  if (!views.length) return 'PENDING';
  if (views.every((v) => v.status === 'PASSED')) return 'PASSED';
  if (views.some((v) => v.status === 'FAILED')) return 'FAILED';
  if (views.every((v) => v.locked)) return 'LOCKED';
  return 'PENDING';
}

// Percent from the gate ledger alone: 0 when no source has MD text, capped
// below 20 until the Step 1 TOC is accepted by the Owner.
export function progressFromGates(subject, tocAccepted) {
  const steps = Array.isArray(subject?.steps) ? subject.steps : [];
  // Accepts the raw /api/subjects entry (books_with_md) or the mapped
  // Library card shape from bookFromSubject (mdReady).
  const mdCount = Number(subject?.books_with_md ?? subject?.mdReady ?? 0);
  if (mdCount <= 0) return { percent: 0, rawPercent: 0, capped: false };
  const total = steps.length || 6;
  const passed = steps.filter((s) => s.status === 'PASSED').length;
  const rawPercent = Math.round((passed / total) * 100);
  const capped = !tocAccepted && rawPercent >= 20;
  return { percent: tocAccepted ? rawPercent : Math.min(rawPercent, 19), rawPercent, capped };
}

// Map the gate ledger to the substep rail: one node per gate step, never the
// static 0A..5E demo list.
export function substepsFromGates(gateSteps) {
  const list = Array.isArray(gateSteps) ? gateSteps : [];
  // A failed gate blocks the pipeline: nothing further is "active".
  const hasFailure = list.some((s) => s.status === 'FAILED');
  let activeTaken = hasFailure;
  return list.map((s) => {
    let status;
    if (s.status === 'PASSED') status = 'complete';
    else if (s.status === 'FAILED') status = 'failed';
    else if (!activeTaken) {
      status = 'active';
      activeTaken = true;
    } else status = 'idle';
    return {
      id: s.step,
      step: STOP_BY_STEP[s.step] || s.step,
      label: s.label || s.step,
      status,
      gate: s.status === 'PASSED' ? 'pass' : s.status === 'FAILED' ? 'fail' : 'pending',
      agent: s.accepted ? 'Owner accepted' : s.locked ? 'Owner lock' : 'System',
      duration: s.status || 'PENDING',
    };
  });
}

// Which stepper stop a gate step belongs to (used by Review & Decide).
export function stopIdForStep(step) {
  return STOP_BY_STEP[step] || null;
}
