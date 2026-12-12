import React, { Suspense, useEffect, useMemo, useState, useCallback } from 'react';
import LiveAgentDock from './LiveAgentDock.jsx';
import SubstepPipelineTrack from './SubstepPipelineTrack.jsx';
import StepReportBar from './StepReportBar.jsx';
import SuggestionCards from './SuggestionCards.jsx';
import { Home, ChevronRight, Book, Search, Sun, Moon, Settings, Layers } from 'lucide-react';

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

const DEFAULT_BOOKS = [
  { slug: 'mppsc-polity-2026', title: 'MPPSC Polity & Governance 2026', profile: 'exam_psc' },
  { slug: 'distributed-systems-field-guide', title: 'Distributed Systems Field Guide', profile: 'technical' },
  { slug: 'india-economy-digest-q4', title: 'India Economy & Budget Digest Q4', profile: 'current_affairs' },
  { slug: 'deccan-urban-history', title: 'Deccan Urban History Reader', profile: 'general' },
];

const PROFILE_STYLES = {
  exam_psc: 'badge-accent',
  technical: 'badge-ok',
  general: 'badge',
  current_affairs: 'badge-warn',
};

// 7-Stop Stepper: Home + 6 pipeline stops
const STEPPER_STOPS = [
  { id: 'home', short: 'Home', label: 'Library', status: 'complete' },
  { id: '0', short: '0', label: 'Sources', status: 'complete' },
  { id: '1', short: '1', label: 'Story & TOC', status: 'complete' },
  { id: '2', short: '2', label: 'Claims', status: 'complete' },
  { id: '2.5', short: '2.5', label: 'Pilot', status: 'complete' },
  { id: '3-4', short: '3-4', label: 'Editorial & Visuals', status: 'active' },
  { id: '5', short: '5', label: 'Release', status: 'idle' },
];

function statusDotClass(status) {
  if (status === 'complete') return 'status-dot status-dot--complete';
  if (status === 'active') return 'status-dot status-dot--active';
  if (status === 'failed') return 'status-dot status-dot--failed';
  return 'status-dot status-dot--idle';
}

// Level 1: Pipeline steps for book workspace (from API manifest)
const PIPELINE_STEPS_DEFAULT = [
  { id: 'home', short: 'Home', label: 'Library', status: 'complete' },
  { id: '0', short: '0', label: 'Sources', status: 'complete' },
  { id: '1', short: '1', label: 'Story & TOC', status: 'complete' },
  { id: '2', short: '2', label: 'Claims', status: 'complete' },
  { id: '2.5', short: '2.5', label: 'Pilot', status: 'complete' },
  { id: '3-4', short: '3-4', label: 'Editorial & Visuals', status: 'active' },
  { id: '5', short: '5', label: 'Release', status: 'idle' },
];

