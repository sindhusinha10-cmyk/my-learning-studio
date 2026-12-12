import React, { Suspense, useEffect, useMemo, useState, useCallback, useRef } from 'react';
import LiveAgentDock from './LiveAgentDock.jsx';
import AgentPresenceBar from './AgentPresenceBar.jsx';
import SubstepPipelineTrack from './SubstepPipelineTrack.jsx';
import StepReportBar from './StepReportBar.jsx';
import SuggestionCards from './SuggestionCards.jsx';
import { ErrorBanner, LoadingRow } from './LiveState.jsx';
import {
  fetchSubjects,
  fetchAcceptance,
  bookFromSubject,
  stepperFromGates,
  deriveReportFromGates,
  stopIdForStep,
  postJson,
} from './library.js';
import { Home, ChevronRight, Book, Search, Sun, Bell, Lock, Unlock, Plus } from 'lucide-react';
import NavRail from './NavRail.jsx';
import MobileTabBar from './MobileTabBar.jsx';
import BottomSheet from './BottomSheet.jsx';
import ConfirmGateSheet from './ConfirmGateSheet.jsx';
import { useOnline } from './useOnline.js';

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
const LazyWorkspacePilotCalibration = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspacePilotCalibration }))
);
const LazyWorkspaceEditorialVisual = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceEditorialVisual }))
);
const LazyWorkspaceRelease = React.lazy(() =>
  import('./Workspaces.jsx').then((m) => ({ default: m.WorkspaceRelease }))
);
const LazyReportsHub = React.lazy(() => import('./ReportsHub.jsx'));
const LazySettingsView = React.lazy(() => import('./SettingsView.jsx'));
const LazyPromptRunnerModal = React.lazy(() => import('./PromptRunnerModal.jsx'));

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

// Gate step -> stepper stop id (mirrors STOP_BY_STEP in library.js).
// Where a book click should land. Returns '1' (TOC) when the book's TOC is not
// accepted: acceptance unknown counts as not accepted, the safe non-skipping
// route. Once accepted, lands on the furthest non-locked gate step, falling
// back to '0' (Sources) when the book has no steps yet.
function landingStopFor(slug, acceptanceBySlug, books) {
  const acceptance = acceptanceBySlug ? acceptanceBySlug[slug] : null;
  if (!acceptance || acceptance.isAccepted !== true) return '1';
  const book = (books || []).find((b) => b.slug === slug);
  const steps = Array.isArray(book && book.steps) ? book.steps : [];
  let landing = '0';
  for (const s of steps) {
    if (s.locked) continue;
    const stopId = stopIdForStep(s.step);
    if (stopId) landing = stopId;
  }
  return landing;
}

// Stops that stay locked until the Owner approves the Step 1 TOC. Sources (0),
// TOC (1) and the Library (home) stay reachable without the gate.
const TOC_GATED_STOPS = new Set(['2', '2.5', '3-4', '5']);

