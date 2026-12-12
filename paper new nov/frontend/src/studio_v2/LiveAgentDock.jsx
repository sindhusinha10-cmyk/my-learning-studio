import React, { useEffect, useRef, useState } from 'react';
import { postJson } from './library.js';

const AGENT_COLORS = {
  Kilo: 'badge',
  Aniket: 'badge-ok',
  Qoder: 'badge-warn',
  'Researcher 2': 'badge',
  Worker: 'badge',
};

function usePrefersReducedMotion() {
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    if (typeof window === 'undefined' || !window.matchMedia) return undefined;
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    setReduced(mq.matches);
    const handler = (e) => setReduced(e.matches);
    if (mq.addEventListener) {
      mq.addEventListener('change', handler);
      return () => mq.removeEventListener('change', handler);
    }
    mq.addListener(handler);
    return () => mq.removeListener(handler);
  }, []);
  return reduced;
}

// Live agent dock. Events come only from the backend SSE streams (no seeded
// log lines) and a failed cancel is reported as a failure, not as success.
export default function LiveAgentDock({
  activeJobId = null,
  apiBase = '',
  activeAgent = null,
  ownerGatePending = false,
  onReviewAndDecide = null,
  defaultCollapsed = false,
}) {
  const [collapsed, setCollapsed] = useState(defaultCollapsed);
  const [manuallyToggled, setManuallyToggled] = useState(false);
  const [mode, setMode] = useState('book'); // "book" | "webapp"
  const [connectionState, setConnectionState] = useState('connecting');
  const [eventsByMode, setEventsByMode] = useState({ book: [], webapp: [] });
  const [cancelState, setCancelState] = useState('idle'); // idle | cancelling | cancelled | failed
  const [cancelError, setCancelError] = useState(null);
  const [currentAgent, setCurrentAgent] = useState(activeAgent);
  const reducedMotion = usePrefersReducedMotion();

  // Buffer incoming SSE events and flush at <= 4 renders/sec (250ms cadence)
  const bufferRef = useRef({ book: [], webapp: [] });

  useEffect(() => {
    setCurrentAgent(activeAgent);
  }, [activeAgent]);

  useEffect(() => {
    const flushTimer = setInterval(() => {
      const pendingBook = bufferRef.current.book;
      const pendingWebapp = bufferRef.current.webapp;
      if (pendingBook.length === 0 && pendingWebapp.length === 0) return;

      bufferRef.current = { book: [], webapp: [] };
      setEventsByMode((prev) => ({
        book: [...pendingBook, ...prev.book].slice(0, 60),
        webapp: [...pendingWebapp, ...prev.webapp].slice(0, 60),
      }));
    }, 250);

    return () => clearInterval(flushTimer);
  }, []);

  useEffect(() => {
    if (typeof window === 'undefined' || typeof EventSource === 'undefined') {
      setConnectionState('offline');
      return undefined;
    }

    const globalUrl = `${apiBase}/api/v2/events/stream`;
    const jobUrl = activeJobId
      ? `${apiBase}/api/v2/jobs/${encodeURIComponent(activeJobId)}/stream`
      : null;

    let globalEs = null;
    let jobEs = null;

    function pushIncoming(rawData, fallbackMode) {
      try {
        const parsed = JSON.parse(rawData);
        const targetMode = parsed.mode === 'webapp' ? 'webapp' : fallbackMode;
        const agentName = parsed.agent || currentAgent || 'Worker';
        if (parsed.agent) {
          setCurrentAgent(parsed.agent);
        }
        bufferRef.current[targetMode].unshift({
          id: parsed.id || `ev_${Date.now()}_${Math.random().toString(36).slice(2, 6)}`,
          ts: parsed.ts || new Date().toTimeString().slice(0, 8),
          agent: agentName,
          level: parsed.level || 'info',
          msg: parsed.message || parsed.msg || String(rawData),
        });
      } catch (_err) {
        bufferRef.current[fallbackMode].unshift({
          id: `ev_${Date.now()}_${Math.random().toString(36).slice(2, 6)}`,
          ts: new Date().toTimeString().slice(0, 8),
          agent: 'Worker',
          level: 'info',
          msg: String(rawData),
        });
      }
    }

    try {
      globalEs = new EventSource(globalUrl);
      globalEs.onopen = () => setConnectionState('live');
      globalEs.onmessage = (e) => pushIncoming(e.data, 'webapp');
      globalEs.onerror = () => setConnectionState('reconnecting');
    } catch (_err) {
      setConnectionState('offline');
    }

    if (jobUrl) {
      try {
        jobEs = new EventSource(jobUrl);
        jobEs.onopen = () => setConnectionState('live');
        jobEs.onmessage = (e) => pushIncoming(e.data, 'book');
        jobEs.onerror = () => setConnectionState('reconnecting');
      } catch (_err) {
        // Keep global stream status
      }
    }

    return () => {
      if (globalEs) globalEs.close();
      if (jobEs) jobEs.close();
    };
  }, [apiBase, activeJobId]);

  async function handleCancelJob() {
    if (!activeJobId) return;
    setCancelState('cancelling');
    setCancelError(null);
    try {
      await postJson(apiBase, `/api/v2/jobs/${encodeURIComponent(activeJobId)}/cancel`, {
        job_id: activeJobId,
        reason: 'owner_pause_stop',
      });
      setCancelState('cancelled');
    } catch (err) {
      setCancelState('failed');
      setCancelError(`Cancel failed: ${err.message}`);
    }
  }

  // ESC key to collapse dock
  useEffect(() => {
    function handleKeyDown(e) {
      if (e.key === 'Escape' && !collapsed) {
        setManuallyToggled(true);
        setCollapsed(true);
      }
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [collapsed]);

  const activeEvents = eventsByMode[mode] || [];

  // Collapsed by default when idle: the dock opens itself only when a real
  // event arrives, and never fights a collapse the user made by hand.
  useEffect(() => {
    if (manuallyToggled) return;
    const busy = activeEvents.length > 0 || ownerGatePending || connectionState === 'live';
    setCollapsed(!busy);
  }, [activeEvents.length, ownerGatePending, connectionState, manuallyToggled]);

  const badgeClass = AGENT_COLORS[currentAgent] || AGENT_COLORS.Worker;

  const connectionDotClass = {
    live: 'bg-[var(--success)]',
    reconnecting: 'bg-[var(--accent)]',
    offline: 'bg-[var(--muted-foreground)]',
    connecting: 'bg-[var(--muted-foreground)]',
  }[connectionState];

  const connectionPulse = connectionState === 'live' && !reducedMotion ? 'animate-pulse' : '';

  const cancelLabel =
    cancelState === 'cancelling'
      ? 'Stopping...'
      : cancelState === 'cancelled'
      ? 'Stopped'
      : cancelState === 'failed'
      ? 'Stop failed'
      : 'Pause / Stop';

  // Docked bottom bar, not a floating card: it sits in normal flow at the end
  // of the workspace (md and up, beside the content column), so it can never
  // overlap the TOC or chapter text. Collapsed it is one slim header row.
  return (
    <aside
      aria-label="Live Agent SSE Dock"
      className={`live-dock w-full rounded-xl border border-[var(--border)] bg-[var(--surface)] text-[var(--text)] shadow-sm ${collapsed ? '' : 'panel-animate'}`}
      style={{
        transition: 'max-height 250ms cubic-bezier(0.16, 1, 0.3, 1)',
      }}
    >
      <div className="flex items-center justify-between gap-2 border-b border-[var(--border)] px-3.5 py-2.5">
        <div className="flex items-center gap-2">
          <span className={`h-2.5 w-2.5 rounded-full ${connectionDotClass} ${connectionPulse}`} />
          <span className="text-xs font-bold tracking-wide text-[var(--text)]">Live Agent Dock</span>
          {currentAgent && <span className={`badge ${badgeClass}`}>{currentAgent}</span>}
        </div>

        <div className="flex items-center gap-1.5">
          {ownerGatePending && (
            <button
              type="button"
              onClick={() => onReviewAndDecide && onReviewAndDecide()}
              className={`btn btn-warn text-[11px] ${reducedMotion ? '' : 'animate-pulse'}`}
            >
              Review &amp; Decide
            </button>
          )}
          <button
            type="button"
            onClick={() => {
              setManuallyToggled(true);
              setCollapsed((v) => !v);
            }}
            className="btn text-[11px]"
            aria-expanded={!collapsed}
            aria-label={collapsed ? 'Expand dock' : 'Collapse dock'}
          >
            {collapsed ? 'Expand' : 'Hide'}
          </button>
        </div>
      </div>

      {!collapsed && (
        <div className="p-3 panel-animate" style={{ animationDelay: '50ms' }}>
          <div className="mb-2.5 flex items-center justify-between gap-2">
            <div className="inline-flex rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] p-0.5 text-[11px] font-semibold">
              <button
                type="button"
                onClick={() => setMode('book')}
                className={`btn text-[11px] ${mode === 'book' ? 'btn-primary' : ''}`}
              >
                Book Pipeline
              </button>
              <button
                type="button"
                onClick={() => setMode('webapp')}
                className={`btn text-[11px] ${mode === 'webapp' ? 'btn-primary' : ''}`}
              >
                Webapp
              </button>
            </div>

            <button
              type="button"
              onClick={handleCancelJob}
              disabled={!activeJobId || cancelState === 'cancelling' || cancelState === 'cancelled'}
              className={`btn btn-danger text-[11px] ${
                !activeJobId || cancelState === 'cancelling' ? 'opacity-50' : ''
              }`}
            >
              {cancelLabel}
            </button>
          </div>

          {cancelError && (
            <p className="mb-2 rounded border border-[var(--danger)] px-2 py-1 text-[11px] text-[var(--danger)]">
              {cancelError}
            </p>
          )}

          <div className="mb-2 flex items-center justify-between text-[10px] text-[var(--muted-foreground)]">
            <span className="">
              {mode === 'book'
                ? activeJobId
                  ? `/api/v2/jobs/${activeJobId}/stream`
                  : 'No active job'
                : '/api/v2/events/stream'}
            </span>
            <span>&lt;= 4 Hz | {reducedMotion ? 'Reduced Motion' : 'Live Motion'}</span>
          </div>

          {activeEvents.length === 0 ? (
            <p className="rounded-lg border border-dashed border-[var(--border)] px-2.5 py-2 text-[11px] text-[var(--muted-foreground)]">
              No events yet. Live events arrive over SSE from the backend.
            </p>
          ) : (
            <ul className="max-h-48 space-y-1.5 overflow-y-auto pr-1 stagger-in">
              {activeEvents.map((ev, index) => {
                const levelStyles = {
                  gate: 'border-[var(--accent)] bg-[var(--accent)]/10 text-[var(--warn)]',
                  warn: 'border-[var(--danger)] bg-[var(--danger)]/10 text-[var(--danger)]',
                  info: 'border-[var(--border)] bg-[var(--surface)] text-[var(--text)]',
                };
                return (
                  <li
                    key={ev.id}
                    className={`rounded-lg border px-2.5 py-1.5 text-xs panel-animate ${levelStyles[ev.level] || levelStyles.info}`}
                    style={{ animationDelay: `${Math.min(index * 30, 300)}ms` }}
                  >
                    <div className="mb-0.5 flex items-center justify-between text-[10px]">
                      <span className="font-bold text-[var(--muted-foreground)]">{ev.agent}</span>
                      <span className="text-[var(--muted-foreground)]">{ev.ts}</span>
                    </div>
                    <p className="leading-snug">{ev.msg}</p>
                  </li>
                );
              })}
            </ul>
          )}

          <div className="mt-2 flex items-center justify-between border-t border-[var(--border)] pt-2 text-[10px] text-[var(--muted-foreground)]">
            <span>SSE event stream</span>
            <span className="uppercase text-[var(--text)]">{connectionState}</span>
          </div>
        </div>
      )}
    </aside>
  );
}
