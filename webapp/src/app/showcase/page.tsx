'use client';

import { useCallback, useEffect, useMemo, useState } from 'react';
import Link from 'next/link';
import {
  Activity,
  AlertTriangle,
  ArrowLeft,
  CheckCircle2,
  ChevronRight,
  Clock,
  Database,
  FileCode,
  FileText,
  GitBranch,
  Layers,
  RefreshCw,
  ShieldAlert,
  ShieldCheck,
  Users,
  X,
} from 'lucide-react';
import { cn } from '@/lib/utils';

type AnyRecord = Record<string, any>;

interface ApiPayload {
  meta: AnyRecord;
  counts: AnyRecord;
  sources: AnyRecord[];
  backupManifestV2: AnyRecord;
  chapters: AnyRecord[];
  lanes: AnyRecord[];
  events: AnyRecord[];
}

interface ArtifactPayload {
  chapter: string | null;
  stage: number | null;
  artifact: string | null;
  path: string | null;
  sha256: string | null;
  bytes: number | null;
  parse_state: string;
  error_code: string | null;
  content: string | null;
  truncated: boolean;
}

const STAGE_PIPELINE = [
  { id: 'S1', label: 'Stage 1', name: 'Source Maps & OCR', key: 'stage1' },
  { id: 'S2', label: 'Stage 2', name: 'OurData', key: 'stage2' },
  { id: 'S3A', label: 'Stage 3A', name: 'CompleteData', key: 'stage3a' },
  { id: 'S3B', label: 'Stage 3B', name: 'Teaching Text', key: 'stage3b' },
  { id: 'S4', label: 'Stage 4', name: 'Blueprint', key: 'stage4' },
  { id: 'S5', label: 'Stage 5', name: 'Assets/Pilot', key: 'stage5' },
  { id: 'S6', label: 'Stage 6', name: 'Release', key: 'stage6' },
] as const;

const ARTIFACT_OPTIONS = [
  { value: 'source-map', label: 'Step 1 source map', stage: 1 },
  { value: 'step1-validation', label: 'Step 1 validation', stage: 1 },
  { value: 'our-data', label: 'Step 2 OurData', stage: 2 },
  { value: 'step2-validation', label: 'Step 2 validation', stage: 2 },
  { value: 'complete-data', label: 'Step 3 complete data', stage: 3 },
  { value: 'step3-validation', label: 'Step 3 validation', stage: 3 },
] as const;

function shortSha(value: unknown): string {
  if (typeof value !== 'string' || !value) return '-';
  return value.slice(0, 12);
}

function statusTone(state: string): string {
  const s = String(state || '').toUpperCase();
  if (s.includes('RESULT_READY')) return 'bg-amber-100 text-amber-900 border-amber-200';
  if (s.includes('HELD')) return 'bg-orange-100 text-orange-900 border-orange-200';
  if (s.includes('PENDING')) return 'bg-slate-100 text-slate-700 border-slate-200';
  if (s.includes('BLOCKED') || s.includes('MISSING') || s.includes('QUARANTINED')) return 'bg-rose-100 text-rose-800 border-rose-200';
  if (s.includes('PASS') || s.includes('TEXT_EXTRACTABLE')) return 'bg-blue-100 text-blue-800 border-blue-200';
  return 'bg-slate-100 text-slate-700 border-slate-200';
}

function boolTone(value: boolean): string {
  return value
    ? 'bg-blue-100 text-blue-800 border-blue-200'
    : 'bg-slate-100 text-slate-600 border-slate-200';
}

function StatCard({
  label,
  value,
  detail,
  tone = 'text-ink-900',
}: {
  label: string;
  value: string | number;
  detail: string;
  tone?: string;
}) {
  return (
    <div className="bg-white border border-parchment-200 rounded-lg p-4 shadow-sm">
      <div className="text-[11px] font-semibold uppercase tracking-wide text-ink-500">{label}</div>
      <div className={cn('text-2xl font-bold mt-1', tone)}>{value}</div>
      <div className="text-xs text-ink-600 mt-1">{detail}</div>
    </div>
  );
}

