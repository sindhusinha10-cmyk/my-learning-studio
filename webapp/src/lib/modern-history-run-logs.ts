import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { execFileSync } from 'child_process';

export type RunLogStep = 1 | 2 | 3;

export interface RunLogEntry {
  chapter: string;
  step: RunLogStep;
  stepLabel: string;
  inputHash: string | null;
  inputHashField: string | null;
  commandRun: string | null;
  commandRunSource: 'artifact' | 'derived' | 'missing';
  validatorResult: {
    status: string | null;
    checks: Record<string, unknown> | null;
    summary: string | null;
  };
  commitSha: string | null;
  commitSubject: string | null;
  source: 'local' | 'remote-branch';
  branch: string | null;
  artifactPath: string;
}

export interface ChapterRunLogs {
  chapter: string;
  title: string | null;
  branch: string | null;
  source: 'local' | 'remote-branch' | 'mixed' | 'missing';
  steps: RunLogEntry[];
}

export interface RunLogPayload {
  ok: boolean;
  chapters: ChapterRunLogs[];
  generatedAt: string;
  warnings: string[];
}

const STEP_LABELS: Record<RunLogStep, string> = {
  1: 'Step 1 - Source Map',
  2: 'Step 2 - Our Data',
  3: 'Step 3 - Complete Data',
};

const STEP_FILES: Record<RunLogStep, string> = {
  1: 'step1-validation.json',
  2: 'step2-validation.json',
  3: 'step3-validation.json',
};

// Critical mapping: MH-05..20 live on remote squad branches.
const REMOTE_CHAPTER_BRANCHES: Record<string, string> = {
  'MH-05': 'origin/arena/deepai-squad2-mh05-08',
  'MH-06': 'origin/arena/deepai-squad2-mh05-08',
  'MH-07': 'origin/arena/deepai-squad2-mh05-08',
  'MH-08': 'origin/arena/deepai-squad2-mh05-08',
  'MH-09': 'origin/arena/deepai-squad3-mh09-12',
  'MH-10': 'origin/arena/deepai-squad3-mh09-12',
  'MH-11': 'origin/arena/deepai-squad3-mh09-12',
  'MH-12': 'origin/arena/deepai-squad3-mh09-12',
  'MH-13': 'origin/arena/squad-5-4-modern-history',
  'MH-14': 'origin/arena/squad-5-4-modern-history',
  'MH-15': 'origin/arena/squad-5-4-modern-history',
  'MH-16': 'origin/arena/squad-5-4-modern-history',
  'MH-17': 'origin/arena/squad-5-4-modern-history',
  'MH-18': 'origin/arena/squad-5-4-modern-history',
  'MH-19': 'origin/arena/squad-5-4-modern-history',
  'MH-20': 'origin/arena/squad-5-4-modern-history',
};

const ALL_CHAPTERS = Array.from({ length: 20 }, (_, i) => `MH-${String(i + 1).padStart(2, '0')}`);

let cachedRepoRoot: string | null = null;

function resolveRepoRoot(): string {
  if (cachedRepoRoot) return cachedRepoRoot;
  const envRoot = process.env.FORGE_REPO_ROOT?.trim();
  const cwd = process.cwd();
  const candidates = [
    envRoot ? path.resolve(envRoot) : null,
    cwd,
    path.resolve(cwd, '..'),
    path.resolve(cwd, '../..'),
    path.resolve(cwd, '../../..'),
  ].filter((v): v is string => Boolean(v));
  for (const candidate of candidates) {
    if (fs.existsSync(path.join(candidate, 'webapp', 'src'))) {
      cachedRepoRoot = candidate;
      return candidate;
    }
  }
  cachedRepoRoot = cwd;
  return cwd;
}

function git(repoRoot: string, args: string[]): string | null {
  try {
    return execFileSync('git', args, { cwd: repoRoot, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], timeout: 15000 }).trim();
  } catch {
    return null;
  }
}

function readLocalFile(filePath: string): string | null {
  try { return fs.readFileSync(filePath, 'utf8'); } catch { return null; }
}

function readRemoteFile(repoRoot: string, branch: string, artifactPath: string): string | null {
  return git(repoRoot, ['show', `${branch}:${artifactPath}`]);
}

