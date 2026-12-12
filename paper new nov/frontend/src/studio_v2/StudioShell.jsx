import React, { Suspense, useEffect, useMemo, useState, useCallback } from 'react';
import LiveAgentDock from './LiveAgentDock.jsx';
import SubstepPipelineTrack from './SubstepPipelineTrack.jsx';
import StepReportBar from './StepReportBar.jsx';
import SuggestionCards from './SuggestionCards.jsx';
import { ErrorBanner, LoadingRow } from './LiveState.jsx';
import {
  fetchSubjects,
  fetchAcceptance,
  bookFromSubject,
  stepperFromGates,
  substepsFromGates,
  deriveReportFromGates,
  stopIdForStep,
} from './library.js';
import { Home, ChevronRight, Book, Search, Sun } from 'lucide-react';

const LazyWorkspaceHome = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceHome }))
);
const LazyWorkspaceSources = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceSources }))
);
const LazyWorkspaceStoryToc = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceStoryToc }))
);
const LazyWorkspaceClaimsPilot = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceClaimsPilot }))
);
const LazyWorkspaceEditorialVisual = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceEditorialVisual }))
);
const LazyWorkspaceRelease = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceRelease }))
);

// 7-Stop Stepper: Home + 6 pipeline stops. Statuses are derived from the gate
// ledger (stepperFromGates), never hardcoded.
const LIBRARY_STOPS = [
  { id: 'home', short: 'Home', label: 'Library' },
  { id: '0', short: '0', label: 'Sources' },
  { id: '1', short: '1', label: 'Story & TOC' },
  { id: '2', short: '2', label: 'Claims' },
  { id: '2.5', short: '2.5', label: 'Pilot' },
  { id: '3-4', short: '3-4', label: 'Editorial & Visuals' },
  { id: '5', short: '5', label: 'Release' },
];

function statusDotClass(status) {
  if (status === 'complete') return 'status-dot status-dot--complete';
  if (status === 'active') return 'status-dot status-dot--active';
  if (status === 'failed') return 'status-dot status-dot--failed';
  return 'status-dot status-dot--idle';
}

