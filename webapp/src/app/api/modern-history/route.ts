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

function gitOutputSafe(args: string[]): string | null {
  try {
    return execFileSync('git', args, {
      cwd: REPO_ROOT,
      encoding: 'utf-8',
      timeout: 3000,
      stdio: ['ignore', 'pipe', 'ignore'],
    }).trim();
  } catch {
    return null;
  }
}

function readRemoteV2Files(remoteRef: string): Record<string, any> {
  const result: Record<string, any> = {};
  const listOut = gitOutputSafe(['ls-tree', '-r', '--name-only', remoteRef, '--', 'data/modern-history/v2']);
  if (!listOut) return result;
  const targetNames = new Set([
    'c1-source-map.json',
    'step1-validation.json',
    'our-data.json',
    'step2-validation.json',
    'complete-data.json',
    'step3-validation.json',
  ]);
  const wanted = listOut
    .split(/\r?\n/)
    .map((p) => p.trim())
    .filter((p) => p && targetNames.has(path.posix.basename(p)));
  if (wanted.length === 0) return result;

  try {
    const specs = wanted.map((p) => `${remoteRef}:${p}`).join('\n') + '\n';
    const buf = execFileSync('git', ['cat-file', '--batch'], {
      cwd: REPO_ROOT,
      input: specs,
      timeout: 5000,
      maxBuffer: 16 * 1024 * 1024,
      stdio: ['pipe', 'pipe', 'ignore'],
    });
    let cursor = 0;
    for (const p of wanted) {
      const nl = buf.indexOf(10, cursor);
      if (nl === -1) break;
      const header = buf.subarray(cursor, nl).toString('utf-8').trim();
      cursor = nl + 1;
      const parts = header.split(' ');
      if (parts.length >= 3 && parts[1] === 'blob') {
        const size = parseInt(parts[2], 10);
        const jsonStr = buf.subarray(cursor, cursor + size).toString('utf-8');
        cursor += size + 1; // skip trailing LF
        try {
          result[p] = JSON.parse(jsonStr);
        } catch {
          // ignore malformed JSON
        }
      }
    }
  } catch {
    return result;
  }
  return result;
}

const LANE_CONFIG = [
  {
    lane: 'Lane 1 (Squad 1)',
    chapters: 'MH-01 to MH-04',
    ids: ['MH-01', 'MH-02', 'MH-03', 'MH-04'],
    trialModel: 'DeepSeek V4.1 Flash 1017 (0 Theos UI trial)',
    reviewTarget: 'Lane 5 (GLM 5.3 Flash trial)',
    remoteRef: 'origin/arena/deepai-squad1-mh01-04-v2',
    remoteDisposition: 'UNMERGED_REMOTE_STEPS_1_TO_3_HELD_PENDING_REVIEW',
  },
  {
    lane: 'Lane 2 (Squad 2)',
    chapters: 'MH-05 to MH-08',
    ids: ['MH-05', 'MH-06', 'MH-07', 'MH-08'],
    trialModel: 'Qwen 3.8 Flash (0 Theos text trial; OCR unverified)',
    reviewTarget: 'Lane 1 (GLM 5.3 Flash trial)',
    remoteRef: 'origin/arena/deepai-squad2-mh05-08',
    remoteDisposition: 'UNMERGED_REMOTE_STEP1_AND_HELD_STEP2_PENDING_REVIEW',
  },
  {
    lane: 'Lane 3 (Squad 3)',
    chapters: 'MH-09 to MH-12',
    ids: ['MH-09', 'MH-10', 'MH-11', 'MH-12'],
    trialModel: 'DeepSeek V4.1 Flash 1017 (0 Theos UI trial)',
    reviewTarget: 'Lane 2 (GLM 5.3 Flash trial)',
    remoteRef: 'origin/arena/deepai-squad3-mh09-12',
    remoteDisposition: 'UNMERGED_REMOTE_STEP1_SEED',
  },
  {
    lane: 'Lane 4 (Squad 4)',
    chapters: 'MH-13 to MH-16',
    ids: ['MH-13', 'MH-14', 'MH-15', 'MH-16'],
    trialModel: 'Qwen 3.8 Flash (0 Theos text trial; OCR unverified)',
    reviewTarget: 'Lane 3 (GLM 5.3 Flash trial)',
    remoteRef: 'origin/arena/squad-5-4-modern-history',
    remoteDisposition: 'UNMERGED_REMOTE_STEP1_PARTIAL',
  },
  {
    lane: 'Lane 5 (Squad 5)',
    chapters: 'MH-17 to MH-20',
    ids: ['MH-17', 'MH-18', 'MH-19', 'MH-20'],
    trialModel: 'DeepSeek V4.1 Flash 1017 (0 Theos UI trial)',
    reviewTarget: 'Lane 4 (GLM 5.3 Flash trial)',
    remoteRef: 'origin/arena/squad-5-4-modern-history',
    remoteDisposition: 'UNMERGED_REMOTE_STEP1_AND_HELD_STEP2_DRAFT',
  },
];

