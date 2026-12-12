#!/usr/bin/env node
// Budget check for the Studio v2 frontend (Spec 16 US-27, testing matrix row 8).
//
// 1. Bundle budget: after `npm run build`, read frontend/dist, find the entry
//    chunk `index-*.js` referenced by dist/index.html, gzip it with zlib and
//    fail (exit 1) when it is at or above 150 KB gzipped.
// 2. Dash budget: scan the authored surfaces (SCOPE_ROOTS below) for U+2013
//    (en dash) and U+2014 (em dash) and fail (exit 1) on any hit. The zero-dash
//    rule is a house rule for what the factory authors; imported corpus
//    material (research notes, source-book data, .planning) is out of scope.
//
// Prints one summary line with the exact gzip size and the dash count.
// Usage: node frontend/scripts/check-budgets.mjs [--max-kb 150]

import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FRONTEND = path.resolve(HERE, '..');
const REPO = path.resolve(FRONTEND, '..', '..');
const DIST = path.join(FRONTEND, 'dist');

const MAX_KB = (() => {
  const i = process.argv.indexOf('--max-kb');
  if (i >= 0 && process.argv[i + 1]) {
    const n = Number(process.argv[i + 1]);
    if (Number.isFinite(n) && n > 0) return n;
  }
  return 150;
})();
const MAX_BYTES = MAX_KB * 1024;

// Authored surfaces the zero-dash house rule applies to, relative to the repo
// root. Imported corpus content (economy/research, data/, .planning) is not
// scanned.
const SCOPE_ROOTS = [
  'paper new nov/frontend/src',
  'paper new nov/frontend/index.html',
  'paper new nov/frontend/public',
  'paper new nov/frontend/scripts',
  'paper new nov/step0',
  'paper new nov/testing',
  'studio',
  'docs',
  'db/migrations',
];

// Directories that are vendored, generated, or tool state. Everything else
// inside SCOPE_ROOTS is treated as authored source and must stay dash-free.
const SKIP_DIRS = new Set([
  'node_modules', 'dist', '.venv', 'venv', 'runtime', 'site-packages',
  'allure-report', 'allure-results', '.git', '__pycache__', '.pytest_cache',
  '.next', '.cache', '.kilo', 'work',
]);

const TEXT_EXTS = new Set([
  '.py', '.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs', '.css', '.html',
  '.json', '.md', '.ini', '.toml', '.yml', '.yaml', '.txt', '.cfg', '.sh',
]);

const MAX_FILE_BYTES = 4 * 1024 * 1024;

function findEntryBundle() {
  const assetsDir = path.join(DIST, 'assets');
  if (!fs.existsSync(assetsDir)) {
    throw new Error('frontend/dist/assets not found; run `npm run build` first');
  }
  const assets = fs.readdirSync(assetsDir);
  const entries = assets.filter((f) => /^index-.*\.js$/.test(f));
  if (entries.length === 0) {
    throw new Error('no entry chunk index-*.js in frontend/dist/assets');
  }
  // Prefer the chunk dist/index.html actually references.
  const indexPath = path.join(DIST, 'index.html');
  if (fs.existsSync(indexPath)) {
    const html = fs.readFileSync(indexPath, 'utf8');
    for (const f of entries) {
      if (html.includes('/assets/' + f)) return path.join(assetsDir, f);
    }
  }
  // Fallback: largest index-*.js is the entry chunk.
  entries.sort((a, b) =>
    fs.statSync(path.join(assetsDir, b)).size - fs.statSync(path.join(assetsDir, a)).size
  );
  return path.join(assetsDir, entries[0]);
}

function scanDashes(root) {
  const hits = [];
  let en = 0;
  let em = 0;
  let scanned = 0;

  function walk(dir) {
    let entries;
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      if (entry.isSymbolicLink()) continue;
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        if (!SKIP_DIRS.has(entry.name)) walk(full);
        continue;
      }
      if (!TEXT_EXTS.has(path.extname(entry.name).toLowerCase())) continue;
      let text;
      try {
        if (fs.statSync(full).size > MAX_FILE_BYTES) continue;
        text = fs.readFileSync(full, 'utf8');
      } catch {
        continue;
      }
      scanned += 1;
      let fileEn = 0;
      let fileEm = 0;
      for (let i = 0; i < text.length; i += 1) {
        const code = text.charCodeAt(i);
        if (code === 0x2013) fileEn += 1;
        else if (code === 0x2014) fileEm += 1;
      }
      if (fileEn + fileEm > 0) {
        en += fileEn;
        em += fileEm;
        hits.push({ file: path.relative(root, full).split(path.sep).join('/'), en: fileEn, em: fileEm });
      }
    }
  }

  walk(root);
  return { hits, en, em, scanned };
}

let failed = false;
let gzipBytes = 0;
let gzipLabel = 'n/a';

try {
  const entry = findEntryBundle();
  const raw = fs.readFileSync(entry);
  gzipBytes = zlib.gzipSync(raw, { level: 9 }).length;
  gzipLabel = path.basename(entry) + ' ' + (gzipBytes / 1024).toFixed(1) + ' KB gz';
  if (gzipBytes >= MAX_BYTES) {
    failed = true;
    console.error('BUNDLE BUDGET FAILED: ' + gzipLabel + ' >= ' + MAX_KB + ' KB gzipped limit');
  }
} catch (err) {
  failed = true;
  console.error('BUNDLE BUDGET ERROR: ' + err.message);
}

const dash = SCOPE_ROOTS.filter((rel) => fs.existsSync(path.join(REPO, rel))).reduce(
  (acc, rel) => {
    const part = scanDashes(path.join(REPO, rel));
    acc.hits.push(...part.hits);
    acc.en += part.en;
    acc.em += part.em;
    acc.scanned += part.scanned;
    return acc;
  },
  { hits: [], en: 0, em: 0, scanned: 0 }
);
if (dash.hits.length > 0) {
  failed = true;
  console.error(
    'DASH BUDGET FAILED: ' + dash.hits.length + ' file(s) with U+2013/U+2014 (' +
    dash.en + ' en, ' + dash.em + ' em) across ' + dash.scanned + ' scanned text files'
  );
  for (const hit of dash.hits.slice(0, 50)) {
    console.error('  ' + hit.file + ' en=' + hit.en + ' em=' + hit.em);
  }
  if (dash.hits.length > 50) {
    console.error('  ... and ' + (dash.hits.length - 50) + ' more file(s)');
  }
}

console.log(
  'budgets: entry gzip ' + gzipBytes + ' B (' + gzipLabel + ', limit ' + MAX_KB + ' KB); ' +
  'dash hits ' + (dash.en + dash.em) + ' (en ' + dash.en + ', em ' + dash.em + ') in ' +
  dash.hits.length + ' file(s); ' + (failed ? 'FAIL' : 'PASS')
);

process.exit(failed ? 1 : 0);
