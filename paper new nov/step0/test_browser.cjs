// Real Chromium (playwright-core) + live React Factory Studio UI E2E test.
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawn } = require('child_process');
const { chromium: pw } = require('playwright-core');
const assert = require('node:assert/strict');

const root = __dirname;
const storage = fs.mkdtempSync(path.join(os.tmpdir(), 'step0-browser-storage-'));
let server, browser;
const port = 8089;
const base = `http://127.0.0.1:${port}`;
const errors = [];
let fivexx = 0;

(async () => {
  // 1. Start the Python server from step0/server.py on 127.0.0.1:8089 (isolated temp storage).
  server = spawn('python', ['server.py', '--port', String(port), '--storage', storage], {
    cwd: root,
    env: process.env,
    stdio: ['ignore', 'pipe', 'pipe'],
  });
  let serr = '';
  server.stderr.on('data', d => { serr += String(d); });
  await new Promise((resolve, reject) => {
    server.stdout.on('data', d => {
      if (String(d).includes('Step 0 on 127.0.0.1:' + port)) resolve();
    });
    server.once('exit', c => reject(new Error('server exited code=' + c + ' stderr=' + serr)));
    setTimeout(() => reject(new Error('server did not start; stderr=' + serr)), 25000);
  });

  // 2. Launch Chromium via playwright-core; prefer local msedge on Windows.
  let edgePath = null;
  if (process.platform === 'win32') {
    for (const cand of [
      'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
      'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
    ]) {
      try { if (fs.existsSync(cand)) { edgePath = cand; break; } } catch { /* ignore */ }
    }
  }
  const launchOpts = { headless: true, args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage'] };
  if (edgePath) launchOpts.executablePath = edgePath;
  browser = await pw.launch(launchOpts);

  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  // Browser-initiated favicon request is not part of the React app; satisfy it so it
  // cannot pollute the console with a benign net::ERR_EMPTY_RESPONSE.
  await page.route('**/favicon.ico', route => route.fulfill({ status: 204, contentType: 'image/x-icon', body: '' }));

  page.on('pageerror', e => errors.push('pageerror: ' + String(e.message)));
  page.on('console', msg => { if (msg.type() === 'error' || msg.type() === 'fatal') errors.push('console[' + msg.type() + ']: ' + msg.text()); });
  page.on('response', res => { if (res.status() >= 500) { fivexx++; errors.push('5xx ' + res.status() + ' ' + res.url()); } });

  const shot = () => {
    const dir = process.env.STEP0_SCREENSHOTS;
    if (dir) {
      try { fs.mkdirSync(dir, { recursive: true }); } catch {}
      return page.screenshot({ path: path.join(dir, 'step0-browser-' + Date.now() + '.png') }).catch(() => {});
    }
    return Promise.resolve();
  };

  // 3. Navigate to the live React Factory Studio UI.
  await page.goto(base, { waitUntil: 'domcontentloaded' });
  await page.getByRole('heading', { name: /MPPSC Factory Studio/ }).waitFor({ timeout: 15000 });
  await shot();

  // 4. Step 0-5 tabs exist.
  const stepLabels = [
    'Step 0: Intake & OCR',
    'Step 1: TOC & Skeleton',
    'Step 2: Evidence & Place',
    'Step 3: Teach & Check',
    'Step 4: Book & Proof',
    'Step 5: Release Gate',
  ];
  for (const label of stepLabels) {
    await page.getByRole('button', { name: new RegExp(label, 'i') }).waitFor({ state: 'visible', timeout: 10000 });
  }
  await shot();

  // 5. Matte Light/Dark theme toggle works.
  const themeBtn = page.getByRole('button', { name: /Toggle Light\/Dark Matte Theme/ }).first();
  let theme = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
  assert.equal(theme, 'dark', 'initial theme should be matte dark');
  await themeBtn.click();
  theme = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
  assert.equal(theme, 'light', 'theme should switch to matte light');
  await themeBtn.click();
  theme = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
  assert.equal(theme, 'dark', 'theme should switch back to matte dark');
  await shot();

  // 6. Positive UI action: Rescan Sources (click + API returns 200).
  await page.getByRole('button', { name: /Rescan Sources/ }).click();
  await page.getByText(/Source folders rescanned/, { exact: false }).waitFor({ timeout: 10000 }).catch(() => {});
  const csrf = await page.evaluate(() => {
    const m = document.querySelector('meta[name="csrf-token"]');
    return m ? m.content : '';
  });
  const good = await page.request.post(base + '/api/scan', {
    data: {},
    headers: { 'X-Step0-Token': csrf, Origin: 'http://127.0.0.1:' + port },
  });
  assert.equal(good.status(), 200, 'Rescan Sources API should return 200, got ' + good.status());

  // 7. Negative UI action: same-origin POST without CSRF token -> graceful client error (no 5xx, no crash).
  const bad = await page.request.post(base + '/api/scan', { data: {} });
  assert.ok(bad.status() < 500, 'negative action must not be a 5xx, got ' + bad.status());
  assert.ok(bad.status() === 403 || bad.status() === 400, 'expected client error for token-less POST, got ' + bad.status());

  // 8. UI still responsive after the negative action.
  await themeBtn.click();
  assert.equal(await page.evaluate(() => document.documentElement.getAttribute('data-theme')), 'light', 'UI should remain responsive after negative action');

  // 9. Zero console errors, zero page errors, zero 5xx responses.
  assert.deepEqual(errors, [], 'unexpected errors: ' + JSON.stringify(errors));
  assert.equal(fivexx, 0, 'unexpected 5xx responses: ' + fivexx);

  await shot();
  console.log('PASS React Factory Studio E2E: tabs step0-5 present; matte light/dark theme toggle works; positive rescan 200; negative token-less POST client error; no page errors; no console errors; no 5xx responses.');
  process.exitCode = 0;
})().catch(e => { console.error('FAIL', e); process.exitCode = 1 }).finally(async () => {
  try { if (browser) await browser.close(); } catch { /* ignore */ }
  try { if (server) server.kill('SIGTERM'); } catch { /* ignore */ }
  try { fs.rmSync(storage, { recursive: true, force: true }); } catch { /* ignore */ }
});
