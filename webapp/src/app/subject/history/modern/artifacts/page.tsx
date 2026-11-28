import Link from 'next/link';
import { ARTIFACTS, resolveArtifact } from '@/lib/modern-history-artifact';

export const dynamic = 'force-dynamic';

type SearchValue = string | string[] | undefined;

interface PageProps {
  searchParams?: Record<string, SearchValue>;
}

const ARTIFACT_STAGE: Record<string, 1 | 2 | 3> = {
  'source-map': 1,
  'step1-validation': 1,
  'our-data': 2,
  'step2-validation': 2,
  'complete-data': 3,
  'step3-validation': 3,
};

const ARTIFACT_LABEL: Record<string, string> = {
  'source-map': 'Step 1 source map',
  'step1-validation': 'Step 1 validation report',
  'our-data': 'Step 2 OurData',
  'step2-validation': 'Step 2 validation report',
  'complete-data': 'Step 3 complete data',
  'step3-validation': 'Step 3 validation report',
};

const CHAPTER_IDS = Array.from({ length: 20 }, (_, i) => `MH-${String(i + 1).padStart(2, '0')}`);

function first(value: SearchValue): string | undefined {
  if (Array.isArray(value)) return value[0];
  return value;
}

function normalizeChapter(value: SearchValue): string {
  const raw = (first(value) || 'MH-01').toUpperCase();
  return CHAPTER_IDS.includes(raw) ? raw : 'MH-01';
}

const stateClass = (state: string) => {
  if (state === 'OK') return 'bg-emerald-100 text-emerald-900 border-emerald-300';
  if (state === 'INVALID_JSON') return 'bg-rose-100 text-rose-900 border-rose-300';
  if (state === 'MISSING') return 'bg-amber-100 text-amber-900 border-amber-300';
  return 'bg-slate-200 text-slate-800 border-slate-400';
};