function getLocalCommit(repoRoot: string, artifactPath: string): { sha: string | null; subject: string | null } {
  const fmt = git(repoRoot, ['log', '-1', '--format=%H%x1f%s', '--', artifactPath]);
  if (!fmt) return { sha: null, subject: null };
  const [sha, subject] = fmt.split('\x1f');
  return { sha: sha || null, subject: subject || null };
}

function getRemoteCommit(repoRoot: string, branch: string, artifactPath: string): { sha: string | null; subject: string | null } {
  const fmt = git(repoRoot, ['log', '-1', '--format=%H%x1f%s', branch, '--', artifactPath]);
  if (!fmt) return { sha: null, subject: null };
  const [sha, subject] = fmt.split('\x1f');
  return { sha: sha || null, subject: subject || null };
}

function asRecord(value: unknown): Record<string, unknown> | null {
  return value && typeof value === 'object' && !Array.isArray(value) ? (value as Record<string, unknown>) : null;
}

function pickString(obj: Record<string, unknown>, keys: string[]): { value: string | null; field: string | null } {
  for (const k of keys) {
    const v = obj[k];
    if (typeof v === 'string' && v.trim()) return { value: v, field: k };
  }
  return { value: null, field: null };
}

function extractInputHash(
  repoRoot: string, chapter: string, step: RunLogStep, obj: Record<string, unknown>,
  branch: string | null, source: 'local' | 'remote-branch',
): { value: string | null; field: string | null } {
  const byStep: Record<RunLogStep, string[]> = {
    1: ['c1_sha256', 'c1_source_map_sha256', 'input_hash', 'input_sha256'],
    2: ['our_data_sha256', 'backup_sha256', 'input_hash', 'input_sha256'],
    3: ['complete_data_sha256', 'c3_complete_data_sha256', 'input_hash', 'input_sha256'],
  };
  const direct = pickString(obj, byStep[step]);
  if (direct.value) return direct;

  // Derived fallback: compute sha256 of the input artifact file.
  const lower = chapter.toLowerCase();
  const byStepFile: Record<RunLogStep, string[]> = {
    1: ['c1-source-map.json', 'source-map.json'],
    2: ['our-data.json'],
    3: ['complete-data.json'],
  };
  for (const name of byStepFile[step]) {
    const ap = path.join('data', 'modern-history', 'v2', lower, name);
    let txt: string | null = null;
    if (source === 'local') txt = readLocalFile(path.join(repoRoot, ap));
    if (!txt && branch) txt = readRemoteFile(repoRoot, branch, ap);
    if (txt) {
      const hash = crypto.createHash('sha256').update(txt, 'utf8').digest('hex');
      return { value: hash, field: `derived:${name}:sha256` };
    }
  }
  return { value: null, field: null };
}

function extractCommandRun(obj: Record<string, unknown>): { value: string | null; source: 'artifact' | 'derived' | 'missing' } {
  const direct = pickString(obj, ['command_run', 'command', 'commandRun']);
  if (direct.value) return { value: direct.value, source: 'artifact' };
  const method = pickString(obj, ['quote_substring_method', 'validation_method', 'method']);
  if (method.value) return { value: method.value, source: 'artifact' };
  const checks = asRecord(obj.validator_checks) ?? asRecord(obj.checks);
  if (checks) {
    const keys = Object.keys(checks);
    if (keys.length > 0) return { value: `[derived] validator checks: ${keys.join(', ')}`, source: 'derived' };
  }
  const checksRun = obj.checks_run;
  if (Array.isArray(checksRun) && checksRun.length > 0) {
    const names = checksRun.map((c) => asRecord(c)?.name).filter((n): n is string => typeof n === 'string');
    if (names.length > 0) return { value: `[derived] checks_run: ${names.join(', ')}`, source: 'derived' };
  }
  return { value: null, source: 'missing' };
}

function extractValidatorResult(obj: Record<string, unknown>): RunLogEntry['validatorResult'] {
  const status = typeof obj.status === 'string' ? obj.status : null;
  const checks = asRecord(obj.validator_checks) ?? asRecord(obj.checks) ?? null;
  let summary: string | null = null;
  if (checks) {
    const entries = Object.entries(checks);
    const pass = entries.filter(([, v]) => v === true || (asRecord(v)?.pass === true) || (asRecord(v)?.ok === true)).length;
    summary = `${pass}/${entries.length} checks passing`; 
  } else if (Array.isArray(obj.checks_run)) {
    const arr = obj.checks_run as unknown[];
    const pass = arr.filter((c) => asRecord(c)?.pass === true).length;
    summary = `${pass}/${arr.length} checks passing`; 
  } else if (status) {
    summary = status;
  }
  return { status, checks, summary };
}

