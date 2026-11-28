import { NextResponse } from 'next/server';
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';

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

function readJsonSafe(filePath: string): any | null {
  try {
    if (!fs.existsSync(filePath)) return null;
    return JSON.parse(fs.readFileSync(filePath, 'utf-8'));
  } catch {
    return null;
  }
}

export async function GET() {
  const eventsDir = path.join(REPO_ROOT, 'work/coordination-v1/data/events');
  let events: any[] = [];
  let totalOnDisk = 0;
  try {
    if (fs.existsSync(eventsDir)) {
      const files = fs.readdirSync(eventsDir).filter((f) => f.endsWith('.json'));
      totalOnDisk = files.length;
      const parsed = files
        .map((f) => readJsonSafe(path.join(eventsDir, f)))
        .filter((e) => e && e.time);
      parsed.sort((a, b) => String(b.time).localeCompare(String(a.time)));
      events = parsed.slice(0, 50).map((e) => ({
        id: String(e.id || '').slice(0, 12),
        time: e.time,
        actor: e.actor || 'unknown',
        kind: e.kind || 'EVENT',
        summary: e.subject || e.input_ref || e.message || e.story || '',
        to: e.to || null,
      }));
    }
  } catch {
    events = [];
  }

  let head = 'unknown';
  let branch = 'unknown';
  try {
    head = execFileSync('git', ['rev-parse', '--short', 'HEAD'], { cwd: REPO_ROOT, encoding: 'utf-8', timeout: 3000, stdio: ['ignore', 'pipe', 'ignore'] }).trim();
    branch = execFileSync('git', ['rev-parse', '--abbrev-ref', 'HEAD'], { cwd: REPO_ROOT, encoding: 'utf-8', timeout: 3000, stdio: ['ignore', 'pipe', 'ignore'] }).trim();
  } catch {}

  return NextResponse.json({
    meta: {
      branch,
      headRevision: head,
      lastRefreshedUtc: new Date().toISOString(),
      totalEventsOnDisk: totalOnDisk,
      returned: events.length,
      note: 'Read-only coordination event log snapshot. Not a live token stream.',
    },
    events,
  });
}
