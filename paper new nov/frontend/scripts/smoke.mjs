// Browser smoke test for the Studio v2 shell. It covers the Level 1 shelf,
// the book workspace, the Owner pin popover, the TOC gate on locked stops,
// Level 2 URL hygiene, and the Step 3-4 reader toggles in both themes.
// API calls are mocked so the test runs without the backend; the app itself is
// the real Vite build. Every /api request the app makes must be answered by
// API_ROUTES: the static server returns 404 for /api paths, and an unmocked
// call is reported as a zero-error failure instead of passing silently.
// Needs playwright-core and a headless Chromium shell outside the repo.
//
// Usage: node scripts/smoke.mjs   (requires `npm run build` first)

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from '../../../node_modules/playwright-core/index.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const DIST = path.resolve(HERE, '..', 'dist');
const MIME = {
  '.html': 'text/html',
  '.js': 'text/javascript',
  '.css': 'text/css',
  '.svg': 'image/svg+xml',
  '.json': 'application/json',
};

function serveDist() {
  const server = http.createServer((req, res) => {
    const urlPath = decodeURIComponent(req.url.split('?')[0]);
    // API calls are mocked in the browser; answer them here with a 404 so the
    // SPA fallback never hands the app index.html for a JSON request.
    if (urlPath.startsWith('/api/')) {
      res.writeHead(404, { 'Content-Type': 'application/json' });
      res.end('{"ok":false}');
      return;
    }
    // Resolve against DIST and require the result to stay inside it, using the
    // platform separator so a Windows backslash path cannot slip past the check.
    let file = path.resolve(DIST, '.' + (urlPath === '/' ? '/index.html' : urlPath));
    if (
      (file !== DIST && !file.startsWith(DIST + path.sep)) ||
      !fs.existsSync(file) ||
      fs.statSync(file).isDirectory()
    ) {
      file = path.join(DIST, 'index.html');
    }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] || 'application/octet-stream' });
    fs.createReadStream(file).pipe(res);
  });
  return new Promise((resolve) => {
    server.listen(0, '127.0.0.1', () => resolve({ server, port: server.address().port }));
  });
}

const SUBJECTS = [
  {
    subject_id: 'economy',
    label: 'Economy',
    domain_profile: 'exam_psc',
    steps: [],
    progress_pct: 62,
    is_accepted_toc: true,
    books_total: 1,
    books_with_md: 1,
  },
  {
    subject_id: 'polity',
    label: 'Polity',
    domain_profile: 'exam_psc',
    steps: [],
    progress_pct: 30,
    is_accepted_toc: true,
    running_count: 1,
    books_total: 1,
  },
];

// GET /api/step1/state for the Step 1 evidence scenario: one top-level node
// with a child, so the TOC list can be checked for a real child count.
const STEP1_STATE = {
  nodes: [
    { id: 'n1', parent_id: null, level: 1, title: 'Fiscal Policy', source_map: [] },
    { id: 'n2', parent_id: 'n1', level: 2, title: 'Budget', source_map: [] },
  ],
  acceptance_status: 'PENDING_M4_REVIEW',
  consolidated_id: 'c1',
  generated_at: '2026-12-12',
};

