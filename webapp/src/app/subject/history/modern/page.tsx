'use client';

import { useState, useEffect, useCallback } from 'react';
import Link from 'next/link';
import {
  RefreshCw,
  FileText,
  Layers,
  ChevronDown,
  ChevronRight,
  ShieldAlert,
  ArrowLeft,
  Users,
  Activity,
  FileCode,
  Database,
  List,
  Edit,
  RotateCcw,
  ShieldCheck,
} from 'lucide-react';
import { cn } from '@/lib/utils';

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
  backupManifestV2: {
    manifestVersion: number;
    preservesV1: string;
    rootCause: string;
    rows: any[];
  };
  chapters: any[];
  lanes: any[];
  events: any[];
}

function getStateBadge(state: string): string {
  if (state.includes('ACCEPTED_BY_R2')) return 'bg-emerald-100 text-emerald-800 border-emerald-200';
  if (state.includes('RESULT_READY')) return 'bg-amber-100 text-amber-900 border-amber-200';
  if (state.includes('HELD_AT_STEP1_GATE')) return 'bg-orange-100 text-orange-900 border-orange-200';
  if (state.includes('BLOCKED') || state.includes('QUARANTINED')) return 'bg-rose-100 text-rose-800 border-rose-200';
  if (state.includes('PRODUCER_INSPECTED')) return 'bg-blue-100 text-blue-800 border-blue-200';
  return 'bg-slate-100 text-slate-700 border-slate-200';
}

function getBooleanBadge(value: boolean): string {
  return value ? 'bg-green-100 text-green-700 border border-green-200 text-xs font-medium px-2 py-0.5 rounded' : 'bg-gray-100 text-gray-500 border border-gray-200 text-xs font-medium px-2 py-0.5 rounded';
}

function formatSha(sha: string | null): string {
  if (!sha) return '-';
  return sha.slice(0, 8);
}

function formatClaims(claims: number | null): string {
  if (claims === null) return '-';
  return claims.toString();
}

