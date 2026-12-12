export const dynamic = 'force-dynamic';
import { NextResponse, NextRequest } from 'next/server';
import { promises as fs } from 'fs';
import path from 'path';

const REPO_ROOT = path.resolve(process.cwd(), '..');
const RUNTIME = path.join(REPO_ROOT, 'mppsc new nov', 'runtime');
const STEPS = ['step0', 'step1', 'step2', 'step3', 'step4', 'step5'];

async function dirExists(dir: string): Promise<boolean> {
  try {
    await fs.access(dir);
    return true;
  } catch {
    return false;
  }
}

async function readJsonSafe(filePath: string): Promise<any | null> {
  try {
    return JSON.parse(await fs.readFile(filePath, 'utf-8'));
  } catch {
    return null;
  }
}

export async function GET(
  request: NextRequest,
  { params }: { params: Promise<{ subject: string }> },
) {
  const { subject } = await params;
  const subjectValue =
    (subject || request.nextUrl.searchParams.get('subject') || '').trim();
  if (!subjectValue) {
    return NextResponse.json(
      { ok: false, error: 'subject is required' },
      { status: 400 },
    );
  }
  const slug = String(subjectValue)
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
  if (!slug) {
    return NextResponse.json(
      { ok: false, error: 'subject is required' },
      { status: 400 },
    );
  }

  const availableSteps: Record<string, boolean> = {};
  for (const step of STEPS) {
    availableSteps[step] = await dirExists(path.join(RUNTIME, step));
  }

  const subjectRoot = path.join(RUNTIME, 'step1', slug);
  const step1State = (await dirExists(subjectRoot))
    ? await readJsonSafe(path.join(subjectRoot, 'state.json'))
    : null;

  const subjectReportsDir = path.join(RUNTIME, 'reports', 'subjects', slug);
  let reportCount = 0;
  if (await dirExists(subjectReportsDir)) {
    try {
      const files = await fs.readdir(subjectReportsDir);
      reportCount = files.filter((f) => f.endsWith('.json')).length;
    } catch {
      reportCount = 0;
    }
  }

  return NextResponse.json({
    ok: true,
    subject: slug,
    steps: availableSteps,
    step1: step1State,
    reports: { subjectReportsDir, reportCount },
  });
}
