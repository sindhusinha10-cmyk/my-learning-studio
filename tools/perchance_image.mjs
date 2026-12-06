// Perchance AI text-to-image generator driver (Playwright + Edge channel).
// Owner-directed Step 4 raster illustration lane (2026-12-06). Generated images
// are illustrations only, never primary evidence; a provenance sidecar is written
// next to every saved image.
//
// Usage:
//   node tools/perchance_image.mjs --prompt "<text>" --out <path.png>
//     [--style "Painted Anime"] [--headful] [--timeout 120000] [--url <url>]
//
// Exit codes: 0 success, 2 timeout / page structure failure, 1 bad usage.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
// playwright-core lives under "mppsc new nov" (repo root package.json).
let chromium;
try {
  ({ chromium } = require('playwright-core'));
} catch {
  ({ chromium } = require(path.join('mppsc new nov', 'node_modules', 'playwright-core')));
}

const DEFAULT_URL = 'https://perchance.org/ai-text-to-image-generator';
const DEFAULT_STYLE = 'Painted Anime';
// Centralized selectors so a page-structure change is a one-line fix.
const SEL = {
  outputFrame: '#outputIframeEl',
  promptTextarea: 'textarea:visible',
  generateButton: 'button:has-text("Generate")',
  resultImage: 'img',
};

function parseArgs(argv) {
  const args = { style: DEFAULT_STYLE, headful: false, timeout: 120000, url: DEFAULT_URL };
  for (let i = 0; i < argv.length; i += 1) {
    const key = argv[i];
    const val = argv[i + 1];
    if (key === '--prompt') { args.prompt = val; i += 1; }
    else if (key === '--out') { args.out = val; i += 1; }
    else if (key === '--style') { args.style = val; i += 1; }
    else if (key === '--url') { args.url = val; i += 1; }
    else if (key === '--headful') { args.headful = true; }
    else if (key === '--timeout') { args.timeout = Number(val); i += 1; }
  }
  return args;
}

async function setArtStyle(frame, style) {
  // The generator exposes an Art Style picker; try select first, then buttons.
  const selects = await frame.locator('select').all();
  for (const sel of selects) {
    const options = await sel.locator('option').allTextContents();
    if (options.some((o) => o.trim().toLowerCase() === style.toLowerCase())) {
      await sel.selectOption({ label: options.find((o) => o.trim().toLowerCase() === style.toLowerCase()) });
      return style;
    }
  }
  const option = frame.locator(`button:has-text("${style}"), [role="button"]:has-text("${style}"), label:has-text("${style}")`).first();
  if (await option.count()) {
    await option.click();
    return style;
  }
  // Fallback: closest style whose tokens match, recorded in provenance.
  const fallback = frame.locator('select').first();
  if (await fallback.count()) {
    const options = await fallback.locator('option').allTextContents();
    const near = options.find((o) => o.toLowerCase().includes('anime')) || options[0];
    if (near) {
      await fallback.selectOption({ label: near });
      return near.trim();
    }
  }
  return null;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.prompt || !args.out) {
    console.error('usage: node tools/perchance_image.mjs --prompt <text> --out <path.png> [--style <s>] [--headful] [--timeout <ms>]');
    process.exit(1);
  }

  const browser = await chromium.launch({ channel: 'msedge', headless: !args.headful });
  let exitCode = 0;
  try {
    const page = await browser.newPage();
    await page.goto(args.url, { waitUntil: 'domcontentloaded', timeout: args.timeout });
    const frame = page.frameLocator(SEL.outputFrame);

    // Wait for the output iframe content to settle.
    await frame.locator(SEL.promptTextarea).first().waitFor({ state: 'visible', timeout: args.timeout });

    const textarea = frame.locator(SEL.promptTextarea).first();
    await textarea.click();
    await textarea.fill('');
    await textarea.type(args.prompt, { delay: 5 });

    const appliedStyle = await setArtStyle(frame, args.style);
    if (!appliedStyle) {
      console.error(`warning: art style "${args.style}" not found; continuing with page default`);
    }

    const generate = frame.locator(SEL.generateButton).first();
    await generate.waitFor({ state: 'visible', timeout: 30000 });
    await generate.click();

    // Wait for a completed image (naturalWidth > 0), not a spinner.
    const deadline = Date.now() + args.timeout;
    let saved = false;
    while (Date.now() < deadline && !saved) {
      const imgs = await frame.locator(SEL.resultImage).all();
      for (const img of imgs) {
        const info = await img.evaluate((el) => ({
          src: el.currentSrc || el.src || '',
          w: el.naturalWidth || 0,
          h: el.naturalHeight || 0,
        }));
        if (info.w > 0 && info.h > 0 && info.src && !info.src.endsWith('favicon.ico')) {
          const dataUrl = await img.evaluate((el) => {
            try {
              const canvas = document.createElement('canvas');
              canvas.width = el.naturalWidth;
              canvas.height = el.naturalHeight;
              canvas.getContext('2d').drawImage(el, 0, 0);
              return canvas.toDataURL('image/png');
            } catch (e) {
              return '';
            }
          });
          let buffer;
          if (dataUrl) {
            buffer = Buffer.from(dataUrl.split(',')[1], 'base64');
          } else {
            // Cross-origin canvas taint fallback: fetch bytes in page context.
            const b64 = await img.evaluate(async (el) => {
              const res = await fetch(el.currentSrc || el.src);
              const buf = await res.arrayBuffer();
              let binary = '';
              const bytes = new Uint8Array(buf);
              for (let i = 0; i < bytes.length; i += 1) binary += String.fromCharCode(bytes[i]);
              return btoa(binary);
            });
            buffer = Buffer.from(b64, 'base64');
          }
          if (buffer && buffer.length > 1024) {
            const outPath = path.resolve(args.out);
            fs.mkdirSync(path.dirname(outPath), { recursive: true });
            fs.writeFileSync(outPath, buffer);
            const provenance = {
              url: args.url,
              prompt: args.prompt,
              style_requested: args.style,
              style_applied: appliedStyle || args.style,
              generated_at: new Date().toISOString(),
              tool: 'tools/perchance_image.mjs',
              engine: 'perchance ai-text-to-image-generator via Edge',
              note: 'AI-generated illustration, not primary evidence. Licensing per perchance.org terms; verify before external disclosure.',
            };
            fs.writeFileSync(outPath + '.provenance.json', JSON.stringify(provenance, null, 2));
            console.log(`saved ${outPath} (${buffer.length} bytes)`);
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