// GET /api/v2/subjects/:slug/step1/evidence (step1.evidence.v1). Two units,
// one TOC node with a passage, and a CA blueprint so every panel has data.
const STEP1_EVIDENCE = {
  ok: true,
  subject: 'economy',
  schema_version: 'step1.evidence.v1',
  generated_at: '2026-12-12T00:00:00Z',
  acceptance_status: 'PENDING_M4_REVIEW',
  books: [{ book_id: 'book_econ', title: 'Indian Economy' }],
  units: [
    {
      unit_id: 'u1',
      title: 'Fiscal Policy - Budget',
      topic: 'Fiscal Policy',
      subtopic: 'Budget',
      status: 'COVERED',
      verdict: 'FULL',
      ca_applicable: true,
      matched_toc_nodes: [{ id: 'toc1', title: 'Fiscal Policy' }],
      evidence: [],
    },
    {
      unit_id: 'u2',
      title: 'Monetary Policy',
      topic: 'Monetary Policy',
      subtopic: '',
      status: 'PARTIAL',
      verdict: 'PARTIAL',
      ca_applicable: false,
      matched_toc_nodes: [],
      evidence: [],
    },
  ],
  toc_nodes: [],
  notes: [],
  coverage: {
    source: 'coverage.json',
    totals: { units: 2, covered_real: 1, partial: 1, gap: 0, topic_coverage_pct: 87.5 },
    coverage_pct: 87.5,
    covered_real: 1,
    partial: 1,
    gaps: 0,
    units: 2,
    ca_applicable_count: 1,
    rows: [
      {
        unit_id: 'u1',
        topic: 'Fiscal Policy',
        subtopic: 'Budget',
        status: 'COVERED',
        verdict: 'FULL',
        counts_as_coverage: true,
        matched_row_id: 'toc1',
        matched_row_title: 'Fiscal Policy',
        evidence: [],
        ca_applicable: true,
        ca_reason: 'current budget',
      },
      {
        unit_id: 'u2',
        topic: 'Monetary Policy',
        subtopic: '',
        status: 'PARTIAL',
        verdict: 'PARTIAL',
        counts_as_coverage: false,
        matched_row_id: null,
        matched_row_title: '',
        evidence: [],
        ca_applicable: false,
        ca_reason: '',
      },
    ],
  },
  ca_tagging: { source: 'blueprint-ca-tagging.json', totals: { units: 2, ca_applicable: 1 } },
  validation: { source: 'validation.json', ok: true, passed: 1, total: 1, acceptance_status: 'PENDING_M4_REVIEW', checks: [] },
  tree: [
    {
      id: 'n1',
      parent_id: null,
      level: 1,
      title: 'Fiscal Policy',
      child_count: 1,
      passages: [{ book_id: 'book_econ', book_title: 'Indian Economy', sheet_start: 2, sheet_end: 2, printed_label: null }],
      coverage_units: [{ unit_id: 'u1', topic: 'Fiscal Policy', status: 'COVERED' }],
      ca_applicable: true,
      children: [
        {
          id: 'n2',
          parent_id: 'n1',
          level: 2,
          title: 'Budget',
          child_count: 0,
          passages: [],
          coverage_units: [],
          ca_applicable: false,
          children: [],
        },
      ],
    },
  ],
  node_count: 2,
  toc_row_count: 1,
  toc_rows_linked: 1,
};

// A gate ledger with a mixed Step 1 report: implementation 1/2, testing and
// validation 14/14. The report bar must color each pillar by its own counts.
const GATE_STEPS_MIXED = [
  {
    step: 'step1',
    label: 'Step 1 TOC',
    status: 'PASSED',
    locked: false,
    accepted: false,
    reports: {
      implementation: {
        status: 'PASSED',
        label: 'Implementation',
        counts: { passed: 1, total: 2, failed: 1 },
        checks: [
          { check: 'skeleton built', ok: true, detail: '' },
          { check: 'critic review', ok: false, detail: 'coverage below target' },
        ],
        recorded_at: '2026-12-12',
        sha256: 'a'.repeat(64),
      },
      testing: {
        status: 'PASSED',
        label: 'Testing',
        counts: { passed: 14, total: 14, failed: 0 },
        checks: [],
        recorded_at: '2026-12-12',
        sha256: 'b'.repeat(64),
      },
      validation: {
        status: 'PASSED',
        label: 'Validation',
        counts: { passed: 14, total: 14, failed: 0 },
        checks: [],
        recorded_at: '2026-12-12',
        sha256: 'c'.repeat(64),
      },
    },
  },
];

const SUBJECTS_WITH_STEPS = SUBJECTS.map((s, i) =>
  i === 0 ? { ...s, steps: GATE_STEPS_MIXED } : s
);

const failures = [];
function check(name, ok, extra = '') {
  if (ok) {
    console.log(`PASS ${name}`);
  } else {
    failures.push(name);
    console.log(`FAIL ${name} ${extra}`);
  }
}

// ---------------------------------------------------------------------------
// Mocked API state. Mutated between scenarios; the route handler reads it at
// request time.
// ---------------------------------------------------------------------------