export default function StudioShell({
  initialStop = 'home',
  apiBase = '',
  activeJobId = null,
  initialSubject = null,
  routeLevel = 2,
  bookSlug = null,
  pipelineManifest = null,
  onNavigateBook = null,
  onNavigateLibrary = null,
}) {
  const [books, setBooks] = useState([]);
  const [booksError, setBooksError] = useState(null);
  const [booksLoading, setBooksLoading] = useState(true);
  const [acceptanceBySlug, setAcceptanceBySlug] = useState({});
  const [activeBookSlug, setActiveBookSlug] = useState(bookSlug || null);
  const [activeStop, setActiveStop] = useState(initialStop);
  const [quickJumpOpen, setQuickJumpOpen] = useState(false);
  const [quickJumpQuery, setQuickJumpQuery] = useState('');
  const [selectedChapterIdx, setSelectedChapterIdx] = useState(0);
  const [selectedSubstep, setSelectedSubstep] = useState(null);
  const [mounted, setMounted] = useState(false);
  const [reducedMotion, setReducedMotion] = useState(false);
  const [matteTheme, setMatteTheme] = useState('warm'); // 'warm' | 'cool'

  const loadBooks = useCallback(async () => {
    setBooksLoading(true);
    setBooksError(null);
    try {
      const subjects = await fetchSubjects(apiBase);
      const mapped = subjects.map(bookFromSubject);
      setBooks(mapped);
      const entries = await Promise.all(
        mapped.map(async (b) => [b.slug, await fetchAcceptance(apiBase, b.slug)])
      );
      const next = {};
      for (const [slug, acc] of entries) if (acc) next[slug] = acc;
      setAcceptanceBySlug(next);
    } catch (err) {
      setBooks([]);
      setAcceptanceBySlug({});
      setBooksError((err && err.message) || 'Request failed');
    } finally {
      setBooksLoading(false);
    }
  }, [apiBase]);

  useEffect(() => {
    loadBooks();
  }, [loadBooks]);

  // The route owns the stop and the book: navigating to a new hash must move
  // this shell, not only the first render.
  useEffect(() => {
    setActiveStop(initialStop);
  }, [initialStop]);

  useEffect(() => {
    if (bookSlug) setActiveBookSlug(bookSlug);
  }, [bookSlug]);

  const activeBook = useMemo(
    () => books.find((b) => b.slug === activeBookSlug) || null,
    [books, activeBookSlug]
  );

  const activeAcceptance = activeBookSlug ? acceptanceBySlug[activeBookSlug] || null : null;
  const tocAccepted = Boolean(activeAcceptance && activeAcceptance.isAccepted);

  // Re-read the Owner TOC gate whenever the workspace changes, so an accept
  // made in Step 1 is reflected in the stepper and progress caps.
  useEffect(() => {
    if (!activeBookSlug) return undefined;
    let cancelled = false;
    fetchAcceptance(apiBase, activeBookSlug).then((acc) => {
      if (!cancelled && acc) {
        setAcceptanceBySlug((prev) => ({ ...prev, [activeBookSlug]: acc }));
      }
    });
    return () => {
      cancelled = true;
    };
  }, [apiBase, activeBookSlug, activeStop]);

  const baseStops = useMemo(() => {
    if (routeLevel === 2 && pipelineManifest?.steps) {
      return pipelineManifest.steps.map((s) => ({
        id: s.id,
        short: s.short || s.id,
        label: s.label || s.id,
      }));
    }
    return LIBRARY_STOPS;
  }, [routeLevel, pipelineManifest]);

  const gateSteps = useMemo(() => activeBook?.steps || [], [activeBook]);

  const pipelineSteps = useMemo(
    () => stepperFromGates(baseStops, gateSteps, tocAccepted),
    [baseStops, gateSteps, tocAccepted]
  );

  const substeps = useMemo(() => substepsFromGates(gateSteps), [gateSteps]);
  const report = useMemo(() => deriveReportFromGates({ steps: gateSteps }), [gateSteps]);

  const pendingOwnerStep = useMemo(
    () => gateSteps.find((s) => s.locked && !s.accepted) || null,
    [gateSteps]
  );

  useEffect(() => {
    setMounted(true);
    const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
    setReducedMotion(mediaQuery.matches);
    const handler = (e) => setReducedMotion(e.matches);
    mediaQuery.addEventListener('change', handler);
    return () => mediaQuery.removeEventListener('change', handler);
  }, []);

  // Ctrl+K Quick-Jump only: no label-only triage shortcuts.
  useEffect(() => {
    function handleKeyDown(e) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setQuickJumpOpen((prev) => !prev);
        return;
      }
      if (e.key === 'Escape') {
        setQuickJumpOpen(false);
      }
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  const quickJumpTargets = useMemo(() => {
    const items = [
      ...(routeLevel === 2
        ? pipelineSteps.map((s) => ({
            id: `stop_${s.id}`,
            group: 'Workspace',
            label: `${s.short} ${s.label}`,
            run: () => setActiveStop(s.id),
          }))
        : []),
      ...books.map((b) => ({
        id: `book_${b.slug}`,
        group: 'Book',
        label: b.title,
        run: () => {
          setActiveBookSlug(b.slug);
          if (routeLevel === 1 && onNavigateBook) {
            onNavigateBook(b.slug, '3-4');
          } else {
            setActiveStop('3-4');
          }
        },
      })),
    ];
    const q = quickJumpQuery.trim().toLowerCase();
    if (!q) return items;
    return items.filter(
      (it) => it.label.toLowerCase().includes(q) || it.group.toLowerCase().includes(q)
    );
  }, [books, quickJumpQuery, pipelineSteps, routeLevel, onNavigateBook]);

  // Level 2 routes are book workspaces: no Library grid under a book route.
  function renderActiveWorkspace() {
    if (activeStop === 'home' && routeLevel === 1) {
      return (
        <LazyWorkspaceHome
          books={books}
          activeBookSlug={activeBookSlug}
          acceptanceBySlug={acceptanceBySlug}
          apiBase={apiBase}
          onSelectBook={(slug) => {
            setActiveBookSlug(slug);
            if (routeLevel === 1 && onNavigateBook) {
              onNavigateBook(slug, '3-4');
            } else {
              setActiveStop('3-4');
            }
          }}
        />
      );
    }
    if (activeStop === '0') {
      return <LazyWorkspaceSources subject={activeBookSlug} apiBase={apiBase} />;
    }
    if (activeStop === '1') {
      return <LazyWorkspaceStoryToc subject={activeBookSlug} apiBase={apiBase} />;
    }
    if (activeStop === '2' || activeStop === '2.5') {
      return <LazyWorkspaceClaimsPilot subject={activeBookSlug} apiBase={apiBase} />;
    }
    if (activeStop === '5') {
      return <LazyWorkspaceRelease bookSlug={activeBookSlug} apiBase={apiBase} />;
    }
    return (
      <LazyWorkspaceEditorialVisual
        subject={activeBookSlug}
        apiBase={apiBase}
        selectedIndex={selectedChapterIdx}
        onSelectIndex={setSelectedChapterIdx}
      />
    );
  }

  // Determine background color based on matte theme
  const bgColor = matteTheme === 'warm' ? '#F6F3EC' : 'var(--bg)';
  const surfaceColor = matteTheme === 'warm' ? '#FAF8F5' : 'var(--surface)';
  const borderColor = matteTheme === 'warm' ? '#E2DACB' : 'var(--border)';
  const textColor = matteTheme === 'warm' ? '#1E293B' : 'var(--text)';
  const mutedColor = matteTheme === 'warm' ? '#64748B' : 'var(--muted-foreground)';

  const shellStyle = {
    background: bgColor,
    color: textColor,
    minHeight: '100vh',
  };

  const headerStyle = {
    background: `${surfaceColor}DD`, // 87% opacity for backdrop blur
    borderBottom: `1px solid ${borderColor}`,
  };

  const currentStop = pipelineSteps.find((s) => s.id === activeStop);

  return (
    <div style={shellStyle} className="font-mono">
      {/* Persistent Top Shell */}
      <header
        style={headerStyle}
        className="sticky top-0 z-30 backdrop-blur supports-[backdrop-filter]:bg-[var(--surface)]/80"
      >
        <div className="mx-auto flex max-w-[1600px] flex-wrap items-center justify-between gap-3 px-4 py-2.5">
          {/* Level 1: Library branding */}
          {routeLevel === 1 && (
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="font-mono text-base font-bold tracking-tight" style={{ color: textColor }}>
                Editorial Desk
              </span>
              <span className="text-[10px] text-[var(--muted-foreground)] uppercase tracking-wider">
                Library
              </span>
            </div>
          )}

          {/* Level 2: Book breadcrumb */}
          {routeLevel === 2 && (
            <div className="flex flex-wrap items-center gap-1.5">
              <button
                type="button"
                onClick={() => onNavigateLibrary && onNavigateLibrary()}
                className="flex items-center gap-1 text-xs font-medium transition-colors"
                style={{ color: mutedColor, background: 'none', border: 'none', cursor: 'pointer', padding: 0 }}
              >
                <Home size={12} />
                <span>Library</span>
              </button>
              <ChevronRight size={12} style={{ color: mutedColor }} />
              <span style={{ fontWeight: 600, color: textColor }}>
                {activeBook?.title || bookSlug || initialSubject || 'Unknown book'}
              </span>
              {pipelineManifest?.profile && (
                <span className="badge">{pipelineManifest.profile}</span>
              )}
              <ChevronRight size={12} style={{ color: mutedColor }} />
              <span className="text-xs font-medium" style={{ color: mutedColor }}>
                {currentStop ? `${currentStop.short} ${currentStop.label}` : activeStop}
              </span>
            </div>
          )}

          {/* Pipeline Stepper (Level 2 only) / Quick Actions (Level 1) */}
          {routeLevel === 2 ? (
            <nav aria-label="Pipeline Stepper" className="flex flex-wrap items-center gap-1">
              {pipelineSteps.map((stop, idx) => {
                const isCurrent = activeStop === stop.id;
                const prevStop = pipelineSteps[idx - 1];
                const isPrevComplete = prevStop && prevStop.status === 'complete';
                const isLocked = !isPrevComplete && idx > 0 && stop.status !== 'active';
                return (
                  <React.Fragment key={stop.id}>
                    <button
                      type="button"
                      onClick={() => setActiveStop(stop.id)}
                      disabled={isLocked}
                      className={`stepper-btn inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1 text-xs font-semibold transition-all duration-300 ease-out focus-ring relative overflow-hidden ${
                        isCurrent
                          ? 'border-[var(--primary)] bg-[var(--primary)] text-[var(--on-primary)] shadow-[0_0_0_2px_var(--primary)]'
                          : stop.status === 'complete'
                          ? 'border-[var(--success)] bg-[var(--success)]/10 text-[var(--success)] hover:bg-[var(--success)]/20'
                          : stop.status === 'active'
                          ? 'border-[var(--accent)] bg-[var(--accent)]/10 text-[var(--accent)] hover:bg-[var(--accent)]/20'
                          : stop.status === 'failed'
                          ? 'border-[var(--danger)] bg-[var(--danger)]/10 text-[var(--danger)] hover:bg-[var(--danger)]/20'
                          : 'border-[var(--border)] bg-[var(--surface)] text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)]'
                      }`}
                      style={{
                        animationDelay: reducedMotion || !mounted ? '0ms' : `${idx * 60}ms`,
                        opacity: isLocked ? 0.5 : 1,
                        pointerEvents: isLocked ? 'none' : 'auto',
                      }}
                    >
                      {isCurrent && (
                        <span
                          className="stepper-progress-ring absolute inset-0 -m-1 rounded-lg border-2 border-[var(--primary)]/30"
                          aria-hidden="true"
                        />
                      )}

                      <span className={`status-dot h-2 w-2 rounded-full relative flex-shrink-0 ${statusDotClass(stop.status)}`}>
                        {stop.status === 'complete' && (
                          <span
                            className="status-dot__check absolute -top-[2px] -left-[2px] text-[8px] leading-none text-[var(--on-primary)]"
                            aria-hidden="true"
                          >
                            ✓
                          </span>
                        )}
                        {stop.status === 'active' && (
                          <span
                            className="status-dot__pulse absolute inset-[-4px] rounded-full border-2 border-[var(--accent)] animate-pulse-ring"
                            aria-hidden="true"
                          />
                        )}
                        {stop.status === 'failed' && (
                          <span
                            className="status-dot__shake absolute inset-[-2px] rounded-full border border-[var(--danger)] animate-shake"
                            aria-hidden="true"
                          />
                        )}
                      </span>
                      <span>{stop.id === 'home' ? stop.label : `${stop.short} ${stop.label}`}</span>

                      {isLocked && (
                        <span
                          className="ml-1 font-mono text-[9px] text-[var(--muted-foreground)]"
                          aria-label="Complete previous step to unlock"
                        >
                          🔒
                        </span>
                      )}
                    </button>
                    {idx < pipelineSteps.length - 1 && (
                      <span
                        aria-hidden="true"
                        className="text-[10px] text-[var(--muted-foreground)] stepper-arrow"
                        style={{ animationDelay: reducedMotion || !mounted ? '0ms' : `${(idx + 0.5) * 60}ms` }}
                      >
                        &rarr;
                      </span>
                    )}
                  </React.Fragment>
                );
              })}
            </nav>
          ) : (
            // Level 1 quick actions: only real actions are wired.
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={() => setActiveStop('home')}
                className="btn text-xs"
                style={{ background: 'var(--primary)', borderColor: 'var(--primary)', color: 'var(--on-primary)' }}
              >
                <Book size={12} /> Library
              </button>
              <button
                type="button"
                onClick={() => setQuickJumpOpen(true)}
                className="btn text-xs"
              >
                <Search size={12} /> Quick Intake
              </button>
              <button type="button" onClick={() => setQuickJumpOpen(true)} className="btn text-xs">
                Ctrl+K
              </button>
              <button
                type="button"
                onClick={() => setMatteTheme((t) => (t === 'warm' ? 'cool' : 'warm'))}
                className="btn text-xs"
                aria-label={matteTheme === 'warm' ? 'Switch to Cool Matte' : 'Switch to Warm Matte Paper'}
                title={matteTheme === 'warm' ? 'Cool Matte' : 'Warm Matte Paper (#F6F3EC)'}
              >
                <Sun size={12} /> {matteTheme === 'warm' ? 'Warm' : 'Cool'}
              </button>
            </div>
          )}

          {/* Ctrl+K trigger (Level 2 only) */}
          {routeLevel === 2 && (
            <div className="relative flex items-center gap-2">
              <button
                type="button"
                onClick={() => setQuickJumpOpen(true)}
                className="rounded-lg border border-[var(--border)] bg-[var(--surface)] px-2.5 py-1 font-mono text-xs font-semibold text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)] focus-ring"
              >
                Ctrl+K
              </button>
            </div>
          )}
        </div>
      </header>

      {/* Main Content Area */}
      <div className="mx-auto max-w-[1600px] space-y-4 px-4 pt-4">
        {routeLevel === 2 && (
          <>
            <SubstepPipelineTrack
              substeps={substeps}
              activeStepFilter={activeStop === '2.5' ? null : activeStop}
              selectedSubstepId={selectedSubstep?.id || null}
              onSelectSubstep={(item) => setSelectedSubstep(item)}
            />

            <StepReportBar
              report={report}
              onOwnerGateClick={() => setActiveStop('5')}
            />

            <SuggestionCards subject={activeBookSlug} apiBase={apiBase} />
          </>
        )}

        {routeLevel === 2 && booksError && (
          <ErrorBanner message={booksError} onRetry={loadBooks} />
        )}
        {routeLevel === 2 && booksLoading && <LoadingRow label="Loading subjects from the backend..." />}

        {/* React.lazy Workspace Switcher */}
        <Suspense
          fallback={
            <div className="rounded-xl border border-[#E2DACB] bg-white p-8 text-center text-xs font-semibold text-[#64748B]">
              Loading workspace...
            </div>
          }
        >
          {renderActiveWorkspace()}
        </Suspense>
      </div>

      {/* Collapsible SSE Live Agent Dock (Level 2 only) */}
      {routeLevel === 2 && (
        <LiveAgentDock
          activeJobId={activeJobId}
          apiBase={apiBase}
          ownerGatePending={Boolean(pendingOwnerStep)}
          onReviewAndDecide={() => {
            const stopId = pendingOwnerStep ? stopIdForStep(pendingOwnerStep.step) : null;
            if (stopId) setActiveStop(stopId);
          }}
        />
      )}

      {/* Ctrl+K Quick-Jump Modal */}
      {quickJumpOpen && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Quick-Jump Modal"
          className="fixed inset-0 z-50 flex items-start justify-center bg-[var(--bg)]/40 p-4 pt-24 backdrop-blur-xs"
          onClick={() => setQuickJumpOpen(false)}
        >
          <div
            className="w-full max-w-lg rounded-2xl border border-[#D8CFC0] bg-[#FAF8F5] p-4 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="mb-2 flex items-center justify-between">
              <span className="text-xs font-bold uppercase tracking-wider text-[#64748B]">
                Quick-Jump (Ctrl+K)
              </span>
              <button
                type="button"
                onClick={() => setQuickJumpOpen(false)}
                className="font-mono text-xs text-[#64748B] hover:text-[#1E293B]"
              >
                ESC
              </button>
            </div>
            <input
              type="text"
              autoFocus
              value={quickJumpQuery}
              onChange={(e) => setQuickJumpQuery(e.target.value)}
              placeholder="Jump to workspace, step, or book..."
              className="mb-3 w-full rounded-lg border border-[#1E293B] bg-white px-3 py-2 text-sm text-[#1E293B] focus:outline-none"
            />
            {quickJumpTargets.length === 0 ? (
              <p className="px-3 py-2 text-xs text-[#64748B]">
                No matching workspace, step or book.
              </p>
            ) : (
              <ul className="max-h-64 space-y-1 overflow-y-auto">
                {quickJumpTargets.map((item) => (
                  <li key={item.id}>
                    <button
                      type="button"
                      onClick={() => {
                        item.run();
                        setQuickJumpOpen(false);
                        setQuickJumpQuery('');
                      }}
                      className="flex w-full items-center justify-between rounded-lg px-3 py-2 text-left text-xs text-[#1E293B] hover:bg-[#EFECE4]"
                    >
                      <span className="font-semibold">{item.label}</span>
                      <span className="rounded bg-white px-2 py-0.5 font-mono text-[10px] text-[#64748B]">
                        {item.group}
                      </span>
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