export async function GET() {
  const refreshedUtc = new Date().toISOString();
  const gitBranch = gitOutputSafe(['rev-parse', '--abbrev-ref', 'HEAD']) || 'unknown';
  const gitHead = gitOutputSafe(['rev-parse', '--short', 'HEAD']) || 'unknown';

  const sourceInspection = readJsonSafe(
    path.join(REPO_ROOT, 'work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json')
  );
  const backupManifestV2 = readJsonSafe(
    path.join(REPO_ROOT, 'data/modern-history/our-data-backup/BACKUP-MANIFEST-V2.json')
  );
  const candidateSkeleton = readJsonSafe(
    path.join(REPO_ROOT, 'data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json')
  );

  // Build remote ref short SHAs once
  const remoteRevs: Record<string, string | null> = {
    'origin/arena/deepai-squad1-mh01-04-v2': gitOutputSafe(['rev-parse', '--short', 'origin/arena/deepai-squad1-mh01-04-v2']),
    'origin/arena/deepai-squad1-mh01-04': gitOutputSafe(['rev-parse', '--short', 'origin/arena/deepai-squad1-mh01-04']),
    'origin/arena/deepai-squad2-mh05-08': gitOutputSafe(['rev-parse', '--short', 'origin/arena/deepai-squad2-mh05-08']),
    'origin/arena/deepai-squad3-mh09-12': gitOutputSafe(['rev-parse', '--short', 'origin/arena/deepai-squad3-mh09-12']),
    'origin/arena/squad-5-4-modern-history': gitOutputSafe(['rev-parse', '--short', 'origin/arena/squad-5-4-modern-history']),
    'origin/arena/deepai-lane5-mh17-20': gitOutputSafe(['rev-parse', '--short', 'origin/arena/deepai-lane5-mh17-20']),
    'origin/arena/f3417d95-mp': gitOutputSafe(['rev-parse', '--short', 'origin/arena/f3417d95-mp']),
    'origin/arena/0bc8aeb1-mp': gitOutputSafe(['rev-parse', '--short', 'origin/arena/0bc8aeb1-mp']),
  };

  // Source inventory rows (25 Modern PDFs + missing mp_gk/)
  const rawFiles: any[] = Array.isArray(sourceInspection?.sources)
    ? sourceInspection.sources
    : Array.isArray(sourceInspection?.files)
    ? sourceInspection.files
    : [];
  const sources = rawFiles.map((f: any, idx: number) => {
    const fn = String(f.filename || f.file || f.path || `file-${idx + 1}`);
    const cls = String(f.readability || f.status || f.classification || 'UNKNOWN');
    const isEncrypted = fn.toLowerCase().includes('vision_2021') || cls.includes('ENCRYPT') || cls.includes('UNREADABLE');
    const needsOcr =
      cls.includes('OCR') ||
      fn.includes('Grover') ||
      fn.includes('NCERT') ||
      /^(1|3|4|5|6|8|9|10|11|12|15)\./.test(fn);
    let step1State = 'PRODUCER_INSPECTED_REVIEW_PENDING';
    if (isEncrypted) step1State = 'BLOCKED_ENCRYPTED';
    else if (needsOcr) step1State = 'BLOCKED_OCR_PENDING';

    return {
      sourceId: `SRC-MOD-${String(idx + 1).padStart(2, '0')}`,
      path: f.path || `history/resource/modern/${fn}`,
      sha256Short: typeof f.sha256 === 'string' ? f.sha256.slice(0, 12) : 'unknown',
      bytes: f.size_bytes || f.bytes || 0,
      pages: isEncrypted ? 'ENC' : (f.pages ?? f.page_count ?? '?'),
      readability: isEncrypted ? 'ENCRYPTED_AES128' : (needsOcr ? 'OCR_NEEDED' : 'TEXT_EXTRACTABLE'),
      step1State,
      independentReview: 'PENDING',
    };
  });

  sources.push({
    sourceId: 'SRC-MPGK-MISSING',
    path: 'history/resource/mp_gk/',
    sha256Short: 'ABSENT',
    bytes: 0,
    pages: 0,
    readability: 'ABSENT_IN_REPO_AND_GIT',
    step1State: 'BLOCKED_MISSING_CORPUS',
    independentReview: 'PENDING_OWNER_HANDOFF',
  });

  // Legacy Backup V2 rows
  const backupFilesObj = backupManifestV2?.files || {};
  const backupRows = Object.entries(backupFilesObj).map(([name, info]: [string, any]) => ({
    file: name,
    chapterId: info.chapter_id,
    title: info.title,
    claimsCount: info.claims_count,
    sha256LfShort: String(info.sha256_lf || '').slice(0, 12),
    sha256CrlfShort: String(info.sha256_crlf || '').slice(0, 12),
    byteEqual: Boolean(info.backup_equals_our_data),
    provenance: info.provenance_status || 'LEGACY_DRAFT',
    r2ByteAcceptance: 'ACCEPTED_BY_R2_068_AT_D53504B7',
  }));

  // Pre-load unmerged remote v2 trees in batch (4 fast git calls covering all 5 lanes)
  const remoteTrees: Record<string, Record<string, any>> = {
    'origin/arena/deepai-squad1-mh01-04-v2': remoteRevs['origin/arena/deepai-squad1-mh01-04-v2']
      ? readRemoteV2Files('origin/arena/deepai-squad1-mh01-04-v2')
      : {},
    'origin/arena/deepai-squad2-mh05-08': remoteRevs['origin/arena/deepai-squad2-mh05-08']
      ? readRemoteV2Files('origin/arena/deepai-squad2-mh05-08')
      : {},
    'origin/arena/deepai-squad3-mh09-12': remoteRevs['origin/arena/deepai-squad3-mh09-12']
      ? readRemoteV2Files('origin/arena/deepai-squad3-mh09-12')
      : {},
    'origin/arena/squad-5-4-modern-history': remoteRevs['origin/arena/squad-5-4-modern-history']
      ? readRemoteV2Files('origin/arena/squad-5-4-modern-history')
      : {},
  };

  // Chapter Step 1 / 2 / 3 Matrix (combining local skeleton + local v2 + read-only remote branch evidence)
  const skeletonChapters: any[] = Array.isArray(candidateSkeleton?.chapters) ? candidateSkeleton.chapters : [];
  const chapters = skeletonChapters.map((ch: any) => {
    const chLower = String(ch.id || '').toLowerCase(); // mh-01
    const laneMeta = LANE_CONFIG.find((l) => l.ids.includes(ch.id)) || LANE_CONFIG[0];
    const localDir = path.join(REPO_ROOT, 'data/modern-history/v2', chLower);

    // 1) Check local merged factory v2 folder first
    let s1 = readJsonSafe(path.join(localDir, 'c1-source-map.json'));
    let s1Val = readJsonSafe(path.join(localDir, 'step1-validation.json'));
    let s2 = readJsonSafe(path.join(localDir, 'our-data.json'));
    let s2Val = readJsonSafe(path.join(localDir, 'step2-validation.json'));
    let s3 = readJsonSafe(path.join(localDir, 'complete-data.json'));
    let s3Val = readJsonSafe(path.join(localDir, 'step3-validation.json'));
    let sourceLocation = s1 || s1Val ? 'LOCAL_FACTORY_DISK' : 'NOT_ON_FACTORY_BRANCH';
    let branchRev = gitHead;

    // 2) Inspect the unmerged remote branch read-only and prefer the revision with more stage evidence.
    // Local-first selection previously hid a richer remote Step 1-3 tree once a local Step 1 file existed.
    const remoteRef = laneMeta.remoteRef;
    const rRev = remoteRevs[remoteRef];
    const rTree = remoteTrees[remoteRef];
    let remoteStageCount = 0;
    if (rRev && rTree) {
      const prefix = `data/modern-history/v2/${chLower}/`;
      const rS1 = rTree[`${prefix}c1-source-map.json`] || null;
      const rS1Val = rTree[`${prefix}step1-validation.json`] || null;
      const rS2 = rTree[`${prefix}our-data.json`] || null;
      const rS2Val = rTree[`${prefix}step2-validation.json`] || null;
      const rS3 = rTree[`${prefix}complete-data.json`] || null;
      const rS3Val = rTree[`${prefix}step3-validation.json`] || null;
      remoteStageCount = [rS1, rS1Val, rS2, rS2Val, rS3, rS3Val].filter(Boolean).length;
      const localStageCount = [s1, s1Val, s2, s2Val, s3, s3Val].filter(Boolean).length;
      if (remoteStageCount > localStageCount) {
        s1 = rS1;
        s1Val = rS1Val;
        s2 = rS2;
        s2Val = rS2Val;
        s3 = rS3;
        s3Val = rS3Val;
        sourceLocation = `UNMERGED_REMOTE (${remoteRef} @ ${rRev})`;
        branchRev = rRev;
      } else if (remoteStageCount > 0) {
        sourceLocation = `${sourceLocation} + REMOTE_AVAILABLE (${remoteRef} @ ${rRev}, ${remoteStageCount} stage files, not preferred)`;
      }
    } else if (!s1 && !s1Val && remoteRef === 'origin/arena/deepai-squad1-mh01-04' && rRev) {
      sourceLocation = `QUARANTINED_LEGACY_REMOTE (${remoteRef} @ ${rRev})`;
      branchRev = rRev;
    }

    const step1State = s1Val?.status
      ? `${s1Val.status} (independent: ${s1Val.independent_acceptance || 'PENDING'})`
      : sourceLocation.startsWith('QUARANTINED')
      ? 'QUARANTINED_DRAFT_RECONCILE_NEEDED'
      : 'NOT_STARTED';

    const step2State = s2Val?.status
      ? `HELD_AT_STEP1_GATE (${s2Val.status}, unpromoted)`
      : s2
      ? 'HELD_AT_STEP1_GATE (draft)'
      : 'BLOCKED_STEP1_OPEN';

    const step3State = s3Val?.status
      ? `HELD_AT_STEP1_GATE (${s3Val.status})`
      : 'NOT_STARTED (BLOCKED_STEP1_AND_2)';

    return {
      id: ch.id,
      title: ch.title,
      squad: ch.squad,
      lane: laneMeta.lane,
      sourceLocation,
      branchRev,
      legacyCrosswalk: ch.legacy_id_crosswalk || [],
      legacyCrosswalkV2: ch.legacy_id_crosswalk_v2 || [],
      legacyJoinStatus: ch.legacy_join_status || 'UNKNOWN',
      legacyOurDataKeys: ch.legacy_our_data_keys || [],
      legacyMissingOurDataKeys: ch.legacy_missing_our_data_keys || [],
      syllabusRefs: ch.syllabus_refs || [],
      svgDrafts: ch.svg_draft_crosswalk || [],
      svgFiles: ch.svg_files || [],
      sourceDerivedTopics: ch.source_derived_topics || [],
      proposedGapCandidates: ch.proposed_gap_candidates || [],
      ocrOrCorpusBlockers: ch.ocr_or_corpus_blockers || [],
      step1: {
        state: step1State,
        independentAcceptance: s1Val?.independent_acceptance || 'PENDING',
        checksRun: s1Val?.checks_run || [],
        notSearched: s1Val?.not_searched || [],
        limits: s1Val?.limits || 'Producer Step 1 artifact not merged to arena/deepai-master-factory yet.',
        hasSourceMap: Boolean(s1),
      },
      step2: {
        state: step2State,
        independentAcceptance: s2Val?.independent_acceptance || 'PENDING',
        claimCount: s2Val?.claims ?? (Array.isArray(s2?.claims) ? s2.claims.length : 0),
        sha256: s2Val?.our_data_sha256 || null,
        limits: s2Val?.limits || 'Blocked until book-wide Step 1 + Owner TOC approval close.',
      },
      step3: {
        state: step3State,
        independentAcceptance: s3Val?.independent_acceptance || 'PENDING',
        hasCompleteData: Boolean(s3),
      },
    };
  });

  // Lane summary table
  const lanes = LANE_CONFIG.map((l) => {
    const laneChs = chapters.filter((c) => l.ids.includes(c.id));
    const step1ReadyCount = laneChs.filter((c) => c.step1.state.includes('RESULT_READY')).length;
    const step2DraftCount = laneChs.filter((c) => c.step2.claimCount > 0).length;
    return {
      lane: l.lane,
      chapters: l.chapters,
      trialModel: l.trialModel,
      reviewTarget: l.reviewTarget,
      remoteRef: l.remoteRef,
      remoteRev: remoteRevs[l.remoteRef] || 'none',
      disposition: l.remoteDisposition,
      step1ReadyCount,
      step2DraftCount,
      independentReview: 'PENDING',
    };
  });

  // Coordination events timeline (latest 25 saved coordination events)
  const eventsDir = path.join(REPO_ROOT, 'work/coordination-v1/data/events');
  let events: any[] = [];
  try {
    if (fs.existsSync(eventsDir)) {
      const files = fs.readdirSync(eventsDir).filter((f) => f.endsWith('.json'));
      const parsed = files
        .map((f) => readJsonSafe(path.join(eventsDir, f)))
        .filter((e) => e && e.time);
      parsed.sort((a, b) => String(b.time).localeCompare(String(a.time)));
      events = parsed.slice(0, 25).map((e) => ({
        id: String(e.id || '').slice(0, 8),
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

  return NextResponse.json({
    meta: {
      appName: 'THE FORGE - Modern History Evidence Workbench',
      branch: gitBranch,
      headRevision: gitHead,
      lastRefreshedUtc: refreshedUtc,
      step1GateStatus: 'STEP_1_OPEN | NO_BOOK_PASS | NO_DOWNSTREAM_PROMOTION',
      isAcceptedToc: Boolean(candidateSkeleton?.is_accepted_toc),
      skeletonAmendment: candidateSkeleton?.repair_amendment || null,
      h25Disposition: candidateSkeleton?.legacy_h25_disposition || null,
      dataOriginNote: 'Read-only live view from local factory files + fetched origin remote squad refs (SAVED_ARTIFACTS, NOT live token stream).',
      remoteRefs: remoteRevs,
    },
    counts: {
      modernPdfsTotal: rawFiles.length,
      textExtractableCount: sources.filter((s) => s.readability === 'TEXT_EXTRACTABLE').length,
      ocrPendingCount: sources.filter((s) => s.readability === 'OCR_NEEDED').length,
      encryptedCount: sources.filter((s) => s.readability === 'ENCRYPTED_AES128').length,
      mpGkPresentCount: 0,
      chaptersTotal: chapters.length,
      chaptersIndependentlyAccepted: 0,
      chaptersWithRemoteStep1Seed: chapters.filter((c) => c.step1.state.includes('RESULT_READY')).length,
      chaptersWithHeldStep2Draft: chapters.filter((c) => c.step2.claimCount > 0).length,
      legacyBackupFilesAcceptedByteLevel: backupRows.length,
    },
    sources,
    backupManifestV2: {
      manifestVersion: backupManifestV2?.manifest_version || 2,
      preservesV1: backupManifestV2?.preserves_v1_manifest || 'data/modern-history/our-data-backup/BACKUP-MANIFEST.json',
      rootCause: backupManifestV2?.root_cause_diagnosis || '',
      rows: backupRows,
    },
    chapters,
    lanes,
    events,
  });
}