// GET /api/step1/acceptance-status. is_accepted false means the Step 1 TOC is
// not accepted, so every TOC-gated stop renders the Step Locked card.
let acceptancePayload = { is_accepted: false, acceptance_status: 'PENDING_M4_REVIEW' };
// Swapped per scenario: the shelf scenarios use the plain list, the report
// bar scenario needs the Step 1 gate ledger with per-pillar counts.
let subjectsPayload = SUBJECTS;
let step1StatePayload = {
  nodes: [],
  acceptance_status: 'PENDING_M4_REVIEW',
  consolidated_id: null,
  generated_at: '2026-12-12',
};

const PRESENCE = {
  ok: true,
  count: 1,
  agents: [
    {
      agent_name: 'Durango',
      machine_id: 'pc-1',
      status: 'ACTIVE',
      effective_status: 'ACTIVE',
      step: 'step1',
      current_action: 'drafting TOC',
      last_heartbeat_at: '2026-12-12T12:00:00Z',
    },
  ],
};

const STEP3_STATE = {
  status: 'READY',
  chapters: [
    {
      chapter_id: 'ch_01',
      name: 'chapter-01.html',
      bytes: 2048,
      freshness_badge: 'FRESH',
      human_locked: false,
      has_exam_companion: false,
      exam_companion_name: null,
      updated_at: '2026-12-12T10:00:00Z',
      freshness: { latest_evidence_sha256: 'a'.repeat(64), latest_current_sha256: 'b'.repeat(64) },
    },
  ],
};

const STEP3_CHAPTER = {
  name: 'chapter-01.html',
  html: '<h1>Chapter One</h1><p>Reader body text.</p>',
};

// GET /api/v2/subjects/:slug/substeps (wave1c ledger). One stop per step with a
// mixed status set so every badge tone is exercised.
const SUBSTEPS_LEDGER = {
  ok: true,
  subject: 'economy',
  generated_at: '2026-12-12T00:00:00Z',
  counts: { total: 4, PASS: 1, PARTIAL: 1, STALE: 0, FAIL: 1, LIVE: 1, WAITING_OWNER: 0, IDLE: 0 },
  stops: [
    {
      stop: '1',
      label: 'Step 1 TOC',
      substeps: [
        {
          id: '1A',
          stop: '1',
          label: 'Source intake',
          status: 'PASS',
          is_stale: false,
          bullets: { found: '2 books', passed: 'intake clean', failed: 'none', next: 'build TOC' },
          report_path: '',
          allure_url: '',
        },
        {
          id: '1B',
          stop: '1',
          label: 'TOC skeleton',
          status: 'PARTIAL',
          is_stale: false,
          bullets: { found: '2 nodes', passed: '1 check', failed: '1 check', next: 'fix coverage' },
          report_path: '',
          allure_url: '',
        },
        {
          id: '1C',
          stop: '1',
          label: 'TOC critic',
          status: 'FAIL',
          is_stale: false,
          bullets: { found: '1 gap', passed: '0', failed: 'coverage below target', next: 'rerun' },
          report_path: '',
          allure_url: '',
        },
        {
          id: '1D',
          stop: '1',
          label: 'TOC validate',
          status: 'LIVE',
          is_stale: false,
          bullets: { found: 'running', passed: '0', failed: '0', next: 'wait' },
          report_path: '',
          allure_url: '',
        },
      ],
    },
  ],
  substeps: [],
  pipeline_state: {},
  owner_gates: {},
  report_base: '',
};

// GET /api/v2/subjects/:slug/media-provenance (Step 5 Gate C).
const MEDIA_PROVENANCE = {
  ok: true,
  subject: 'economy',
  manifest_present: true,
  manifest_path: 'media/manifest.json',
  audit_report_path: '',
  audit: { path: '', generated: '', verdict: '' },
  branch: 'main',
  summary: {
    total: 1,
    verified: 1,
    internal_qa: 0,
    sample_only: 0,
    publishable_blockers: 0,
    svg_font_violations: 0,
    publishable: 1,
    non_publishable: 0,
    pending_owner_attestation: 0,
    svg_xss_not_clean: 0,
  },
  files: [
    {
      relative_path: 'media/map.svg',
      sha256: 'd'.repeat(64),
      file_size_bytes: 1024,
      dimensions_or_viewbox: '0 0 320 200',
      media_role: 'diagram',
      media_type: 'image/svg+xml',
      origin_classification: 'internal',
      publishability: 'PUBLISHABLE',
      license_status: 'OWNED',
      svg_min_font_px: 14,
      svg_min_font_px_below_12: false,
      svg_xss_clean: true,
    },
  ],
  note: '',
};

