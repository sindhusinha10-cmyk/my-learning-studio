'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import {
  FileText,
  CheckCircle2,
  AlertTriangle,
  ShieldCheck,
  Database,
  List,
} from 'lucide-react';
import { cn } from '@/lib/utils';

interface ValidationResult {
  file: string;
  twinFile: string;
  twinExists: boolean;
  emDash: number;
  enDash: number;
  dashFree: boolean;
  xmlWellFormed: boolean;
  xmlError?: string;
  snippets: string[];
  status: 'PASS' | 'FAIL';
}

interface ValidationResponse {
  repoRoot: string;
  svgDir: string;
  totals: {
    total: number;
    pass: number;
    fail: number;
    dashViolations: number;
    xmlFailures: number;
    missingTwins: number;
  };
  results: ValidationResult[];
}

export default function ValidationPage() {
  const [data, setData] = useState<ValidationResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch('/api/validation', { cache: 'no-store' })
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then((json: ValidationResponse) => {
        setData(json);
        setLoading(false);
      })
      .catch((err: any) => {
        setError(err?.message || 'Failed to load validation results');
        setLoading(false);
      });
  }, []);

  return (
    <div className="min-h-screen bg-parchment-50 text-ink-900 font-sans">
      <header className="bg-white border-b border-parchment-200 sticky top-0 z-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 py-4 flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <Link
              href="/"
              className="inline-flex items-center gap-1.5 text-xs font-medium text-ink-600 hover:text-ink-900 px-2.5 py-1.5 rounded-md bg-parchment-100 border border-parchment-200"
            >
              <span className="w-3 h-3 mr-1">←</span>
              <span>Forge Home</span>
            </Link>
            <div>
              <h1 className="text-lg font-bold text-ink-900">Validation Tools - SVG & Accessibility Audit</h1>
              <p className="text-xs text-ink-500">
                Runs nodash.py zero-dash checks, XML well-formedness, and .twin.html accessibility coverage on all MH SVGs
              </p>
            </div>
          </div>
          <Link
            href="/subject/history/modern"
            className="px-3 py-1.5 rounded-md text-xs font-semibold bg-parchment-100 border border-parchment-200 hover:bg-parchment-200"
          >
            ← History Evidence Page
          </Link>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 py-6 space-y-6">
        {error && (
          <div className="p-4 rounded-lg bg-rose-50 border border-rose-200 text-rose-800 text-sm">
            Error loading validation results: {error}
          </div>
        )}

        {data && (
          <>
            {/* Totals Panel */}
            <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
              <h2 className="text-lg font-bold text-ink-900 mb-4 flex items-center gap-2">
                <ShieldCheck className="w-5 h-5 text-accent-blue" />
                Validation Totals
              </h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">
                <div className="bg-white p-4 rounded border border-parchment-200">
                  <div className="text-xs text-ink-500 uppercase mb-1">Total SVGs</div>
                  <div className="text-2xl font-bold text-ink-900">{data.totals.total}</div>
                </div>
                <div className="bg-white p-4 rounded border border-parchment-200">
                  <div className="text-xs text-ink-500 uppercase mb-1">Pass</div>
                  <div className="text-2xl font-bold text-sage">{data.totals.pass}</div>
                </div>
                <div className="bg-white p-4 rounded border border-parchment-200">
                  <div className="text-xs text-ink-500 uppercase mb-1">Fail</div>
                  <div className="text-2xl font-bold text-crimson">{data.totals.fail}</div>
                </div>
                <div className="bg-white p-4 rounded border border-parchment-200">
                  <div className="text-xs text-ink-500 uppercase mb-1">Missing .twin.html</div>
                  <div className="text-2xl font-bold text-amber-700">{data.totals.missingTwins}</div>
                </div>
              </div>
              <div className="mt-4 p-3 bg-parchment-200 rounded border border-parchment-300">
                <p className="text-xs text-ink-600 space-y-1">
                  <span className="font-semibold">Dash violations:</span> {data.totals.dashViolations} &nbsp;|&nbsp;
                  <span className="font-semibold">XML failures:</span> {data.totals.xmlFailures}
                </p>
                <p className="text-xs text-ink-600">
                  <span className="font-semibold">SVG directory:</span> {data.svgDir}
                </p>
              </div>
            </section>

            {/* Results Table */}
            <section className="bg-white border border-parchment-200 rounded-lg p-6 shadow-sm">
              <h2 className="text-lg font-bold text-ink-900 mb-4">SVG Validation Results</h2>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs">
                  <thead className="bg-parchment-100 border-b border-parchment-200">
                    <tr>
                      <th className="p-3 w-1/3">SVG File</th>
                      <th className="p-3 w-1/6 text-center">.twin.html</th>
                      <th className="p-3 w-1/6 text-center">Zero-Dash</th>
                      <th className="p-3 w-1/6 text-center">XML Valid</th>
                      <th className="p-3 w-1/6 text-center">Status</th>
                      <th className="p-3 w-1/3">Violations</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-parchment-100">
                    {data.results.map((r) => (
                      <tr key={r.file} className={cn('hover:bg-parchment-50', r.status === 'FAIL' ? 'bg-rose-50/50' : '')}>
                        <td className="p-3 font-mono text-[11px]">{r.file}</td>
                        <td className="p-3 text-center">
                          {r.twinExists ? (
                            <span className="badge badge-success">✓ EXISTS</span>
                          ) : (
                            <span className="badge badge-warning">✗ MISSING</span>
                          )}
                        </td>
                        <td className="p-3 text-center">
                          {r.dashFree ? (
                            <span className="badge badge-success">✓ CLEAN</span>
                          ) : (
                            <span className="badge badge-warning">✗ {r.emDash + r.enDash} DASHES</span>
                          )}
                        </td>
                        <td className="p-3 text-center">
                          {r.xmlWellFormed ? (
                            <span className="badge badge-success">✓ VALID</span>
                          ) : (
                            <span className="badge badge-warning">✗ INVALID</span>
                          )}
                        </td>
                        <td className="p-3 text-center">
                          <span
                            className={cn(
                              'px-2 py-0.5 rounded text-[10px] font-bold border',
                              r.status === 'PASS'
                                ? 'bg-green-100 text-green-700 border-green-200'
                                : 'bg-rose-100 text-rose-700 border-rose-200'
                            )}
                          >
                            {r.status}
                          </span>
                        </td>
                        <td className="p-3 text-[10px] text-ink-600 font-mono">
                          {r.emDash > 0 && r.snippets.some((s) => s.includes('\u2014')) ? `em-dash: ${r.emDash}` : ''}
                          {r.enDash > 0 && r.snippets.some((s) => s.includes('\u2013')) ? `en-dash: ${r.enDash}` : ''}
                          {!r.xmlWellFormed ? `XML: ${r.xmlError}` : ''}
                          {r.emDash === 0 && r.enDash === 0 && r.xmlWellFormed ? 'Clean' : ''}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {/* Detail snippets for failures */}
              {data.results.some((r) => r.status === 'FAIL') && (
                <div className="mt-6">
                  <h3 className="text-sm font-bold text-ink-700 mb-2">Failure Details</h3>
                  {data.results
                    .filter((r) => r.status === 'FAIL')
                    .map((r) => (
                      <div key={r.file} className="p-3 bg-rose-50 rounded border border-rose-200 mb-3">
                        <div className="font-semibold text-rose-900 text-xs mb-1">{r.file}</div>
                        <ul className="text-xs text-rose-700 space-y-1 list-disc list-inside">
                          {r.emDash > 0 && (
                            <li>Em-dash (U+2014) found: {r.snippets.filter((s) => s.includes('\u2014')).slice(0, 3).join('; ')}</li>
                          )}
                          {r.enDash > 0 && (
                            <li>En-dash (U+2013) found: {r.snippets.filter((s) => s.includes('\u2013')).slice(0, 3).join('; ')}</li>
                          )}
                          {!r.xmlWellFormed && (
                            <li>XML not well-formed: {r.xmlError}</li>
                          )}
                          {!r.twinExists && (
                            <li>Missing .twin.html accessibility companion: {r.twinFile}</li>
                          )}
                        </ul>
                      </div>
                    ))}
                </div>
              )}
            </section>
          </>
        )}
      </main>
    </div>
  );
}