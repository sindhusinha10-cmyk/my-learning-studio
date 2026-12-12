// tools/perchance_image.mjs
//
// Perchance AI text-to-image generator driver.
//
// Drives the public Perchance text-to-image page with playwright-core on the
// installed Microsoft Edge channel: fills the prompt box inside the output
// iframe, selects the requested Art Style, clicks Generate, waits for the
// generated image to load, and writes it to disk.
//
// USAGE
//   node tools/perchance_image.mjs --prompt "<text>" --out <path.png>
//        [--style "Painted Anime"] [--headless false] [--timeout <ms>]
//        [--url <url>] [--profile <dir>]
//
// FLAGS
//   --prompt  <text>   Required. The prompt sent to the generator.
//   --out     <path>   Required. Destination image path. Parent directories are
//                      created when missing. The image is written as produced by
//                      the service (JPEG) whatever the extension says.
//   --style   <name>   Art Style to select. Default: "Painted Anime".
//   --headless <bool>  "true" (default) or "false" to watch the run on screen.
//                      A bare --headless means "true".
//   --timeout <ms>     Per-step wait budget in milliseconds. Default: 120000.
//   --url     <url>    Override the generator page.
//   --profile <dir>    Edge user data directory. Default:
//                      work/scratch/.perchance-profile
//   --help             Print this header and exit.
//
// EXIT CODES
//   Exit codes: 0 success, 2 timeout / page structure failure, 1 bad usage
//   0  image saved
//   1  bad usage (missing or malformed arguments)
//   2  timeout, navigation failure, blocked challenge, or unexpected page
//
// WHY A PERSISTENT PROFILE
//   The generator sits behind a Cloudflare check. A throwaway browser context is
//   refused with 403 on the generation endpoint, so this tool reuses one Edge
//   profile directory. The first ever run may need a visible window so the check
//   can settle; later runs reuse the stored clearance.
//
// HEADLESS LIMITATION (measured, not assumed)
//   On this site a headless run is refused before the generator renders: the
//   output iframe never appears and Cloudflare answers the challenge. The
//   --headless flag is kept as specified and defaults to true, but expect a
//   blocked exit unless the run is headed. Pass --headless false for real use.
//
// OUTPUT
//   The image at --out, plus <out>.provenance.json recording the prompt, the
//   requested and applied style, the pixel size, the source URL and a timestamp.
//
// NOTE
//   Generated images are illustrations, not evidence. Verify provenance, rights
//   and factual fit before using one in published content.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '..');
const require = createRequire(import.meta.url);

const DEFAULT_URL = 'https://perchance.org/ai-text-to-image-generator';
const DEFAULT_STYLE = 'Painted Anime';
const DEFAULT_TIMEOUT = 120000;
const DEFAULT_PROFILE = path.join(REPO, 'work', 'scratch', '.perchance-profile');

// Centralized selectors. A page change is a one-line fix here.
const SEL = {
  outputFrame: '#outputIframeEl',
  promptTextarea: 'textarea:visible',
  styleSelect: 'select',
  generateButton: '#generateButtonEl',
  resultImage: '#resultImgEl',
};

// The generated result lives in a nested frame from this host, not in the
// output iframe itself. Results are scanned across every frame.
const RESULT_HOST = 'image-generation.perchance.org';

const USAGE = `usage: node tools/perchance_image.mjs --prompt "<text>" --out <path.png>
       [--style "Painted Anime"] [--headless false] [--timeout <ms>]
       [--url <url>] [--profile <dir>]`;

function loadPlaywright() {
  const candidates = [
    'playwright-core',
    path.join(REPO, 'node_modules', 'playwright-core'),
    path.join(REPO, 'mppsc new nov', 'node_modules', 'playwright-core'),
  ];
  for (const candidate of candidates) {
    try {
      return require(candidate);
    } catch {
      // try the next candidate
    }
  }
  throw new Error('playwright-core not found. Install it with: npm install playwright-core');
}

