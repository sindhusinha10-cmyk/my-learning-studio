import { NextResponse } from 'next/server';
import fs from 'fs';
import path from 'path';

export const dynamic = 'force-dynamic';

function resolveRepoRoot(): string {
  if (process.env.MPPSC_REPO_ROOT && fs.existsSync(process.env.MPPSC_REPO_ROOT)) {
    return process.env.MPPSC_REPO_ROOT;
  }
  let cur = process.cwd();
  for (let i = 0; i < 6; i++) {
    if (fs.existsSync(path.join(cur, 'work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json'))) {
      return cur;
    }
    const parent = path.dirname(cur);
    if (parent === cur) break;
    cur = parent;
  }
  return path.resolve(process.cwd(), '..');
}

const REPO_ROOT = resolveRepoRoot();
const SVG_DIR = path.join(REPO_ROOT, 'subjects', 'history', 'assets', 'svg');

const DASH_PAT = /[\u2014\u2013]/;

function scanText(text: string): { emDash: number; enDash: number; snippets: string[] } {
  let emDash = 0;
  let enDash = 0;
  const snippets: string[] = [];
  for (const m of text.matchAll(DASH_PAT)) {
    const ch = m[0];
    if (ch === '\u2014') emDash++;
    if (ch === '\u2013') enDash++;
    const a = Math.max(0, m.index - 40);
    const b = Math.min(text.length, m.index + 60);
    snippets.push(text.slice(a, b).replace(/\s+/g, ' '));
    if (snippets.length >= 6) break;
  }
  return { emDash, enDash, snippets };
}

function isXmlWellFormed(xml: string): { ok: boolean; error?: string } {
  try {
    const doc = new DOMParser().parseFromString(xml, 'application/xml');
    const parseError = doc.querySelector('parsererror');
    if (parseError) return { ok: false, error: parseError.textContent || 'XML parse error' };
    return { ok: true };
  } catch (e: any) {
    return { ok: false, error: e.message };
  }
}

export async function GET() {
  const svgFiles = fs.existsSync(SVG_DIR)
    ? fs.readdirSync(SVG_DIR).filter((f) => f.endsWith('.svg')).sort()
    : [];

  const results = svgFiles.map((file) => {
    const fullPath = path.join(SVG_DIR, file);
    const content = fs.readFileSync(fullPath, 'utf-8');
    const dashes = scanText(content);
    const xmlCheck = isXmlWellFormed(content);
    const twinFile = file.replace(/\.svg$/, '.twin.html');
    const twinExists = fs.existsSync(path.join(SVG_DIR, twinFile));

    return {
      file,
      twinFile,
      twinExists,
      emDash: dashes.emDash,
      enDash: dashes.enDash,
      dashFree: dashes.emDash === 0 && dashes.enDash === 0,
      xmlWellFormed: xmlCheck.ok,
      xmlError: xmlCheck.error,
      snippets: dashes.snippets,
      status: (dashes.emDash === 0 && dashes.enDash === 0 && xmlCheck.ok && twinExists) ? 'PASS' : 'FAIL',
    };
  });

  const totals = {
    total: results.length,
    pass: results.filter((r) => r.status === 'PASS').length,
    fail: results.filter((r) => r.status === 'FAIL').length,
    dashViolations: results.reduce((sum, r) => sum + r.emDash + r.enDash, 0),
    xmlFailures: results.filter((r) => !r.xmlWellFormed).length,
    missingTwins: results.filter((r) => !r.twinExists).length,
  };

  return NextResponse.json({ repoRoot: REPO_ROOT, svgDir: SVG_DIR, totals, results });
}