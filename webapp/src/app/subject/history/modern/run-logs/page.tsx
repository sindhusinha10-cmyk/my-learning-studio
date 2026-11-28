import Link from 'next/link';
import { getRunLogs } from '@/lib/modern-history-run-logs';

export const dynamic = 'force-dynamic';
export const revalidate = 0;

function shortSha(sha: string | null): string {
  if (!sha) return '—';
  return sha.length > 12 ? sha.slice(0, 12) : sha;
}

function statusTone(status: string | null): string {
  const s = (status || '').toUpperCase();
  if (s.includes('READY') || s.includes('PASS') || s.includes('OK')) return 'bg-green-100 text-green-800 border-green-200';
  if (s.includes('FAIL') || s.includes('BLOCK') || s.includes('ERROR')) return 'bg-red-100 text-red-800 border-red-200';
  if (s.includes('PENDING') || s.includes('REVIEW')) return 'bg-amber-100 text-amber-800 border-amber-200';
  return 'bg-gray-100 text-gray-700 border-gray-200';
}

function sourceTone(source: string): string {
  if (source === 'remote-branch') return 'bg-blue-100 text-blue-800 border-blue-200';
  if (source === 'local') return 'bg-emerald-100 text-emerald-800 border-emerald-200';
  if (source === 'mixed') return 'bg-purple-100 text-purple-800 border-purple-200';
  return 'bg-gray-100 text-gray-700 border-gray-200';
}