function parseJson(text: string): Record<string, unknown> | null {
  try { return asRecord(JSON.parse(text)); } catch { return null; }
}

function resolveChapterTitle(repoRoot: string, chapter: string, branch: string | null): string | null {
  const lower = chapter.toLowerCase();
  const localPaths = [
    path.join(repoRoot, 'data', 'modern-history', 'v2', lower, 'c1-source-map.json'),
    path.join(repoRoot, 'data', 'modern-history', 'v2', lower, 'our-data.json'),
  ];
  for (const p of localPaths) {
    const obj = parseJson(readLocalFile(p) ?? '');
    const t = obj && typeof obj.chapter_title === 'string' ? obj.chapter_title : null;
    if (t) return t;
  }
  if (branch) {
    for (const name of ['c1-source-map.json', 'our-data.json']) {
      const ap = `data/modern-history/v2/${lower}/${name}`;
      const obj = parseJson(readRemoteFile(repoRoot, branch, ap) ?? '');
      const t = obj && typeof obj.chapter_title === 'string' ? obj.chapter_title : null;
      if (t) return t;
    }
  }
  return null;
}

function buildStepEntry(repoRoot: string, chapter: string, step: RunLogStep, branch: string | null): RunLogEntry | null {
  const lower = chapter.toLowerCase();
  const fileName = STEP_FILES[step];
  const artifactPath = `data/modern-history/v2/${lower}/${fileName}`;
  const localAbs = path.join(repoRoot, 'data', 'modern-history', 'v2', lower, fileName);

  let text = readLocalFile(localAbs);
  let source: 'local' | 'remote-branch' | null = text ? 'local' : null;
  let usedBranch: string | null = null;
  if (!text && branch) {
    text = readRemoteFile(repoRoot, branch, artifactPath);
    if (text) { source = 'remote-branch'; usedBranch = branch; }
  }
  if (!text || !source) return null;

  const obj = parseJson(text);
  if (!obj) return null;

  const inputHash = extractInputHash(repoRoot, chapter, step, obj, usedBranch ?? branch, source);
  const command = extractCommandRun(obj);
  const validatorResult = extractValidatorResult(obj);
  const commit = source === 'remote-branch' && usedBranch
    ? getRemoteCommit(repoRoot, usedBranch, artifactPath)
    : getLocalCommit(repoRoot, artifactPath);

  return {
    chapter, step, stepLabel: STEP_LABELS[step],
    inputHash: inputHash.value, inputHashField: inputHash.field,
    commandRun: command.value, commandRunSource: command.source,
    validatorResult, commitSha: commit.sha, commitSubject: commit.subject,
    source, branch: usedBranch, artifactPath,
  };
}

export function getRunLogs(chapters?: string[]): RunLogPayload {
  const repoRoot = resolveRepoRoot();
  const warnings: string[] = [];
  const requested = (chapters && chapters.length > 0 ? chapters : ALL_CHAPTERS)
    .map((c) => c.toUpperCase()).filter((c) => /^MH-\d{2}$/.test(c));
  const unique = Array.from(new Set(requested));
  const results: ChapterRunLogs[] = [];

  for (const chapter of unique) {
    const branch = REMOTE_CHAPTER_BRANCHES[chapter] ?? null;
    if (branch) {
      const hasRef = git(repoRoot, ['rev-parse', '--verify', '--quiet', branch]);
      if (!hasRef) warnings.push(`Remote branch not found for ${chapter}: ${branch}`);
    }
    const steps: RunLogEntry[] = [];
    for (const step of [1, 2, 3] as RunLogStep[]) {
      const entry = buildStepEntry(repoRoot, chapter, step, branch);
      if (entry) steps.push(entry);
    }
    const title = resolveChapterTitle(repoRoot, chapter, branch);
    let source: ChapterRunLogs['source'] = 'missing';
    if (steps.length > 0) {
      const sources = new Set(steps.map((s) => s.source));
      source = sources.size === 1 ? ([...sources][0] as 'local' | 'remote-branch') : 'mixed';
    }
    results.push({ chapter, title, branch, source, steps });
  }

  return { ok: true, chapters: results, generatedAt: new Date().toISOString(), warnings };
}