// GET /api/v2/subjects/:slug/pilot-calibration (Step 2.5).
const PILOT_CALIBRATION = {
  ok: true,
  subject: 'economy',
  generated_at: '2026-12-12T00:00:00Z',
  state: 'READY',
  benchmark: { present: true, path: 'benchmark.json', metadata: {} },
  results: { present: false, path: '', run_id: '', judge_model: '', summary: {} },
  pilot_outputs: [],
  owner_gate: { name: 'pilot_calibration', status: 'PENDING_M4_REVIEW', auto_signed: false, accepted_by: '' },
};

const json = (body) => ({ status: 200, contentType: 'application/json', body: JSON.stringify(body) });

// [match(url, method), respond(url, request)]
const API_ROUTES = [
  [(u) => u.pathname === '/api/state', () => ({ ok: true, subjects: [] })],
  [(u) => u.pathname === '/api/ai/status', () => ({ vault: { unlocked: false, configured: false } })],
  [(u) => u.pathname === '/api/catalog', () => ({ ok: true, books: [] })],
  [(u) => u.pathname === '/api/pipeline/subject-status', () => ({ ok: true, subjects: [] })],
  [(u) => u.pathname === '/api/subjects', () => ({ subjects: subjectsPayload })],
  [(u) => u.pathname === '/api/step1/acceptance-status', () => acceptancePayload],
  [
    (u) => /^\/api\/v2\/subjects\/[^/]+\/step1\/evidence$/.test(u.pathname),
    () => STEP1_EVIDENCE,
  ],
  [(u) => u.pathname === '/api/v2/allure/runs', () => ({ ok: true, runs: [] })],
  [
    (u) => /^\/api\/v2\/subjects\/[^/]+\/reports\/traceability$/.test(u.pathname),
    () => ({ ok: true, features: [] }),
  ],
  [(u) => u.pathname === '/api/v2/presence', () => PRESENCE],
  [
    (u, method) => u.pathname === '/api/v2/work-inbox' && method === 'GET',
    () => ({ ok: true, count: 0, items: [] }),
  ],
  [
    (u, method) => u.pathname === '/api/v2/work-inbox' && method === 'POST',
    () => ({ ok: true, item: { id: 'wi_1', status: 'OPEN' } }),
  ],
  [(u) => u.pathname === '/api/v2/notifications', () => ({ ok: true, notifications: [] })],
  [
    (u) => u.pathname === '/api/v2/vault/status',
    () => ({ vault_unlocked: false, internal_ai_enabled: false }),
  ],
  [
    (u) => /^\/api\/v2\/books\/[^/]+\/pipeline-manifest$/.test(u.pathname),
    () => ({ ok: true }),
  ],
  [
    (u) => /^\/api\/v2\/subjects\/[^/]+\/suggestions$/.test(u.pathname),
    () => ({ ok: true, suggestions: [] }),
  ],
  [(u) => u.pathname === '/api/step1/state', () => step1StatePayload],
  [
    (u) => u.pathname === '/api/step1/prepared-toc',
    () => ({ book_count: 0, prepared_toc_sha256: '', prepared_toc_path: '' }),
  ],
  [(u) => u.pathname === '/api/step2/state', () => ({ status: 'IDLE' })],
  [(u) => u.pathname === '/api/step2/proposals', () => ({ proposals: [] })],
  [(u) => u.pathname === '/api/step2/conflicts', () => ({ conflicts: [] })],
  [(u) => u.pathname === '/api/step2/omissions', () => ({ omissions: [] })],
  [(u) => u.pathname === '/api/step3/state', () => STEP3_STATE],
  [(u) => u.pathname === '/api/step3/chapter', () => STEP3_CHAPTER],
  [(u) => u.pathname === '/api/step5/state', () => ({ verdict: 'PENDING', reasons: [] })],
  [
    (u) => u.pathname === '/api/step5/signoff-manifest',
    () => ({ manifest: { chapters: {}, summary: null } }),
  ],
  [(u) => u.pathname === '/api/step4/book', () => ({ chapter_count: 1, book: { exists: false } })],
  // Wave 1C workspace APIs.
  [
    (u) => /^\/api\/v2\/subjects\/[^/]+\/substeps$/.test(u.pathname),
    () => SUBSTEPS_LEDGER,
  ],
  [
    (u) => /^\/api\/v2\/subjects\/[^/]+\/media-provenance$/.test(u.pathname),
    () => MEDIA_PROVENANCE,
  ],
  [
    (u) => /^\/api\/v2\/subjects\/[^/]+\/pilot-calibration$/.test(u.pathname),
    () => PILOT_CALIBRATION,
  ],
  [
    (u, method) =>
      /^\/api\/v2\/subjects\/[^/]+\/pilot-calibration\/dry-run$/.test(u.pathname) && method === 'POST',
    () => ({
      ok: true,
      dry_run: true,
      offline: true,
      paid_ai_calls: 0,
      checks: [{ name: 'benchmark_file', ok: true, detail: 'benchmark present' }],
      candidates: [],
    }),
  ],
  [
    (u) => u.pathname === '/api/step0/ocr-health',
    () => ({
      ok: true,
      subject: 'economy',
      status: 'CLEAN',
      files_total: 1,
      files_scanned: 1,
      broken_glyph_count: 0,
      unreadable_token_count: 0,
      broken_glyph_ratio_per_1k: 0,
      unreadable_token_ratio: 0,
      note: '',
    }),
  ],
  [
    (u, method) => /^\/api\/step0\/quarantine\/[^/]+\/action$/.test(u.pathname) && method === 'POST',
    () => ({ ok: true, ticket: { ticket_id: 'qt_1', status: 'EXCLUDE' } }),
  ],
  [(u) => /^\/api\/v2\/subjects\/[^/]+\/quarantine$/.test(u.pathname), () => ({ ok: true, tickets: [] })],
  [(u) => /^\/api\/step0\/linked-materials$/.test(u.pathname), () => ({ ok: true, books: [] })],
];

