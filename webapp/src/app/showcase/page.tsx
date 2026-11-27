'use client';

import { useState, useEffect } from 'react';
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
} from 'lucide-react';
import { cn } from '@/lib/utils';
import { MH_SHOWCASE_DATA } from '@/lib/mhShowcaseData';

interface ChapterRow {
  chapter_id: string;
  title: string;
  squad: string;
  branch: string | null;
  commit_sha: string | null;
  step1_pushed: boolean;
  step2_pushed: boolean;
  step3_pushed: boolean;
  our_data_claims: number | null;
  independent_acceptance: string;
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

function formatSha(sha: string | null): string {
  if (!sha) return '-';
  return sha.slice(0, 8);
}

function formatClaims(claims: number | null): string {
  if (claims === null) return '-';
  return claims.toString();
}

export default function MhShowcasePage() {
  const data = MH_SHOWCASE_DATA;
  const chapters: ChapterRow[] = data.chapters.map((c) => ({
    chapter_id: c.chapter_id,
    title: c.title,
    squad: c.squad,
    branch: c.branch,
    commit_sha: c.commit_sha,
    step1_pushed: c.step1_pushed,
    step2_pushed: c.step2_pushed,
    step3_pushed: c.step3_pushed,
    our_data_claims: c.our_data_claims,
    independent_acceptance: c.independent_acceptance,
  }));

  const corpus = data.source_corpus_summary;
  const totals = data.totals;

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
              <strong>Gate:</strong> {data.current_gate} &nbsp;|&nbsp;
              <strong>Source:</strong> origin/arena/deepai-master-factory @ 97ae4a7d
            </p>
            <p className="text-xs text-ink-500">
              No live token stream; saved artifacts only. Read-only view from origin/arena/deepai-master-factory @ 97ae4a7d.
            </p>
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-7xl mx-auto px-4 py-6 space-y-8">
        {/* Corpus Summary Section */}
        <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
          <h2 className="text-lg font-bold text-ink-900 mb-4 flex items-center gap-2">
            <FileText className="w-5 h-5 text-accent-blue" />
            25-Book Corpus Status
          </h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-ink-500 uppercase mb-1">Total PDFs</div>
              <div className="text-2xl font-bold text-ink-900">{corpus.total_modern_pdfs}</div>
            </div>
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-sage uppercase mb-1">Text Extractable</div>
              <div className="text-2xl font-bold text-sage">{corpus.by_status.TEXT_EXTRACTABLE}</div>
            </div>
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-accent-blue uppercase mb-1">OCR Needed</div>
              <div className="text-2xl font-bold text-accent-blue">{corpus.by_status.SCAN_OR_WATERMARK_OCR_NEEDED}</div>
            </div>
            <div className="bg-parchment-50 p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-crimson uppercase mb-1">Unreadable Error</div>
              <div className="text-2xl font-bold text-crimson">{corpus.by_status.UNREADABLE_ERROR}</div>
            </div>
          </div>

          <div className="bg-amber-50 p-4 rounded border border-amber-100 mb-6">
            <h3 className="text-sm font-bold text-amber-800 mb-2 flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-amber-600" />
              MP GK Corpus Blocked
            </h3>
            <p className="text-sm text-amber-700">{corpus.mp_gk_corpus}</p>
          </div>

          <h3 className="text-sm font-semibold text-ink-700 mb-2">Source File Breakdown</h3>
          <div className="overflow-x-auto">
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="text-left text-ink-500 border-b border-parchment-200">
                  <th className="p-3 w-1/3">Filename</th>
                  <th className="p-3 w-1/6 text-right">Pages</th>
                  <th className="p-3 w-1/3">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-parchment-100">
                {corpus.sources.map((s) => (
                  <tr key={s.filename} className="hover:bg-parchment-50">
                    <td className="p-3 font-mono text-xs">{s.filename}</td>
                    <td className="p-3 text-xs text-right">{s.pages === null ? '-' : s.pages}</td>
                    <td className="p-3 text-xs">
                      <span className={cn(
                        'px-2 py-0.5 rounded text-xs font-medium border',
                        s.status === 'TEXT_EXTRACTABLE'
                          ? 'bg-green-100 text-green-700 border-green-200'
                          : s.status === 'SCAN_OR_WATERMARK_OCR_NEEDED'
                          ? 'bg-amber-100 text-amber-800 border-amber-200'
                          : 'bg-gray-100 text-gray-600 border-gray-200'
                      )}>
                        {s.status}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        {/* Chapter Status Table */}
        <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
          <h2 className="text-lg font-bold text-ink-900 mb-4 flex items-center gap-2">
            <Activity className="w-5 h-5 text-accent-blue" />
            Chapter Pipeline Status (MH-01 to MH-20)
          </h2>
          <p className="text-sm text-ink-600 mb-4">
            Independent acceptance is shown honestly as <span className="font-medium text-amber-800">PENDING</span> —
            no chapter has been independently accepted. Steps marked NOT_PUSHED have no remote artifacts yet.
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
                </tr>
              </thead>
              <tbody className="divide-y divide-parchment-100">
                {chapters.map((c) => (
                  <tr key={c.chapter_id} className="hover:bg-parchment-50 group">
                    <td className="p-3 font-mono text-xs font-bold">{c.chapter_id}</td>
                    <td className="p-3 text-xs max-w-[200px] truncate" title={c.title}>{c.title}</td>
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
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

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
                    step1Ready: 0,
                    step2Draft: 0,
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
              <div className="text-2xl font-bold text-sage">{totals.step1_pushed}</div>
            </div>
            <div className="bg-white p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-ink-500 uppercase mb-1">Step 2 Pushed</div>
              <div className="text-2xl font-bold text-sage">{totals.step2_pushed}</div>
            </div>
            <div className="bg-white p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-ink-500 uppercase mb-1">Step 3 Pushed</div>
              <div className="text-2xl font-bold text-sage">{totals.step3_pushed}</div>
            </div>
            <div className="bg-white p-4 rounded border border-parchment-200">
              <div className="text-xs font-semibold text-crimson uppercase mb-1">Independently Accepted</div>
              <div className="text-2xl font-bold text-crimson">{totals.independent_accepted}</div>
            </div>
          </div>
          <div className="mt-4 p-3 bg-parchment-200 rounded border border-parchment-300">
            <p className="text-xs text-ink-600">
              <strong>JSON files checked:</strong> {totals.json_files_checked} &nbsp;|&nbsp;
              <strong>Valid:</strong> {totals.json_files_valid} &nbsp;|&nbsp;
              <strong>Zero-dash valid:</strong> {totals.zero_dash_files_valid}
            </p>
            <p className="text-xs text-ink-600 mt-1">
              <strong>Kilo visual branch:</strong> {data.kilo_visual_branch.branch} @ {data.kilo_visual_branch.commit_sha.slice(0,8)}
            </p>
            <p className="text-xs text-ink-600 mt-1">
              <strong>Lane 5 alternate:</strong> {data.lane5_alternate_branch.branch} @ {data.lane5_alternate_branch.commit_sha.slice(0,8)}
            </p>
          </div>
        </section>
      </main>
    </div>
  );
}
