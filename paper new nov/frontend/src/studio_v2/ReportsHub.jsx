import React, { useMemo, useState } from 'react';
import { useLiveJson } from './library.js';
import { EmptyState, ErrorBanner, LoadingRow } from './LiveState.jsx';

// Reports & Allure Hub: two views over the same live data.
//  - By Feature & User Stories: /api/v2/subjects/{slug}/reports/traceability
//  - By Pipeline Step: gate reports + /api/v2/allure/runs
// Global (all books) or scoped to one book. No demo rows: empty says so.
function asList(value) {
  if (Array.isArray(value)) return value;
  if (value === null || value === undefined || value === '') return [];
  return [value];
}
const PIPELINE_STEPS = ['step0', 'step1', 'step2', 'step3', 'step4', 'step5'];

// Per-step blueprints for the pipeline view: Image, SVG, Writing and the
// AI Thought vs Delivered pair. Rendered as text only (never as raw HTML).
// Each step gets its own hook instance through this child component.
function BlueprintBlock({ apiBase, slug, step }) {
  const live = useLiveJson(
    apiBase,
    slug && step
      ? `/api/v2/subjects/${encodeURIComponent(slug)}/steps/${encodeURIComponent(step)}/blueprints`
      : null
  );
  const data = live.data || {};
  const parts = [
    ['Image Blueprint', data.image_blueprint],
    ['SVG Blueprint', data.svg_blueprint],
    ['Writing Blueprint', data.writing_blueprint],
  ].filter(([, value]) => value);
  const hasAny = parts.length > 0 || data.ai_thought || data.ai_delivered;
  if (!slug) {
    return <p className="mt-2 text-[11px] text-[var(--muted-foreground)]">Pick a book to see its blueprints.</p>;
  }
  if (live.loading) {
    return <p className="mt-2 text-[11px] text-[var(--muted-foreground)]">Loading blueprints...</p>;
  }
  if (live.error) {
    return <p className="mt-2 text-[11px] text-[var(--danger)]">Blueprints: {live.error}</p>;
  }
  if (!hasAny) {
    return <p className="mt-2 text-[11px] text-[var(--muted-foreground)]">No blueprints recorded for this step.</p>;
  }
  return (
    <div className="mt-2 space-y-1.5 border-t border-[var(--border)] pt-2">
      {parts.map(([label, value]) => (
        <details key={label} className="rounded-lg border border-[var(--border)] px-2.5 py-1.5 text-[11px]">
          <summary className="cursor-pointer font-semibold text-[var(--text)]">{label}</summary>
          <pre className="mt-1 whitespace-pre-wrap break-words font-[var(--sans)] text-[var(--muted-foreground)]">{String(value)}</pre>
        </details>
      ))}
      {(data.ai_thought || data.ai_delivered) && (
        <div className="grid gap-1.5 sm:grid-cols-2">
          <div className="rounded-lg border border-[var(--border)] px-2.5 py-1.5 text-[11px]">
            <div className="font-semibold text-[var(--text)]">AI Thought</div>
            <div className="text-[var(--muted-foreground)]">{data.ai_thought || 'Not recorded.'}</div>
          </div>
          <div className="rounded-lg border border-[var(--border)] px-2.5 py-1.5 text-[11px]">
            <div className="font-semibold text-[var(--text)]">AI Delivered</div>
            <div className="text-[var(--muted-foreground)]">{data.ai_delivered || 'Not recorded.'}</div>
          </div>
        </div>
      )}
      {data.svg_font_floor_violated && (
        <p className="text-[11px] text-[var(--danger)]">
          SVG text is below the {data.svg_font_floor_px}px print floor.
        </p>
      )}
    </div>
  );
}