function ChapterDrilldown({ ch }: { ch: any }): JSX.Element {
  const [openStage, setOpenStage] = useState<'step1' | 'step2' | 'step3' | null>(null);
  const isOpen = (stage: 'step1' | 'step2' | 'step3') => openStage === stage;
  const toggle = (stage: 'step1' | 'step2' | 'step3') => {
    setOpenStage((prev) => (prev === stage ? null : stage));
  };

  return (
    <div className="bg-parchment-50/70 p-4 border-t border-parchment-200">
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 text-xs">
        <div className="space-y-3">
          <div className="bg-white rounded border border-parchment-200 p-3 shadow-sm">
            <div className="flex items-center gap-2 mb-2">
              <FileCode className="w-4 h-4 text-blue-600 shrink-0" />
              <h4 className="font-bold text-sm text-ink-900">Stage 1: Source Map & Validation</h4>
            </div>
            <button onClick={() => toggle('step1')} className="w-full flex items-center justify-between px-2 py-1 rounded hover:bg-parchment-100 cursor-pointer text-xs">
              <span>{isOpen('step1') ? 'Collapse' : 'Expand'} Stage 1</span>
              <ChevronRight className={cn('w-3 h-3', isOpen('step1') ? 'rotate-90' : '')} />
            </button>
            {isOpen('step1') && (
              <div className="mt-3 space-y-2 text-xs">
                <div className="p-2 bg-blue-50 rounded border border-blue-100 space-y-1">
                  <div className="flex justify-between text-[10px]"><span className="text-ink-600">Status</span><span className="font-mono text-blue-800 font-bold">{ch.step1.state}</span></div>
                  <div className="flex justify-between text-[10px]"><span className="text-ink-600">Independent Acceptance</span><span className={cn('font-mono text-ink-800', getStateBadge(ch.step1.independentAcceptance))}>{ch.step1.independentAcceptance}</span></div>
                  <div className="flex justify-between text-[10px]"><span className="text-ink-600">Has Source Map</span>{getBooleanBadge(ch.step1.hasSourceMap)}</div>
                </div>
                <div className="p-2 bg-white rounded border border-parchment-200">
                  <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-ink-700">Validation Report</span><span className="text-ink-500">{ch.step1.checksRun.length} checks run</span></div>
                  <div className="space-y-1">
                    {ch.step1.checksRun.length > 0 ? (
                      <ul className="list-disc list-inside text-[10px] text-ink-700">{ch.step1.checksRun.map((c: string, i: number) => <li key={i}>{c}</li>)}</ul>
                    ) : (
                      <div className="text-ink-500 italic">No checks recorded yet</div>
                                                )}
                    {ch.step1.notSearched && ch.step1.notSearched.length > 0 && (
                      <>
                        <div className="font-semibold text-rose-700 text-[10px] mt-1">Not Searched:</div>
                        <ul className="list-disc list-inside text-[10px] text-rose-600">{ch.step1.notSearched.map((n: string, i: number) => <li key={i}>{n}</li>)}</ul>
                      </>
                    )}
                  </div>
                </div>
                <div className="p-2 bg-amber-50 rounded border border-amber-100">
                  <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-amber-800">Improvement Decisions</span></div>
                  <div className="text-[10px] text-amber-700 space-y-1">
                    <div><span className="font-semibold">Decision:</span> Choke point at Step 1 gate; no book-wide TOC acceptance yet</div>
                    <div><span className="font-semibold">Pending:</span> Owner TOC approval before any downstream promotion</div>
                    <div><span className="font-semibold">Limits:</span> {ch.step1.limits}</div>
                  </div>
                </div>
                <div className="p-2 bg-orange-50 rounded border border-orange-100">
                  <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-orange-800">Repair / Retest View</span></div>
                  <div className="text-[10px] text-orange-700 space-y-1">
                    <div><span className="font-semibold">Repair needed:</span> {ch.step1.notSearched && ch.step1.notSearched.length > 0 ? 'Re-run validation on ' + ch.step1.notSearched.length + ' unsearched items' : 'None recorded'}</div>
                    <div><span className="font-semibold">Retest trigger:</span> Owner TOC approval + re-run nodash.py + static validator</div>
                    <div><span className="font-semibold">Gate:</span> Step 1 must reach RESULT_READY + independent acceptance before any Step 2/3 promotion</div>
                  </div>
                </div>
              </div>
            )}
          </div>

          <div className="space-y-3">
            <div className="bg-white rounded border border-parchment-200 p-3 shadow-sm">
              <div className="flex items-center gap-2 mb-2">
                <Database className="w-4 h-4 text-amber-600 shrink-0" />
                <h4 className="font-bold text-sm text-ink-900">Stage 2: OurData Claims & Backup</h4>
              </div>
              <button onClick={() => toggle('step2')} className="w-full flex items-center justify-between px-2 py-1 rounded hover:bg-parchment-100 cursor-pointer text-xs">
                <span>{isOpen('step2') ? 'Collapse' : 'Expand'} Stage 2</span>
                <ChevronRight className={cn('w-3 h-3', isOpen('step2') ? 'rotate-90' : '')} />
              </button>
              {isOpen('step2') && (
                <div className="mt-3 space-y-2 text-xs">
                  <div className="p-2 bg-amber-50 rounded border border-amber-100 space-y-1">
                    <div className="flex justify-between text-[10px]"><span className="text-ink-600">Status</span><span className="font-mono text-amber-800 font-bold">{ch.step2.state.split(' (')[0]}</span></div>
                    <div className="flex justify-between text-[10px]"><span className="text-ink-600">Claims Count</span><span className="font-mono text-amber-800 font-bold">{formatClaims(ch.step2.claimCount)}</span></div>
                    <div className="flex justify-between text-[10px]"><span className="text-ink-600">SHA-256</span><span className="font-mono text-amber-800">{formatSha(ch.step2.sha256)}</span></div>
                    <div className="flex justify-between text-[10px]"><span className="text-ink-600">Independent Acceptance</span><span className={cn('font-mono text-ink-800', getStateBadge(ch.step2.independentAcceptance))}>{ch.step2.independentAcceptance}</span></div>
                  </div>
                  <div className="p-2 bg-white rounded border border-parchment-200">
                    <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-ink-700">Validation Report</span><span className="text-ink-500">{ch.step2.limits ? 'limits defined' : 'no limits'}</span></div>
                    <div className="text-[10px] text-ink-700">{ch.step2.limits}</div>
                  </div>
                  <div className="p-2 bg-amber-50 rounded border border-amber-100">
                    <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-amber-800">Improvement Decisions</span></div>
                    <div className="text-[10px] text-amber-700 space-y-1">
                      <div><span className="font-semibold">Decision:</span> Step 2 drafts held until Step 1 + Owner TOC gate closes</div>
                      <div><span className="font-semibold">Pending:</span> Unpromoted drafts awaiting independent acceptance</div>
                    </div>
                  </div>
                  <div className="p-2 bg-orange-50 rounded border border-orange-100">
                    <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-orange-800">Repair / Retest View</span></div>
                    <div className="text-[10px] text-orange-700 space-y-1">
                      <div><span className="font-semibold">Repair needed:</span> {ch.step2.claimCount > 0 ? 'Verify ' + ch.step2.claimCount + ' claims against source documents' : 'No claims to verify'}</div>
                      <div><span className="font-semibold">Retest trigger:</span> Cross-check claims against c1-source-map.json byte-for-byte</div>
                    </div>
                  </div>
                </div>
              )}
            </div>

            <div className="space-y-3">
              <div className="bg-white rounded border border-parchment-200 p-3 shadow-sm">
                <div className="flex items-center gap-2 mb-2">
                  <ShieldCheck className="w-4 h-4 text-emerald-600 shrink-0" />
                  <h4 className="font-bold text-sm text-ink-900">Stage 3: Complete Data & Prose</h4>
                </div>
                <button onClick={() => toggle('step3')} className="w-full flex items-center justify-between px-2 py-1 rounded hover:bg-parchment-100 cursor-pointer text-xs">
                  <span>{isOpen('step3') ? 'Collapse' : 'Expand'} Stage 3</span>
                  <ChevronRight className={cn('w-3 h-3', isOpen('step3') ? 'rotate-90' : '')} />
                </button>
                {isOpen('step3') && (
                  <div className="mt-3 space-y-2 text-xs">
                    <div className="p-2 bg-emerald-50 rounded border border-emerald-100 space-y-1">
                      <div className="flex justify-between text-[10px]"><span className="text-ink-600">Status</span><span className="font-mono text-emerald-800 font-bold">{ch.step3.state.split(' (')[0]}</span></div>
                      <div className="flex justify-between text-[10px]"><span className="text-ink-600">Complete Data Exists</span>{getBooleanBadge(ch.step3.hasCompleteData)}</div>
                    </div>
                    <div className="p-2 bg-white rounded border border-parchment-200">
                      <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-ink-700">Validation Report</span><span className="text-ink-500">Promotion-blocked</span></div>
                      <div className="text-[10px] text-ink-700">Stage 3 is held at Step 1 gate until independent acceptance closes</div>
                    </div>
                    <div className="p-2 bg-amber-50 rounded border border-amber-100">
                      <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-amber-800">Improvement Decisions</span></div>
                      <div className="text-[10px] text-amber-700 space-y-1">
                        <div><span className="font-semibold">Decision:</span> No Step 3 promotion until Step 1 RESULT_READY + R2 acceptance</div>
                        <div><span className="font-semibold">Pending:</span> complete-data.json authoring</div>
                      </div>
                    </div>
                    <div className="p-2 bg-orange-50 rounded border border-orange-100">
                      <div className="flex justify-between text-[10px] mb-1"><span className="font-semibold text-orange-800">Repair / Retest View</span></div>
                      <div className="text-[10px] text-orange-700 space-y-1">
                        <div><span className="font-semibold">Repair needed:</span> {ch.step3.hasCompleteData ? 'Validate complete-data.json against source map' : 'No complete data to repair'}</div>
                        <div><span className="font-semibold">Retest trigger:</span> Full static validation + A4 print proof + accessibility review</div>
                      </div>
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default function ModernHistoryEvidencePage() {
  const [data, setData] = useState<ApiPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [tab, setTab] = useState<'chapters' | 'sources' | 'lanes' | 'events'>('chapters');
  const [expandedCh, setExpandedCh] = useState<string | null>('MH-01');
  const [sourceFilter, setSourceFilter] = useState<string>('ALL');
  const [stageDrilldown, setStageDrilldown] = useState<Record<string, 'step1' | 'step2' | 'step3' | null>>({});

  const loadData = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch('/api/modern-history', { cache: 'no-store' });
      if (!res.ok) throw new Error('HTTP ' + res.status);
      const json = await res.json();
      setData(json);
    } catch (err: any) {
      setError(err?.message || 'Failed to load Modern History stage evidence');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadData();
  }, [loadData]);

  const toggleStage = (chapterId: string, stage: 'step1' | 'step2' | 'step3') => {
    setStageDrilldown((prev) => {
      const next = { ...prev };
      if (next[chapterId] === stage) delete next[chapterId];
      else next[chapterId] = stage;
      return next;
    });
  };

  const isStageOpen = (chapterId: string, stage: 'step1' | 'step2' | 'step3') => {
    return stageDrilldown[chapterId] === stage;
  };

  return (
    <div className="min-h-screen bg-parchment-50 text-ink-900 font-sans">
      <header className="bg-white border-b border-parchment-200 sticky top-0 z-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 py-4 flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <Link
              href="/"
              className="inline-flex items-center gap-1.5 text-xs font-medium text-ink-600 hover:text-ink-900 px-2.5 py-1.5 rounded-md bg-parchment-100 border border-parchment-200"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              <span>Forge Home</span>
            </Link>
            <div>
              <h1 className="text-lg font-bold text-ink-900">
                Modern History Rebuild: Step 1 to Step 3 Stage Evidence
              </h1>
              <p className="text-xs text-ink-500">
                {data ? 'Branch: ' + data.meta.branch + ' | HEAD: ' + data.meta.headRevision : 'Loading canonical evidence...'}
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <Link
              href="/owner"
              className="px-3 py-1.5 rounded-md text-xs font-semibold bg-parchment-100 border border-parchment-200 hover:bg-parchment-200"
            >
              Fleet / Owner Console
            </Link>
            <button
              onClick={loadData}
              disabled={loading}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold bg-ink-900 text-white hover:bg-ink-800 disabled:opacity-50"
            >
              <RefreshCw className={cn('w-3.5 h-3.5', loading && 'animate-spin')} />
              <span>Refresh Disk & Refs</span>
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 py-6 space-y-6">
        {error && (
          <div className="p-4 rounded-lg bg-rose-50 border border-rose-200 text-rose-800 text-sm">
            Error loading '/api/modern-history': {error}
          </div>
        )}
        {data && (
          <>
            <div className="p-4 rounded-lg bg-amber-50 border border-amber-200 flex flex-wrap items-center justify-between gap-3">
              <div className="flex items-start gap-3">
                <ShieldAlert className="w-5 h-5 text-amber-700 mt-0.5 shrink-0" />
                <div className="text-xs space-y-1">
                  <div className="font-bold text-amber-950">
                    Gate Verdict: {data.meta.step1GateStatus} | Accepted TOC:{' '}
                    {data.meta.isAcceptedToc ? 'YES' : 'NO (PROPOSED CANDIDATE ONLY)'}
                  </div>
                  <div className="text-amber-900">{data.meta.dataOriginNote}</div>
                </div>
              </div>
              <div className="text-xs font-mono text-amber-950 bg-white/80 px-3 py-1.5 rounded border border-amber-200">
                Independently Accepted Chapters: {data.counts.chaptersIndependentlyAccepted} / {data.counts.chaptersTotal}
              </div>
            </div>
            <div className="grid grid-cols-2 lg:grid-cols-5 gap-3">
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Modern PDFs Audited</div>
                <div className="text-xl font-bold mt-1">{data.counts.modernPdfsTotal}</div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">MP GK Corpus (mp_gk/)</div>
                <div className="text-xl font-bold mt-1 text-rose-700">{data.counts.mpGkPresentCount} files</div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Step 1 Remote Producer Seeds</div>
                <div className="text-xl font-bold mt-1 text-amber-700">
                  {data.counts.chaptersWithRemoteStep1Seed} / {data.counts.chaptersTotal}
                </div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Step 2/3 Promotion</div>
                <div className="text-xl font-bold mt-1 text-orange-700">
                  {data.counts.chaptersWithHeldStep2Draft} drafts held
                </div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Legacy Backup V2 (R2-068)</div>
                <div className="text-xl font-bold mt-1 text-emerald-700">
                  {data.counts.legacyBackupFilesAcceptedByteLevel} / 10 bytes OK
                </div>
              </div>
            </div>
            <div className="flex flex-wrap gap-2 border-b border-parchment-200 pb-2">
              <button
                onClick={() => setTab('chapters')}
                className={cn('inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold', tab === 'chapters' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700')}
              >
                <Layers className="w-3.5 h-3.5" />
                <span>20-Chapter Step 1-3 & Skeleton Matrix ({data.chapters.length})</span>
              </button>
              <button
                onClick={() => setTab('sources')}
                className={cn('inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold', tab === 'sources' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700')}
              >
                <FileText className="w-3.5 h-3.5" />
                <span>Source Matrix & Backup V2 ({data.sources.length})</span>
              </button>
              <button
                onClick={() => setTab('lanes')}
                className={cn('inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold', tab === 'lanes' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700')}
              >
                <Users className="w-3.5 h-3.5" />
                <span>5-Lane & Chief Accountability</span>
              </button>
              <button
                onClick={() => setTab('events')}
                className={cn('inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold', tab === 'events' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700')}
              >
                <Activity className="w-3.5 h-3.5" />
                <span>Saved Coordination Events ({data.events.length})</span>
              </button>
            </div>

            {tab === 'chapters' && (
              <div className="bg-white rounded-lg border border-parchment-200 overflow-hidden">
                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs">
                    <thead className="bg-parchment-100 border-b border-parchment-200 text-ink-700">
                      <tr>
                        <th className="p-3">Chapter & Proposed Title</th>
                        <th className="p-3">Lane</th>
                        <th className="p-3">Step 1 (Mapping & Skeleton)</th>
                        <th className="p-3">Step 2 (OurData & Backup)</th>
                        <th className="p-3">Step 3 (CompleteData & Prose)</th>
                        <th className="p-3">Evidence Location</th>
                        <th className="p-3 text-center">Drilldown</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-parchment-100">
                      {data.chapters.map((ch) => {
                        const isOpen = expandedCh === ch.id;
                        return (
                          <>
                            <tr key={ch.id} onClick={() => setExpandedCh(isOpen ? null : ch.id)} className="hover:bg-parchment-50 cursor-pointer">
                              <td className="p-3 font-medium">
                                <div className="flex items-center gap-2">
                                  {isOpen ? <ChevronDown className="w-3.5 h-3.5 text-ink-500 shrink-0" /> : <ChevronRight className="w-3.5 h-3.5 text-ink-500 shrink-0" />}
                                  <span className="font-mono font-bold text-ink-900">{ch.id}</span>
                                  <span>{ch.title}</span>
                                </div>
                              </td>
                              <td className="p-3 whitespace-nowrap text-ink-600">{ch.lane}</td>
                              <td className="p-3">
                                <span className={cn('inline-block px-2 py-0.5 rounded border text-[11px]', getStateBadge(ch.step1.state))}>{ch.step1.state.split(' (')[0]}</span>
                              </td>
                              <td className="p-3">
                                <span className={cn('inline-block px-2 py-0.5 rounded border text-[11px]', getStateBadge(ch.step2.state))}>{ch.step2.state.split(' (')[0]}</span>
                              </td>
                              <td className="p-3">
                                <span className={cn('inline-block px-2 py-0.5 rounded border text-[11px]', getStateBadge(ch.step3.state))}>{ch.step3.state.split(' (')[0]}</span>
                              </td>
                              <td className="p-3 font-mono text-[11px] text-ink-600">{ch.sourceLocation}</td>
                              <td className="p-3 text-center">
                                <button onClick={() => setExpandedCh(isOpen ? null : ch.id)} className="p-1 text-ink-500 hover:text-accent-blue transition-colors" title={isOpen ? 'Collapse chapter' : 'Expand chapter drilldowns'}>
                                  {isOpen ? <ChevronDown className="w-3 h-3" /> : <ChevronRight className="w-3 h-3" />}
                                </button>
                              </td>
                            </tr>
                            {isOpen && (
                              <tr key={ch.id + '-detail'} className="bg-parchment-50/70">
                                <td colSpan={7} className="p-0 border-t border-parchment-200">
                                  <ChapterDrilldown ch={ch} />
                                </td>
                              </tr>
                            )}
                          </>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              </div>
            )}
          </>
        )}
      </main>
    </div>
  );
}