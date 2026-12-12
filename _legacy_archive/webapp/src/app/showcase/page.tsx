'use client';

import { useState, useEffect, useCallback } from 'react';
import Link from 'next/link';
import {
  FileText,
  CheckCircle2,
  Clock,
  AlertTriangle,
  ShieldAlert,
  Layers,
  GitBranch,
  ChevronDown,
  ChevronRight,
  Users,
  Activity,
  ArrowLeft,
  FileCode,
  Database,
  List,
} from 'lucide-react';
import { cn } from '@/lib/utils';
import { MH_SHOWCASE_DATA, type ChapterRecord, type TocChapterHierarchy } from '@/lib/mhShowcaseData';

interface ApiChapterStep1 {
  state: string;
  independentAcceptance: string;
  checksRun: string[];
  notSearched: string[];
  limits: string;
  hasSourceMap: boolean;
}
interface ApiChapterStep2 {
  state: string;
  independentAcceptance: string;
  claimCount: number;
  sha256: string | null;
  limits: string;
}
interface ApiChapterStep3 {
  state: string;
  independentAcceptance: string;
  hasCompleteData: boolean;
  limits?: string;
}
interface ApiChapter {
  id: string;
  title: string;
  squad: string;
  branch: string | null;
  commit_sha: string | null;
  step1_pushed: boolean;
  step2_pushed: boolean;
  step3_pushed: boolean;
  our_data_claims: number | null;
  independent_acceptance: string;
  step1: ApiChapterStep1;
  step2: ApiChapterStep2;
  step3: ApiChapterStep3;
  files: Record<string, { exists: boolean; json_ok: boolean; zero_dash_ok: boolean }>;
}

interface ApiPayload {
  meta: {
    appName: string;
    branch: string;
    headRevision: string;
    lastRefreshedUtc: string;
    step1GateStatus: string;
    isAcceptedToc: boolean;
    dataOriginNote: string;
    remoteRefs: Record<string, string | null>;
  };
  counts: {
    modernPdfsTotal: number;
    textExtractableCount: number;
    ocrPendingCount: number;
    encryptedCount: number;
    mpGkPresentCount: number;
    chaptersTotal: number;
    chaptersIndependentlyAccepted: number;
    chaptersWithRemoteStep1Seed: number;
    chaptersWithHeldStep2Draft: number;
    legacyBackupFilesAcceptedByteLevel: number;
  };
  sources: any[];
  chapters: ApiChapter[];
  lanes: any[];
  events: any[];
}

function getStateBadge(state: string): string {
  switch (state) {
    case 'PENDING':
      return 'bg-amber-100 text-amber-800 border border-amber-200';
    case 'NOT_PUSHED':
      return 'bg-gray-100 text-gray-600 border border-gray-200';
    default:
      return 'bg-gray-100 text-gray-600 border border-gray-200';
  }
}

function getBooleanBadge(value: boolean): string {
  return value
    ? 'bg-green-100 text-green-700 border border-green-200 text-xs font-medium px-2 py-0.5 rounded'
    : 'bg-gray-100 text-gray-500 border border-gray-200 text-xs font-medium px-2 py-0.5 rounded';
}

function getStepState(step1: boolean, step2: boolean, step3: boolean): string {
  if (step3) return 'RESULT_READY';
  if (step2) return 'HELD';
  if (step1) return 'PENDING';
  return 'NOT_STARTED';
}

function getStepStateBadge(state: string): string {
  switch (state) {
    case 'RESULT_READY':
      return 'bg-green-100 text-green-800 border border-green-200';
    case 'HELD':
      return 'bg-amber-100 text-amber-800 border border-amber-200';
    case 'PENDING':
      return 'bg-amber-50 text-amber-700 border border-amber-100';
    default:
      return 'bg-gray-100 text-gray-500 border border-gray-200';
  }
}

function formatSha(sha: string | null): string {
  if (!sha) return '-';
  return sha.slice(0, 8);
}

function formatClaims(claims: number | null): string {
  if (claims === null) return '-';
  return claims.toString();
}

