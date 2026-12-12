import { NextRequest, NextResponse } from 'next/server';
import { execFileSync } from 'child_process';
import path from 'path';

export const dynamic = 'force-dynamic';

const REPO_ROOT = path.resolve(process.cwd(), '..');

const CHAPTER_BRANCH_MAP: Record<string, { squad: string; branch: string; model: string }> = {
  'MH-01': { squad: 'Squad 1', branch: 'origin/arena/deepai-squad1-mh01-04-v2', model: 'DeepAI Free + GLM 5.3 Flash critic' },
  'MH-02': { squad: 'Squad 1', branch: 'origin/arena/deepai-squad1-mh01-04-v2', model: 'DeepAI Free + GLM 5.3 Flash critic' },
  'MH-03': { squad: 'Squad 1', branch: 'origin/arena/deepai-squad1-mh01-04-v2', model: 'DeepAI Free + GLM 5.3 Flash critic' },
  'MH-04': { squad: 'Squad 1', branch: 'origin/arena/deepai-squad1-mh01-04-v2', model: 'DeepAI Free + GLM 5.3 Flash critic' },
  'MH-05': { squad: 'Squad 2', branch: 'origin/arena/deepai-squad2-mh05-08', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-06': { squad: 'Squad 2', branch: 'origin/arena/deepai-squad2-mh05-08', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-07': { squad: 'Squad 2', branch: 'origin/arena/deepai-squad2-mh05-08', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-08': { squad: 'Squad 2', branch: 'origin/arena/deepai-squad2-mh05-08', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-09': { squad: 'Squad 3', branch: 'origin/arena/deepai-squad3-mh09-12', model: 'DeepSeek V4.1 Flash 1017' },
  'MH-10': { squad: 'Squad 3', branch: 'origin/arena/deepai-squad3-mh09-12', model: 'DeepSeek V4.1 Flash 1017' },
  'MH-11': { squad: 'Squad 3', branch: 'origin/arena/deepai-squad3-mh09-12', model: 'DeepSeek V4.1 Flash 1017' },
  'MH-12': { squad: 'Squad 3', branch: 'origin/arena/deepai-squad3-mh09-12', model: 'DeepSeek V4.1 Flash 1017' },
  'MH-13': { squad: 'Squad 4', branch: 'origin/arena/squad-5-4-modern-history', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-14': { squad: 'Squad 4', branch: 'origin/arena/squad-5-4-modern-history', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-15': { squad: 'Squad 4', branch: 'origin/arena/squad-5-4-modern-history', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-16': { squad: 'Squad 4', branch: 'origin/arena/squad-5-4-modern-history', model: 'Qwen 3.8 Flash / DeepAI Free' },
  'MH-17': { squad: 'Squad 5', branch: 'origin/arena/squad-5-4-modern-history', model: 'DeepSeek V4.1 Flash 1017' },
  'MH-18': { squad: 'Squad 5', branch: 'origin/arena/squad-5-4-modern-history', model: 'DeepSeek V4.1 Flash 1017' },
  'MH-19': { squad: 'Squad 5', branch: 'origin/arena/squad-5-4-modern-history', model: 'DeepSeek V4.1 Flash 1017' },
  'MH-20': { squad: 'Squad 5', branch: 'origin/arena/squad-5-4-modern-history', model: 'DeepSeek V4.1 Flash 1017' },
};

function gitShowJson(ref: string, relPath: string): unknown | null {
  try {
    const out = execFileSync('git', ['show', `${ref}:${relPath}`], {
      cwd: REPO_ROOT,
      encoding: 'utf-8',
      maxBuffer: 20 * 1024 * 1024,
    });
    return JSON.parse(out);
  } catch {
    return null;
  }
}

export async function GET(request: NextRequest) {
  const chapterParam = request.nextUrl.searchParams.get('chapter');

  if (chapterParam) {
    const cid = chapterParam.toUpperCase();
    const meta = CHAPTER_BRANCH_MAP[cid];
    if (!meta) {
      return NextResponse.json({ error: `Unknown chapter ${cid}` }, { status: 404 });
    }
    const slug = cid.toLowerCase();
    const base = `data/modern-history/v2/${slug}`;
    return NextResponse.json({
      chapter_id: cid,
      ...meta,
      c1_source_map: gitShowJson(meta.branch, `${base}/c1-source-map.json`),
      step1_validation: gitShowJson(meta.branch, `${base}/step1-validation.json`),
      our_data: gitShowJson(meta.branch, `${base}/our-data.json`),
      step2_validation: gitShowJson(meta.branch, `${base}/step2-validation.json`),
      complete_data: gitShowJson(meta.branch, `${base}/complete-data.json`),
      step3_validation: gitShowJson(meta.branch, `${base}/step3-validation.json`),
    });
  }

  const showcase = gitShowJson(
    'origin/arena/deepai-master-factory',
    'work/factory/evidence/MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.json'
  ) as Record<string, unknown> | null;

  const skeleton = gitShowJson(
    'origin/arena/deepai-master-factory',
    'data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json'
  ) as { chapters?: Array<Record<string, unknown>> } | null;

  if (!showcase) {
    return NextResponse.json(
      { error: 'MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.json not found on origin/arena/deepai-master-factory' },
      { status: 500 }
    );
  }

  const skeletonMap = new Map<string, Record<string, unknown>>();
  for (const ch of skeleton?.chapters || []) {
    if (typeof ch.id === 'string') {
      skeletonMap.set(ch.id, ch);
    }
  }

  const chapters = Array.isArray(showcase.chapters)
    ? showcase.chapters.map((c: Record<string, unknown>) => {
        const cid = String(c.chapter_id || '');
        const sk = skeletonMap.get(cid);
        const meta = CHAPTER_BRANCH_MAP[cid];
        return {
          ...c,
          model: meta?.model || 'Unassigned',
          skeleton_topics: sk?.source_derived_topics || [],
          legacy_crosswalk: sk?.legacy_id_crosswalk || [],
        };
      })
    : [];

  return NextResponse.json({
    ...showcase,
    chapters,
    ai_roster: [
      { role: 'Squad 1 (MH-01 to MH-04)', ai: 'DeepAI Free + GLM 5.3 Flash critic', stage: 'Step 1 + Step 2 + Step 3 (Producer RESULT_READY)', branch: 'origin/arena/deepai-squad1-mh01-04-v2', status: 'HOLDING_FOR_REVIEW' },
      { role: 'Squad 2 (MH-05 to MH-08)', ai: 'Qwen 3.8 Flash / DeepAI Free', stage: 'Step 1 + Step 2 (Step 3 HELD)', branch: 'origin/arena/deepai-squad2-mh05-08', status: 'HOLDING_FOR_REVIEW' },
      { role: 'Squad 3 (MH-09 to MH-12)', ai: 'DeepSeek V4.1 Flash 1017', stage: 'Step 1 Complete (Step 2 HELD)', branch: 'origin/arena/deepai-squad3-mh09-12', status: 'HOLDING_FOR_REVIEW' },
      { role: 'Squad 4 (MH-13 to MH-16)', ai: 'Qwen 3.8 Flash / DeepAI Free', stage: 'Step 1 Complete (Step 2 HELD)', branch: 'origin/arena/squad-5-4-modern-history', status: 'HOLDING_FOR_REVIEW' },
      { role: 'Squad 5 (MH-17 to MH-20)', ai: 'DeepSeek V4.1 Flash 1017', stage: 'Step 1 + Step 2 (Step 3 HELD)', branch: 'origin/arena/squad-5-4-modern-history', status: 'HOLDING_FOR_REVIEW' },
      { role: 'Chief2 (OCR + App Wiring)', ai: 'deepai-avd', stage: 'Step 1 OCR Batches (Grover, NCERT Part 3, 11 Slides)', branch: 'origin/arena/deepai-master-factory', status: 'OCR_PENDING' },
      { role: 'Researcher 2 (Independent QA)', ai: 'researcher2', stage: 'Non-Author Step 1 Acceptance (0/20 Accepted)', branch: 'origin/arena/0bc8aeb1-mp', status: 'REVIEW_REQUESTED' },
      { role: 'Kilo (Visuals + Webapp)', ai: 'kilo', stage: '13 SVG Drafts + /showcase UI', branch: 'origin/arena/f3417d95-mp', status: 'IN_PROGRESS' },
    ],
  });
}
