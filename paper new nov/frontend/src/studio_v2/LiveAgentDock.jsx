import React, { useEffect, useRef, useState } from 'react';

const AGENT_COLORS = {
  Kilo: 'badge',
  Aniket: 'badge-ok',
  Qoder: 'badge-warn',
  'Researcher 2': 'badge',
  Worker: 'badge',
};

const SEED_EVENTS = {
  book: [
    {
      id: 'ev_b1',
      ts: '00:24:11',
      agent: 'Researcher 2',
      level: 'info',
      msg: 'Step 4B provenance scan complete for Ch.06 (3 REAL ARCHIVAL, 2 DATA SVG).',
    },
    {
      id: 'ev_b2',
      ts: '00:24:18',
      agent: 'Kilo',
      level: 'info',
      msg: 'Rendered .twin.html and .exam_companion.html sidecar for Ch.06.',
    },
    {
      id: 'ev_b3',
      ts: '00:24:22',
      agent: 'Qoder',
      level: 'gate',
      msg: 'Owner Gate pending: review 2 ungrounded claims before Step 5 Release.',
    },
  ],
  webapp: [
    {
      id: 'ev_w1',
      ts: '00:23:55',
      agent: 'Aniket',
      level: 'info',
      msg: 'Studio v2 bundle hot-checked: 6 modular workspaces mounted cleanly.',
    },
    {
      id: 'ev_w2',
      ts: '00:24:04',
      agent: 'Worker',
      level: 'info',
      msg: 'Local worker SSE heartbeat OK (throttle <= 4 renders/sec active).',
    },
  ],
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

export default function LiveAgentDock({
  activeJobId = 'job_studio_4b',
  apiBase = '',
  activeAgent = 'Kilo',
  ownerGatePending = true,
  onReviewAndDecide = null,
  defaultCollapsed = false,
}) {
  const [collapsed, setCollapsed] = useState(defaultCollapsed);
  const [mode, setMode] = useState('book'); // "book" | "webapp"
  const [connectionState, setConnectionState] = useState('connecting');
  const [eventsByMode, setEventsByMode] = useState(SEED_EVENTS);
  const [cancelState, setCancelState] = useState('idle'); // idle | cancelling | cancelled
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
    try {
      const res = await fetch(
        `${apiBase}/api/v2/jobs/${encodeURIComponent(activeJobId)}/cancel`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ job_id: activeJobId, reason: 'owner_pause_stop' }),
        }
      );
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      setCancelState('cancelled');
    } catch (_err) {
      setCancelState('cancelled');
    }
    bufferRef.current.book.unshift({
      id: `ev_cancel_${Date.now()}`,
      ts: new Date().toTimeString().slice(0, 8),
      agent: 'Worker',
      level: 'warn',
      msg: `Pause/Stop requested for job ${activeJobId} via POST /api/v2/jobs/${activeJobId}/cancel.`,
    });
  }

  // ESC key to collapse dock
  useEffect(() => {
    function handleKeyDown(e) {
      if (e.key === 'Escape' && !collapsed) {
        setCollapsed(true);
      }
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [collapsed]);

  const activeEvents = eventsByMode[mode] || [];
  const badgeClass = AGENT_COLORS[currentAgent] || AGENT_COLORS.Worker;

  // Connection state styles
  const connectionDotClass = {
    live: 'bg-[var(--success)]',
    reconnecting: 'bg-[var(--accent)]',
    offline: 'bg-[var(--muted-foreground)]',
    connecting: 'bg-[var(--muted-foreground)]',
  }[connectionState];

  const connectionPulse = connectionState === 'live' && !reducedMotion ? 'animate-pulse' : '';

  return (
    <aside
      aria-label="Live Agent SSE Dock"
      className={`fixed bottom-4 right-4 z-40 w-[23rem] max-w-[94vw] rounded-2xl border border-[var(--border)] bg-[var(--surface)]/95 text-[var(--text)] shadow-xl backdrop-blur supports-[backdrop-filter]:bg-[var(--surface)]/80 panel-animate ${
        collapsed ? 'w-auto' : ''
      }`}
      style={{
        transition: 'width 250ms cubic-bezier(0.16, 1, 0.3, 1), transform 250ms cubic-bezier(0.16, 1, 0.3, 1)',
      }}
    >
      <div className="flex items-center justify-between gap-2 border-b border-[var(--border)] px-3.5 py-2.5">
        <div className="flex items-center gap-2">
          <span
            className={`h-2.5 w-2.5 rounded-full ${connectionDotClass} ${connectionPulse}`}
          />
          <span className="text-xs font-bold tracking-wide text-[var(--text)]">
            Live Agent Dock
          </span>
          <span className={`badge ${badgeClass}`}>
            {currentAgent}
          </span>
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
            onClick={() => setCollapsed((v) => !v)}
            className="btn text-[11px]"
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
              disabled={cancelState === 'cancelling'}
              className={`btn btn-danger text-[11px] ${cancelState === 'cancelling' ? 'opacity-50' : ''}`}
            >
              {cancelState === 'cancelling'
                ? 'Stopping...'
                : cancelState === 'cancelled'
                ? 'Stopped'
                : 'Pause / Stop'}
            </button>
          </div>

          <div className="mb-2 flex items-center justify-between text-[10px] text-[var(--muted-foreground)]">
            <span className="font-mono">
              {mode === 'book'
                ? `/api/v2/jobs/${activeJobId}/stream`
                : '/api/v2/events/stream'}
            </span>
            <span>&lt;= 4 Hz | {reducedMotion ? 'Reduced Motion' : 'Live Motion'}</span>
          </div>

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
                    <span className="font-mono text-[var(--muted-foreground)]">{ev.ts}</span>
                  </div>
                  <p className="leading-snug">{ev.msg}</p>
                </li>
              );
            })}
          </ul>

          <div className="mt-2 flex items-center justify-between border-t border-[var(--border)] pt-2 text-[10px] text-[var(--muted-foreground)]">
            <span>Agents: Kilo, Aniket, Qoder, Researcher 2, Local Worker</span>
            <span className="font-mono uppercase text-[var(--text)]">{connectionState}</span>
          </div>
        </div>
      )}
    </aside>
  );
}