export default function StudioShell({
  initialStop = '3-4',
  apiBase = '',
  activeJobId = 'job_studio_4b',
  initialSubject = 'economy',
  routeLevel = 2,
  bookSlug = null,
  pipelineManifest = null,
  onNavigateBook = null,
  onNavigateLibrary = null,
}) {
  const [books, setBooks] = useState(DEFAULT_BOOKS);
  const [activeBookSlug, setActiveBookSlug] = useState(bookSlug || DEFAULT_BOOKS[0].slug);
  const [activeStop, setActiveStop] = useState(initialStop);
  const [quickJumpOpen, setQuickJumpOpen] = useState(false);
  const [quickJumpQuery, setQuickJumpQuery] = useState('');
  const [routerPopoverOpen, setRouterPopoverOpen] = useState(false);
  const [selectedChapterIdx, setSelectedChapterIdx] = useState(1);
  const [lastTriageAction, setLastTriageAction] = useState('');
  const [selectedSubstep, setSelectedSubstep] = useState(null);
  const [mounted, setMounted] = useState(false);
  const [reducedMotion, setReducedMotion] = useState(false);
  const [matteTheme, setMatteTheme] = useState('warm'); // 'warm' | 'cool'

  const activeBook = useMemo(
    () => books.find((b) => b.slug === activeBookSlug) || books[0],
    [books, activeBookSlug]
  );

  // Build dynamic pipeline steps from manifest for Level 2
  const pipelineSteps = useMemo(() => {
    if (routeLevel === 2 && pipelineManifest?.steps) {
      return pipelineManifest.steps.map((s, idx) => ({
        id: s.id,
        short: s.short || s.id,
        label: s.label || s.id,
        status: idx === 0 ? 'active' : s.status || 'idle',
      }));
    }
    return STEPPER_STOPS;
  }, [routeLevel, pipelineManifest]);

  useEffect(() => {
    setMounted(true);
    const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
    setReducedMotion(mediaQuery.matches);
    const handler = (e) => setReducedMotion(e.matches);
    mediaQuery.addEventListener('change', handler);
    return () => mediaQuery.removeEventListener('change', handler);
  }, []);

  // Ctrl+K Quick-Jump & Keyboard Triage Shortcuts (J/K/A/E/R)
  useEffect(() => {
    function handleKeyDown(e) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        setQuickJumpOpen((prev) => !prev);
        return;
      }
      if (e.key === 'Escape') {
        // Global ESC: close any open overlay
        if (quickJumpOpen) {
          setQuickJumpOpen(false);
        }
        if (routerPopoverOpen) {
          setRouterPopoverOpen(false);
        }
        return;
      }

      const tag = (e.target && e.target.tagName) || '';
      const isEditable =
        tag === 'INPUT' ||
        tag === 'TEXTAREA' ||
        tag === 'SELECT' ||
        Boolean(e.target && e.target.isContentEditable);
      if (isEditable || e.ctrlKey || e.metaKey || e.altKey) {
        return;
      }

      const key = e.key.toLowerCase();
      if (key === 'j') {
        setSelectedChapterIdx((idx) => Math.min(idx + 1, 2));
        setLastTriageAction('Shortcut J: Next chapter');
      } else if (key === 'k') {
        setSelectedChapterIdx((idx) => Math.max(idx - 1, 0));
        setLastTriageAction('Shortcut K: Previous chapter');
      } else if (key === 'a') {
        setLastTriageAction('Shortcut A: Approved current item');
      } else if (key === 'e') {
        setLastTriageAction('Shortcut E: Inline Edit + Lock toggled');
      } else if (key === 'r') {
        setLastTriageAction('Shortcut R: Returned item to Step 4D');
      }
    }

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [quickJumpOpen, routerPopoverOpen]);

  const quickJumpTargets = useMemo(() => {
    const items = [
      ...pipelineSteps.map((s) => ({
        id: `stop_${s.id}`,
        group: 'Workspace',
        label: `${s.short} ${s.label}`,
        run: () => setActiveStop(s.id),
      })),
      ...books.map((b) => ({
        id: `book_${b.slug}`,
        group: 'Book',
        label: `${b.title} (${b.profile})`,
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
      (it) =>
        it.label.toLowerCase().includes(q) || it.group.toLowerCase().includes(q)
    );
  }, [books, quickJumpQuery, pipelineSteps, routeLevel, onNavigateBook]);

  function handleBookCreated(newBook) {
    setBooks((prev) => [
      { slug: newBook.slug, title: newBook.title, profile: newBook.profile },
      ...prev,
    ]);
    setActiveBookSlug(newBook.slug);
    if (routeLevel === 1 && onNavigateBook) {
      onNavigateBook(newBook.slug, '3-4');
    } else {
      setActiveStop('3-4');
    }
  }

  function renderActiveWorkspace() {
    if (activeStop === 'home') {
      return (
        <LazyWorkspaceHome
          activeBookSlug={activeBookSlug}
          onSelectBook={(slug) => {
            setActiveBookSlug(slug);
            if (routeLevel === 1 && onNavigateBook) {
              onNavigateBook(slug, '3-4');
            } else {
              setActiveStop('3-4');
            }
          }}
          onCreateBook={handleBookCreated}
        />
      );
    }
    if (activeStop === '0') {
      return <LazyWorkspaceSources />;
    }
    if (activeStop === '1') {
      return <LazyWorkspaceStoryToc />;
    }
    if (activeStop === '2' || activeStop === '2.5') {
      return <LazyWorkspaceClaimsPilot />;
    }
    if (activeStop === '5') {
      return <LazyWorkspaceRelease bookSlug={activeBookSlug} apiBase={apiBase} />;
    }
    return (
      <LazyWorkspaceEditorialVisual
        selectedIndex={selectedChapterIdx}
        onSelectIndex={setSelectedChapterIdx}
        lastTriageAction={lastTriageAction}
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

  const navStyle = {
    background: `${surfaceColor}DD`,
    borderBottom: `1px solid ${borderColor}`,
  };

  return (
    <div style={shellStyle} className="font-mono">
      {/* Persistent Top Shell */}
      <header style={headerStyle} className="sticky top-0 z-30 backdrop-blur supports-[backdrop-filter]:bg-[var(--surface)]/80">
        <div className="mx-auto flex max-w-[1600px] flex-wrap items-center justify-between gap-3 px-4 py-2.5">
          {/* Level 1: Library branding */}
          {routeLevel === 1 && (
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="font-mono text-base font-bold tracking-tight" style={{ color: textColor }}>
                Editorial Desk
              </span>
              <span className="text-[10px] text-[var(--muted-foreground)] uppercase tracking-wider">Library</span>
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
              <span style={{ fontWeight: 600, color: textColor }}>{activeBook?.title}</span>
              <span className={`badge ${PROFILE_STYLES[activeBook?.profile] || PROFILE_STYLES.general}`}>
                {activeBook?.profile}
              </span>
              <ChevronRight size={12} style={{ color: mutedColor }} />
              <span className="text-xs font-medium" style={{ color: mutedColor }}>{activeStop}</span>
            </div>
          )}

          {/* Pipeline Stepper (Level 2 only) / Quick Actions (Level 1) */}
          {routeLevel === 2 ? (
            // Level 2: Full 7-stop stepper
            <nav aria-label="Pipeline Stepper" className="flex flex-wrap items-center gap-1">
              {pipelineSteps.map((stop, idx) => {
                const isCurrent = activeStop === stop.id;
                const prevStop = pipelineSteps[idx - 1];
                const isPrevComplete = prevStop && prevStop.status === 'complete';
                return (
                  <React.Fragment key={stop.id}>
                    <button
                      type="button"
                      onClick={() => setActiveStop(stop.id)}
                      disabled={!isPrevComplete && idx > 0 && stop.status !== 'active'}
                      className={`stepper-btn inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1 text-xs font-semibold transition-all duration-300 ease-out focus-ring relative overflow-hidden ${isCurrent
                          ? 'border-[var(--primary)] bg-[var(--primary)] text-[var(--on-primary)] shadow-[0_0_0_2px_var(--primary)]'
                          : stop.status === 'complete'
                          ? 'border-[var(--success)] bg-[var(--success)]/10 text-[var(--success)] hover:bg-[var(--success)]/20'
                          : stop.status === 'active'
                          ? 'border-[var(--accent)] bg-[var(--accent)]/10 text-[var(--accent)] hover:bg-[var(--accent)]/20'
                          : stop.status === 'failed'
                          ? 'border-[var(--danger)] bg-[var(--danger)]/10 text-[var(--danger)] hover:bg-[var(--danger)]/20'
                          : 'border-[var(--border)] bg-[var(--surface)] text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)]'}`}
                      style={{
                        animationDelay: reducedMotion || !mounted ? '0ms' : `${idx * 60}ms`,
                        opacity: (!isPrevComplete && idx > 0 && stop.status !== 'active') ? 0.5 : 1,
                        pointerEvents: (!isPrevComplete && idx > 0 && stop.status !== 'active') ? 'none' : 'auto',
                      }}
                    >
                      {/* Progress ring for active step */}
                      {isCurrent && (
                        <span className="stepper-progress-ring absolute inset-0 -m-1 rounded-lg border-2 border-[var(--primary)]/30" aria-hidden="true" />
                      )}

                      {/* Status dot with state-specific animations */}
                      <span className={`status-dot h-2 w-2 rounded-full relative flex-shrink-0 ${statusDotClass(stop.status)} flex-shrink-0`}>
                        {/* Complete: checkmark appears */}
                        {stop.status === 'complete' && (
                          <span className="status-dot__check absolute -top-[2px] -left-[2px] text-[8px] leading-none text-[var(--on-primary)]" aria-hidden="true">✓</span>
                        )}
                        {/* Active: pulsing ring */}
                        {stop.status === 'active' && (
                          <span className="status-dot__pulse absolute inset-[-4px] rounded-full border-2 border-[var(--accent)] animate-pulse-ring" aria-hidden="true" />
                        )}
                        {/* Failed: shake on mount */}
                        {stop.status === 'failed' && (
                          <span className="status-dot__shake absolute inset-[-2px] rounded-full border border-[var(--danger)] animate-shake" aria-hidden="true" />
                        )}
                      </span>
                      <span>
                        {stop.id === 'home' ? stop.label : `${stop.short} ${stop.label}`}
                      </span>

                      {/* Locked indicator for future steps */}
                      {!isPrevComplete && idx > 0 && stop.status !== 'active' && (
                        <span className="ml-1 font-mono text-[9px] text-[var(--muted-foreground)]" aria-label="Complete previous step to unlock">🔒</span>
                      )}
                    </button>
                    {idx < pipelineSteps.length - 1 && (
                      <span aria-hidden="true" className="text-[10px] text-[var(--muted-foreground)] stepper-arrow" style={{ animationDelay: reducedMotion || !mounted ? '0ms' : `${(idx + 0.5) * 60}ms` }}>
                        &rarr;
                      </span>
                    )}
                  </React.Fragment>
                );
              })}
            </nav>
          ) : (
            // Level 1: Quick actions - Library, Quick Intake, Series & Repos, Reports, Settings/Vault, Ctrl+K, Matte toggle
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
                onClick={() => { setActiveStop('home'); setQuickJumpOpen(true); }}
                className="btn text-xs"
              >
                <Search size={12} /> Quick Intake
              </button>
              <button
                type="button"
                onClick={() => { /* Series & Repos */ }}
                className="btn text-xs"
              >
                <Layers size={12} /> Series &amp; Repos
              </button>
              <button
                type="button"
                onClick={() => { /* Reports */ }}
                className="btn text-xs"
              >
                <Book size={12} /> Reports
              </button>
              <button
                type="button"
                onClick={() => { /* Settings/Vault */ }}
                className="btn text-xs"
              >
                <Settings size={12} /> Settings
              </button>
              <button
                type="button"
                onClick={() => setQuickJumpOpen(true)}
                className="btn text-xs"
              >
                Ctrl+K
              </button>
              <button
                type="button"
                onClick={() => setMatteTheme(t => t === 'warm' ? 'cool' : 'warm')}
                className="btn text-xs"
                aria-label={matteTheme === 'warm' ? 'Switch to Cool Matte' : 'Switch to Warm Matte Paper'}
                title={matteTheme === 'warm' ? 'Cool Matte' : 'Warm Matte Paper (#F6F3EC)'}
              >
                <Sun size={12} /> {matteTheme === 'warm' ? 'Warm' : 'Cool'}
              </button>
            </div>
          )}

          {/* Free-Model Router Health Pill + Ctrl+K Trigger (Level 2 only) */}
          {routeLevel === 2 && (
            <div className="relative flex items-center gap-2">
              <button
                type="button"
                onClick={() => setRouterPopoverOpen((v) => !v)}
                className="inline-flex items-center gap-1.5 rounded-full border border-emerald-300 bg-emerald-50 px-3 py-1 text-xs font-semibold text-emerald-900 hover:bg-emerald-100"
              >
                <span className="h-2 w-2 rounded-full bg-emerald-600" />
                <span>Free-Model Router: Healthy</span>
              </button>

              <button
                type="button"
                onClick={() => setQuickJumpOpen(true)}
                className="rounded-lg border border-[var(--border)] bg-[var(--surface)] px-2.5 py-1 font-mono text-xs font-semibold text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)] focus-ring"
              >
                Ctrl+K
              </button>

              {routerPopoverOpen && (
                <div className="absolute right-0 top-10 z-50 w-72 rounded-xl border border-[var(--border)] bg-[var(--surface)] p-3 text-xs shadow-lg panel-animate">
                  <div className="mb-1.5 flex items-center justify-between font-bold text-[var(--text)]">
                    <span>Free-Model Router Health</span>
                    <button
                      type="button"
                      onClick={() => setRouterPopoverOpen(false)}
                      className="text-[11px] text-[var(--muted-foreground)] hover:text-[var(--text)]"
                    >
                      Close
                    </button>
                  </div>
                  <ul className="space-y-1 text-[11px] text-[var(--muted-foreground)]">
                    <li>Kilo Route: Online (142ms)</li>
                    <li>Aniket Route: Online (168ms)</li>
                    <li>Qoder Route: Online (154ms)</li>
                    <li>Researcher 2: Online (189ms)</li>
                    <li>Local Workers: 4/4 Ready</li>
                  </ul>
                </div>
              )}
            </div>
          )}
        </div>
      </header>

      {/* Main Content Area */}
      <div className="mx-auto max-w-[1600px] space-y-4 px-4 pt-4">
        {routeLevel === 2 && (
          <>
            <SubstepPipelineTrack
              activeStepFilter={activeStop === '2.5' ? null : activeStop}
              selectedSubstepId={selectedSubstep?.id || null}
              onSelectSubstep={(item) => setSelectedSubstep(item)}
            />

            <StepReportBar
              onOwnerGateClick={() => setActiveStop('5')}
            />

            <SuggestionCards apiBase={apiBase} />
          </>
        )}

        {/* Keyboard Triage Shortcuts Bar (Level 2 only) */}
        {routeLevel === 2 && (
          <div className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-[#E6DFD2] bg-[#F3EFE6]/70 px-3 py-1.5 text-[11px] text-[#475569]">
            <div className="flex flex-wrap items-center gap-3 font-mono">
              <span>
                <strong className="text-[#1E293B]">J</strong> Next
              </span>
              <span>
                <strong className="text-[#1E293B]">K</strong> Prev
              </span>
              <span>
                <strong className="text-[#1E293B]">A</strong> Approve
              </span>
              <span>
                <strong className="text-[#1E293B]">E</strong> Inline Edit + Lock
              </span>
              <span>
                <strong className="text-[#1E293B]">R</strong> Return to 4D
              </span>
              <span>
                <strong className="text-[#1E293B]">Ctrl+K</strong> Quick-Jump
              </span>
            </div>
            {lastTriageAction && (
              <span className="font-mono font-semibold text-[#1E293B]">
                {lastTriageAction}
              </span>
            )}
          </div>
        )}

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
          activeAgent="Kilo"
          ownerGatePending={activeStop !== '5'}
          onReviewAndDecide={() => setActiveStop('5')}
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
          </div>
        </div>
      )}
    </div>
  );
}