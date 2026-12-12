// Browser smoke test for the Studio v2 shell: the Level 1 shelf renders, a
// shelf card opens a book workspace, and the Owner pin popover talks to the
// canonical presence and work-inbox endpoints. API calls are mocked so the
// test runs without the backend; the app itself is the real Vite build.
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
const page = await browser.newPage();
// The shipped service worker caches static and API responses; the smoke test
// must see live mocked responses instead of a previous run's cache.
await page.addInitScript(() => {
  Object.defineProperty(navigator, 'serviceWorker', { get: () => undefined });
});

try {
  await page.route('**/api/**', async (route) => {
    const url = new URL(route.request().url());
    const p = url.pathname;
    let body = { ok: true };
    if (p === '/api/subjects') body = { subjects: SUBJECTS };
    else if (p === '/api/v2/presence') {
      body = {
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
    } else if (p === '/api/v2/work-inbox' && route.request().method() === 'GET') {
      body = { ok: true, count: 0, items: [] };
    } else if (p === '/api/v2/work-inbox' && route.request().method() === 'POST') {
      body = { ok: true, item: { id: 'wi_1', status: 'OPEN' } };
    }
    await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(body) });
  });

  const base = `http://127.0.0.1:${port}/`;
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
} finally {
  await browser.close();
  server.close();
}

if (failures.length) {
  console.log(`\n${failures.length} check(s) failed`);
  process.exit(1);
}
console.log('\nAll smoke checks passed');
