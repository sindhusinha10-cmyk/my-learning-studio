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
    let file = path.join(DIST, urlPath === '/' ? 'index.html' : urlPath);
    if (!file.startsWith(DIST) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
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

const json = (body) => ({ status: 200, contentType: 'application/json', body: JSON.stringify(body) });

// [match(url, method), respond(url, request)]
const API_ROUTES = [
  [(u) => u.pathname === '/api/state', () => ({ ok: true, subjects: [] })],
  [(u) => u.pathname === '/api/ai/status', () => ({ vault: { unlocked: false, configured: false } })],
  [(u) => u.pathname === '/api/catalog', () => ({ ok: true, books: [] })],
  [(u) => u.pathname === '/api/pipeline/subject-status', () => ({ ok: true, subjects: [] })],
  [(u) => u.pathname === '/api/subjects', () => ({ subjects: SUBJECTS })],
  [(u) => u.pathname === '/api/step1/acceptance-status', () => acceptancePayload],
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
  [
    (u) => u.pathname === '/api/step1/state',
    () => ({ nodes: [], acceptance_status: 'PENDING_M4_REVIEW', consolidated_id: null, generated_at: '2026-12-12' }),
  ],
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
} finally {
  await browser.close();
  server.close();
}

if (failures.length) {
  console.log(`\n${failures.length} check(s) failed`);
  process.exit(1);
}
console.log('\nAll smoke checks passed');