function isStopLocked(stopId, tocAccepted) {
  return !tocAccepted && TOC_GATED_STOPS.has(stopId);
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
  const [shellView, setShellView] = useState('library'); // library | reports | series | prompt | settings
  const [wizardSignal, setWizardSignal] = useState(0);
  const [promptOpen, setPromptOpen] = useState(false);
  const [vaultStatus, setVaultStatus] = useState(null);
  const [notifications, setNotifications] = useState([]);
  const [bellOpen, setBellOpen] = useState(false);
  const [isMobile, setIsMobile] = useState(false);
  const [notificationsSheetOpen, setNotificationsSheetOpen] = useState(false);
  const [vaultSheetOpen, setVaultSheetOpen] = useState(false);
  const [vaultPassword, setVaultPassword] = useState('');
  const [vaultUnlocking, setVaultUnlocking] = useState(false);
  const [vaultUnlockError, setVaultUnlockError] = useState(null);
  const [gateConfirm, setGateConfirm] = useState(null); // { gateName, bookTitle, tocSha256, detail, action }
  const online = useOnline();
  const stepperRefs = useRef({});

  const loadBooks = useCallback(async () => {
    setBooksLoading(true);
    setBooksError(null);
    try {
      const subjects = await fetchSubjects(apiBase);
      const mapped = subjects.map(bookFromSubject);
      setBooks(mapped);
      // Bounded fan-out: an unbounded Promise.all over every subject opened
      // more sockets at once than the step0 server's listen backlog accepts,
      // so the browser saw net::ERR_CONNECTION_REFUSED. One subject at a time
      // keeps the burst inside the backlog.
      const entries = [];
      for (const b of mapped) {
        entries.push([b.slug, await fetchAcceptance(apiBase, b.slug)]);
      }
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

  // Vault pill and notification bell. Both read the backend; a failure leaves
  // the pill showing "Vault" and the bell at zero rather than inventing state.
  const loadNotifications = useCallback(async () => {
    try {
      const res = await fetch(`${apiBase}/api/v2/notifications?limit=50`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      setNotifications(Array.isArray(data.notifications) ? data.notifications : []);
    } catch (_err) {
      setNotifications([]);
    }
  }, [apiBase]);

  useEffect(() => {
    let cancelled = false;
    fetch(`${apiBase}/api/v2/vault/status`)
      .then((r) => (r.ok ? r.json() : null))
      // Keep only the masked status fields: the vault payload may carry more,
      // and raw keys must never reach component state.
      .then((data) => {
        if (!cancelled) {
          setVaultStatus(
            data
              ? {
                  vault_unlocked: data.vault_unlocked === true,
                  internal_ai_enabled: data.internal_ai_enabled === true,
                }
              : null
          );
        }
      })
      .catch(() => { if (!cancelled) setVaultStatus(null); });
    loadNotifications();
    return () => { cancelled = true; };
  }, [apiBase, loadNotifications]);

  const unreadCount = useMemo(
    () => notifications.filter((n) => !n.is_read).length,
    [notifications]
  );

  // Notification click deep-links to the exact book, step or report mode.
  const openNotification = useCallback(
    (note) => {
      if (!note) return;
      if (note.subject_slug) setActiveBookSlug(note.subject_slug);
      if (note.target_step) {
        const stopId = stopIdForStep(note.target_step);
        if (stopId) setActiveStop(stopId);
      }
      if (note.target_report_mode === 'allure') {
        setShellView('reports');
      } else if (note.target_report_mode === 'pipeline') {
        setShellView('library');
      }
      setBellOpen(false);
      setNotificationsSheetOpen(false);
      fetch(`${apiBase}/api/v2/notifications/${encodeURIComponent(note.id)}/read`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ is_read: true }),
      })
        .then(() => loadNotifications())
        .catch(() => {});
    },
    [apiBase, loadNotifications]
  );

  // Mobile vault unlock: the password lives only in this component's state,
  // is cleared the moment it is sent, and only masked status is shown after.
  const closeVaultSheet = useCallback(() => {
    setVaultSheetOpen(false);
    setVaultPassword('');
    setVaultUnlockError(null);
  }, []);

  const unlockVault = useCallback(
    async (e) => {
      if (e) e.preventDefault();
      const password = vaultPassword;
      if (!password) return;
      setVaultPassword('');
      setVaultUnlocking(true);
      setVaultUnlockError(null);
      try {
        await postJson(apiBase, '/api/v2/vault/unlock', { password });
        const res = await fetch(`${apiBase}/api/v2/vault/status`);
        const data = res.ok ? await res.json() : null;
        setVaultStatus(
          data
            ? {
                vault_unlocked: data.vault_unlocked === true,
                internal_ai_enabled: data.internal_ai_enabled === true,
              }
            : null
        );
        setVaultSheetOpen(false);
      } catch (err) {
        setVaultUnlockError((err && err.message) || 'Vault unlock failed');
      } finally {
        setVaultUnlocking(false);
      }
    },
    [apiBase, vaultPassword]
  );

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

  // Level 2 book routes carry a stale ?subject= from older links. The book is
  // already in the path, so drop only that param and keep everything else.
  useEffect(() => {
    if (routeLevel !== 2 || typeof window === 'undefined') return;
    const rawHash = String(window.location.hash || '');
    const qIndex = rawHash.indexOf('?');
    if (qIndex < 0) return;
    const params = new URLSearchParams(rawHash.slice(qIndex + 1));
    if (!params.has('subject')) return;
    params.delete('subject');
    const rest = params.toString();
    const nextHash = rawHash.slice(0, qIndex) + (rest ? `?${rest}` : '');
    window.history.replaceState(null, '', nextHash);
  }, [routeLevel, initialStop, bookSlug]);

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

  // Mobile detection
  useEffect(() => {
    const mediaQuery = window.matchMedia('(max-width: 767px)');
    setIsMobile(mediaQuery.matches);
    const handler = (e) => setIsMobile(e.matches);
    mediaQuery.addEventListener('change', handler);
    return () => mediaQuery.removeEventListener('change', handler);
  }, []);

  // Keep the active stepper stop centered in the horizontally scrollable row.
  useEffect(() => {
    const el = stepperRefs.current[activeStop];
    if (el && typeof el.scrollIntoView === 'function') {
      el.scrollIntoView({ inline: 'center', block: 'nearest', behavior: reducedMotion ? 'auto' : 'smooth' });
    }
  }, [activeStop, reducedMotion]);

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
          const landingStop = landingStopFor(b.slug, acceptanceBySlug, books);
          if (routeLevel === 1 && onNavigateBook) {
            onNavigateBook(b.slug, landingStop);
          } else {
            setActiveStop(landingStop);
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
    if (routeLevel === 2 && isStopLocked(activeStop, tocAccepted)) {
      return (
        <div className="card flex flex-col items-center justify-center gap-2 px-6 py-12 text-center">
          <Lock size={28} aria-hidden="true" style={{ color: 'var(--muted-foreground)' }} />
          <h2 className="text-lg font-bold tracking-tight text-[var(--text)]">Step Locked</h2>
          <p className="text-xs text-[var(--muted-foreground)]">Approve Step 1 TOC First</p>
          <button type="button" onClick={() => setActiveStop('1')} className="btn btn-primary mt-2">
            Go to Step 1: TOC &amp; Structure
          </button>
        </div>
      );
    }
    if (activeStop === 'home' && routeLevel === 1) {
      return (
        <LazyWorkspaceHome
          books={books}
          activeBookSlug={activeBookSlug}
          acceptanceBySlug={acceptanceBySlug}
          wizardSignal={wizardSignal}
          apiBase={apiBase}
          onSelectBook={(slug) => {
            setActiveBookSlug(slug);
            const landingStop = landingStopFor(slug, acceptanceBySlug, books);
            if (routeLevel === 1 && onNavigateBook) {
              onNavigateBook(slug, landingStop);
            } else {
              setActiveStop(landingStop);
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
    if (activeStop === '2') {
      return <LazyWorkspaceClaimsPilot subject={activeBookSlug} apiBase={apiBase} />;
    }
    if (activeStop === '2.5') {
      return (
        <LazyWorkspacePilotCalibration subject={activeBookSlug} apiBase={apiBase} book={activeBook} />
      );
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

  // Warm Matte Linen and Matte Dark both come from the theme tokens.
  const bgColor = 'var(--bg)';
  const surfaceColor = 'var(--surface)';
  const borderColor = 'var(--border)';
  const textColor = 'var(--text)';
  const mutedColor = 'var(--muted-foreground)';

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

  // One notification list markup shared by the desktop dropdown and the
  // mobile bottom sheet, so both read the same state and handlers.
  const notificationList =
    notifications.length === 0 ? (
      <p className="px-2 py-1.5 text-[11px] text-[var(--muted-foreground)]">No notifications.</p>
    ) : (
      <ul className="max-h-72 space-y-1 overflow-y-auto">
        {notifications.map((note) => (
          <li key={note.id}>
            <button
              type="button"
              onClick={() => openNotification(note)}
              className="w-full min-h-[44px] rounded-lg px-2 py-1.5 text-left hover:bg-[var(--muted-bg)] md:min-h-0"
            >
              <span className="flex items-center justify-between gap-2">
                <span className="text-[11px] font-semibold text-[var(--text)]">{note.title}</span>
                {!note.is_read && <span className="h-1.5 w-1.5 flex-shrink-0 rounded-full bg-[var(--danger)]" />}
              </span>
              {note.detail && (
                <span className="block truncate text-[10px] text-[var(--muted-foreground)]">{note.detail}</span>
              )}
            </button>
          </li>
        ))}
      </ul>
    );

  return (
    <div style={shellStyle} className="flex">
      <NavRail
        activeId={shellView}
        onSelect={(id, slug) => {
          if (slug) {
            setActiveBookSlug(slug);
            const landingStop = landingStopFor(slug, acceptanceBySlug, books);
            if (routeLevel === 1 && onNavigateBook) onNavigateBook(slug, landingStop);
            else setActiveStop(landingStop);
            setShellView('library');
            return;
          }
          if (id === 'prompt') {
            setPromptOpen(true);
            return;
          }
          setShellView(id);
        }}
        books={books}
        activeBookSlug={activeBookSlug}
        theme={matteTheme === 'cool' ? 'dark' : 'light'}
        onToggleTheme={() => {
          setMatteTheme((t) => {
            const next = t === 'warm' ? 'cool' : 'warm';
            document.documentElement.setAttribute('data-theme', next === 'cool' ? 'dark' : 'light');
            return next;
          });
        }}
        onAddSource={() => setQuickJumpOpen(true)}
      />
      <div className="min-w-0 flex-1">
      {!online && (
        <div className="offline-banner" role="status">
          Offline: Owner gate accepts, AI runs and uploads are disabled until the connection returns.
        </div>
      )}
      {/* Persistent Top Shell */}
      <header
        style={headerStyle}
        className="sticky top-0 z-30 backdrop-blur supports-[backdrop-filter]:bg-[var(--surface)]/80"
      >
        <div className="mx-auto flex max-w-[1600px] flex-wrap items-center justify-between gap-3 px-4 py-2.5">
          {/* Level 1: Library branding. The generic pipeline stepper lives only
              under a book route; here the shelf itself is the navigation. */}
          {routeLevel === 1 && (
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="text-base font-bold tracking-tight" style={{ color: textColor }}>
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
            <nav
              aria-label="Pipeline Stepper"
              className="flex items-center gap-1 overflow-x-auto flex-nowrap pb-1 px-1 [scrollbar-width:none] [&::-webkit-scrollbar]:hidden -mx-1"
            >
              {pipelineSteps.map((stop, idx) => {
                const isCurrent = activeStop === stop.id;
                const prevStop = pipelineSteps[idx - 1];
                const isPrevComplete = prevStop && prevStop.status === 'complete';
                const isLocked = !isPrevComplete && idx > 0 && stop.status !== 'active';
                return (
                  <React.Fragment key={stop.id}>
                    <button
                      ref={(el) => { stepperRefs.current[stop.id] = el; }}
                      type="button"
                      onClick={() => setActiveStop(stop.id)}
                      disabled={isLocked}
                      data-stepper-active={isCurrent}
                      className={`stepper-btn inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1 text-xs font-semibold transition-all duration-300 ease-out focus-ring relative overflow-hidden whitespace-nowrap shrink-0 min-h-[44px] md:min-h-0 ${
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
                      title={isLocked ? 'Complete previous step to unlock' : ''}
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
                          className="ml-1  text-[9px] text-[var(--muted-foreground)]"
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
                        // Level 1 quick actions: airy layout.
            <div className="flex items-center gap-2 max-md:hidden">
              <button
                type="button"
                onClick={() => setQuickJumpOpen(true)}
                className="rounded-lg border border-[var(--border)] bg-[var(--surface)] px-2.5 py-1 text-xs font-semibold text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)] focus-ring"
              >
                Ctrl+K
              </button>
            </div>
          )}

          {/* Ctrl+K trigger (Level 2 only) */}
          {routeLevel === 2 && (
            <div className="relative flex items-center gap-2">
              <button
                type="button"
                onClick={() => setQuickJumpOpen(true)}
                className="rounded-lg border border-[var(--border)] bg-[var(--surface)] px-2.5 py-1  text-xs font-semibold text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)] focus-ring"
              >
                Ctrl+K
              </button>
            </div>
          )}
          {/* AI / Vault lock pill, Bell, and + New Book */}
          <div className="relative flex items-center gap-2">
            {!isMobile && (
              <button
                type="button"
                onClick={() => { setActiveStop("home"); setWizardSignal((n) => n + 1); }}
                className="btn btn-primary text-xs flex items-center gap-1.5"
              >
                <Plus size={14} /> New Book
              </button>
            )}
            <button
              type="button"
              onClick={() => (isMobile ? setVaultSheetOpen(true) : setShellView('settings'))}
              className="badge inline-flex items-center gap-1.5 max-md:min-h-[44px] max-md:px-3"
              title={
                (vaultStatus && vaultStatus.vault_unlocked
                  ? 'Vault unlocked (RAM only). '
                  : 'Vault locked. ') + 'Internal AI ' + (vaultStatus && vaultStatus.internal_ai_enabled ? 'on.' : 'off.')
              }
            >
              {vaultStatus && vaultStatus.vault_unlocked ? <Unlock size={11} /> : <Lock size={11} />}
              <span>
                AI {vaultStatus && vaultStatus.internal_ai_enabled ? 'On' : 'Off'} /{' '}
                {vaultStatus && vaultStatus.vault_unlocked ? 'Vault Open' : 'Vault Locked'}
              </span>
            </button>
            <button
              type="button"
              onClick={() => (isMobile ? setNotificationsSheetOpen((v) => !v) : setBellOpen((v) => !v))}
              aria-label={'Notifications, ' + unreadCount + ' unread'}
              aria-expanded={isMobile ? notificationsSheetOpen : bellOpen}
              className="relative flex min-h-[44px] min-w-[44px] items-center justify-center rounded-lg border border-[var(--border)] bg-[var(--surface)] p-1.5 text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)] focus-ring md:min-h-0 md:min-w-0"
            >
              <Bell size={14} />
              {unreadCount > 0 && (
                <span className="absolute -right-1.5 -top-1.5 min-w-[16px] rounded-full bg-[var(--danger)] px-1 text-center text-[9px] font-bold leading-4 text-white">
                  {unreadCount > 99 ? '99+' : unreadCount}
                </span>
              )}
            </button>
            {bellOpen && !isMobile && (
              <div className="absolute right-0 top-full z-40 mt-1 w-[22rem] max-w-[90vw] rounded-xl border border-[var(--border)] bg-[var(--surface)] p-2 shadow-xl panel-animate">
                {notificationList}
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Main Content Area */}
      <div className="mx-auto max-w-[1600px] space-y-4 px-4 pt-4 pb-24 md:pb-4">
        <AgentPresenceBar apiBase={apiBase} subject={activeBookSlug} />

        {routeLevel === 2 && (
          <>
            <SubstepPipelineTrack
              apiBase={apiBase}
              activeStepFilter={activeStop}
              selectedSubstepId={selectedSubstep?.id || null}
              onSelectSubstep={(item) => setSelectedSubstep(item)}
              reducedMotion={reducedMotion}
              subject={activeBookSlug || ''}
              onOpenReports={() => setShellView('reports')}
            />

            <StepReportBar
              report={report}
              reducedMotion={reducedMotion}
              subject={activeBookSlug || ''}
              step={activeStop === '1' ? 'step1' : `step${activeStop === '0' ? '0' : activeStop}`}
              onOpenReports={() => setShellView('reports')}
              onOwnerGateClick={() => {
                if (isMobile) {
                  // Mobile: confirm what is being accepted before the gate path opens.
                  setGateConfirm({
                    gateName: 'Owner Gate sign-off',
                    bookTitle: activeBook?.title || activeBookSlug || '',
                    tocSha256: '',
                    detail: report?.ownerGate?.detail || '',
                    action: () => setActiveStop('5'),
                  });
                } else {
                  setActiveStop('5');
                }
              }}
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
            <div className="rounded-xl border border-[var(--border)] bg-[var(--surface)] p-8 text-center text-xs font-semibold text-[var(--muted-foreground)]">
              Loading workspace...
            </div>
          }
        >
          {shellView === 'reports' ? (
            <LazyReportsHub apiBase={apiBase} books={books} initialSlug={activeBookSlug} />
          ) : shellView === 'settings' ? (
            <LazySettingsView apiBase={apiBase} />
          ) : shellView === 'series' ? (
            <section className="space-y-2" aria-label="Series and repositories">
              <h2 className="text-lg font-bold tracking-tight text-[var(--text)]">Series &amp; Repos</h2>
              {books.length === 0 ? (
                <p className="text-xs text-[var(--muted-foreground)]">No series registered yet.</p>
              ) : (
                <ul className="card-grid">
                  {books.map((b) => (
                    <li key={b.slug} className="card">
                      <h3 className="text-sm font-bold text-[var(--text)]">{b.title}</h3>
                      <p className="text-[11px] text-[var(--muted-foreground)]">{b.slug}</p>
                      <div className="mt-2 flex flex-wrap gap-1.5">
                        <span className="badge">{b.booksTotal} sources</span>
                        <span className="badge">{b.mdReady} with MD</span>
                      </div>
                    </li>
                  ))}
                </ul>
              )}
            </section>
          ) : (
            renderActiveWorkspace()
          )}
        </Suspense>

        {/* Live agent dock: a docked bottom bar inside the content column, so
            it reserves its own space instead of floating over the TOC or the
            chapter reader. Collapsed by default when idle. */}
        <LiveAgentDock
          activeJobId={activeJobId}
          apiBase={apiBase}
          ownerGatePending={Boolean(pendingOwnerStep)}
          defaultCollapsed
          onReviewAndDecide={() => {
            const stopId = pendingOwnerStep ? stopIdForStep(pendingOwnerStep.step) : null;
            if (stopId) setActiveStop(stopId);
          }}
        />

        {promptOpen && !isMobile && (
          <Suspense fallback={null}>
            {/* PromptRunnerModal is owned elsewhere: block its mutating Run
                button offline from the outside instead of editing it. */}
            <div
              title={!online ? 'Offline: reconnect to run CrewAI' : undefined}
              onClickCapture={(e) => {
                if (!online && e.target.closest && e.target.closest('.btn-primary')) {
                  e.preventDefault();
                  e.stopPropagation();
                }
              }}
              className={!online ? '[&_.btn-primary]:pointer-events-none [&_.btn-primary]:opacity-50' : undefined}
            >
              <LazyPromptRunnerModal
                apiBase={apiBase}
                bookSlug={activeBookSlug}
                bookTitle={activeBook ? activeBook.title : ''}
                onClose={() => setPromptOpen(false)}
                onJobStarted={() => setPromptOpen(false)}
              />
            </div>
          </Suspense>
        )}
      </div>

      {/* Mobile: the prompt runner renders inside the bottom sheet; the wrapper
          neutralizes its own fixed overlay so the sheet stays the only surface. */}
      {promptOpen && isMobile && (
        <BottomSheet
          isOpen
          onClose={() => setPromptOpen(false)}
          title="AI Prompt & CrewAI"
        >
          <Suspense fallback={null}>
            <div
              title={!online ? 'Offline: reconnect to run CrewAI' : undefined}
              onClickCapture={(e) => {
                if (!online && e.target.closest && e.target.closest('.btn-primary')) {
                  e.preventDefault();
                  e.stopPropagation();
                }
              }}
              className={`[&>div]:static [&>div]:bg-transparent [&>div]:p-0 [&>div]:pt-0 [&>div]:backdrop-blur-none ${
                !online ? '[&_.btn-primary]:pointer-events-none [&_.btn-primary]:opacity-50' : ''
              }`}
            >
              <LazyPromptRunnerModal
                apiBase={apiBase}
                bookSlug={activeBookSlug}
                bookTitle={activeBook ? activeBook.title : ''}
                onClose={() => setPromptOpen(false)}
                onJobStarted={() => setPromptOpen(false)}
              />
            </div>
          </Suspense>
        </BottomSheet>
      )}

      {/* Mobile notifications sheet: same list and handlers as the desktop dropdown. */}
      <BottomSheet
        isOpen={isMobile && notificationsSheetOpen}
        onClose={() => setNotificationsSheetOpen(false)}
        title={`Notifications (${unreadCount} unread)`}
      >
        {notificationList}
      </BottomSheet>

      {/* Mobile vault unlock: masked status only; the password is cleared on send. */}
      <BottomSheet
        isOpen={isMobile && vaultSheetOpen}
        onClose={closeVaultSheet}
        title="Vault unlock"
      >
        <form onSubmit={unlockVault} className="space-y-3">
          <p className="flex items-center gap-1.5 text-xs font-semibold text-[var(--text)]">
            {vaultStatus && vaultStatus.vault_unlocked ? <Unlock size={13} /> : <Lock size={13} />}
            <span>
              Vault {vaultStatus && vaultStatus.vault_unlocked ? 'unlocked (RAM only)' : 'locked'} | Internal AI{' '}
              {vaultStatus && vaultStatus.internal_ai_enabled ? 'on' : 'off'}
            </span>
          </p>
          <input
            type="password"
            value={vaultPassword}
            onChange={(e) => setVaultPassword(e.target.value)}
            placeholder="Vault password"
            autoComplete="current-password"
            className="field min-h-[44px] text-sm"
            aria-label="Vault password"
          />
          <button
            type="submit"
            disabled={!vaultPassword || vaultUnlocking || !online}
            title={!online ? 'Offline: reconnect to unlock the vault' : undefined}
            className="btn btn-primary min-h-[44px] w-full text-sm"
          >
            {vaultUnlocking ? 'Unlocking...' : 'Unlock vault'}
          </button>
          {vaultUnlockError && <ErrorBanner message={vaultUnlockError} />}
          <p className="text-[11px] leading-relaxed text-[var(--muted-foreground)]">
            The password is cleared from this screen the moment it is sent and is never stored.
            Only the masked vault status is shown here.
          </p>
        </form>
      </BottomSheet>

      {/* 2-step confirmation before a manual Owner gate accept (mobile only). */}
      <ConfirmGateSheet
        isOpen={Boolean(gateConfirm)}
        onClose={() => setGateConfirm(null)}
        onConfirm={() => {
          const action = gateConfirm?.action;
          setGateConfirm(null);
          if (action) action();
        }}
        gateName={gateConfirm?.gateName || ''}
        bookTitle={gateConfirm?.bookTitle || ''}
        tocSha256={gateConfirm?.tocSha256 || ''}
        detail={gateConfirm?.detail || ''}
        holdDisabledReason={!online ? 'Offline: reconnect before accepting an Owner gate.' : ''}
      />

      <MobileTabBar
        shellView={
          isMobile && notificationsSheetOpen ? 'alerts' : promptOpen ? 'prompt' : shellView
        }
        onSelect={(id) => {
          setShellView(id);
          setNotificationsSheetOpen(false);
          setPromptOpen(false);
        }}
        onPrompt={() => setPromptOpen(true)}
        onAlerts={() => (isMobile ? setNotificationsSheetOpen((v) => !v) : setBellOpen((v) => !v))}
      />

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
            className="w-full max-w-lg rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="mb-2 flex items-center justify-between">
              <span className="text-xs font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
                Quick-Jump (Ctrl+K)
              </span>
              <button
                type="button"
                onClick={() => setQuickJumpOpen(false)}
                className="text-xs text-[var(--muted-foreground)] hover:text-[var(--text)]"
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
              className="mb-3 w-full rounded-lg border border-[var(--border)] bg-[var(--surface)] px-3 py-2 text-sm text-[var(--text)] focus:outline-none"
            />
            {quickJumpTargets.length === 0 ? (
              <p className="px-3 py-2 text-xs text-[var(--muted-foreground)]">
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
                      className="flex w-full items-center justify-between rounded-lg px-3 py-2 text-left text-xs text-[var(--text)] hover:bg-[var(--muted-bg)]"
                    >
                      <span className="font-semibold">{item.label}</span>
                      <span className="rounded bg-[var(--muted-bg)] px-2 py-0.5 text-[10px] text-[var(--muted-foreground)]">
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
    </div>
  );
}