export default function ModernHistoryArtifactsPage({ searchParams }: PageProps) {
  const params = searchParams || {};
  const chapter = normalizeChapter(params.chapter);

  const rawArtifact = (first(params.artifact) || 'source-map').toLowerCase();
  const artifact = (ARTIFACTS as readonly string[]).includes(rawArtifact) ? rawArtifact : 'source-map';

  const rawStage = first(params.stage);
  const stage = rawStage && ['1', '2', '3'].includes(rawStage) ? rawStage : String(ARTIFACT_STAGE[artifact] || 1);

  const query = new URLSearchParams({ chapter, stage, artifact });
  const { status, payload } = resolveArtifact(query);

  const hrefFor = (nextArtifact: string) => {
    const q = new URLSearchParams({
      chapter,
      stage: String(ARTIFACT_STAGE[nextArtifact] || stage),
      artifact: nextArtifact,
    });
    return `/subject/history/modern/artifacts?${q.toString()}`;
  };

  return (
    <div className="min-h-screen bg-parchment-50 text-ink-900 font-sans">
          <div className="flex flex-wrap gap-2">
            <Link
              href="/subject/history/modern"
              className="inline-flex items-center gap-1.5 text-xs px-2.5 py-1.5 rounded-md bg-parchment-100 border border-parchment-200"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              Back to Modern History workbench
            </Link>
            <Link
              href="/subject/history/modern/run-logs"
              className="inline-flex items-center gap-1.5 text-xs px-2.5 py-1.5 rounded-md bg-white border border-parchment-300 hover:bg-parchment-50"
            >
              Run Logs
            </Link>
          </div>
              Back to Modern History workbench
            </Link>
            <h1 className="text-lg font-bold mt-2">Stage artifact drilldown (read-only)</h1>
            <p className="text-xs text-ink-600 mt-1">
              Full source map, validation reports, OurData and complete-data text from the factory disk only. Static
              server render of saved files, not a live worker stream.
            </p>
          </div>
          <form method="GET" action="/subject/history/modern/artifacts" className="flex items-end gap-2">
            <label className="text-xs font-semibold text-ink-700 block mb-1" htmlFor="chapter">
              Chapter
            </label>
            <select
              id="chapter"
              name="chapter"
              defaultValue={chapter}
              className="text-xs border border-parchment-300 rounded-md bg-white px-2 py-1.5"
            >
              {CHAPTER_IDS.map((id) => (
                <option key={id} value={id}>
                  {id}
                </option>
              ))}
            </select>
            <input type="hidden" name="artifact" value={artifact} />
            <input type="hidden" name="stage" value={stage} />
            <button
              type="submit"
              className="text-xs font-semibold px-3 py-1.5 rounded-md bg-ink-900 text-white hover:bg-ink-800"
            >
              Open
            </button>
          </form>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-4 sm:px-6 py-6 space-y-5">
        <nav className="flex flex-wrap gap-2">
          {ARTIFACTS.map((a) => (
            <Link
              key={a}
              href={hrefFor(a)}
              className={
                a === artifact
                  ? 'px-3 py-1.5 rounded-md text-xs font-semibold bg-ink-900 text-white'
                  : 'px-3 py-1.5 rounded-md text-xs font-semibold bg-white border border-parchment-200 text-ink-700 hover:bg-parchment-100'
              }
            >
              {ARTIFACT_LABEL[a]}
            </Link>
          ))}
        </nav>

        <section className="bg-white rounded-lg border border-parchment-200 p-4">
          <div className="flex flex-wrap items-center gap-3 text-xs">
            <span className="font-mono font-bold text-sm">{payload.chapter ?? chapter}</span>
            <span className="px-2 py-0.5 rounded border font-semibold bg-parchment-100 border-parchment-200">
              Stage {payload.stage ?? stage}
            </span>
            <span
              className={
                'px-2 py-0.5 rounded border font-semibold ' + stateClass(status === 400 ? 'NOT_FOUND' : payload.parse_state)
              }
            >
              {status === 400 ? `REJECTED (${payload.error_code})` : payload.parse_state}
            </span>
            {payload.error_code && status !== 400 ? (
              <span className="px-2 py-0.5 rounded border font-semibold bg-parchment-100 border-parchment-300">
                error_code: {payload.error_code}
              </span>
            ) : null}
          </div>

          <dl className="grid grid-cols-1 md:grid-cols-2 gap-x-6 gap-y-2 mt-4 text-xs">
            <div>
              <dt className="font-semibold text-ink-700">Resolved path</dt>
              <dd className="font-mono text-[11px] text-ink-800 break-all mt-0.5">{payload.path ?? 'None'}</dd>
            </div>
            <div>
              <dt className="font-semibold text-ink-700">SHA-256</dt>
              <dd className="font-mono text-[11px] text-ink-800 break-all mt-0.5">{payload.sha256 ?? 'Not available'}</dd>
            </div>
            <div>
              <dt className="font-semibold text-ink-700">Bytes</dt>
              <dd className="font-mono text-[11px] text-ink-800 mt-0.5">{payload.bytes ?? 'Not available'}</dd>
            </div>
            <div>
              <dt className="font-semibold text-ink-700">Truncated at 200000 characters</dt>
              <dd className="font-mono text-[11px] text-ink-800 mt-0.5">{String(payload.truncated)}</dd>
            </div>
          </dl>

          {status === 400 ? (
            <p className="mt-4 text-xs text-rose-800 bg-rose-50 border border-rose-200 rounded-md p-3">
              Request rejected: {(payload as any).error || 'Invalid query parameters.'}
            </p>
          ) : null}

          {payload.parse_state === 'MISSING' ? (
            <p className="mt-4 text-xs text-amber-900 bg-amber-50 border border-amber-200 rounded-md p-3">
              MISSING: the expected artifact directory exists on this revision, but this file was not produced. Nothing
              here is accepted evidence; the stage is not proven complete by a count or a badge.
            </p>
          ) : null}

          {payload.parse_state === 'NOT_FOUND' && status !== 400 ? (
            <p className="mt-4 text-xs text-slate-800 bg-slate-100 border border-slate-300 rounded-md p-3">
              NOT_FOUND: no candidate location for this artifact exists on this factory revision (for example
              data/modern-history/complete-data/ is absent). Producer stage files may live only on unmerged squad refs,
              which this viewer does not read.
            </p>
          ) : null}

          {payload.parse_state === 'INVALID_JSON' ? (
            <p className="mt-4 text-xs text-rose-900 bg-rose-50 border border-rose-200 rounded-md p-3">
              INVALID_JSON: the file exists but does not parse as JSON. Raw text is shown below for diagnosis.
            </p>
          ) : null}

          {payload.error_code === 'LEGACY_CROSSWALK_FILE' ? (
            <p className="mt-4 text-xs text-ink-700 bg-parchment-100 border border-parchment-300 rounded-md p-3">
              Resolved through the candidate skeleton legacy join key, so this is a partial legacy H-id OurData file, not
              a chapter-owned Step 2 artifact. Scope and join status stay open questions.
            </p>
          ) : null}
        </section>

        <section className="bg-white rounded-lg border border-parchment-200 overflow-hidden">
          <div className="px-4 py-2 border-b border-parchment-200 flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-xs font-bold">
              Raw artifact text ({payload.parse_state === 'OK' || payload.parse_state === 'INVALID_JSON' ? 'as saved on disk' : 'no file to read'})
            </h2>
            <span className="text-[11px] text-ink-500">Internal evidence viewer. Not a rights-cleared public export.</span>
          </div>
          <pre className="p-4 text-[11px] leading-relaxed font-mono whitespace-pre-wrap break-all max-h-[70vh] overflow-auto bg-parchment-50 text-ink-900">
            {payload.content && payload.content.length > 0
              ? payload.content
              : payload.parse_state === 'OK'
              ? 'EMPTY_FILE_ON_DISK: file parsed but contained no readable text.'
              : `No content returned (${payload.parse_state}${payload.error_code ? ` / ${payload.error_code}` : ''}).`}
          </pre>
          {payload.truncated ? (
            <div className="px-4 py-2 border-t border-parchment-200 text-[11px] text-amber-900 bg-amber-50">
              TRUNCATED: showing the first 200000 characters of {payload.bytes} bytes. Read the file at the path above for
              the full document.
            </div>
          ) : null}
        </section>
      </main>
    </div>
  );
}
