// tools/perchance_image.mjs
// Perchance AI text-to-image generator driver. Drives the public Perchance
// text-to-image page with playwright-core using the installed Microsoft Edge
// channel, fills the prompt, selects an Art Style, clicks Generate, waits for
// the generated image to load inside the output iframe, and writes it to disk.
//
// USAGE
//   node tools/perchance_image.mjs --prompt "<text>" --out <path.png>
//        [--style "Painted Anime"] [--headless false] [--timeout <ms>] [--url <url>]
//
// FLAGS
//   --prompt   <text>    Required. Prompt sent to the generator.
//   --out      <path>    Required. Destination .png path. Parent directories are
//                        created when missing.
//   --style    <name>    Art Style to select. Default: "Painted Anime".
//   --headless <bool>    "true" (default) or "false" to watch the run on screen.
//                        A bare --headless means "true".
//   --timeout  <ms>      Per-step wait budget in milliseconds. Default: 120000.
//   --url      <url>     Override the generator page.
//   --help               Print this header and exit.
//
// EXIT CODES
//   0  image saved
//   1  bad usage (missing or malformed arguments)
//   2  timeout, navigation failure, or unexpected page structure
//
// OUTPUT
//   Writes <out>.provenance.json beside the image recording the prompt, the
//   requested and applied style, the source URL, and a generation timestamp.
//
// NOTE
//   Generated images are illustrations, not evidence. Verify provenance, rights
//   and factual fit before using one in published content.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);

