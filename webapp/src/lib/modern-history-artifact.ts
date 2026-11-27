import fs from 'fs';
import path from 'path';
import crypto from 'crypto';

const MAX_CONTENT_CHARS = 200000;

const CHAPTER_PATTERN = /^MH-(0[1-9]|1[0-9]|20)$/;

export const ARTIFACTS = [
  'source-map',
  'step1-validation',
  'our-data',
  'step2-validation',
  'complete-data',
  'step3-validation',
] as const;
export type Artifact = (typeof ARTIFACTS)[number];

const STAGES = ['1', '2', '3'] as const;

const ARTIFACT_FILENAMES: Record<Artifact, string> = {
  'source-map': 'c1-source-map.json',
  'step1-validation': 'step1-validation.json',
  'our-data': 'our-data.json',
  'step2-validation': 'step2-validation.json',
  'complete-data': 'complete-data.json',
  'step3-validation': 'step3-validation.json',
};

const ARTIFACT_STAGE: Record<Artifact, number> = {
  'source-map': 1,
  'step1-validation': 1,
  'our-data': 2,
  'step2-validation': 2,
  'complete-data': 3,
  'step3-validation': 3,
};

export type ParseState = 'OK' | 'MISSING' | 'INVALID_JSON' | 'NOT_FOUND';

export interface ArtifactPayload {
  chapter: string | null;
  stage: number | null;
  artifact: string | null;
  path: string | null;
  sha256: string | null;
  bytes: number | null;
  parse_state: ParseState;
  error_code: string | null;
  content: string | null;
  truncated: boolean;
}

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
const DATA_ROOT = path.join(REPO_ROOT, 'data', 'modern-history');

function relPosix(absPath: string): string {
  return path.relative(REPO_ROOT, absPath).split(path.sep).join('/');
}

function isInsideDataRoot(absPath: string): boolean {
  const rel = path.relative(DATA_ROOT, absPath);
  return rel === '' ? false : !rel.startsWith('..') && !path.isAbsolute(rel);
}

function directoryExists(absPath: string): boolean {
  try {
    return fs.statSync(absPath).isDirectory();
  } catch {
    return false;
  }
}

// Legacy H-id join keys recorded in the candidate skeleton (for example MH-04 -> h16, h17).
// Used only for the our-data artifact, and only when the chapter has no own Step 2 file on this revision.
function legacyOurDataKeys(chapter: string): string[] {
  const skeletonPath = path.join(DATA_ROOT, 'CANDIDATE-MH-TOC-SKELETON-01.json');
  try {
    const raw = JSON.parse(fs.readFileSync(skeletonPath, 'utf-8'));
    const chapters = Array.isArray(raw?.chapters) ? raw.chapters : [];
    const ch = chapters.find((c: any) => String(c?.id || '').toUpperCase() === chapter);
    const keys = Array.isArray(ch?.legacy_our_data_keys) ? ch.legacy_our_data_keys : [];
    return keys
      .map((k: any) => String(k).toLowerCase())
      .filter((k: string) => /^[a-z0-9_-]{1,24}$/.test(k));
  } catch {
    return [];
  }
}

// Candidate locations are the known factory tree only:
//   data/modern-history/v2/<lower>/      Step 1 map, Step 1 validation and stage validation files
//   data/modern-history/our-data/        OurData (chapter file, then recorded legacy join keys)
//   data/modern-history/complete-data/   CompleteData (absent on this factory revision)
export function candidatePaths(chapter: string, artifact: Artifact): string[] {
  const lower = chapter.toLowerCase();
  const fileName = ARTIFACT_FILENAMES[artifact];
  const v2Dir = path.join(DATA_ROOT, 'v2', lower);

  if (artifact === 'our-data') {
    const list = [path.join(v2Dir, fileName), path.join(DATA_ROOT, 'our-data', `${lower}.json`)];
    for (const key of legacyOurDataKeys(chapter)) {
      list.push(path.join(DATA_ROOT, 'our-data', `${key}.json`));
    }
    return list;
  }

  if (artifact === 'complete-data') {
    return [path.join(v2Dir, fileName), path.join(DATA_ROOT, 'complete-data', `${lower}.json`)];
  }

  return [path.join(v2Dir, fileName)];
}

