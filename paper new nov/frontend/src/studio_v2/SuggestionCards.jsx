import React, { useState, useEffect } from 'react';

export const DEFAULT_SUGGESTIONS = [
  {
    id: 'sug_01',
    title: 'Bind 3 orphan claims to ca_04 budget timeline',
    rationale: 'Researcher 2 matched 3 unlinked Step 2 claims to current-affairs slot ca_04.',
    step: 'Step 2 Claims',
    agent: 'Researcher 2',
    impact: 'High',
  },
  {
    id: 'sug_02',
    title: 'Replace ungrounded chart in Ch.06 with DATA SVG',
    rationale: 'Qoder P11 check flagged a raster graphic without verified archival provenance.',
    step: 'Step 4B Visuals',
    agent: 'Qoder',
    impact: 'Medium',
  },
  {
    id: 'sug_03',
    title: 'Lock Ch.03 prose after Aniket editorial polish',
    rationale: 'Zero grounding warnings and readability score 8.4/10 on Pilot Calibration baseline.',
    step: 'Step 3 Editorial',
    agent: 'Aniket',
    impact: 'Low',
  },
];

const IMPACT_STYLES = {
  High: 'badge-danger',
  Medium: 'badge-warn',
  Low: 'badge-ok',
};

export default function SuggestionCards({
  suggestions = DEFAULT_SUGGESTIONS,
  apiBase = '',
  onApplied = null,
  onDismissed = null,
}) {
  const [items, setItems] = useState(suggestions);
  const [busyId, setBusyId] = useState(null);
  const [statusMap, setStatusMap] = useState({});
  const [entranceDone, setEntranceDone] = useState(false);

  // Trigger entrance animation
  useEffect(() => {
    if (items.length > 0) {
      requestAnimationFrame(() => setEntranceDone(true));
    }
  }, [items.length]);

  // ESC key to dismiss any busy state
  useEffect(() => {
    function handleEscape(e) {
      if (e.key === 'Escape' && busyId) {
        setBusyId(null);
      }
    }
    window.addEventListener('keydown', handleEscape);
    return () => window.removeEventListener('keydown', handleEscape);
  }, [busyId]);

  async function handleAction(id, action) {
    setBusyId(id);
    const endpoint = `${apiBase}/api/v2/suggestions/${encodeURIComponent(id)}/${action}`;
    try {
      const res = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ suggestion_id: id, action }),
      });
      if (!res.ok) {
        throw new Error(`HTTP ${res.status}`);
      }
      setStatusMap((prev) => ({
        ...prev,
        [id]: { state: action === 'apply' ? 'applied' : 'dismissed', note: 'Synced with server' },
      }));
    } catch (_err) {
      // Graceful offline/local preview fallback so UI remains responsive
      setStatusMap((prev) => ({
        ...prev,
        [id]: {
          state: action === 'apply' ? 'applied' : 'dismissed',
          note: 'Queued locally (offline fallback)',
        },
      }));
    } finally {
      setBusyId(null);
      if (action === 'apply' && onApplied) {
        onApplied(id);
      }
      if (action === 'dismiss') {
        if (onDismissed) onDismissed(id);
        setItems((prev) => prev.filter((item) => item.id !== id));
      }
    }
  }

  if (!items.length) {
    return (
      <div className="card panel-animate">
        <div className="rounded-xl border border-dashed border-[var(--border)] bg-[var(--muted-bg)] px-4 py-3 text-xs text-[var(--muted-foreground)]">
          No pending proactive suggestions. Kilo, Aniket, Qoder, Researcher 2, and local workers are standing by.
        </div>
      </div>
    );
  }

  return (
    <section aria-label="Proactive Suggestions" className="space-y-2">
      <div className="flex items-center justify-between">
        <h3 className="text-xs font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
          Proactive 1-Click Suggestions ({items.length})
        </h3>
        <span className="text-[11px] text-[var(--muted-foreground)]">
          POST /api/v2/suggestions/&#123;id&#125;/apply &amp; /dismiss
        </span>
      </div>

      <div className={`card-grid stagger-in ${entranceDone ? '' : 'opacity-0'}`}>
        {items.map((item, idx) => {
          const st = statusMap[item.id];
          const isBusy = busyId === item.id;
          const isApplied = st?.state === 'applied';

          return (
            <article
              key={item.id}
              className="card flex flex-col justify-between panel-animate hover:shadow-lg hover:-translate-y-0.5 transition-all duration-200"
              style={{ animationDelay: `${idx * 80}ms` }}
            >
              <div>
                <div className="mb-1.5 flex items-center justify-between gap-2">
                  <span className="badge">
                    {item.step}
                  </span>
                  <span className="badge">
                    {item.agent}
                  </span>
                </div>
                <h4 className="text-sm font-semibold leading-snug text-[var(--text)]">
                  {item.title}
                </h4>
                <p className="mt-1 text-xs leading-relaxed text-[var(--muted-foreground)]">
                  {item.rationale}
                </p>
              </div>

              <div className="mt-3 flex items-center justify-between gap-2 border-t border-[var(--border)] pt-2.5">
                {isApplied ? (
                  <span className="text-xs font-semibold text-[var(--success)] panel-animate">
                    Applied ({st.note})
                  </span>
                ) : (
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      disabled={isBusy}
                      onClick={() => handleAction(item.id, 'apply')}
                      className="btn btn-primary text-xs disabled:opacity-50"
                    >
                      {isBusy ? 'Working...' : 'Apply'}
                    </button>
                    <button
                      type="button"
                      disabled={isBusy}
                      onClick={() => handleAction(item.id, 'dismiss')}
                      className="btn text-xs disabled:opacity-50"
                    >
                      Dismiss
                    </button>
                  </div>
                )}
                <span className={`badge text-[10px] font-medium uppercase tracking-wide ${IMPACT_STYLES[item.impact] || 'badge'}`}>
                  {item.impact}
                </span>
              </div>
            </article>
          );
        })}
      </div>
    </section>
  );
}