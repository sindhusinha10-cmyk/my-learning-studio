// Actual Chromium interaction test using a temporary server and private TEST state.
// Dependencies: playwright-core and @sparticuz/chromium in an approved test installation.
const fs = require('fs');
const os = require('os');
const path = require('path');
const assert = require('node:assert/strict');
const {spawn} = require('child_process');
const {chromium: playwright} = require('playwright-core');
const chromiumModule = require('@sparticuz/chromium'); const chromium = chromiumModule.default || chromiumModule;
const root = __dirname;
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'book086-browser-'));
const script = `import importlib.util; from http.server import ThreadingHTTPServer; s=importlib.util.spec_from_file_location('w',${JSON.stringify(path.join(root, 'server.py'))}); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); h=ThreadingHTTPServer(('127.0.0.1',0),m.Handler); print(h.server_port,flush=True); h.serve_forever()`;
const server = spawn('python', ['-u', '-c', script], {env: {...process.env, BOOK_QNA_STATE: path.join(temp, 'test-decisions.json')}, stdio: ['ignore', 'pipe', 'pipe']});
let browser;
(async () => {
  const port = await new Promise((resolve, reject) => {
    server.stdout.once('data', d => resolve(Number(String(d).trim())));
    server.once('exit', code => reject(Error('Test server exited: ' + code)));
  });
  browser = await playwright.launch({executablePath: await chromium.executablePath(), args: chromium.args.filter(arg => !['--disable-web-security', '--allow-running-insecure-content', '--disable-site-isolation-trials'].includes(arg)), env: {...process.env, LD_LIBRARY_PATH: ['/tmp/al2023/lib', process.env.LD_LIBRARY_PATH].filter(Boolean).join(':')}, headless: true});
  const page = await browser.newPage({viewport: {width: 1280, height: 900}});
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  const base = `http://127.0.0.1:${port}`;
  await page.goto(base);
  await page.locator('[data-screen="s1"]').waitFor();
  assert.equal(await page.locator('[data-screen]').count(), 18);
  assert.match(await page.locator('#content').innerText(), /RBI monetary policy|RBI|overnight/i);
  assert.match(await page.locator('.paper').innerText(), /SUBTOPIC/);
  assert.match(await page.locator('.paper').innerText(), /SUBHEADING/);
  const outputDir = process.env.BOOK_TEST_SCREENSHOTS;
  if (outputDir) {fs.mkdirSync(outputDir, {recursive: true}); await page.screenshot({path: path.join(outputDir, 's1-desktop.png')});}
  await page.getByRole('radio', {name: 'Approve this example skeleton', exact: true}).check();
  await page.locator('[data-screen="s2"]').click();
  assert.equal(await page.locator('[data-block]').count(), 34);
  assert.match(await page.locator('[data-block]').first().innerText(), /Meera|schoolteacher/);
  assert.doesNotMatch(await page.locator('#content').innerText(), /Plassey|Buxar|Diwani|DEMO-A/);
  await page.getByRole('radio', {name: 'Approve this example placement', exact: true}).check();
  await page.locator('[data-screen="s3"]').click();
  const teacher = page.frameLocator('iframe').first();
  await teacher.getByRole('heading', {name: 'A rate cut on Friday, an unchanged EMI on Monday', exact: true}).waitFor();
  assert.equal(await teacher.locator('svg').count(), 0);
  assert.match(await teacher.locator('body').innerText(), /Meera/);
  await page.getByRole('radio', {name: 'Approve this example text version', exact: true}).check();
  await page.locator('[data-screen="s5"]').click();
  assert.match(await page.locator('#content').innerText(), /Blueprint/);
  await page.locator('[data-screen="s6"]').click();
  assert.equal(await page.locator('.candidate').count(), 3);
  for (const frame of page.frames().slice(1)) await frame.locator('svg').first().waitFor();
  await page.getByRole('button', {name: 'Select B / Original corridor + vertical transmission', exact: true}).click();
  await page.getByRole('radio', {name: 'Approve selected example SVG bundle', exact: true}).check();
  await page.getByRole('radio', {name: 'Accept no raster images for this example', exact: true}).check();
  await page.locator('#finalbutton').click();
  const final = page.frameLocator('iframe').first();
  await final.getByRole('heading', {name: 'A rate cut on Friday, an unchanged EMI on Monday', exact: true}).waitFor();
  assert.equal(await final.locator('svg').count(), 2);
  assert.match(await final.locator('svg').nth(1).textContent(), /vertical alternative/);
  await page.getByRole('radio', {name: 'Approve this assembled example version', exact: true}).check();
  await page.locator('#save').click();
  await page.waitForFunction(() => document.getElementById('status').textContent.includes('Saved revision 1'));
  const saved = await (await page.request.get(base + '/api/state')).json();
  assert.equal(saved.artifactBindings.selectedAsset, 'vertical');
  assert.equal(saved.artifactBindings.productionAcceptance, 'BLOCKED');
  assert.equal(saved.answers['review-final'].choice, 'Approve this assembled example version');
  if (outputDir) await page.screenshot({path: path.join(outputDir, 'final-desktop.png')});
  await page.reload();
  await page.getByRole('radio', {name: 'Approve this assembled example version', exact: true}).waitFor();
  assert.equal(await page.getByRole('radio', {name: 'Approve this assembled example version', exact: true}).isChecked(), true);
  // A changed choice must invalidate approvals immediately, and that state must persist.
  await page.getByRole('radio', {name: 'balance', exact: true}).check();
  assert.equal(await page.getByRole('radio', {name: 'Approve selected example SVG bundle', exact: true}).isChecked(), false);
  assert.equal(await page.getByRole('radio', {name: 'Approve this assembled example version', exact: true}).isChecked(), false);
  await page.locator('#save').click();
  await page.waitForFunction(() => document.getElementById('status').textContent.includes('Saved revision 2'));
  await page.setViewportSize({width: 390, height: 844});
  await page.locator('[data-screen="s1"]').click();
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), true);
  assert.match(await page.locator('.paper').innerText(), /SUBTOPIC/);
  if (outputDir) await page.screenshot({path: path.join(outputDir, 's1-mobile.png')});
  // Exercise every screen, ensuring a single-topic example and detailed processing/test sections.
  for (const id of await page.locator('[data-screen]').evaluateAll(nodes => nodes.map(n => n.dataset.screen))) {
    await page.locator(`[data-screen="${id}"]`).click();
    assert.match(await page.locator('#content').innerText(), /PROCESSING|TEST METHODS/);
    assert.doesNotMatch(await page.locator('#content').innerText(), /Plassey|Buxar|Diwani|DEMO-A/);
  }
  assert.deepEqual(errors, []);
  console.log('PASS actual Chromium: full skeleton; 34 placed source blocks including table; complete teacher lesson; three real SVG bundles; assembled view; persisted exact-version sample approvals; approval invalidation; reload; all18 screens; 390px no page overflow. No Owner state touched.');
})().catch(e => {console.error(e); process.exitCode = 1;}).finally(async () => {if (browser) await browser.close(); server.kill('SIGTERM'); fs.rmSync(temp, {recursive: true, force: true});});