// Open a page with the service worker and SSE disabled, the theme preselected,
// all /api routes mocked, and per-page error tracking attached.
async function openPage(browser, { theme = 'light' } = {}) {
  const page = await browser.newPage();
  const track = { errors: [], apiFails: [], unmocked: [] };

  await page.addInitScript((themeName) => {
    // The shipped service worker caches static and API responses; the smoke
    // test must see live mocked responses instead of a previous run's cache.
    // A no-op stub keeps index.html's inline registration from throwing while
    // guaranteeing that nothing is ever cached.
    Object.defineProperty(navigator, 'serviceWorker', {
      configurable: true,
      value: {
        register: () => Promise.resolve({}),
        getRegistrations: () => Promise.resolve([]),
        addEventListener() {},
        removeEventListener() {},
        controller: null,
        ready: Promise.resolve({}),
      },
    });
    // The Live Agent Dock opens an EventSource. There is no SSE server here,
    // so report it as unavailable instead of leaving a hanging stream request.
    Object.defineProperty(window, 'EventSource', { value: undefined, configurable: true });
    // The theme is read from this key on boot (see src/App.jsx).
    try { localStorage.setItem('mppsc_theme', themeName); } catch (_err) {}
  }, theme);

  page.on('console', (msg) => {
    if (msg.type() === 'error') track.errors.push('console: ' + msg.text());
  });
  page.on('pageerror', (err) => track.errors.push('pageerror: ' + err.message));
  page.on('requestfailed', (req) => {
    const failure = req.failure();
    track.errors.push('requestfailed: ' + req.url() + ' ' + ((failure && failure.errorText) || ''));
  });
  page.on('response', (res) => {
    const u = new URL(res.url());
    if (u.pathname.startsWith('/api/') && res.status() >= 400) {
      track.apiFails.push(res.status() + ' ' + u.pathname + u.search);
    }
  });

  await page.route('**/api/**', async (route) => {
    const request = route.request();
    const url = new URL(request.url());
    for (const [match, respond] of API_ROUTES) {
      if (match(url, request.method())) {
        await route.fulfill(json(respond(url, request)));
        return;
      }
    }
    track.unmocked.push(url.pathname + url.search);
    await route.fulfill({ status: 404, contentType: 'application/json', body: '{"ok":false}' });
  });

  return { page, track };
}