// playwright-core is a root dependency; fall back to known nested locations so
// the tool still runs from a fresh checkout layout.
function loadPlaywright() {
  const candidates = [
    'playwright-core',
    path.join(HERE, '..', 'node_modules', 'playwright-core'),
    path.join(HERE, '..', 'mppsc new nov', 'node_modules', 'playwright-core'),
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

const DEFAULT_URL = 'https://perchance.org/ai-text-to-image-generator';
const DEFAULT_STYLE = 'Painted Anime';
const DEFAULT_TIMEOUT = 120000;

// Centralized selectors: a page structure change is a one-line fix here.
const SEL = {
  outputFrame: '#outputIframeEl',
  promptTextarea: 'textarea:visible',
  styleSelect: 'select',
  generateButton: 'button:has-text("Generate")',
  resultImage: 'img',
};

const USAGE = `usage: node tools/perchance_image.mjs --prompt "<text>" --out <path.png>
       [--style "Painted Anime"] [--headless false] [--timeout <ms>] [--url <url>]`;

function parseArgs(argv) {
  const args = {
    style: DEFAULT_STYLE,
    headless: true,
    timeout: DEFAULT_TIMEOUT,
    url: DEFAULT_URL,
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
    } else if (key === '--timeout') {
      const ms = Number(val);
      if (!Number.isFinite(ms) || ms <= 0) throw new Error(`--timeout expects a positive number, got "${val}"`);
      args.timeout = ms; i += 1;
    } else if (key === '--headless') {
      // "--headless false" disables headless; a bare "--headless" leaves it on.
      if (val === 'false' || val === '0' || val === 'no') { args.headless = false; i += 1; }
      else if (val === 'true' || val === '1' || val === 'yes') { args.headless = true; i += 1; }
      else args.headless = true;
    } else {
      throw new Error(`unknown argument "${key}"`);
    }
  }
  return args;
}

// Select the requested Art Style. Tries a native <select> first, then
// button/label style pickers, then records the closest match as a fallback.
async function setArtStyle(frame, style) {
  const wanted = style.trim().toLowerCase();
  const selects = await frame.locator(SEL.styleSelect).all();
  for (const sel of selects) {
    const options = await sel.locator('option').allTextContents();
    const match = options.find((o) => o.trim().toLowerCase() === wanted);
    if (match) {
      await sel.selectOption({ label: match });
      return match.trim();
    }
  }
  const picker = frame
    .locator(`button:has-text("${style}"), [role="button"]:has-text("${style}"), label:has-text("${style}")`)
    .first();
  if (await picker.count()) {
    await picker.click();
    return style;
  }
  const first = frame.locator(SEL.styleSelect).first();
  if (await first.count()) {
    const options = await first.locator('option').allTextContents();
    const near = options.find((o) => o.trim().toLowerCase().includes(wanted)) || options[0];
    if (near) {
      await first.selectOption({ label: near });
      return near.trim();
    }
  }
  return null;
}

// Read a loaded image out of the iframe as bytes. Canvas works for same-origin
// or CORS-enabled images; otherwise fetch the bytes inside the page context.
async function readImageBytes(img) {
  const dataUrl = await img.evaluate((el) => {
    try {
      const canvas = document.createElement('canvas');
      canvas.width = el.naturalWidth;
      canvas.height = el.naturalHeight;
      canvas.getContext('2d').drawImage(el, 0, 0);
      return canvas.toDataURL('image/png');
    } catch {
      return '';
    }
  });
  if (dataUrl) return Buffer.from(dataUrl.split(',')[1], 'base64');

  const b64 = await img.evaluate(async (el) => {
    const res = await fetch(el.currentSrc || el.src);
    const buf = await res.arrayBuffer();
    const bytes = new Uint8Array(buf);
    let binary = '';
    for (let i = 0; i < bytes.length; i += 1) binary += String.fromCharCode(bytes[i]);
    return btoa(binary);
  });
  return Buffer.from(b64, 'base64');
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
  const browser = await chromium.launch({ channel: 'msedge', headless: args.headless });
  let exitCode = 0;

  try {
    const page = await browser.newPage();
    await page.goto(args.url, { waitUntil: 'domcontentloaded', timeout: args.timeout });

    const frame = page.frameLocator(SEL.outputFrame);
    const textarea = frame.locator(SEL.promptTextarea).first();
    await textarea.waitFor({ state: 'visible', timeout: args.timeout });

    await textarea.click();
    await textarea.fill(args.prompt);

    const appliedStyle = await setArtStyle(frame, args.style);
    if (!appliedStyle) {
      console.error(`warning: art style "${args.style}" not found; continuing with the page default`);
    }

    const generate = frame.locator(SEL.generateButton).first();
    await generate.waitFor({ state: 'visible', timeout: 30000 });
    await generate.click();

    // Wait for a fully decoded image rather than a placeholder or spinner.
    const deadline = Date.now() + args.timeout;
    let saved = false;
    while (Date.now() < deadline && !saved) {
      const images = await frame.locator(SEL.resultImage).all();
      for (const img of images) {
        const info = await img.evaluate((el) => ({
          src: el.currentSrc || el.src || '',
          w: el.naturalWidth || 0,
          h: el.naturalHeight || 0,
        }));
        if (info.w > 0 && info.h > 0 && info.src && !info.src.endsWith('favicon.ico')) {
          const buffer = await readImageBytes(img);
          if (buffer && buffer.length > 1024) {
            const outPath = path.resolve(args.out);
            fs.mkdirSync(path.dirname(outPath), { recursive: true });
            fs.writeFileSync(outPath, buffer);

            const provenance = {
              url: args.url,
              prompt: args.prompt,
              style_requested: args.style,
              style_applied: appliedStyle || args.style,
              width: info.w,
              height: info.h,
              generated_at: new Date().toISOString(),
              tool: 'tools/perchance_image.mjs',
              engine: 'perchance ai-text-to-image-generator via Microsoft Edge',
              note: 'AI-generated illustration, not primary evidence. Verify provenance, rights and factual fit before external disclosure.',
            };
            fs.writeFileSync(`${outPath}.provenance.json`, JSON.stringify(provenance, null, 2));

            console.log(`saved ${outPath} (${info.w}x${info.h}, ${buffer.length} bytes)`);
            console.log(`style applied: ${provenance.style_applied}`);
            saved = true;
            break;
          }
        }
      }
      if (!saved) await page.waitForTimeout(1500);
    }

    if (!saved) {
      console.error(`timeout: no completed image within ${args.timeout} ms`);
      exitCode = 2;
    }
  } catch (err) {
    console.error(`error: ${err && err.message ? err.message : String(err)}`);
    exitCode = 2;
  } finally {
    await browser.close();
  }

  process.exit(exitCode);
}

main();