export default function MhShowcasePage() {
  const [apiData, setApiData] = useState<ApiPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [expandedChapter, setExpandedChapter] = useState<string | null>(null);
  const [expandedStage, setExpandedStage] = useState<Record<string, boolean>>({});

  const staticData = MH_SHOWCASE_DATA;
  const tocHierarchies = staticData.toc_hierarchies;

  useEffect(() => {
    let cancelled = false;
    fetch('/api/modern-history')
      .then((r) => {
        if (!r.ok) throw new Error(`API returned ${r.status}`);
        return r.json();
      })
      .then((json: ApiPayload) => {
        if (!cancelled) {
          setApiData(json);
          setLoading(false);
        }
      })
      .catch((err) => {
        if (!cancelled) {
          setError(err.message);
          setLoading(false);
        }
      });
    return () => {
      cancelled = true;
    };
  }, []);

  const chapters = apiData?.chapters || staticData.chapters.map((c) => ({
    id: c.chapter_id,
    title: c.title,
    squad: c.squad,
    branch: c.branch,
    commit_sha: c.commit_sha,
    step1_pushed: c.step1_pushed,
    step2_pushed: c.step2_pushed,
    step3_pushed: c.step3_pushed,
    our_data_claims: c.our_data_claims,
    independent_acceptance: c.independent_acceptance,
    step1: {
      state: c.step1_pushed ? 'RESULT_READY' : 'NOT_STARTED',
      independentAcceptance: c.independent_acceptance,
      checksRun: [],
      notSearched: [],
      limits: c.step1_pushed ? '' : 'Producer Step 1 artifact not merged yet.',
      hasSourceMap: c.files['c1-source-map.json'].exists,
    },
    step2: {
      state: c.step2_pushed ? 'HELD' : 'NOT_STARTED',
      independentAcceptance: c.independent_acceptance,
      claimCount: c.our_data_claims ?? 0,
      sha256: null,
      limits: c.step2_pushed ? '' : 'Blocked until book-wide Step 1 + Owner TOC approval close.',
    },
    step3: {
      state: c.step3_pushed ? 'RESULT_READY' : 'NOT_STARTED',
      independentAcceptance: c.independent_acceptance,
      hasCompleteData: c.step3_pushed,
    },
    files: c.files,
  }));

  const toggleChapter = (id: string) => {
    setExpandedChapter(expandedChapter === id ? null : id);
  };

  const toggleStage = (chapterId: string, stage: string) => {
    setExpandedStage((prev) => {
      const key = `${chapterId}-${stage}`;
      const next = { ...prev };
      if (next[key]) delete next[key];
      else next[key] = true;
      return next;
    });
  };

  const isStageExpanded = (chapterId: string, stage: string) => {
    return Boolean(expandedStage[`${chapterId}-${stage}`]);
  };

  const toc = tocHierarchies[expandedChapter || ''];

  return (
    <div className="min-h-screen bg-parchment-50 text-ink-800 flex flex-col">
      <header className="bg-parchment-100 border-b border-parchment-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between gap-4">
            <div className="flex items-center gap-2">
              <Layers className="w-5 h-5 text-accent-blue" />
              <h1 className="text-xl font-bold text-ink-900">Modern History Stage-Evidence Showcase</h1>
            </div>
            <Link href="/" className="btn-ghost px-3 py-1 text-xs text-ink-600 hover:bg-parchment-200">
              <ArrowLeft className="w-3 h-3 mr-1" /> Back to Dashboard
            </Link>
          </div>
          <div className="mt-3 text-sm text-ink-600 space-y-1">
            <p className="font-medium text-ink-900">
              Read-only stage-evidence view backed by <code className="font-mono text-xs bg-parchment-200 px-1">MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.json</code>
            </p>
            <p>
              <strong>Gate:</strong> {staticData.current_gate} &nbsp;|&nbsp;
              <strong>Source:</strong> origin/arena/deepai-master-factory @ b6affc7f &nbsp;|&nbsp;
              <strong>Live API:</strong> /api/modern-history
            </p>
            {error && (
              <p className="text-xs text-crimson">Live API fetch failed: {error}. Showing static fallback data.</p>
            )}
            <p className="text-xs text-ink-500">
              No live token stream; saved artifacts only. Independent acceptance shown honestly as PENDING - no chapter independently accepted.
            </p>
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-7xl mx-auto px-4 py-6 space-y-8">
        {/* Live Animated Pipeline Tracker: Where We Are, Ownership, Done & Remaining */}
        <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
          <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
            <h2 className="text-lg font-bold text-ink-900 flex items-center gap-2">
              <span className="inline-block w-2.5 h-2.5 rounded-full bg-green-500 animate-ping" />
              <span>Live Factory Tracker: Where We Are & What Remains</span>
            </h2>
            <span className="text-xs font-mono px-2 py-1 rounded bg-amber-50 text-amber-800 border border-amber-200">
              Active Gate: STEP_1_OPEN
            </span>
          </div>

          {/* Animated Stage Progress Bars */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
            {[
              { label: 'Stage 1: Source Maps', done: staticData.totals.step1_pushed, total: 20, owner: 'Squads 1-5 + Chief2 OCR', color: 'bg-green-600', active: true },
              { label: 'Stage 2: Our Data', done: staticData.totals.step2_pushed, total: 20, owner: 'Squads 1, 2, 5 (3-4 HELD)', color: 'bg-blue-600', active: false },
              { label: 'Stage 3: Complete Data', done: staticData.totals.step3_pushed, total: 20, owner: 'Squad 1 (2-5 HELD)', color: 'bg-purple-600', active: false },
              { label: 'Independent QA', done: staticData.totals.independent_accepted, total: 20, owner: 'Researcher 2 (PENDING)', color: 'bg-amber-500', active: true },
            ].map((st) => {
              const pct = Math.round((st.done / st.total) * 100);
              return (
                <div key={st.label} className="p-3 rounded border border-parchment-200 bg-parchment-50">
                  <div className="flex items-center justify-between text-xs font-semibold text-ink-900">
                    <span className="flex items-center gap-1.5">
                      {st.active && <span className="w-2 h-2 rounded-full bg-amber-500 animate-pulse" />}
                      {st.label}
                    </span>
                    <span>{st.done}/{st.total}</span>
                  </div>
                  <div className="w-full h-2 bg-parchment-200 rounded-full overflow-hidden mt-2">
                    <div className={cn('h-full transition-all duration-700', st.color)} style={{ width: `${pct}%` }} />
                  </div>
                  <div className="text-[11px] text-ink-600 mt-1.5">{st.owner}</div>
                </div>
              );
            })}
          </div>

          {/* Done vs Active vs Remaining Ownership Strip */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
            <div className="p-3 rounded border border-green-200 bg-green-50">
              <div className="font-bold text-green-900 mb-1">Done (Pushed on origin)</div>
              <ul className="space-y-1 text-green-800 list-disc list-inside">
                <li>20/20 text-layer Step 1 maps (Squads 1-5)</li>
                <li>12/20 Step 2 our-data packets (Squads 1, 2, 5)</li>
                <li>4/20 Step 3 drafts (Squad 1 producer-side)</li>
                <li>72/72 JSON + zero-dash checks pass</li>
              </ul>
            </div>
            <div className="p-3 rounded border border-blue-200 bg-blue-50">
              <div className="font-bold text-blue-900 mb-1">Active / Owned Right Now</div>
              <ul className="space-y-1 text-blue-800 list-disc list-inside">
                <li>Grover 616p OCR Map: PUSHED (`ca30535b` on `arena/deepai-ocr-grover`)</li>
                <li>Chief2 (`deepai-avd`): NCERT Part 3 & 11 Slides OCR</li>
                <li>Researcher 2: Independent Step 1 review (0/20 accepted)</li>
                <li>Kilo + Chief1: /showcase live UI & SVGs</li>
              </ul>
            </div>
            <div className="p-3 rounded border border-amber-200 bg-amber-50">
              <div className="font-bold text-amber-900 mb-1">Remaining Before Step 2/3 Unlock</div>
              <ul className="space-y-1 text-amber-800 list-disc list-inside">
                <li>Complete OCR maps for 13 scan/garbled PDFs</li>
                <li>Researcher 2 non-author Step 1 acceptance</li>
                <li>Owner TOC approval on MH-01..20 skeleton</li>
                <li>MP GK corpus supply (currently missing)</li>
              </ul>
            </div>
          </div>
        </section>

        {/* Planned Stage Architecture & Criterion Questions (07-STAGE-CRITERIA-REGISTER.md) */}
        <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
          <h2 className="text-lg font-bold text-ink-900 mb-2 flex items-center gap-2">
            <Layers className="w-5 h-5 text-accent-blue" />
            Planned Stage-by-Stage Architecture: Inputs, Outputs, Validations & Criterion Questions
          </h2>
          <p className="text-xs text-ink-600 mb-4">
            Aligned with <code className="font-mono">07-STAGE-CRITERIA-REGISTER.md</code> (`e0cab448`), <code className="font-mono">cf4c724f</code>, and <code className="font-mono">R2-065/R2-074</code>. Review Ring: Lane 1 reviews Lane 5, Lane 2 reviews Lane 1, Lane 3 reviews Lane 2, Lane 4 reviews Lane 3, Lane 5 reviews Lane 4.
          </p>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
            <div className="p-4 rounded border border-green-200 bg-parchment-50 space-y-2">
              <div className="flex items-center justify-between">
                <span className="font-bold text-sm text-ink-900">Stage 1: Source Intake & TOC</span>
                <span className="px-2 py-0.5 rounded bg-amber-100 text-amber-900 font-semibold">OPEN (20/20 Text, Grover OCR Pushed)</span>
              </div>
              <p><strong>Planned Input:</strong> 25 Modern PDFs + MP GK + legacy crosswalk + `CANDIDATE-MH-TOC-SKELETON-01.json`.</p>
              <p><strong>Planned Output:</strong> `c1-source-map.json`, `step1-validation.json`, OCR `BOOK-MAP-*.md/json`.</p>
              <p><strong>Key Questions (`C1-01..C1-12`):</strong> Source identity tuple & SHA-256 (`C1-01`), edition check (`C1-02`), separate printed vs PDF sheet (`C1-04`), explicit blockers (`C1-07`), zero dash & no invented facts (`C1-12`).</p>
              <p><strong>Gate to Close:</strong> All OCR maps + cross-lane non-author review + Owner TOC sign-off.</p>
            </div>
            <div className="p-4 rounded border border-blue-200 bg-parchment-50 space-y-2">
              <div className="flex items-center justify-between">
                <span className="font-bold text-sm text-ink-900">Stage 2: Lossless Our Data</span>
                <span className="px-2 py-0.5 rounded bg-blue-100 text-blue-900 font-semibold">HELD (12/20 Pushed, 8/20 Held)</span>
              </div>
              <p><strong>Planned Input:</strong> Closed Step 1 source maps + approved TOC boundaries.</p>
              <p><strong>Planned Output:</strong> `our-data.json` (verbatim quotes, disputes, gaps), `step2-validation.json`, SHA-256 backup + scratch restore proof.</p>
              <p><strong>Key Questions (`C2-01..C2-12`):</strong> Stable claim IDs (`C2-01`), exact locator & read receipt (`C2-02/03`), preserved conflicts (`C2-07`), observed vs inferred (`C2-09`), `independent_acceptance: PENDING` (`C2-11`).</p>
              <p><strong>Gate to Close:</strong> Non-author Step 2 verification across all 20 chapters.</p>
            </div>
            <div className="p-4 rounded border border-purple-200 bg-parchment-50 space-y-2">
              <div className="flex items-center justify-between">
                <span className="font-bold text-sm text-ink-900">Stage 3: Complete Data & Teaching</span>
                <span className="px-2 py-0.5 rounded bg-purple-100 text-purple-900 font-semibold">HELD (4/20 Producer Drafts Only)</span>
              </div>
              <p><strong>Planned Input:</strong> Verified Step 2 `our-data.json` + `GPT-6 Luna` / `Claude Haiku 5.5` gap research + Strategic-Psychology POV + SVGs.</p>
              <p><strong>Planned Output:</strong> `complete-data.json`, `step3-validation.json`, static HTML/PDF reader, compact revision + separate exam companion.</p>
              <p><strong>Key Questions (`C3-01..C3-12`):</strong> Approved blueprint (`C3-01`), causal/mechanism clarity (`C3-02/03`), prose-to-claim map (`C3-06`), visual accessible text (`C3-07`), JS-disabled + print/a11y proof (`C3-08/09`), non-author acceptance (`C3-11/12`).</p>
              <p><strong>Gate to Close:</strong> Independent review + Owner final chapter acceptance.</p>
            </div>
          </div>
        </section>

        {/* Corpus Summary Section */}
        <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
          <h2 className="text-lg font-bold text-ink-900 mb-4 flex items-center gap-2">
            <FileText className="w-5 h-5 text-accent-blue" />
            25-Book Corpus Status
          </h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-ink-500 uppercase mb-1">Total PDFs</div>
              <div className="text-2xl font-bold text-ink-900">{staticData.source_corpus_summary.total_modern_pdfs}</div>
            </div>
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-sage uppercase mb-1">Text Extractable</div>
              <div className="text-2xl font-bold text-sage">{staticData.source_corpus_summary.by_status.TEXT_EXTRACTABLE}</div>
            </div>
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-accent-blue uppercase mb-1">OCR Needed</div>
              <div className="text-2xl font-bold text-accent-blue">{staticData.source_corpus_summary.by_status.SCAN_OR_WATERMARK_OCR_NEEDED}</div>
            </div>
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-crimson uppercase mb-1">Unreadable Error</div>
              <div className="text-2xl font-bold text-crimson">{staticData.source_corpus_summary.by_status.UNREADABLE_ERROR}</div>
            </div>
          </div>

          <div className="bg-amber-50 p-4 rounded border border-amber-100 mb-6">
            <h3 className="text-sm font-bold text-amber-800 mb-2 flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-amber-600" />
              MP GK Corpus Blocked
            </h3>
            <p className="text-sm text-amber-700">{staticData.source_corpus_summary.mp_gk_corpus}</p>
          </div>
        </section>

        {/* Chapter Status Table */}
        <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
          <h2 className="text-lg font-bold text-ink-900 mb-4 flex items-center gap-2">
            <Activity className="w-5 h-5 text-accent-blue" />
            Chapter Pipeline Status (MH-01 to MH-20)
          </h2>
          <p className="text-sm text-ink-600 mb-4">
            Independent acceptance is shown honestly as <span className="font-medium text-amber-800">PENDING</span> - no chapter has been independently accepted. Click a chapter to expand its topic hierarchy and stage inspector.
          </p>
          <div className="overflow-x-auto">
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="text-left text-ink-500 border-b border-parchment-200 sticky top-0 bg-white">
                  <th className="p-3 w-14">Chapter</th>
                  <th className="p-3 w-1/3">Title</th>
                  <th className="p-3 w-16">Squad</th>
                  <th className="p-3 w-24 text-center">Step 1</th>
                  <th className="p-3 w-24 text-center">Step 2</th>
                  <th className="p-3 w-24 text-center">Step 3</th>
                  <th className="p-3 w-20 text-center">Claims</th>
                  <th className="p-3 w-20 text-center">Independent Acceptance</th>
                  <th className="p-3 w-24">Branch / Commit</th>
                  <th className="p-3 w-10 text-center">Expand</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-parchment-100">
                {chapters.map((c) => {
                  const stepState = getStepState(c.step1_pushed, c.step2_pushed, c.step3_pushed);
                  const isExpanded = expandedChapter === c.id;
                  return (
                    <tr key={c.id} className="hover:bg-parchment-50 group border-b border-parchment-50 last:border-0">
                      <td className="p-3 font-mono text-xs font-bold">{c.id}</td>
                      <td className="p-3 text-xs max-w-[220px] truncate" title={c.title}>{c.title}</td>
                      <td className="p-3 text-xs">{c.squad}</td>
                      <td className="p-3 text-center">
                        <span className={getBooleanBadge(c.step1_pushed)}>
                          {c.step1_pushed ? 'PUSHED' : 'NOT_PUSHED'}
                        </span>
                      </td>
                      <td className="p-3 text-center">
                        <span className={getBooleanBadge(c.step2_pushed)}>
                          {c.step2_pushed ? 'PUSHED' : 'NOT_PUSHED'}
                        </span>
                      </td>
                      <td className="p-3 text-center">
                        <span className={getBooleanBadge(c.step3_pushed)}>
                          {c.step3_pushed ? 'PUSHED' : 'NOT_PUSHED'}
                        </span>
                      </td>
                      <td className="p-3 text-center font-mono text-xs">{formatClaims(c.our_data_claims)}</td>
                      <td className="p-3 text-center">
                        <span className={getStateBadge(c.independent_acceptance)}>
                          {c.independent_acceptance}
                        </span>
                      </td>
                      <td className="p-3 text-xs">
                        <div className="font-mono text-ink-500 truncate" title={c.branch || '-'}>
                          {c.branch || '-'}
                        </div>
                        <div className="font-mono text-xs text-ink-400">{formatSha(c.commit_sha)}</div>
                      </td>
                      <td className="p-3 text-center">
                        <button
                          onClick={() => toggleChapter(c.id)}
                          className="p-1.5 text-ink-500 hover:text-accent-blue transition-colors"
                          title={isExpanded ? 'Collapse' : 'Expand chapter'}
                        >
                          {isExpanded ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
                        </button>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </section>

        {/* Expanded Chapter Detail */}
        {expandedChapter && toc && (
          <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
            <div className="flex items-center justify-between mb-6">
              <div>
                <h2 className="text-lg font-bold text-ink-900 flex items-center gap-2">
                  <Database className="w-5 h-5 text-accent-blue" />
                  {toc.id}: {toc.title}
                </h2>
                <p className="text-sm text-ink-600 mt-1">
                  Squad: {toc.squad} &nbsp;|&nbsp; Status: {toc.progress_status} &nbsp;|&nbsp;
                  Progress: {'Source-derived topics + gap candidates + OCR/corpus blockers + SVG crosswalk'}
                </p>
              </div>
              <button
                onClick={() => setExpandedChapter(null)}
                className="btn-ghost px-3 py-1 text-xs text-ink-600 hover:bg-parchment-200"
              >
                <ArrowLeft className="w-3 h-3 mr-1" /> Collapse
              </button>
            </div>

            {/* Topic Hierarchy */}
            <div className="space-y-6">
              <div className="border-t border-parchment-200 pt-4">
                <h3 className="text-sm font-bold text-ink-700 mb-3 flex items-center gap-2">
                  <List className="w-4 h-4 text-accent-blue" />
                  Chapter Hierarchy: Topics, Headings & Subheadings
                </h3>

                {/* Source-Derived Topics */}
                <div className="space-y-3">
                  <h4 className="text-xs font-semibold text-ink-500 uppercase mb-2">Source-Derived Topics (from TOC Skeleton)</h4>
                  {toc.source_derived_topics.map((topic, i) => (
                    <div key={i} className="p-3 bg-parchment-50 rounded border border-parchment-200">
                      <div className="flex items-start gap-3">
                        <span className="text-xs font-mono text-accent-blue font-bold">T{i + 1}</span>
                        <div>
                          <p className="text-sm font-medium text-ink-900">{topic.heading}</p>
                          <p className="text-xs text-ink-500 mt-1">
                            Sources: {topic.sources.join('; ')}
                          </p>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Proposed Gap Candidates */}
                {toc.proposed_gap_candidates.length > 0 && (
                  <div className="space-y-3 mt-4 pt-4 border-t border-parchment-200">
                    <h4 className="text-xs font-semibold text-ink-500 uppercase mb-2">Proposed Gap Candidates</h4>
                    {toc.proposed_gap_candidates.map((gap, i) => (
                      <div key={i} className="p-3 bg-amber-50 rounded border border-amber-100">
                        <div className="flex items-start gap-3">
                          <span className="badge bg-amber-100 text-amber-800 text-[10px] font-bold">GAP</span>
                          <div>
                            <p className="text-sm font-medium text-ink-900">{gap.heading}</p>
                            <p className="text-xs text-ink-500 mt-1">{gap.requires}</p>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                )}

                {/* OCR / Corpus Blockers */}
                {toc.ocr_or_corpus_blockers.length > 0 && (
                  <div className="space-y-3 mt-4 pt-4 border-t border-parchment-200">
                    <h4 className="text-xs font-semibold text-ink-500 uppercase mb-2">OCR / Corpus Blockers</h4>
                    <ul className="space-y-1 text-xs text-crimson-700 list-disc list-inside">
                      {toc.ocr_or_corpus_blockers.map((b, i) => (
                        <li key={i}>{b}</li>
                      ))}
                    </ul>
                  </div>
                )}

                {/* SVG Crosswalk */}
                {toc.svg_draft_crosswalk.length > 0 && (
                  <div className="space-y-3 mt-4 pt-4 border-t border-parchment-200">
                    <h4 className="text-xs font-semibold text-ink-500 uppercase mb-2">SVG Draft Crosswalk</h4>
                    <ul className="space-y-1 text-xs text-ink-500 list-disc list-inside font-mono">
                      {toc.svg_draft_crosswalk.map((s, i) => (
                        <li key={i}>{s}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </div>

            {/* Stage Inspectors */}
            <div className="mt-8 border-t border-parchment-200 pt-6">
              <h3 className="text-sm font-bold text-ink-700 mb-4 flex items-center gap-2">
                <FileCode className="w-4 h-4 text-accent-blue" />
                Stage Results & Validation Inspector
              </h3>

              {/* Chapter data from static (has file exists flags) */}
              {(() => {
                const apiCh = apiData?.chapters.find((c) => c.id === toc.id);
                if (!apiCh) {
                  return <p className="text-xs text-ink-500">Loading live stage results from /api/modern-history...</p>;
                }
                return (
                  <div className="space-y-4">
                {/* Stage 1 */}
                <div
                  className={cn(
                    'p-4 rounded border',
                    isStageExpanded(toc.id, 'step1')
                      ? 'bg-blue-50 border-blue-200'
                      : 'bg-parchment-50 border-parchment-200'
                  )}
                >
                  <div className="flex items-center justify-between mb-3 cursor-pointer" onClick={() => toggleStage(toc.id, 'step1')}>
                    <div className="flex items-center gap-2">
                      <span className="text-xs font-mono font-bold text-blue-800">Stage 1 - Source Map & Validation</span>
                      <span className={getStepStateBadge(apiCh.step1.state)}>
                        {apiCh.step1.state}
                      </span>
                      <ChevronRight className={`w-3 h-3 transition-transform ${isStageExpanded(toc.id, 'step1') ? 'rotate-90' : ''}`} />
                    </div>
                    <span className="text-xs text-ink-500">{apiCh.step1.hasSourceMap ? 'Source map exists' : 'No source map'}</span>
                  </div>
                  {isStageExpanded(toc.id, 'step1') && (
                    <div className="mt-3 space-y-3 text-xs">
                      <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Status</span>
                          <span className="font-mono text-ink-800">{apiCh.step1.state}</span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Independent Acceptance</span>
                          <span className={cn('font-mono text-ink-800', getStateBadge(apiCh.step1.independentAcceptance))}>
                            {apiCh.step1.independentAcceptance}
                          </span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Checks Run</span>
                          <span className="font-mono text-ink-800">{apiCh.step1.checksRun.length}</span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Has Source Map</span>
                          <span className={getBooleanBadge(apiCh.step1.hasSourceMap)}>
                            {apiCh.step1.hasSourceMap ? 'YES' : 'NO'}
                          </span>
                        </div>
                      </div>
                      {apiCh.step1.limits && (
                        <div className="p-2 bg-amber-50 rounded border border-amber-100">
                          <span className="text-[10px] text-amber-800 uppercase block font-bold">Limits</span>
                          <p className="text-xs text-amber-700">{apiCh.step1.limits}</p>
                        </div>
                      )}
                      {apiCh.step1.notSearched.length > 0 && (
                        <div className="p-2 bg-gray-50 rounded border border-gray-100">
                          <span className="text-[10px] text-ink-500 uppercase block font-bold">Not Searched</span>
                          <ul className="text-xs text-ink-600 list-disc list-inside space-y-1">
                            {apiCh.step1.notSearched.map((n: string, i: number) => (
                              <li key={i}>{n}</li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </div>
                  )}
                </div>

                {/* Stage 2 */}
                <div
                  className={cn(
                    'p-4 rounded border',
                    isStageExpanded(toc.id, 'step2')
                      ? 'bg-amber-50 border-amber-200'
                      : 'bg-parchment-50 border-parchment-200'
                  )}
                >
                  <div className="flex items-center justify-between mb-3 cursor-pointer" onClick={() => toggleStage(toc.id, 'step2')}>
                    <div className="flex items-center gap-2">
                      <span className="text-xs font-mono font-bold text-amber-800">Stage 2 - Our Data Claims</span>
                      <span className={getStepStateBadge(apiCh.step2.state)}>
                        {apiCh.step2.state}
                      </span>
                      <ChevronRight className={`w-3 h-3 transition-transform ${isStageExpanded(toc.id, 'step2') ? 'rotate-90' : ''}`} />
                    </div>
                    <span className="text-xs text-ink-500">{apiCh.step2.claimCount} claims</span>
                  </div>
                  {isStageExpanded(toc.id, 'step2') && (
                    <div className="mt-3 space-y-3 text-xs">
                      <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Status</span>
                          <span className="font-mono text-ink-800">{apiCh.step2.state}</span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Claims</span>
                          <span className="font-mono text-ink-800">{apiCh.step2.claimCount}</span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">SHA-256</span>
                          <span className="font-mono text-ink-800">{apiCh.step2.sha256 || '-'}</span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Independent Acceptance</span>
                          <span className={cn('font-mono text-ink-800', getStateBadge(apiCh.step2.independentAcceptance))}>
                            {apiCh.step2.independentAcceptance}
                          </span>
                        </div>
                      </div>
                      {apiCh.step2.limits && (
                        <div className="p-2 bg-amber-50 rounded border border-amber-100">
                          <span className="text-[10px] text-amber-800 uppercase block font-bold">Limits</span>
                          <p className="text-xs text-amber-700">{apiCh.step2.limits}</p>
                        </div>
                      )}
                    </div>
                  )}
                </div>

                {/* Stage 3 */}
                <div
                  className={cn(
                    'p-4 rounded border',
                    isStageExpanded(toc.id, 'step3')
                      ? 'bg-emerald-50 border-emerald-200'
                      : 'bg-parchment-50 border-parchment-200'
                  )}
                >
                  <div className="flex items-center justify-between mb-3 cursor-pointer" onClick={() => toggleStage(toc.id, 'step3')}>
                    <div className="flex items-center gap-2">
                      <span className="text-xs font-mono font-bold text-emerald-800">Stage 3 - Complete Data</span>
                      <span className={getStepStateBadge(apiCh.step3.state)}>
                        {apiCh.step3.state}
                      </span>
                      <ChevronRight className={`w-3 h-3 transition-transform ${isStageExpanded(toc.id, 'step3') ? 'rotate-90' : ''}`} />
                    </div>
                    <span className="text-xs text-ink-500">{apiCh.step3.hasCompleteData ? 'Complete data exists' : 'No complete data'}</span>
                  </div>
                  {isStageExpanded(toc.id, 'step3') && (
                    <div className="mt-3 space-y-3 text-xs">
                      <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Status</span>
                          <span className="font-mono text-ink-800">{apiCh.step3.state}</span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Complete Data</span>
                          <span className={getBooleanBadge(apiCh.step3.hasCompleteData)}>
                            {apiCh.step3.hasCompleteData ? 'YES' : 'NO'}
                          </span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Independent Acceptance</span>
                          <span className={cn('font-mono text-ink-800', getStateBadge(apiCh.step3.independentAcceptance))}>
                            {apiCh.step3.independentAcceptance}
                          </span>
                        </div>
                        <div className="p-2 bg-white rounded border border-parchment-200">
                          <span className="text-[10px] text-ink-500 uppercase block">Promotable</span>
                          <span className="font-mono text-ink-500">NO</span>
                        </div>
                      </div>
                      {apiCh.step3.limits && (
                        <div className="p-2 bg-amber-50 rounded border border-amber-100">
                          <span className="text-[10px] text-amber-800 uppercase block font-bold">Limits</span>
                          <p className="text-xs text-amber-700">{apiCh.step3.limits}</p>
                        </div>
                      )}
                    </div>
                  )}
                </div>
                  </div>
                );
              })()}
            </div>
          </section>
        )}

        {/* Lane Summary */}
        <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
          <h2 className="text-lg font-bold text-ink-900 mb-4 flex items-center gap-2">
            <Users className="w-5 h-5 text-accent-blue" />
            Five-Lane Producer Summary
          </h2>
          <div className="overflow-x-auto">
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="text-left text-ink-500 border-b border-parchment-200">
                  <th className="p-3">Lane</th>
                  <th className="p-3 w-1/4">Chapters</th>
                  <th className="p-3 w-1/3">Trial Model</th>
                  <th className="p-3 w-1/4 text-center">Step 1 Ready</th>
                  <th className="p-3 w-1/4 text-center">Step 2 Drafts</th>
                  <th className="p-3 w-20 text-center">Independent Review</th>
                  <th className="p-3 w-1/3">Remote Disposition</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-parchment-100">
                {[
                  {
                    lane: 'Lane 1 (Squad 1)',
                    chapters: 'MH-01 to MH-04',
                    trialModel: 'DeepSeek V4.1 Flash 1017 (0 Theos UI trial)',
                    step1Ready: 4,
                    step2Draft: 4,
                    independentReview: 'PENDING',
                    disposition: 'UNMERGED_REMOTE_STEPS_1_TO_3_HELD_PENDING_REVIEW',
                  },
                  {
                    lane: 'Lane 2 (Squad 2)',
                    chapters: 'MH-05 to MH-08',
                    trialModel: 'Qwen 3.8 Flash (0 Theos text trial; OCR unverified)',
                    step1Ready: 4,
                    step2Draft: 4,
                    independentReview: 'PENDING',
                    disposition: 'UNMERGED_REMOTE_STEP1_AND_HELD_STEP2_PENDING_REVIEW',
                  },
                  {
                    lane: 'Lane 3 (Squad 3)',
                    chapters: 'MH-09 to MH-12',
                    trialModel: 'DeepSeek V4.1 Flash 1017 (0 Theos UI trial)',
                    step1Ready: 4,
                    step2Draft: 0,
                    independentReview: 'PENDING',
                    disposition: 'UNMERGED_REMOTE_STEP1_SEED',
                  },
                  {
                    lane: 'Lane 4 (Squad 4)',
                    chapters: 'MH-13 to MH-16',
                    trialModel: 'Qwen 3.8 Flash (0 Theos text trial; OCR unverified)',
                    step1Ready: 4,
                    step2Draft: 0,
                    independentReview: 'PENDING',
                    disposition: 'UNMERGED_REMOTE_STEP1_PARTIAL',
                  },
                  {
                    lane: 'Lane 5 (Squad 5)',
                    chapters: 'MH-17 to MH-20',
                    trialModel: 'DeepSeek V4.1 Flash 1017 (0 Theos UI trial)',
                    step1Ready: 4,
                    step2Draft: 4,
                    independentReview: 'PENDING',
                    disposition: 'UNMERGED_REMOTE_STEP1_AND_HELD_STEP2_DRAFT',
                  },
                ].map((lane, i) => (
                  <tr key={i} className="hover:bg-parchment-50">
                    <td className="p-3 font-mono text-xs font-bold">{lane.lane}</td>
                    <td className="p-3 text-xs">{lane.chapters}</td>
                    <td className="p-3 text-xs">{lane.trialModel}</td>
                    <td className="p-3 text-center">{lane.step1Ready}</td>
                    <td className="p-3 text-center">{lane.step2Draft}</td>
                    <td className="p-3 text-center">
                      <span className={getStateBadge(lane.independentReview)}>{lane.independentReview}</span>
                    </td>
                    <td className="p-3 text-xs text-ink-500">{lane.disposition}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        {/* Totals Panel */}
        <section className="bg-parchment-100 border border-parchment-200 rounded-lg p-6">
          <h2 className="text-lg font-bold text-ink-900 mb-4">Pipeline Totals</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">
            <div className="bg-white p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-ink-500 uppercase mb-1">Step 1 Pushed</div>
              <div className="text-2xl font-bold text-sage">{staticData.totals.step1_pushed}</div>
            </div>
            <div className="bg-white p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-ink-500 uppercase mb-1">Step 2 Pushed</div>
              <div className="text-2xl font-bold text-sage">{staticData.totals.step2_pushed}</div>
            </div>
            <div className="bg-white p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-ink-500 uppercase mb-1">Step 3 Pushed</div>
              <div className="text-2xl font-bold text-sage">{staticData.totals.step3_pushed}</div>
            </div>
            <div className="bg-white p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-crimson uppercase mb-1">Independently Accepted</div>
              <div className="text-2xl font-bold text-crimson">{staticData.totals.independent_accepted}</div>
            </div>
          </div>
          <div className="mt-4 p-3 bg-parchment-200 rounded border border-parchment-300">
            <p className="text-xs text-ink-600">
              <strong>JSON files checked:</strong> {staticData.totals.json_files_checked} &nbsp;|&nbsp;
              <strong>Valid:</strong> {staticData.totals.json_files_valid} &nbsp;|&nbsp;
              <strong>Zero-dash valid:</strong> {staticData.totals.zero_dash_files_valid}
            </p>
            <p className="text-xs text-ink-600 mt-1">
              <strong>Kilo visual branch:</strong> {staticData.kilo_visual_branch.branch} @ {staticData.kilo_visual_branch.commit_sha.slice(0,8)}
            </p>
            <p className="text-xs text-ink-600 mt-1">
              <strong>Lane 5 alternate:</strong> {staticData.lane5_alternate_branch.branch} @ {staticData.lane5_alternate_branch.commit_sha.slice(0,8)}
            </p>
          </div>
        </section>
      </main>
    </div>
  );
}