function buildPayload(chapter: string, stage: number, artifact: Artifact): ArtifactPayload {
  const candidates = candidatePaths(chapter, artifact);
  const primaryRel = candidates.length > 0 ? relPosix(candidates[0]) : null;

  let hit: string | null = null;
  let hitViaLegacy = false;
  for (let i = 0; i < candidates.length; i++) {
    try {
      if (fs.statSync(candidates[i]).isFile()) {
        hit = candidates[i];
        // A third-or-later our-data candidate is a legacy H-id crosswalk file, not the chapter's own Step 2 file.
        hitViaLegacy = artifact === 'our-data' && i >= 2;
        break;
      }
    } catch {
      // candidate absent
    }
  }

  if (!hit) {
    const anyParentExists = candidates.some((c) => directoryExists(path.dirname(c)));
    return {
      chapter,
      stage,
      artifact,
      path: primaryRel,
      sha256: null,
      bytes: null,
      parse_state: anyParentExists ? 'MISSING' : 'NOT_FOUND',
      error_code: anyParentExists ? 'ARTIFACT_NOT_ON_THIS_REVISION' : 'PATH_NOT_ON_THIS_REVISION',
      content: null,
      truncated: false,
    };
  }

  const abs = hit;
  let buf: Buffer;
  try {
    buf = fs.readFileSync(abs);
  } catch {
    return {
      chapter,
      stage,
      artifact,
      path: relPosix(abs),
      sha256: null,
      bytes: null,
      parse_state: 'MISSING',
      error_code: 'READ_ERROR',
      content: null,
      truncated: false,
    };
  }

  const sha256 = crypto.createHash('sha256').update(buf).digest('hex');
  const bytes = buf.length;
  const fullText = buf.toString('utf-8');
  const truncated = fullText.length > MAX_CONTENT_CHARS;
  const content = truncated ? fullText.slice(0, MAX_CONTENT_CHARS) : fullText;

  try {
    JSON.parse(fullText);
    return {
      chapter,
      stage,
      artifact,
      path: relPosix(abs),
      sha256,
      bytes,
      parse_state: 'OK',
      error_code: hitViaLegacy ? 'LEGACY_CROSSWALK_FILE' : null,
      content,
      truncated,
    };
  } catch {
    return {
      chapter,
      stage,
      artifact,
      path: relPosix(abs),
      sha256,
      bytes,
      parse_state: 'INVALID_JSON',
      error_code: 'JSON_PARSE_ERROR',
      content,
      truncated,
    };
  }
}

export interface ResolveResult {
  status: number;
  payload: ArtifactPayload;
}

// Single source of truth for both the HTTP route and the server-rendered drilldown page.
export function resolveArtifact(params: URLSearchParams): ResolveResult {
  const chapterRaw = params.get('chapter');
  const stageRaw = params.get('stage');
  const artifactRaw = params.get('artifact');

  const reject = (errorCode: string, message: string, echo: Partial<ArtifactPayload>): ResolveResult => ({
    status: 400,
    payload: {
      chapter: echo.chapter ?? null,
      stage: echo.stage ?? null,
      artifact: echo.artifact ?? null,
      path: null,
      sha256: null,
      bytes: null,
      parse_state: 'NOT_FOUND',
      error_code: errorCode,
      content: null,
      truncated: false,
      ...(message ? { error: message } : {}),
    } as ArtifactPayload,
  });

  if (!chapterRaw || !stageRaw || !artifactRaw) {
    return reject('MISSING_PARAMETER', 'Required query parameters: chapter, stage, artifact.', {});
  }

  const values = [chapterRaw, stageRaw, artifactRaw];
  const traversal = values.some(
    (v) => v.includes('..') || v.includes('/') || v.includes('\\') || v.includes('\0')
  );
  if (traversal) {
    return reject('PATH_TRAVERSAL', 'Path traversal or separator in a query value is rejected.', {
      chapter: chapterRaw.toUpperCase(),
      artifact: artifactRaw.toLowerCase(),
    });
  }

  const chapter = chapterRaw.toUpperCase();
  const artifact = artifactRaw.toLowerCase();

  if (!CHAPTER_PATTERN.test(chapter)) {
    return reject('UNKNOWN_CHAPTER', 'chapter must be MH-01 through MH-20.', { chapter: chapterRaw, artifact });
  }

  if (!(STAGES as readonly string[]).includes(stageRaw)) {
    return reject('UNKNOWN_STAGE', 'stage must be 1, 2 or 3.', { chapter, artifact });
  }

  if (!(ARTIFACTS as readonly string[]).includes(artifact)) {
    return reject('UNKNOWN_ARTIFACT', 'artifact must be one of the six whitelisted names.', {
      chapter,
      stage: Number(stageRaw),
      artifact: artifactRaw,
    });
  }

  const stage = Number(stageRaw);
  const forResolution = artifact as Artifact;

  if (ARTIFACT_STAGE[forResolution] !== stage) {
    return reject('STAGE_ARTIFACT_MISMATCH', 'The requested artifact does not belong to the requested stage.', {
      chapter,
      stage,
      artifact,
    });
  }

  const outside = candidatePaths(chapter, forResolution).some(
    (c) => !isInsideDataRoot(path.resolve(c))
  );
  if (outside) {
    return reject('PATH_OUTSIDE_ROOT', 'Resolved location is outside data/modern-history.', { chapter, artifact });
  }

  return { status: 200, payload: buildPayload(chapter, stage, forResolution) };
}