// Zero-error gate for one scenario: no console errors, no page errors, no
// failed requests, no unintended 4xx /api responses, no unmocked API calls.
async function finishScenario(page, track, name) {
  await page.waitForTimeout(400);
  check(`${name}: no console or page errors`, track.errors.length === 0, JSON.stringify(track.errors));
  check(`${name}: no failed or 4xx API responses`, track.apiFails.length === 0, JSON.stringify(track.apiFails));
  check(`${name}: every API call was mocked`, track.unmocked.length === 0, JSON.stringify(track.unmocked));
  await page.close();
}

const { server, port } = await serveDist();
// playwright-core ships no browsers of its own; use the headless shell that
// is already installed for this machine instead of downloading another.
const SHELL = path.join(
  process.env.LOCALAPPDATA || path.join(process.env.USERPROFILE || '', 'AppData', 'Local'),
  'ms-playwright',
  'chromium_headless_shell-1259',
  'chrome-headless-shell-win64',
  'chrome-headless-shell.exe'
);
const browser = await chromium.launch({
  headless: true,
  ...(fs.existsSync(SHELL) ? { executablePath: SHELL } : {}),
});
const base = `http://127.0.0.1:${port}/`;

try {
  // -------------------------------------------------------------------------
  // 1. Shelf, workspace, presence and Owner pin (the original checks).
  // -------------------------------------------------------------------------
  {
    const { page, track } = await openPage(browser);
    // A tall viewport keeps the anchored pin popover inside the viewport.
    await page.setViewportSize({ width: 1280, height: 900 });
    await page.goto(`${base}#/home`, { waitUntil: 'networkidle' });

    await page.waitForSelector('.shelf-card', { timeout: 10000 });
    const cards = await page.locator('.shelf-card').count();
    check('shelf renders one card per book', cards === 2, `got ${cards}`);
    const sectionHeads = await page.locator('.shelf-section__head').count();
    check('shelf groups books into domain sections', sectionHeads >= 1, `got ${sectionHeads}`);

    await page.locator('.shelf-card').first().click();
    await page.waitForURL(/#\/books\/economy/, { timeout: 10000 });
    check('shelf card opens the book workspace', page.url().includes('#/books/economy'));

    await page.waitForSelector('.presence-bar', { timeout: 10000 });
    const presenceText = await page.locator('.presence-bar').innerText();
    check('presence bar lists the live agent', presenceText.includes('Durango'), presenceText);

    await page.locator('.presence-chip--action').click();
    const popover = page.locator('.pin-popover');
    await popover.waitFor({ timeout: 5000 });
    check('owner chip opens the pin popover', await popover.isVisible());

    let posted = null;
    page.on('request', (req) => {
      if (req.url().includes('/api/v2/work-inbox') && req.method() === 'POST') posted = req.postDataJSON();
    });
    await popover.locator('textarea').fill('Tighten the chapter 3 intro.');
    await popover.getByRole('button', { name: /Pin & move on/ }).click();
    await page.waitForTimeout(500);
    check(
      'pin posts to the work inbox',
      posted && posted.subject === 'economy' && posted.owner_note === 'Tighten the chapter 3 intro.',
      JSON.stringify(posted)
    );

    const dashes = await page.evaluate(
      () => (document.body.innerText.match(new RegExp(`[${String.fromCharCode(0x2013, 0x2014)}]`, 'g')) || []).length
    );
    check('no en or em dashes in rendered text', dashes === 0, `got ${dashes}`);
    await finishScenario(page, track, 'shelf');
  }

  // -------------------------------------------------------------------------
  // 2a. Locked steps: TOC not accepted gates stops 2, 3-4 and 5.
  // -------------------------------------------------------------------------
  acceptancePayload = { is_accepted: false, acceptance_status: 'PENDING_M4_REVIEW' };
  for (const stop of ['2', '3-4', '5']) {
    const { page, track } = await openPage(browser);
    await page.goto(`${base}#/books/economy/${stop}`, { waitUntil: 'networkidle' });

    const heading = page.getByRole('heading', { name: 'Step Locked' });
    const headingShown = await heading.waitFor({ timeout: 10000 }).then(() => true).catch(() => false);
    check(`locked stop ${stop}: Step Locked card is visible`, headingShown);
    check(
      `locked stop ${stop}: card asks to approve the TOC`,
      (await page.getByText('Approve Step 1 TOC First').count()) > 0
    );
    check(
      `locked stop ${stop}: Step 1 button is visible`,
      await page.getByRole('button', { name: 'Go to Step 1: TOC & Structure' }).isVisible()
    );

    const legacy = await page.evaluate(() => {
      const frames = Array.from(document.querySelectorAll('iframe')).map(
        (f) => f.getAttribute('srcdoc') || ''
      );
      const all = document.body.innerText + '\n' + frames.join('\n');
      const links = Array.from(document.querySelectorAll('a')).map((a) => a.textContent || '');
      return {
        hasLegacySource: /legacy-|_qa_test_/.test(all),
        hasLegacyLink: links.some((t) => t.includes('Open Legacy Step 3')),
      };
    });
    check(`locked stop ${stop}: no legacy or QA chapter source`, !legacy.hasLegacySource);
    check(`locked stop ${stop}: no Open Legacy Step 3 link`, !legacy.hasLegacyLink);
    await finishScenario(page, track, `locked stop ${stop}`);
  }

  // -------------------------------------------------------------------------
  // 2b. URL hygiene: a stale ?subject= on a Level 2 hash is stripped.
  // -------------------------------------------------------------------------
  acceptancePayload = { is_accepted: true, acceptance_status: 'ACCEPTED' };
  {
    const { page, track } = await openPage(browser);
    await page.goto(`${base}#/books/economy/1?subject=polity`, { waitUntil: 'networkidle' });
    const stripped = await page
      .waitForFunction(() => !window.location.hash.includes('subject='), null, { timeout: 5000 })
      .then(() => true)
      .catch(() => false);
    const hash = await page.evaluate(() => window.location.hash);
    check('url hygiene: stale subject param is stripped from the Level 2 hash', stripped, hash);
    await finishScenario(page, track, 'url hygiene');
  }

  // -------------------------------------------------------------------------
  // 2c / 2e. Step 3-4 reader toggles, once per theme. The theme comes from
  // localStorage 'mppsc_theme' and lands on documentElement data-theme.
  // -------------------------------------------------------------------------
  async function readerScenario(theme) {
    acceptancePayload = { is_accepted: true, acceptance_status: 'ACCEPTED' };
    const { page, track } = await openPage(browser, { theme });
    const label = theme === 'dark' ? 'dark theme' : 'warm theme';
    await page.goto(`${base}#/books/economy/3-4`, { waitUntil: 'networkidle' });

    const iframe = page.locator('iframe[title="chapter-01.html"]');
    const hasChapter = await iframe.waitFor({ timeout: 10000 }).then(() => true).catch(() => false);
    check(`${label}: Step 3-4 reader renders chapter content`, hasChapter);

    const xray = page.getByRole('button', { name: 'X-Ray', exact: true });
    // exact: the stepper buttons carry the aria-label "Complete previous step
    // to unlock", which would otherwise match a loose "Unlock" name.
    const lock = page.getByRole('button', { name: 'Unlock', exact: true });
    check(`${label}: X-Ray button is visible`, await xray.isVisible());
    check(`${label}: Lock button is visible`, await lock.isVisible());

    await xray.click();
    const xrayOn = await page
      .waitForSelector('.xray-on iframe', { timeout: 3000 })
      .then(() => true)
      .catch(() => false);
    check(`${label}: X-Ray adds the xray-on wrapper`, xrayOn);
    check(`${label}: X-Ray shows the grounding legend`, (await page.getByText('Grounding').count()) > 0);

    await lock.click();
    const locked = await page
      .getByRole('button', { name: 'Locked', exact: true })
      .waitFor({ timeout: 3000 })
      .then(() => true)
      .catch(() => false);
    check(`${label}: Lock toggles to Locked`, locked);

    const dataTheme = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
    check(
      `${label}: theme attribute applied`,
      dataTheme === (theme === 'dark' ? 'dark' : 'light'),
      String(dataTheme)
    );
    await finishScenario(page, track, label);
  }

  await readerScenario('light');
  await readerScenario('dark');

  // -------------------------------------------------------------------------
  // 3. Step 1 evidence: per-pillar report colors, inline check breakdown,
  //    Open Reports routing, coverage panel, and TOC source-book linkage.
  // -------------------------------------------------------------------------
  {
    acceptancePayload = { is_accepted: true, acceptance_status: 'ACCEPTED' };
    subjectsPayload = SUBJECTS_WITH_STEPS;
    step1StatePayload = STEP1_STATE;
    const { page, track } = await openPage(browser);
    await page.goto(`${base}#/books/economy/1`, { waitUntil: 'networkidle' });

    // 1. Each pill is colored by its own counts, not the step's rolled-up status.
    const impl = page.getByRole('button', { name: /Implementation:/ });
    const test = page.getByRole('button', { name: /Testing:/ });
    const val = page.getByRole('button', { name: /Validation:/ });
    await impl.waitFor({ timeout: 10000 });
    check('report bar: implementation pill shows 1/2 passed', (await impl.innerText()).includes('1/2 passed'));
    check('report bar: testing pill shows 14/14 passed', (await test.innerText()).includes('14/14 passed'));
    check(
      'report bar: mixed implementation pill is not green (warn)',
      (await impl.getAttribute('class')).includes('btn-warn'),
      await impl.getAttribute('class')
    );
    check(
      'report bar: full testing pill is green (success)',
      (await test.getAttribute('class')).includes('btn-success'),
      await test.getAttribute('class')
    );
    check(
      'report bar: full validation pill is green (success)',
      (await val.getAttribute('class')).includes('btn-success'),
      await val.getAttribute('class')
    );

    // Clicking a pill opens the inline per-check breakdown.
    await impl.click();
    await page.getByText('skeleton built', { exact: false }).first().waitFor({ timeout: 5000 });
    check('report bar: clicking a pill opens its check breakdown', (await page.getByText('critic review').count()) > 0);

    // 2. Open Full Reports routes into the in-app Reports Hub.
    await page.getByRole('link', { name: /Open detailed Allure report/i }).click();
    const hubShown = await page
      .getByText('Reports', { exact: false })
      .first()
      .waitFor({ timeout: 10000 })
      .then(() => true)
      .catch(() => false);
    check('report bar: Open Full Reports opens the Reports Hub', hubShown);
    await finishScenario(page, track, 'step 1 report bar');

    // A fresh page: the Reports Hub view persists on this hash, so the Step 1
    // workspace checks run in their own session.
    const { page: p2, track: t2 } = await openPage(browser);
    await p2.goto(`${base}#/books/economy/1`, { waitUntil: 'networkidle' });
    await p2.getByText('Step 1 Evidence').first().waitFor({ timeout: 10000 });

    // 3. Coverage Analysis panel is fed by the live evidence payload.
    check('step 1: evidence panel renders', (await p2.getByText('Step 1 Evidence').count()) > 0);
    check('step 1: coverage KPI shows 88%', (await p2.getByText('88%').count()) > 0);
    const filterGroup = p2.getByRole('group', { name: 'Filter units' });
    check('step 1: unit table lists both units', (await p2.getByText('Monetary Policy').count()) > 0);
    await filterGroup.getByRole('button', { name: /^Covered/ }).click();
    check(
      'step 1: covered filter narrows the unit table',
      (await p2.getByText('Monetary Policy').count()) === 0
    );

    // 4. TOC node shows its real child count and source book, never bare "0 children".
    await p2.getByText('Fiscal Policy', { exact: false }).first().waitFor({ timeout: 10000 });
    check('step 1: TOC top node shows 1 children', (await p2.getByText('1 children').count()) > 0);
    check('step 1: TOC node shows its source book', (await p2.getByText('Indian Economy', { exact: false }).count()) > 0);

    // 5. Empty suggestions stay hidden.
    check('step 1: empty proactive suggestions box is hidden', (await p2.getByText(/Proactive Suggestions/).count()) === 0);

    await finishScenario(p2, t2, 'step 1 evidence');

    subjectsPayload = SUBJECTS;
    step1StatePayload = { nodes: [], acceptance_status: 'PENDING_M4_REVIEW', consolidated_id: null, generated_at: '2026-12-12' };
  }
} finally {
  await browser.close();
  server.close();
}

if (failures.length) {
  console.log(`\n${failures.length} check(s) failed`);
  process.exit(1);
}
console.log('\nAll smoke checks passed');