export default function ReportsHub({ apiBase = '', books = [], initialSlug = null }) {
  const [view, setView] = useState('feature'); // 'feature' | 'pipeline'
  const [slug, setSlug] = useState(initialSlug || (books[0] && books[0].slug) || '');
  const [openFeature, setOpenFeature] = useState(null);

  const traceability = useLiveJson(
    apiBase,
    slug ? `/api/v2/subjects/${encodeURIComponent(slug)}/reports/traceability` : null
  );
  const allure = useLiveJson(apiBase, '/api/v2/allure/runs');

  const features = useMemo(
    () => (Array.isArray(traceability.data?.features) ? traceability.data.features : []),
    [traceability.data]
  );
  const runs = useMemo(
    () => (Array.isArray(allure.data?.runs) ? allure.data.runs : []),
    [allure.data]
  );
  const runsByStep = useMemo(() => {
    const map = {};
    for (const run of runs) {
      if (slug && run.subject_slug && run.subject_slug !== slug) continue;
      const key = run.step_id || 'unassigned';
      (map[key] = map[key] || []).push(run);
    }
    return map;
  }, [runs, slug]);

  const storyCount = features.reduce((n, f) => n + asList(f.stories).length, 0);

  // Steps come from the Allure runs; with a book picked and no runs yet,
  // fall back to the fixed pipeline so its blueprints stay reachable.
  const stepKeys = useMemo(() => {
    const keys = Object.keys(runsByStep);
    if (keys.length) return keys;
    return slug ? PIPELINE_STEPS : [];
  }, [runsByStep, slug]);

  return (
    <section className="space-y-4" aria-label="Reports and Allure Hub">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-bold tracking-tight text-[var(--text)]">Reports &amp; Allure</h2>
          <p className="text-xs text-[var(--muted-foreground)]">
            {features.length} feature(s), {storyCount} user story(ies), {runs.length} Allure run(s)
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <select
            className="field w-auto text-xs"
            value={slug}
            onChange={(e) => setSlug(e.target.value)}
            aria-label="Book"
          >
            <option value="">All books</option>
            {books.map((b) => (
              <option key={b.slug} value={b.slug}>{b.title}</option>
            ))}
          </select>
          <div className="inline-flex rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] p-0.5 text-[11px] font-semibold">
            <button
              type="button"
              onClick={() => setView('feature')}
              className={`btn text-[11px] ${view === 'feature' ? 'btn-primary' : ''}`}
            >
              By Feature &amp; User Stories
            </button>
            <button
              type="button"
              onClick={() => setView('pipeline')}
              className={`btn text-[11px] ${view === 'pipeline' ? 'btn-primary' : ''}`}
            >
              By Pipeline Step
            </button>
          </div>
        </div>
      </div>

      {view === 'feature' ? (
        !slug ? (
          <EmptyState title="Pick a book" detail="Traceability is reported per book. Select one above." />
        ) : traceability.loading ? (
          <LoadingRow label="Loading traceability report..." />
        ) : traceability.error ? (
          <ErrorBanner message={traceability.error} onRetry={traceability.reload} />
        ) : features.length === 0 ? (
          <EmptyState
            title="No user stories recorded"
            detail="Nothing is in the traceability report for this book yet. Stories appear once a prompt run records them."
          />
        ) : (
          <ul className="space-y-2">
            {features.map((feature) => {
              const id = feature.feature_id || 'unassigned';
              const open = openFeature === id;
              const stories = asList(feature.stories);
              return (
                <li key={id} className="card">
                  <button
                    type="button"
                    onClick={() => setOpenFeature(open ? null : id)}
                    className="flex w-full items-center justify-between gap-2 text-left"
                    aria-expanded={open}
                  >
                    <span className="text-sm font-bold text-[var(--text)]">
                      {feature.feature_name || id}
                    </span>
                    <span className="badge">{stories.length} stories</span>
                  </button>
                  {open && (
                    <ul className="mt-3 space-y-2">
                      {stories.map((story, idx) => {
                        const ac = asList(story.acceptance_criteria);
                        const asked = asList(story.questions_asked);
                        const thought = asList(story.ai_thought_before);
                        const did = asList(story.ai_did_summary);
                        return (
                          <li key={story.story_id || idx} className="rounded-lg border border-[var(--border)] p-2.5">
                            <div className="flex flex-wrap items-center justify-between gap-2">
                              <span className="text-xs font-semibold text-[var(--text)]">
                                {story.title || story.story_id}
                              </span>
                              <span className="badge">{story.status || 'draft'}</span>
                            </div>
                            {ac.length > 0 && (
                              <ul className="mt-1 list-disc pl-4 text-[11px] text-[var(--muted-foreground)]">
                                {ac.map((item, i) => <li key={i}>{typeof item === 'string' ? item : JSON.stringify(item)}</li>)}
                              </ul>
                            )}
                            {asked.length > 0 && (
                              <div className="mt-1.5 text-[11px]">
                                <span className="font-semibold text-[var(--text)]">Questions asked: </span>
                                {asked.join(' / ')}
                              </div>
                            )}
                            {thought.length > 0 && (
                              <div className="mt-1 text-[11px] text-[var(--muted-foreground)]">
                                <span className="font-semibold text-[var(--text)]">AI thought before: </span>
                                {thought.join(' / ')}
                              </div>
                            )}
                            {did.length > 0 && (
                              <div className="mt-1 text-[11px] text-[var(--muted-foreground)]">
                                <span className="font-semibold text-[var(--text)]">AI did: </span>
                                {did.join(' / ')}
                              </div>
                            )}
                          </li>
                        );
                      })}
                    </ul>
                  )}
                </li>
              );
            })}
          </ul>
        )
      ) : allure.loading ? (
        <LoadingRow label="Loading Allure runs..." />
      ) : allure.error ? (
        <ErrorBanner message={allure.error} onRetry={allure.reload} />
      ) : stepKeys.length === 0 ? (
        <EmptyState
          title="No Allure runs imported"
          detail="Import results from runtime/testing/allure-results with POST /api/v2/allure/import."
        />
      ) : (
        <ul className="space-y-2">
          {stepKeys.map((step) => {
            const stepRuns = runsByStep[step] || [];
            return (
              <li key={step} className="card">
                <div className="mb-2 flex items-center justify-between">
                  <span className="text-sm font-bold text-[var(--text)]">{step}</span>
                  <span className="badge">{stepRuns.length} run(s)</span>
                </div>
                {stepRuns.length > 0 && (
                  <ul className="space-y-1.5">
                    {stepRuns.map((run) => (
                      <li key={run.run_id} className="rounded-lg border border-[var(--border)] px-2.5 py-1.5 text-[11px]">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <span className="font-semibold text-[var(--text)]">{run.run_id}</span>
                          <span className="flex gap-1.5">
                            <span className="badge badge-ok">{run.passed || 0} passed</span>
                            {(run.failed || 0) > 0 && <span className="badge badge-danger">{run.failed} failed</span>}
                            {(run.skipped || 0) > 0 && <span className="badge">{run.skipped} skipped</span>}
                          </span>
                        </div>
                        {asList(run.cases)
                          .filter((c) => c.status === 'failed')
                          .slice(0, 3)
                          .map((c) => (
                            <div key={c.case_id || c.name} className="mt-1 text-[var(--danger)]">
                              {c.name}
                              {c.message ? `: ${c.message}` : ''}
                            </div>
                          ))}
                      </li>
                    ))}
                  </ul>
                )}
                <BlueprintBlock apiBase={apiBase} slug={slug} step={step === 'unassigned' ? null : step} />
              </li>
            );
          })}
        </ul>
      )}
    </section>
  );
}
