'use client';

import { useState, useEffect, useCallback } from 'react';
import Link from 'next/link';
import {
  RefreshCw,
  CheckCircle2,
  Clock,
  AlertTriangle,
  FileText,
  Layers,
  GitBranch,
  ChevronDown,
  ChevronRight,
  ShieldAlert,
  ArrowLeft,
  Users,
  Activity,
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

export default function ModernHistoryEvidencePage() {
  const [data, setData] = useState<ApiPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [tab, setTab] = useState<'chapters' | 'sources' | 'lanes' | 'events'>('chapters');
  const [expandedCh, setExpandedCh] = useState<string | null>('MH-01');
  const [sourceFilter, setSourceFilter] = useState<string>('ALL');

  const loadData = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch('/api/modern-history', { cache: 'no-store' });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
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

  const badgeClass = (state: string) => {
    if (state.includes('ACCEPTED_BY_R2')) return 'bg-emerald-100 text-emerald-800 border-emerald-200';
    if (state.includes('RESULT_READY')) return 'bg-amber-100 text-amber-900 border-amber-200';
    if (state.includes('HELD_AT_STEP1_GATE')) return 'bg-orange-100 text-orange-900 border-orange-200';
    if (state.includes('BLOCKED') || state.includes('QUARANTINED')) return 'bg-rose-100 text-rose-800 border-rose-200';
    if (state.includes('PRODUCER_INSPECTED')) return 'bg-blue-100 text-blue-800 border-blue-200';
    return 'bg-slate-100 text-slate-700 border-slate-200';
  };

  const filteredSources =
    data?.sources.filter((s) => (sourceFilter === 'ALL' ? true : s.readability === sourceFilter)) || [];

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
                {data
                  ? `Branch: ${data.meta.branch} | HEAD: ${data.meta.headRevision} | Refreshed: ${data.meta.lastRefreshedUtc}`
                  : 'Loading canonical evidence...'}
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2">
            <Link
            <Link
              href="/subject/history/modern/artifacts"
              className="inline-flex items-center gap-2 text-sm px-3 py-2 rounded-md bg-white border border-parchment-300 hover:bg-parchment-50"
            >
              <Database className="w-4 h-4" />
              Open Stage Artifact Drilldown
            </Link>
            <Link
              href="/subject/history/modern/run-logs"
              className="inline-flex items-center gap-2 text-sm px-3 py-2 rounded-md bg-white border border-parchment-300 hover:bg-parchment-50"
            >
              <FileText className="w-4 h-4" />
              Per-Step Run Logs
            </Link>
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
            Error loading `/api/modern-history`: {error}
          </div>
        )}

        {data && (
          <>
            {/* Honest Gate Banner */}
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

            {/* Summary KPI Cards */}
            <div className="grid grid-cols-2 lg:grid-cols-5 gap-3">
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Modern PDFs Audited</div>
                <div className="text-xl font-bold mt-1">{data.counts.modernPdfsTotal}</div>
                <div className="text-[11px] text-ink-600 mt-1">
                  {data.counts.textExtractableCount} readable | {data.counts.ocrPendingCount} OCR |{' '}
                  {data.counts.encryptedCount} encrypted
                </div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">MP GK Corpus (`mp_gk/`)</div>
                <div className="text-xl font-bold mt-1 text-rose-700">{data.counts.mpGkPresentCount} files</div>
                <div className="text-[11px] text-rose-700 mt-1">BLOCKED_MISSING_CORPUS</div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Step 1 Remote Producer Seeds</div>
                <div className="text-xl font-bold mt-1 text-amber-700">
                  {data.counts.chaptersWithRemoteStep1Seed} / {data.counts.chaptersTotal}
                </div>
                <div className="text-[11px] text-ink-600 mt-1">Unmerged / independent_acceptance PENDING</div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Step 2/3 Promotion</div>
                <div className="text-xl font-bold mt-1 text-orange-700">
                  {data.counts.chaptersWithHeldStep2Draft} drafts held
                </div>
                <div className="text-[11px] text-ink-600 mt-1">Deferred until Step 1 + TOC gate closes</div>
              </div>
              <div className="bg-white p-4 rounded-lg border border-parchment-200">
                <div className="text-xs text-ink-500">Legacy Backup V2 (`R2-068`)</div>
                <div className="text-xl font-bold mt-1 text-emerald-700">
                  {data.counts.legacyBackupFilesAcceptedByteLevel} / 10 bytes OK
                </div>
                <div className="text-[11px] text-ink-600 mt-1">Byte restore accepted; drafts unpromoted</div>
              </div>
            </div>

            {/* Navigation Tabs */}
            <div className="flex flex-wrap gap-2 border-b border-parchment-200 pb-2">
              <button
                onClick={() => setTab('chapters')}
                className={cn(
                  'inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold',
                  tab === 'chapters' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700'
                )}
              >
                <Layers className="w-3.5 h-3.5" />
                <span>20-Chapter Step 1-3 & Skeleton Matrix ({data.chapters.length})</span>
              </button>
              <button
                onClick={() => setTab('sources')}
                className={cn(
                  'inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold',
                  tab === 'sources' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700'
                )}
              >
                <FileText className="w-3.5 h-3.5" />
                <span>Source Matrix & Backup V2 ({data.sources.length})</span>
              </button>
              <button
                onClick={() => setTab('lanes')}
                className={cn(
                  'inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold',
                  tab === 'lanes' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700'
                )}
              >
                <Users className="w-3.5 h-3.5" />
                <span>5-Lane & Chief Accountability</span>
              </button>
              <button
                onClick={() => setTab('events')}
                className={cn(
                  'inline-flex items-center gap-1.5 px-3 py-2 rounded-md text-xs font-semibold',
                  tab === 'events' ? 'bg-ink-900 text-white' : 'bg-white border border-parchment-200 text-ink-700'
                )}
              >
                <Activity className="w-3.5 h-3.5" />
                <span>Saved Coordination Events ({data.events.length})</span>
              </button>
            </div>

            {/* TAB 1: 20-Chapter Step 1..3 Matrix + Expandable Skeleton */}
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
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-parchment-100">
                      {data.chapters.map((ch) => {
                        const isOpen = expandedCh === ch.id;
                        return (
                          <>
                            <tr
                              key={ch.id}
                              onClick={() => setExpandedCh(isOpen ? null : ch.id)}
                              className="hover:bg-parchment-50 cursor-pointer"
                            >
                              <td className="p-3 font-medium">
                                <div className="flex items-center gap-2">
                                  {isOpen ? (
                                    <ChevronDown className="w-3.5 h-3.5 text-ink-500 shrink-0" />
                                  ) : (
                                    <ChevronRight className="w-3.5 h-3.5 text-ink-500 shrink-0" />
                                  )}
                                  <span className="font-mono font-bold text-ink-900">{ch.id}</span>
                                  <span>{ch.title}</span>
                                </div>
                              </td>
                              <td className="p-3 whitespace-nowrap text-ink-600">{ch.lane}</td>
                              <td className="p-3">
                                <span className={cn('inline-block px-2 py-0.5 rounded border text-[11px]', badgeClass(ch.step1.state))}>
                                  {ch.step1.state}
                                </span>
                              </td>
                              <td className="p-3">
                                <span className={cn('inline-block px-2 py-0.5 rounded border text-[11px]', badgeClass(ch.step2.state))}>
                                  {ch.step2.state}
                                  {ch.step2.claimCount > 0 ? ` (${ch.step2.claimCount} claims)` : ''}
                                </span>
                              </td>
                              <td className="p-3">
                                <span className={cn('inline-block px-2 py-0.5 rounded border text-[11px]', badgeClass(ch.step3.state))}>
                                  {ch.step3.state}
                                </span>
                              </td>
                              <td className="p-3 font-mono text-[11px] text-ink-600">{ch.sourceLocation}</td>
                            </tr>
                            {isOpen && (
                              <tr key={`${ch.id}-detail`} className="bg-parchment-50/70">
                                <td colSpan={6} className="p-4 border-t border-parchment-200">
                                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                                    <div className="space-y-2">
                                      <div className="font-bold text-ink-900">
                                        SOURCE_DERIVED Skeleton Topics ({ch.sourceDerivedTopics.length})
                                      </div>
                                      <ul className="space-y-1.5">
                                        {ch.sourceDerivedTopics.map((t: any, i: number) => (
                                          <li key={i} className="p-2 bg-white rounded border border-parchment-200">
                                            <div className="font-semibold text-ink-900">{t.heading}</div>
                                            <div className="text-[11px] text-ink-600 mt-0.5">
                                              Sources: {(t.sources || []).join(' | ')}
                                            </div>
                                          </li>
                                        ))}
                                      </ul>

                                      <div className="font-bold text-ink-900 pt-2">
                                        PROPOSED_GAP_CANDIDATE (Unverified External / MP Proposals)
                                      </div>
                                      {ch.proposedGapCandidates.length === 0 ? (
                                        <div className="text-ink-500 italic">None listed.</div>
                                      ) : (
                                        <ul className="space-y-1.5">
                                          {ch.proposedGapCandidates.map((g: any, i: number) => (
                                            <li key={i} className="p-2 bg-amber-50/80 rounded border border-amber-200">
                                              <div className="font-semibold text-amber-950">{g.heading}</div>
                                              <div className="text-[11px] text-amber-800 mt-0.5">
                                                Requires: {g.requires}
                                              </div>
                                            </li>
                                          ))}
                                        </ul>
                                      )}
                                    </div>

                                    <div className="space-y-2">
                                      <div className="font-bold text-ink-900">Step 1/2 Validation & Blockers</div>
                                      <div className="p-3 bg-white rounded border border-parchment-200 space-y-1.5">
                                        <div>
                                          <span className="font-semibold">Independent Acceptance:</span>{' '}
                                          {ch.step1.independentAcceptance}
                                        </div>
                                        <div>
                                          <span className="font-semibold">Legacy Crosswalk:</span>{' '}
                                          {(ch.legacyCrosswalk || []).join(', ') || 'None'}
                                        </div>
                                        <div>
                                          <span className="font-semibold">SVG Draft Crosswalk:</span>{' '}
                                          {(ch.svgDrafts || []).join(', ') || 'None'}
                                        </div>
                                        <div>
                                          <span className="font-semibold">Corpus / OCR Blockers:</span>{' '}
                                          {(ch.ocrOrCorpusBlockers || []).join('; ') || 'None'}
                                        </div>
                                        {ch.step1.notSearched?.length > 0 && (
                                          <div className="text-rose-700">
                                            <span className="font-semibold">Producer `not_searched`:</span>{' '}
                                            {ch.step1.notSearched.join(', ')}
                                          </div>
                                        )}
                                        <div className="text-[11px] text-ink-600 pt-1 border-t border-parchment-100">
                                          {ch.step1.limits}
                                        </div>
                                      </div>
                                    </div>
                                  </div>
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

            {/* TAB 2: Source Coverage & Backup V2 */}
            {tab === 'sources' && (
              <div className="space-y-6">
                <div className="bg-white rounded-lg border border-parchment-200 p-4 space-y-3">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <h2 className="font-bold text-sm">
                      All {data.sources.length} Sources (25 Modern PDFs + Absent `mp_gk/` Corpus)
                    </h2>
                    <div className="flex flex-wrap gap-1.5 text-xs">
                      {['ALL', 'TEXT_EXTRACTABLE', 'OCR_NEEDED', 'ENCRYPTED_AES128', 'ABSENT_IN_REPO_AND_GIT'].map(
                        (f) => (
                          <button
                            key={f}
                            onClick={() => setSourceFilter(f)}
                            className={cn(
                              'px-2.5 py-1 rounded border',
                              sourceFilter === f
                                ? 'bg-ink-900 text-white border-ink-900'
                                : 'bg-parchment-50 border-parchment-200 text-ink-700'
                            )}
                          >
                            {f}
                          </button>
                        )
                      )}
                    </div>
                  </div>
                  <div className="overflow-x-auto">
                    <table className="w-full text-left text-xs">
                      <thead className="bg-parchment-100 border-b border-parchment-200">
                        <tr>
                          <th className="p-2.5">Source ID</th>
                          <th className="p-2.5">Path</th>
                          <th className="p-2.5">SHA-256 (12)</th>
                          <th className="p-2.5">Pages</th>
                          <th className="p-2.5">Readability</th>
                          <th className="p-2.5">Step 1 State</th>
                          <th className="p-2.5">Independent Review</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-parchment-100">
                        {filteredSources.map((s) => (
                          <tr key={s.sourceId} className="hover:bg-parchment-50">
                            <td className="p-2.5 font-mono font-semibold">{s.sourceId}</td>
                            <td className="p-2.5 font-mono text-[11px]">{s.path}</td>
                            <td className="p-2.5 font-mono text-[11px]">{s.sha256Short}</td>
                            <td className="p-2.5">{s.pages}</td>
                            <td className="p-2.5">{s.readability}</td>
                            <td className="p-2.5">
                              <span className={cn('px-2 py-0.5 rounded border text-[11px]', badgeClass(s.step1State))}>
                                {s.step1State}
                              </span>
                            </td>
                            <td className="p-2.5 text-ink-600">{s.independentReview}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>

                <div className="bg-white rounded-lg border border-parchment-200 p-4 space-y-3">
                  <h2 className="font-bold text-sm">
                    Legacy Backup Manifest V2 (`R2-068` Byte-Integrity Repair Accepted; Drafts Unpromoted)
                  </h2>
                  <p className="text-xs text-ink-600">{data.backupManifestV2.rootCause}</p>
                  <div className="overflow-x-auto">
                    <table className="w-full text-left text-xs">
                      <thead className="bg-parchment-100 border-b border-parchment-200">
                        <tr>
                          <th className="p-2.5">File</th>
                          <th className="p-2.5">Chapter</th>
                          <th className="p-2.5">Claims</th>
                          <th className="p-2.5">SHA-256 (LF)</th>
                          <th className="p-2.5">SHA-256 (CRLF)</th>
                          <th className="p-2.5">Byte Restore Status</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-parchment-100">
                        {data.backupManifestV2.rows.map((r) => (
                          <tr key={r.file}>
                            <td className="p-2.5 font-mono font-semibold">{r.file}</td>
                            <td className="p-2.5">
                              {r.chapterId}: {r.title}
                            </td>
                            <td className="p-2.5">{r.claimsCount}</td>
                            <td className="p-2.5 font-mono text-[11px]">{r.sha256LfShort}</td>
                            <td className="p-2.5 font-mono text-[11px]">{r.sha256CrlfShort}</td>
                            <td className="p-2.5">
                              <span className={cn('px-2 py-0.5 rounded border text-[11px]', badgeClass(r.r2ByteAcceptance))}>
                                {r.r2ByteAcceptance}
                              </span>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              </div>
            )}

            {/* TAB 3: 5-Lane & Chief Accountability */}
            {tab === 'lanes' && (
              <div className="space-y-4">
                <div className="bg-white rounded-lg border border-parchment-200 p-4">
                  <h2 className="font-bold text-sm mb-3">Five Chapter Lanes (`R2-069` / `R2-071`)</h2>
                  <div className="overflow-x-auto">
                    <table className="w-full text-left text-xs">
                      <thead className="bg-parchment-100 border-b border-parchment-200">
                        <tr>
                          <th className="p-2.5">Lane</th>
                          <th className="p-2.5">Chapters</th>
                          <th className="p-2.5">UI Trial Model (`0 Theos`)</th>
                          <th className="p-2.5">Remote Branch & Rev</th>
                          <th className="p-2.5">Step 1 Ready / Step 2 Held</th>
                          <th className="p-2.5">Cross-Reviewer</th>
                          <th className="p-2.5">Independent Acceptance</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-parchment-100">
                        {data.lanes.map((l) => (
                          <tr key={l.lane}>
                            <td className="p-2.5 font-semibold">{l.lane}</td>
                            <td className="p-2.5 font-mono">{l.chapters}</td>
                            <td className="p-2.5">{l.trialModel}</td>
                            <td className="p-2.5 font-mono text-[11px]">
                              {l.remoteRef} ({l.remoteRev})
                            </td>
                            <td className="p-2.5">
                              Step 1: {l.step1ReadyCount}/4 | Step 2 held: {l.step2DraftCount}/4
                            </td>
                            <td className="p-2.5">{l.reviewTarget}</td>
                            <td className="p-2.5">
                              <span className="px-2 py-0.5 rounded border bg-slate-100 text-slate-700 text-[11px]">
                                {l.independentReview}
                              </span>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                  <div className="bg-white rounded-lg border border-parchment-200 p-4 space-y-1.5">
                    <div className="font-bold text-sm">Role Accountability (`R2-071`)</div>
                    <div>
                      <span className="font-semibold">Chief1 (`chief`):</span> `arena/deepai-master-factory` ({data.meta.headRevision}); owns Step 1 source index, `CANDIDATE-MH-TOC-SKELETON-01`, prompt pack, `webapp/` evidence UI, and fleet integration.
                    </div>
                    <div>
                      <span className="font-semibold">Chief2 (`deepai-avd`):</span> Distinct `deepai-avd` ACK & canonical merged discussion MD + OCR mapping slice still pending (`NOT_STARTED_ON_REMOTE`).
                    </div>
                    <div>
                      <span className="font-semibold">Kilo (`arena/f3417d95-mp`):</span> `45c53bca` (12 SVG drafts merged as unpromoted at `8bdb25dc`; `.twin.html` companions & ID remapping pending).
                    </div>
                    <div>
                      <span className="font-semibold">Researcher 2 (`arena/0bc8aeb1-mp`):</span> `{data.meta.remoteRefs['origin/arena/0bc8aeb1-mp'] || 'latest'}`; non-author gatekeeper & byte/source validator.
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* TAB 4: Coordination Events */}
            {tab === 'events' && (
              <div className="bg-white rounded-lg border border-parchment-200 p-4 space-y-3">
                <div className="flex items-center justify-between">
                  <h2 className="font-bold text-sm">Latest Saved Coordination Events (`work/coordination-v1/data/events/`)</h2>
                  <span className="text-[11px] text-ink-500">Static JSON records (NOT live token stream)</span>
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs">
                    <thead className="bg-parchment-100 border-b border-parchment-200">
                      <tr>
                        <th className="p-2.5">Time (UTC)</th>
                        <th className="p-2.5">Actor</th>
                        <th className="p-2.5">Kind</th>
                        <th className="p-2.5">To</th>
                        <th className="p-2.5">Summary / Reference</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-parchment-100">
                      {data.events.map((e, i) => (
                        <tr key={`${e.id}-${i}`}>
                          <td className="p-2.5 font-mono text-[11px] whitespace-nowrap">{e.time}</td>
                          <td className="p-2.5 font-semibold">{e.actor}</td>
                          <td className="p-2.5 font-mono text-[11px]">{e.kind}</td>
                          <td className="p-2.5">{e.to || '-'}</td>
                          <td className="p-2.5">{e.summary}</td>
                        </tr>
                      ))}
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