function StageCard({
  title,
  status,
  count,
  input,
  processing,
  output,
  validation,
}: {
  title: string;
  status: string;
  count: string;
  input: string;
  processing: string;
  output: string;
  validation: string;
}) {
  return (
    <div className="bg-white border border-parchment-200 rounded-lg p-4 shadow-sm">
      <div className="flex items-start justify-between gap-3">
        <div>
          <h3 className="text-sm font-bold text-ink-900">{title}</h3>
          <p className="text-xs text-ink-500 mt-0.5">{count}</p>
        </div>
        <span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px] font-medium', statusTone(status))}>
          {status}
        </span>
      </div>
      <dl className="mt-3 space-y-2 text-xs">
        <div>
          <dt className="font-semibold text-ink-700">Input</dt>
          <dd className="text-ink-600">{input}</dd>
        </div>
        <div>
          <dt className="font-semibold text-ink-700">Processing</dt>
          <dd className="text-ink-600">{processing}</dd>
        </div>
        <div>
          <dt className="font-semibold text-ink-700">Output</dt>
          <dd className="text-ink-600">{output}</dd>
        </div>
        <div>
          <dt className="font-semibold text-ink-700">Validation</dt>
          <dd className="text-ink-600">{validation}</dd>
        </div>
      </dl>
    </div>
  );
}

function DrawerSection({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="bg-white border border-parchment-200 rounded-lg p-4">
      <h4 className="text-xs font-bold uppercase tracking-wide text-ink-600 mb-3">{title}</h4>
      {children}
    </section>
  );
}