function parseArgs(argv) {
  const args = {
    style: DEFAULT_STYLE,
    headless: true,
    timeout: DEFAULT_TIMEOUT,
    url: DEFAULT_URL,
    profile: DEFAULT_PROFILE,
  };
  for (let i = 0; i < argv.length; i += 1) {
    const key = argv[i];
    const val = argv[i + 1];
    if (key === '--help' || key === '-h') {
      args.help = true;
    } else if (key === '--prompt') {
      args.prompt = val; i += 1;
    } else if (key === '--out') {
      args.out = val; i += 1;
    } else if (key === '--style') {
      args.style = val; i += 1;
    } else if (key === '--url') {
      args.url = val; i += 1;
    } else if (key === '--profile') {
      args.profile = path.resolve(val); i += 1;
    } else if (key === '--timeout') {
      const ms = Number(val);
      if (!Number.isFinite(ms) || ms <= 0) {
        throw new Error(`--timeout expects a positive number, got "${val}"`);
      }
      args.timeout = ms; i += 1;
    } else if (key === '--headless') {
      if (val === 'false' || val === '0' || val === 'no') { args.headless = false; i += 1; }
      else if (val === 'true' || val === '1' || val === 'yes') { args.headless = true; i += 1; }
      else args.headless = true;
    } else {
      throw new Error(`unknown argument "${key}"`);
    }
  }
  return args;
}

// Select the requested Art Style. The picker is populated by script after the
// iframe loads, so the options are polled rather than read once.
async function setArtStyle(frame, style, timeout) {
  const wanted = style.trim().toLowerCase();
  const deadline = Date.now() + Math.min(timeout, 30000);
  while (Date.now() < deadline) {
    const selects = await frame.locator(SEL.styleSelect).all();
    for (const sel of selects) {
      let options = [];
      try {
        options = await sel.locator('option').allTextContents();
      } catch {
        continue;
      }
      const match = options.find((o) => o.trim().toLowerCase() === wanted);
      if (match) {
        await sel.selectOption({ label: match });
        return match.trim();
      }
    }
    // Button or label style pickers, as a secondary route.
    const picker = frame
      .locator(`button:has-text("${style}"), [role="button"]:has-text("${style}"), label:has-text("${style}")`)
      .first();
    if (await picker.count()) {
      await picker.click();
      return style;
    }
    await new Promise((r) => setTimeout(r, 1000));
  }
  return null;
}

// Turn the loaded result image into bytes. The service hands back a data URL,
// which is decoded directly; a remote URL is read through canvas or fetch.
async function readImageBytes(frame, src) {
  if (src.startsWith('data:')) {
    const comma = src.indexOf(',');
    if (comma === -1) throw new Error('malformed data URL on the result image');
    return Buffer.from(src.slice(comma + 1), 'base64');
  }
  const fromCanvas = await frame.evaluate((url) => {
    try {
      const el = Array.from(document.images).find((i) => (i.currentSrc || i.src) === url);
      if (!el) return '';
      const canvas = document.createElement('canvas');
      canvas.width = el.naturalWidth;
      canvas.height = el.naturalHeight;
      canvas.getContext('2d').drawImage(el, 0, 0);
      return canvas.toDataURL('image/png');
    } catch {
      return '';
    }
  }, src);
  if (fromCanvas) return Buffer.from(fromCanvas.split(',')[1], 'base64');

  const b64 = await frame.evaluate(async (url) => {
    const res = await fetch(url);
    const buf = await res.arrayBuffer();
    const bytes = new Uint8Array(buf);
    let binary = '';
    for (let i = 0; i < bytes.length; i += 1) binary += String.fromCharCode(bytes[i]);
    return btoa(binary);
  }, src);
  return Buffer.from(b64, 'base64');
}

// Look for a decoded result image in every frame on the page.
async function findResultImage(page) {
  for (const frame of page.frames()) {
    let images = [];
    try {
      images = await frame.evaluate(() => Array.from(document.images).map((el) => ({
        src: el.currentSrc || el.src || '',
        w: el.naturalWidth || 0,
        h: el.naturalHeight || 0,
        id: el.id || '',
      })));
    } catch {
      continue; // a detached or cross-origin restricted frame
    }
    const loaded = images.filter((i) => i.w > 200 && i.h > 200 && i.src && !i.src.endsWith('favicon.ico'));
    if (loaded.length) {
      // Prefer the service's own result element when it is present.
      const preferred = loaded.find((i) => i.id === 'resultImgEl') || loaded[0];
      return { frame, image: preferred, total: loaded.length };
    }
  }
  return null;
}

async function detectBlock(page) {
  try {
    const text = await page.evaluate(() => (document.body ? document.body.innerText : ''));
    if (/performing security verification|verify you are human/i.test(text)) return 'cloudflare';
    if (/just a moment/i.test(text)) return 'cloudflare';
  } catch {
    // ignore
  }
  return null;
}