export default function ModernHistoryRunLogsPage() {
  const payload = getRunLogs();
  const chapters = payload.chapters;
  const withSteps = chapters.filter((c) => c.steps.length > 0);
  const remoteChapters = chapters.filter((c) => c.steps.some((s) => s.source === 'remote-branch'));

  return (
    <div className="min-h-screen bg-parchment-50 text-ink-900">
      <header className="border-b border-parchment-300 bg-parchment-100/90 backdrop-blur-sm sticky top-0 z-20">
        <div className="max-w-7xl mx-auto px-4 py-4 flex flex-wrap items-center justify-between gap-3">
          <div>
            <p className="text-[11px] uppercase tracking-[0.2em] text-ink-500">Modern History · Factory</p>
            <h1 className="font-serif text-2xl font-bold">Per-Step Run Logs</h1>
            <p className="text-sm text-ink-600 mt-1">
              Read-only view of step validation runs. MH-05..20 are read from their remote squad branches.
            </p>
          </div>
          <div className="flex gap-2">
            <Link href="/subject/history/modern/artifacts" className="text-xs px-3 py-1.5 rounded-md bg-white border border-parchment-300 hover:bg-parchment-50">Artifact Drilldown</Link>
            <Link href="/subject/history/modern" className="text-xs px-3 py-1.5 rounded-md bg-white border border-parchment-300 hover:bg-parchment-50">Modern History</Link>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-6 space-y-6">
        <section className="grid grid-cols-2 md:grid-cols-4 gap-3">
          <div className="bg-white rounded-lg border border-parchment-200 p-4">
            <div className="text-[11px] uppercase tracking-wide text-ink-500">Chapters</div>
            <div className="text-2xl font-bold font-mono">{chapters.length}</div>
          </div>
          <div className="bg-white rounded-lg border border-parchment-200 p-4">
            <div className="text-[11px] uppercase tracking-wide text-ink-500">With Step Logs</div>
            <div className="text-2xl font-bold font-mono">{withSteps.length}</div>
          </div>
          <div className="bg-white rounded-lg border border-parchment-200 p-4">
            <div className="text-[11px] uppercase tracking-wide text-ink-500">Remote-Branch Reads</div>
            <div className="text-2xl font-bold font-mono">{remoteChapters.length}</div>
          </div>
          <div className="bg-white rounded-lg border border-parchment-200 p-4">
            <div className="text-[11px] uppercase tracking-wide text-ink-500">Generated</div>
            <div className="text-xs font-mono text-ink-700 mt-2 break-all">{payload.generatedAt}</div>
          </div>
        </section>

        {payload.warnings.length > 0 && (
          <section className="bg-amber-50 border border-amber-200 rounded-lg p-4">
            <h2 className="font-semibold text-amber-900 mb-2">Warnings</h2>
            <ul className="list-disc pl-5 text-sm text-amber-800 space-y-1">
              {payload.warnings.map((w, i) => <li key={i}>{w}</li>)}
            </ul>
          </section>
        )}

        <section className="space-y-4">
          {chapters.map((chapter) => (
            <article key={chapter.chapter} className="bg-white rounded-lg border border-parchment-200 overflow-hidden">
              <div className="px-4 py-3 border-b border-parchment-200 bg-parchment-50 flex flex-wrap items-center gap-2 justify-between">
                <div>
                  <h2 className="font-serif text-lg font-bold">
                    {chapter.chapter}{chapter.title ? <span className="font-normal text-ink-600"> — {chapter.title}</span> : null}
                  </h2>
                  <div className="flex flex-wrap gap-2 mt-1 text-[11px]">
                    <span className={`px-2 py-0.5 rounded border ${sourceTone(chapter.source)}`}>source: {chapter.source}</span>
                    {chapter.branch && <span className="px-2 py-0.5 rounded border bg-slate-100 text-slate-700 border-slate-200 font-mono">{chapter.branch}</span>}
                  </div>
                </div>
                <div className="text-xs text-ink-500 font-mono">{chapter.steps.length} step log(s)</div>
              </div>

              {chapter.steps.length === 0 ? (
                <div className="px-4 py-4 text-sm text-ink-500">No step validation logs found for this chapter.</div>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="text-left text-[11px] uppercase tracking-wide text-ink-500 border-b border-parchment-200 bg-white">
                        <th className="px-4 py-2">Step</th>
                        <th className="px-4 py-2">Input Hash</th>
                        <th className="px-4 py-2">Command Run</th>
                        <th className="px-4 py-2">Validator Result</th>
                        <th className="px-4 py-2">Commit SHA</th>
                      </tr>
                    </thead>
                    <tbody>
                      {chapter.steps.map((step) => (
                        <tr key={step.step} className="border-b border-parchment-100 align-top">
                          <td className="px-4 py-3">
                            <div className="font-medium">{step.stepLabel}</div>
                            <div className="text-[11px] text-ink-500 font-mono mt-1">{step.artifactPath}</div>
                            <span className={`inline-block mt-1 text-[10px] px-1.5 py-0.5 rounded border ${sourceTone(step.source)}`}>{step.source}</span>
                          </td>
                          <td className="px-4 py-3">
                            {step.inputHash ? (
                              <div>
                                <code className="text-[11px] bg-parchment-100 px-1.5 py-0.5 rounded break-all">{step.inputHash}</code>
                                {step.inputHashField && <div className="text-[11px] text-ink-500 mt-1">field: {step.inputHashField}</div>}
                              </div>
                            ) : <span className="text-ink-400">—</span>}
                          </td>
                          <td className="px-4 py-3">
                            {step.commandRun ? (
                              <div>
                                <div className="text-xs whitespace-pre-wrap break-words font-mono bg-parchment-50 border border-parchment-200 rounded p-2 max-w-xl">{step.commandRun}</div>
                                <div className="text-[11px] text-ink-500 mt-1">source: {step.commandRunSource}</div>
                              </div>
                            ) : <span className="text-ink-400">—</span>}
                          </td>
                          <td className="px-4 py-3">
                            <div className="flex flex-wrap gap-2 items-center">
                              <span className={`text-[11px] px-2 py-0.5 rounded border ${statusTone(step.validatorResult.status)}`}>
                                {step.validatorResult.status ?? 'UNKNOWN'}
                              </span>
                              {step.validatorResult.summary && <span className="text-[11px] text-ink-600">{step.validatorResult.summary}</span>}
                            </div>
                            {step.validatorResult.checks && (
                              <details className="mt-2">
                                <summary className="text-[11px] text-ink-500 cursor-pointer">checks</summary>
                                <pre className="text-[11px] mt-1 bg-parchment-50 border border-parchment-200 rounded p-2 overflow-x-auto max-w-xl">{JSON.stringify(step.validatorResult.checks, null, 2)}</pre>
                              </details>
                            )}
                          </td>
                          <td className="px-4 py-3">
                            {step.commitSha ? (
                              <div>
                                <code className="text-[11px] bg-parchment-100 px-1.5 py-0.5 rounded">{shortSha(step.commitSha)}</code>
                                <div className="text-[11px] text-ink-500 mt-1 break-all font-mono">{step.commitSha}</div>
                                {step.commitSubject && <div className="text-[11px] text-ink-600 mt-1 max-w-xs">{step.commitSubject}</div>}
                              </div>
                            ) : <span className="text-ink-400">—</span>}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </article>
          ))}
        </section>
      </main>
    </div>
  );
}