export default function ShowcasePage() {
  const [data, setData] = useState<ApiPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [selectedChapterId, setSelectedChapterId] = useState<string | null>(null);
  const [selectedArtifact, setSelectedArtifact] = useState<string>('source-map');
  const [artifact, setArtifact] = useState<ArtifactPayload | null>(null);
  const [artifactLoading, setArtifactLoading] = useState(false);
  const [artifactError, setArtifactError] = useState<string | null>(null);
  const [runLogs, setRunLogs] = useState<AnyRecord | null>(null);
  const [parsedSourceMap, setParsedSourceMap] = useState<AnyRecord | null>(null);

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const [mainRes, logsRes] = await Promise.all([
        fetch('/api/modern-history', { cache: 'no-store' }),
        fetch('/api/modern-history/run-logs', { cache: 'no-store' }),
      ]);
      if (!mainRes.ok) throw new Error(`Modern History API HTTP ${mainRes.status}`);
      const json = (await mainRes.json()) as ApiPayload;
      setData(json);
      if (logsRes.ok) {
        setRunLogs(await logsRes.json());
      } else {
        setRunLogs(null);
      }
    } catch (e: any) {
      setError(e?.message || 'Failed to load Modern History evidence.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  const chapters = data?.chapters || [];
  const selectedChapter = useMemo(
    () => chapters.find((c) => c.id === selectedChapterId) || null,
    [chapters, selectedChapterId]
  );
  const selectedLane = useMemo(() => {
    if (!selectedChapter || !Array.isArray(data?.lanes)) return null;
    return data!.lanes.find((l: AnyRecord) => Array.isArray(l.chapters) && l.chapters.includes(selectedChapter.id)) || null;
  }, [selectedChapter, data]);

  useEffect(() => {
    if (!selectedChapter) {
      setArtifact(null);
      setArtifactError(null);
      setParsedSourceMap(null);
      return;
    }
    const chapterId = selectedChapter.id;
    const option = ARTIFACT_OPTIONS.find((a) => a.value === selectedArtifact) || ARTIFACT_OPTIONS[0];
    let cancelled = false;
    async function loadArtifact() {
      setArtifactLoading(true);
      setArtifactError(null);
      try {
        const qs = new URLSearchParams({
          chapter: chapterId,
          stage: String(option.stage),
          artifact: option.value,
        });
        const res = await fetch(`/api/modern-history/artifact?${qs.toString()}`, { cache: 'no-store' });
        const json = (await res.json()) as ArtifactPayload;
        if (!cancelled) {
          setArtifact(json);
          if (option.value === 'source-map' && json.parse_state === 'OK' && json.content) {
            try { setParsedSourceMap(JSON.parse(json.content)); } catch { setParsedSourceMap(null); }
          } else if (option.value === 'source-map') {
            setParsedSourceMap(null);
          }
        }
      } catch (e: any) {
        if (!cancelled) setArtifactError(e?.message || 'Failed to load artifact.');
      } finally {
        if (!cancelled) setArtifactLoading(false);
      }
    }
    loadArtifact();
    return () => {
      cancelled = true;
    };
  }, [selectedChapter, selectedArtifact]);

  const counts = data?.counts || {};
  const step1 = Number(counts.chaptersWithRemoteStep1Seed || 0);
  const step2 = Number(counts.chaptersWithHeldStep2Draft || 0);
  const step3 = chapters.filter((c) => Boolean(c?.step3?.hasCompleteData)).length;
  const accepted = Number(counts.chaptersIndependentlyAccepted || 0);
  const total = Number(counts.chaptersTotal || 20);
  const sources = data?.sources || [];
  const mpGkMissing = sources.some((s) => String(s.sourceId) === 'SRC-MPGK-MISSING');

  const pipelineStatus = (key: string): { status: string; count: string } => {
    if (key === 'stage1') return { status: step1 === total ? 'RESULT_READY' : 'IN_PROGRESS', count: `${step1}/${total} chapters have Step 1 evidence` };
    if (key === 'stage2') return { status: step2 > 0 ? 'HELD' : 'PENDING', count: `${step2}/${total} chapters have held Step 2 drafts` };
    if (key === 'stage3a') return { status: step3 > 0 ? 'HELD' : 'PENDING', count: `${step3}/${total} chapters have complete-data artifacts` };
    if (key === 'stage3b') return { status: 'PENDING', count: `0/${total} teaching-text promotions` };
    if (key === 'stage4') return { status: 'PENDING', count: `0/${total} blueprint promotions` };
    if (key === 'stage5') return { status: 'PENDING', count: `0/${total} asset/pilot promotions` };
    return { status: 'PENDING', count: `0/${total} release-ready chapters` };
  };

  return (
    <div className="min-h-screen bg-parchment-50 text-ink-900">
      <header className="bg-white border-b border-parchment-200 sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 py-4 flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <Link href="/" className="inline-flex items-center gap-1.5 text-xs font-medium text-ink-600 hover:text-ink-900 px-2.5 py-1.5 rounded-md bg-parchment-100 border border-parchment-200">
              <ArrowLeft className="w-3.5 h-3.5" /> Forge Home
            </Link>
            <div>
              <p className="text-[11px] uppercase tracking-wide text-ink-500 font-semibold">MPPSC Modern History Book Factory</p>
              <h1 className="text-xl font-bold text-ink-900">Owner Showcase</h1>
              <p className="text-xs text-ink-500">
                {data ? `Branch: ${data.meta.branch} | HEAD: ${data.meta.headRevision} | Refreshed: ${String(data.meta.lastRefreshedUtc || '').replace('T', ' ').replace('Z', ' UTC')}` : 'Loading read-only factory evidence...'}
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <Link href="/subject/history/modern/artifacts" className="px-3 py-1.5 rounded-md text-xs font-semibold bg-parchment-100 border border-parchment-200 hover:bg-parchment-200">
              Artifact Drilldown
            </Link>
            <button onClick={load} disabled={loading} className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold bg-ink-900 text-white hover:bg-ink-800 disabled:opacity-50">
              <RefreshCw className={cn('w-3.5 h-3.5', loading && 'animate-spin')} /> Refresh
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 py-6 space-y-6">
        {error && (
          <div className="p-4 rounded-lg bg-rose-50 border border-rose-200 text-rose-800 text-sm flex items-start gap-2">
            <AlertTriangle className="w-4 h-4 mt-0.5 shrink-0" />
            <div>Error loading read-only evidence: {error}</div>
          </div>
        )}

        <section className="bg-white border border-parchment-200 rounded-lg p-4 shadow-sm">
          <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
            <div>
              <h2 className="text-sm font-bold text-ink-900">077 Pipeline Stages</h2>
              <p className="text-xs text-ink-500">Read-only factory status. Counts below are derived from saved artifacts and remote refs visible to the API.</p>
            </div>
            <div className="text-xs text-ink-600 bg-parchment-100 border border-parchment-200 rounded px-2 py-1">
              Gate: {String(data?.meta?.step1GateStatus || 'STEP_1_OPEN | NO_BOOK_PASS | NO_DOWNSTREAM_PROMOTION')}
            </div>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-7 gap-2">
            {STAGE_PIPELINE.map((stage, idx) => {
              const st = pipelineStatus(stage.key);
              return (
                <div key={stage.id} className="relative bg-parchment-50 border border-parchment-200 rounded-md p-3">
                  <div className="text-[10px] font-bold uppercase tracking-wide text-ink-500">{stage.label}</div>
                  <div className="text-xs font-semibold text-ink-900 mt-1 leading-snug">{stage.name}</div>
                  <div className={cn('inline-flex mt-2 px-2 py-0.5 rounded border text-[10px] font-medium', statusTone(st.status))}>{st.status}</div>
                  <div className="text-[11px] text-ink-600 mt-2 leading-snug">{st.count}</div>
                  {idx < STAGE_PIPELINE.length - 1 && <ChevronRight className="hidden lg:block absolute -right-2 top-1/2 -translate-y-1/2 w-4 h-4 text-parchment-400" />}
                </div>
              );
            })}
          </div>
          <div className="mt-4 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
            <div className="bg-blue-50 border border-blue-100 rounded p-3"><span className="font-semibold text-blue-900">Step 1 text-layer:</span> <span className="font-mono">{step1}/{total}</span></div>
            <div className="bg-amber-50 border border-amber-100 rounded p-3"><span className="font-semibold text-amber-900">Step 2 held:</span> <span className="font-mono">{step2}/{total}</span></div>
            <div className="bg-orange-50 border border-orange-100 rounded p-3"><span className="font-semibold text-orange-900">Step 3 held:</span> <span className="font-mono">{step3}/{total}</span></div>
            <div className="bg-slate-100 border border-slate-200 rounded p-3"><span className="font-semibold text-slate-900">Independently accepted:</span> <span className="font-mono">{accepted}/{total} PENDING</span></div>
          </div>
        </section>

        <section className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <StatCard label="Chapter Scope" value={`${total}/20`} detail="Candidate MH-01 to MH-20 in skeleton; TOC not independently accepted." />
          <StatCard label="Source Corpus" value={`${counts.modernPdfsTotal ?? 25} PDFs`} detail={`${counts.textExtractableCount ?? 0} text-extractable, ${counts.ocrPendingCount ?? 0} OCR/watermark needed, ${counts.encryptedCount ?? 0} unreadable.`} />
          <StatCard label="MP GK Corpus" value={mpGkMissing || Number(counts.mpGkPresentCount || 0) === 0 ? 'MISSING' : 'PRESENT'} detail="history/resource/mp_gk/ is absent from repo and git evidence." tone={mpGkMissing ? 'text-crimson' : 'text-ink-900'} />
          <StatCard label="Run Logs" value={Number(runLogs?.meta?.returned || 0)} detail={`Read-only coordination events returned; ${Number(runLogs?.meta?.totalEventsOnDisk || data?.events?.length || 0)} visible on disk/API sample.`} />
        </section>

        <section>
          <div className="flex items-center gap-2 mb-3">
            <Layers className="w-4 h-4 text-ink-700" />
            <h2 className="text-sm font-bold text-ink-900">Per-Stage Input / Processing / Output / Validation</h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
            <StageCard
              title="Stage 1: Source Maps & OCR"
              status={step1 === total ? 'RESULT_READY' : 'IN_PROGRESS'}
              count={`${step1}/${total} Step 1 evidence`}
              input="25 modern PDFs, candidate skeleton, chapter scopes, and OCR/watermark readability checks."
              processing="Extract source-grounded topics, headings, blockers, and validation reports per MH chapter."
              output="c1-source-map.json and step1-validation.json artifacts for chapters with saved evidence."
              validation={`Remote Step 1 evidence present for ${step1}/${total}; independent acceptance ${accepted}/${total} PENDING.`}
            />
            <StageCard
              title="Stage 2: OurData"
              status={step2 > 0 ? 'HELD' : 'PENDING'}
              count={`${step2}/${total} held drafts`}
              input="Stage 1 source maps, legacy backup joins, and accepted TOC constraints."
              processing="Build chapter OurData claims and validation records without promotion past gate."
              output="our-data.json and step2-validation.json where drafts exist."
              validation={`Held Step 2 drafts: ${step2}/${total}. No downstream promotion before independent Step 1 acceptance.`}
            />
            <StageCard
              title="Stage 3A: CompleteData"
              status={step3 > 0 ? 'HELD' : 'PENDING'}
              count={`${step3}/${total} complete-data artifacts`}
              input="Accepted Step 2 OurData and source-map evidence."
              processing="Assemble complete chapter data payloads for review."
              output="complete-data.json and step3-validation.json where present."
              validation={`Complete-data artifacts detected: ${step3}/${total}. Independent acceptance remains ${accepted}/${total} PENDING.`}
            />
            <StageCard
              title="Stage 3B: Teaching Text"
              status="PENDING"
              count={`0/${total} promoted`}
              input="Accepted CompleteData, blueprint constraints, and pedagogy rules."
              processing="Draft teaching text with zero-dash and evidence constraints."
              output="No promoted teaching-text artifacts counted on this dashboard."
              validation="Blocked by upstream acceptance gates; no fake promotion shown."
            />
            <StageCard
              title="Stage 4: Blueprint"
              status="PENDING"
              count={`0/${total} promoted`}
              input="Accepted teaching text and chapter structure decisions."
              processing="Create print/static layout blueprint for book pages."
              output="No blueprint promotion counted on this dashboard."
              validation="Not started for release; awaiting upstream accepted artifacts."
            />
            <StageCard
              title="Stage 5: Assets/Pilot"
              status="PENDING"
              count={`0/${total} promoted`}
              input="Approved blueprint and vetted static visual assets."
              processing="Prepare print-safe static assets and pilot pages."
              output="No pilot assets promoted on this dashboard."
              validation="No release assets are marked accepted."
            />
            <StageCard
              title="Stage 6: Release"
              status="PENDING"
              count={`0/${total} release-ready`}
              input="Independently accepted chapter packages, QA, and print proof."
              processing="Final release packaging and owner signoff."
              output="No chapters release-ready."
              validation={`Independent acceptance is ${accepted}/${total} PENDING. Release remains blocked.`}
            />
          </div>
        </section>

        <section className="bg-white border border-parchment-200 rounded-lg shadow-sm overflow-hidden">
          <div className="px-4 py-3 border-b border-parchment-200 flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 className="text-sm font-bold text-ink-900 flex items-center gap-2"><Database className="w-4 h-4" /> Chapter Explorer (MH-01 to MH-20)</h2>
              <p className="text-xs text-ink-500">Click a chapter to inspect TOC, stage deliverables, validation, and ownership. Read-only evidence only.</p>
            </div>
            <div className="text-[11px] text-ink-500 bg-parchment-100 border border-parchment-200 rounded px-2 py-1">
              0/20 independently accepted. No chapter is marked ACCEPTED.
            </div>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-sm min-w-[980px]">
              <thead className="bg-parchment-100 text-ink-600 text-xs uppercase tracking-wide">
                <tr>
                  <th className="text-left px-4 py-3">Chapter</th>
                  <th className="text-left px-4 py-3">Squad / Owner</th>
                  <th className="text-left px-4 py-3">Branch / Rev</th>
                  <th className="text-left px-4 py-3">Step 1</th>
                  <th className="text-left px-4 py-3">Step 2</th>
                  <th className="text-left px-4 py-3">Step 3</th>
                  <th className="text-left px-4 py-3">Independent</th>
                  <th className="text-left px-4 py-3">Inspect</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-parchment-100">
                {chapters.map((ch) => {
                  const selected = selectedChapterId === ch.id;
                  const s1 = String(ch?.step1?.state || 'PENDING');
                  const s2 = String(ch?.step2?.state || 'PENDING');
                  const s3 = String(ch?.step3?.state || 'PENDING');
                  const acc = String(ch?.step1?.independentAcceptance || 'PENDING');
                  return (
                    <tr key={ch.id} className={cn('hover:bg-parchment-50/60', selected && 'bg-parchment-50')}>
                      <td className="px-4 py-3">
                        <div className="font-mono font-bold text-ink-900">{ch.id}</div>
                        <div className="text-xs text-ink-600 max-w-[280px]">{ch.title}</div>
                      </td>
                      <td className="px-4 py-3 text-xs text-ink-700">
                        <div className="font-semibold">{ch.squad || '-'}</div>
                        <div className="text-ink-500">{ch.lane || ''}</div>
                      </td>
                      <td className="px-4 py-3 text-xs text-ink-600">
                        <div className="max-w-[220px] truncate" title={String(ch?.sourceLocation || '')}>{String(ch?.sourceLocation || '-')}</div>
                        <div className="font-mono text-[11px]">{shortSha(ch?.branchRev)}</div>
                      </td>
                      <td className="px-4 py-3"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(s1))}>{s1}</span></td>
                      <td className="px-4 py-3"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(s2))}>{s2}</span></td>
                      <td className="px-4 py-3"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(s3))}>{s3}</span></td>
                      <td className="px-4 py-3"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(acc))}>{acc}</span></td>
                      <td className="px-4 py-3">
                        <button
                          onClick={() => { setSelectedChapterId(ch.id); setSelectedArtifact('source-map'); }}
                          className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-md text-xs font-semibold bg-white border border-parchment-300 hover:bg-parchment-100"
                        >
                          Open <ChevronRight className="w-3.5 h-3.5" />
                        </button>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </section>

        <section className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <div className="bg-white border border-parchment-200 rounded-lg p-4 shadow-sm">
            <h3 className="text-sm font-bold text-ink-900 flex items-center gap-2"><ShieldCheck className="w-4 h-4" /> Validation / Quality Gates</h3>
            <div className="mt-3 space-y-2 text-xs text-ink-700">
              <div className="flex justify-between gap-3 border-b border-parchment-100 pb-2"><span>JSON parse validity (API payload)</span><span className={cn('px-2 py-0.5 rounded border', boolTone(!error && !!data))}>{!error && !!data ? 'PASS' : 'FAIL'}</span></div>
              <div className="flex justify-between gap-3 border-b border-parchment-100 pb-2"><span>Zero em/en dash in generated UI files</span><span className="px-2 py-0.5 rounded border bg-slate-100 text-slate-700 border-slate-200">CHECKED AT BUILD</span></div>
              <div className="flex justify-between gap-3 border-b border-parchment-100 pb-2"><span>Independent chapter acceptance</span><span className={cn('px-2 py-0.5 rounded border', statusTone('PENDING'))}>{accepted}/{total} PENDING</span></div>
              <div className="flex justify-between gap-3 border-b border-parchment-100 pb-2"><span>Raw copyrighted dump exposure</span><span className="px-2 py-0.5 rounded border bg-blue-100 text-blue-800 border-blue-200">NOT EXPOSED</span></div>
              <div className="flex justify-between gap-3"><span>Step 1 gate status</span><span className="text-right font-mono text-[11px] text-ink-600">{String(data?.meta?.step1GateStatus || 'STEP_1_OPEN')}</span></div>
            </div>
          </div>
          <div className="bg-white border border-parchment-200 rounded-lg p-4 shadow-sm">
            <h3 className="text-sm font-bold text-ink-900 flex items-center gap-2"><Activity className="w-4 h-4" /> Recent Run / Coordination Log</h3>
            <p className="text-xs text-ink-500 mt-1">Read-only snapshot from /api/modern-history/run-logs. Not a live token stream.</p>
            <div className="mt-3 space-y-2 max-h-56 overflow-auto pr-1">
              {(Array.isArray(runLogs?.events) ? runLogs.events : data?.events || []).slice(0, 8).map((ev: AnyRecord, i: number) => (
                <div key={String(ev.id || i)} className="text-xs border border-parchment-100 rounded p-2 bg-parchment-50/50">
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-semibold text-ink-800">{String(ev.actor || 'unknown')}</span>
                    <span className="text-[11px] text-ink-500 font-mono">{String(ev.time || '').replace('T', ' ').replace('Z', '')}</span>
                  </div>
                  <div className="text-ink-600 mt-0.5">{String(ev.kind || 'EVENT')}: {String(ev.summary || '')}</div>
                </div>
              ))}
              {!((runLogs?.events || data?.events || []).length) && <div className="text-xs text-ink-500">No events available.</div>}
            </div>
          </div>
        </section>
      </main>

      {selectedChapter && (
        <div className="fixed inset-0 z-40">
          <button aria-label="Close chapter drawer" className="absolute inset-0 bg-black/20" onClick={() => setSelectedChapterId(null)} />
          <aside className="absolute right-0 top-0 h-full w-full max-w-3xl bg-parchment-50 border-l border-parchment-300 shadow-2xl overflow-y-auto">
            <div className="sticky top-0 z-10 bg-white border-b border-parchment-200 px-4 py-3 flex items-start justify-between gap-3">
              <div>
                <div className="text-[11px] uppercase tracking-wide text-ink-500 font-semibold">Chapter Drilldown</div>
                <h3 className="text-lg font-bold text-ink-900 font-mono">{selectedChapter.id}</h3>
                <p className="text-sm text-ink-600">{selectedChapter.title}</p>
              </div>
              <button onClick={() => setSelectedChapterId(null)} className="p-2 rounded-md border border-parchment-200 hover:bg-parchment-100" aria-label="Close">
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="p-4 space-y-4">
              <DrawerSection title="AI / Squad / Branch / Exact Status">
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
                  <div><div className="text-ink-500">AI / Trial model</div><div className="font-semibold text-ink-900">{String(selectedLane?.trialModel || 'Unknown')}</div></div>
                  <div><div className="text-ink-500">Review target</div><div className="font-semibold text-ink-900">{String(selectedLane?.reviewTarget || '-')}</div></div>
                  <div><div className="text-ink-500">Squad / Owner</div><div className="font-semibold text-ink-900">{selectedChapter.squad || '-'} ({selectedChapter.lane || '-'})</div></div>
                  <div><div className="text-ink-500">Branch / Rev</div><div className="font-semibold text-ink-900 break-all">{selectedChapter.sourceLocation || '-'} @ {shortSha(selectedChapter.branchRev)}</div></div>
                  <div><div className="text-ink-500">Step 1 status</div><div className="mt-1"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(String(selectedChapter?.step1?.state || 'PENDING')))}>{String(selectedChapter?.step1?.state || 'PENDING')}</span></div></div>
                  <div><div className="text-ink-500">Step 2 status</div><div className="mt-1"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(String(selectedChapter?.step2?.state || 'PENDING')))}>{String(selectedChapter?.step2?.state || 'PENDING')}</span></div></div>
                  <div><div className="text-ink-500">Step 3 status</div><div className="mt-1"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(String(selectedChapter?.step3?.state || 'PENDING')))}>{String(selectedChapter?.step3?.state || 'PENDING')}</span></div></div>
                  <div><div className="text-ink-500">Independent acceptance</div><div className="mt-1"><span className={cn('inline-flex px-2 py-0.5 rounded border text-[11px]', statusTone(String(selectedChapter?.step1?.independentAcceptance || 'PENDING')))}>{String(selectedChapter?.step1?.independentAcceptance || 'PENDING')}</span></div></div>
                </div>
              </DrawerSection>

              <DrawerSection title="Topics, Headings & Subtopics (CANDIDATE-MH-TOC-SKELETON-01.json + c1-source-map.json)">
                <div className="space-y-4 text-xs">
                  <div>
                    <div className="font-semibold text-ink-800 mb-1">Source-derived topics (candidate skeleton)</div>
                    {Array.isArray(selectedChapter.sourceDerivedTopics) && selectedChapter.sourceDerivedTopics.length > 0 ? (
                      <ul className="list-disc pl-5 space-y-1 text-ink-700">
                        {selectedChapter.sourceDerivedTopics.map((t: AnyRecord, i: number) => (
                          <li key={i}><span className="font-mono text-[11px] text-ink-500">{t.topic_id || 'T?'}</span> {t.heading || JSON.stringify(t)}</li>
                        ))}
                      </ul>
                    ) : <div className="text-ink-500">No source-derived topics in API payload.</div>}
                  </div>
                  <div>
                    <div className="font-semibold text-ink-800 mb-1">Headings & subtopics (c1-source-map.json)</div>
                    {parsedSourceMap?.topics_source_located?.length ? (
                      <div className="space-y-2">
                        {parsedSourceMap.topics_source_located.map((t: AnyRecord, i: number) => (
                          <div key={i} className="border border-parchment-200 rounded p-2 bg-parchment-50/60">
                            <div className="font-medium text-ink-800"><span className="font-mono text-[11px] text-ink-500 mr-1">{t.topic_id || 'T?'}</span>{t.heading || 'Untitled topic'}</div>
                            {Array.isArray(t.locators) && t.locators.length > 0 && <div className="text-[11px] text-ink-500 mt-1">Locators: {t.locators.join(', ')}</div>}
                            {Array.isArray(t.subtopics) && t.subtopics.length > 0 && (
                              <ul className="list-disc pl-5 mt-1 text-ink-700 space-y-0.5">
                                {t.subtopics.map((st: any, j: number) => <li key={j}>{typeof st === 'string' ? st : (st.heading || st.title || JSON.stringify(st))}</li>)}
                              </ul>
                            )}
                          </div>
                        ))}
                      </div>
                    ) : (
                      <div className="text-ink-500">{selectedArtifact === 'source-map' ? (artifactLoading ? 'Loading source map...' : 'No parsed topics_source_located in loaded source map. Select Step 1 source map to load.') : 'Select "Step 1 source map" to load headings and subtopics from c1-source-map.json.'}</div>
                    )}
                  </div>
                  <div>
                    <div className="font-semibold text-ink-800 mb-1">Proposed gap candidates</div>
                    {Array.isArray(selectedChapter.proposedGapCandidates) && selectedChapter.proposedGapCandidates.length > 0 ? (
                      <ul className="list-disc pl-5 space-y-1 text-ink-700">
                        {selectedChapter.proposedGapCandidates.map((t: string, i: number) => <li key={i}>{t}</li>)}
                      </ul>
                    ) : <div className="text-ink-500">No gap candidates listed.</div>}
                  </div>
                  <div>
                    <div className="font-semibold text-ink-800 mb-1">OCR / corpus blockers</div>
                    {Array.isArray(selectedChapter.ocrOrCorpusBlockers) && selectedChapter.ocrOrCorpusBlockers.length > 0 ? (
                      <ul className="list-disc pl-5 space-y-1 text-ink-700">
                        {selectedChapter.ocrOrCorpusBlockers.map((t: string, i: number) => <li key={i}>{t}</li>)}
                      </ul>
                    ) : <div className="text-ink-500">No blockers listed by API.</div>}
                  </div>
                  <div className="text-[11px] text-ink-500 bg-parchment-100 border border-parchment-200 rounded p-2">
                    Read-only evidence from /api/modern-history, /api/modern-history/artifact, and /api/modern-history/run-logs. No raw copyrighted book dumps are exposed.
                  </div>
                </div>
              </DrawerSection>

              <DrawerSection title="Stage 1/2/3 Deliverables & Validation (Read-only)">
                <div className="mb-3 text-[11px] text-ink-600 bg-white border border-parchment-200 rounded p-2">
                  <div className="font-semibold text-ink-800 mb-1">Run logs (/api/modern-history/run-logs)</div>
                  <div>Branch: {String(runLogs?.meta?.branch || 'unknown')} @ {String(runLogs?.meta?.head || 'unknown')}</div>
                  <div>Recent events: {Array.isArray(runLogs?.events) ? runLogs.events.length : 0}</div>
                </div>
                <div className="flex flex-wrap gap-2 mb-3">
                  {ARTIFACT_OPTIONS.map((opt) => (
                    <button
                      key={opt.value}
                      onClick={() => setSelectedArtifact(opt.value)}
                      className={cn(
                        'px-2.5 py-1.5 rounded-md text-xs font-medium border',
                        selectedArtifact === opt.value ? 'bg-ink-900 text-white border-ink-900' : 'bg-white text-ink-700 border-parchment-300 hover:bg-parchment-100'
                      )}
                    >
                      {opt.label}
                    </button>
                  ))}
                </div>
                <div className="text-xs text-ink-600 mb-2">
                  <span className="font-semibold">Status:</span>{' '}
                  {artifactLoading ? 'Loading artifact...' : artifactError ? `Error: ${artifactError}` : artifact ? `${artifact.parse_state}${artifact.error_code ? ` (${artifact.error_code})` : ''}` : 'No artifact loaded'}
                  {artifact?.path ? <span> | <span className="font-mono">{artifact.path}</span></span> : null}
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 text-xs mb-3">
                  <div className="bg-parchment-100 border border-parchment-200 rounded p-2"><div className="text-ink-500">Step 1</div><div className="font-semibold">{String(selectedChapter?.step1?.state || 'PENDING')}</div></div>
                  <div className="bg-parchment-100 border border-parchment-200 rounded p-2"><div className="text-ink-500">Step 2</div><div className="font-semibold">{String(selectedChapter?.step2?.state || 'PENDING')}</div><div className="text-[11px] text-ink-500">claims: {String(selectedChapter?.step2?.claimCount ?? '-')}</div></div>
                  <div className="bg-parchment-100 border border-parchment-200 rounded p-2"><div className="text-ink-500">Step 3</div><div className="font-semibold">{String(selectedChapter?.step3?.state || 'PENDING')}</div><div className="text-[11px] text-ink-500">complete-data: {selectedChapter?.step3?.hasCompleteData ? 'present' : 'absent'}</div></div>
                </div>
                <pre className="text-[11px] leading-relaxed bg-white border border-parchment-200 rounded p-3 overflow-auto max-h-[360px] whitespace-pre-wrap break-words">
                  {artifact?.content ? artifact.content.slice(0, 12000) : artifact?.parse_state === 'MISSING' ? 'Artifact missing (read-only state).' : artifact?.parse_state === 'NOT_FOUND' ? 'Artifact not found.' : 'Select an artifact to load.'}
                </pre>
                {artifact?.truncated && <div className="text-[11px] text-amber-700 mt-2">Artifact content truncated by API.</div>}
              </DrawerSection>
            </div>
          </aside>
        </div>
      )}
    </div>
  );
}