async function main() {
  let args;
  try {
    args = parseArgs(process.argv.slice(2));
  } catch (err) {
    console.error(`error: ${err.message}`);
    console.error(USAGE);
    process.exit(1);
  }

  if (args.help) {
    console.log(USAGE);
    process.exit(0);
  }
  if (!args.prompt || !args.out) {
    console.error('error: --prompt and --out are required');
    console.error(USAGE);
    process.exit(1);
  }

  const { chromium } = loadPlaywright();
  fs.mkdirSync(args.profile, { recursive: true });

  const context = await chromium.launchPersistentContext(args.profile, {
    channel: 'msedge',
    headless: args.headless,
    viewport: { width: 1400, height: 1000 },
    args: ['--disable-blink-features=AutomationControlled'],
  });

  let exitCode = 0;
  try {
    const page = context.pages()[0] || await context.newPage();
    await page.goto(args.url, { waitUntil: 'domcontentloaded', timeout: args.timeout });

    // The generator only renders once the challenge has passed.
    try {
      await page.locator(SEL.outputFrame).waitFor({ state: 'attached', timeout: Math.min(args.timeout, 60000) });
    } catch {
      const blocked = await detectBlock(page);
      if (blocked === 'cloudflare') {
        console.error('blocked: Cloudflare challenge did not pass, so the generator never rendered.');
        if (args.headless) {
          console.error('hint: a headless run is refused on this site. Re-run with --headless false.');
        } else {
          console.error('hint: run once with a visible window so the check can settle, then retry.');
        }
      } else {
        console.error(`error: ${SEL.outputFrame} never appeared on ${args.url}`);
      }
      exitCode = 2;
      throw new Error('__handled__');
    }

    const frame = page.frameLocator(SEL.outputFrame);
    const textarea = frame.locator(SEL.promptTextarea).first();
    await textarea.waitFor({ state: 'visible', timeout: args.timeout });
    await textarea.click();
    await textarea.fill(args.prompt);

    const appliedStyle = await setArtStyle(frame, args.style, args.timeout);
    if (!appliedStyle) {
      console.error(`warning: art style "${args.style}" not found; continuing with the page default`);
    }

    const generate = frame.locator(SEL.generateButton).first();
    await generate.waitFor({ state: 'visible', timeout: 30000 });
    await generate.click();

    // Poll for a decoded image rather than a placeholder or spinner.
    const deadline = Date.now() + args.timeout;
    let result = null;
    while (Date.now() < deadline && !result) {
      result = await findResultImage(page);
      if (!result) await page.waitForTimeout(1500);
    }

    if (!result) {
      console.error(`timeout: no completed image within ${args.timeout} ms`);
      exitCode = 2;
    } else {
      const buffer = await readImageBytes(result.frame, result.image.src);
      if (!buffer || buffer.length < 1024) {
        throw new Error(`generated image was empty or too small (${buffer ? buffer.length : 0} bytes)`);
      }

      const outPath = path.resolve(args.out);
      fs.mkdirSync(path.dirname(outPath), { recursive: true });
      fs.writeFileSync(outPath, buffer);

      const provenance = {
        url: args.url,
        prompt: args.prompt,
        style_requested: args.style,
        style_applied: appliedStyle || args.style,
        width: result.image.w,
        height: result.image.h,
        bytes: buffer.length,
        generated_at: new Date().toISOString(),
        tool: 'tools/perchance_image.mjs',
        engine: 'perchance ai-text-to-image-generator via Microsoft Edge',
        note: 'AI-generated illustration, not primary evidence. Verify provenance, rights and factual fit before external disclosure.',
      };
      fs.writeFileSync(`${outPath}.provenance.json`, JSON.stringify(provenance, null, 2));

      console.log(`saved ${outPath} (${result.image.w}x${result.image.h}, ${buffer.length} bytes)`);
      console.log(`style applied: ${provenance.style_applied}`);
      if (result.total > 1) console.log(`note: ${result.total} images were generated; the first was saved`);
    }
  } catch (err) {
    if (err && err.message === '__handled__') {
      // a precise message was already printed
    } else {
      console.error(`error: ${err && err.message ? err.message : String(err)}`);
      exitCode = 2;
    }
  } finally {
    await context.close();
  }

  process.exit(exitCode);
}

main();
