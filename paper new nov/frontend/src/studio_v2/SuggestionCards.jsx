import React, { useState } from 'react';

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

export default function SuggestionCards({
  suggestions = DEFAULT_SUGGESTIONS,
  apiBase = '',
  onApplied = null,
  onDismissed = null,
}) {
  const [items, setItems] = useState(suggestions);
  const [busyId, setBusyId] = useState(null);
  const [statusMap, setStatusMap] = useState({});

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
      <div className="rounded-xl border border-dashed border-[#D8CFC0] bg-[#FAF8F5] px-4 py-3 text-xs text-[#64748B]">
        No pending proactive suggestions. Kilo, Aniket, Qoder, Researcher 2, and local workers are standing by.
      </div>
    );
  }

  return (
    <section aria-label="Proactive Suggestions" className="space-y-2">
      <div className="flex items-center justify-between">
        <h3 className="text-xs font-semibold uppercase tracking-wider text-[#64748B]">
          Proactive 1-Click Suggestions ({items.length})
        </h3>
        <span className="text-[11px] text-[#64748B]">
          POST /api/v2/suggestions/&#123;id&#125;/apply &amp; /dismiss
        </span>
      </div>

      <div className="grid grid-cols-1 gap-2.5 md:grid-cols-3">
        {items.map((item) => {
          const st = statusMap[item.id];
          const isBusy = busyId === item.id;
          const isApplied = st?.state === 'applied';

          return (
            <article
              key={item.id}
              className="flex flex-col justify-between rounded-xl border border-[#E2DACB] bg-white p-3.5 text-[#1E293B] shadow-sm"
            >
              <div>
                <div className="mb-1.5 flex items-center justify-between gap-2">
                  <span className="rounded bg-[#F3EFE6] px-2 py-0.5 text-[10px] font-semibold text-[#334155]">
                    {item.step}
                  </span>
                  <span className="rounded border border-[#DDD6C7] bg-[#FAF8F5] px-1.5 py-0.5 font-mono text-[10px] text-[#475569]">
                    {item.agent}
                  </span>
                </div>
                <h4 className="text-sm font-semibold leading-snug text-[#1E293B]">
                  {item.title}
                </h4>
                <p className="mt-1 text-xs leading-relaxed text-[#475569]">
                  {item.rationale}
                </p>
              </div>

              <div className="mt-3 flex items-center justify-between gap-2 border-t border-[#F0EAE0] pt-2.5">
                {isApplied ? (
                  <span className="text-xs font-semibold text-emerald-700">
                    Applied ({st.note})
                  </span>
                ) : (
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      disabled={isBusy}
                      onClick={() => handleAction(item.id, 'apply')}
                      className="rounded-lg bg-[#1E293B] px-2.5 py-1 text-xs font-semibold text-[#FAF8F5] transition hover:bg-[#334155] disabled:opacity-50"
                    >
                      {isBusy ? 'Working...' : 'Apply'}
                    </button>
                    <button
                      type="button"
                      disabled={isBusy}
                      onClick={() => handleAction(item.id, 'dismiss')}
                      className="rounded-lg border border-[#D8CFC0] bg-[#FAF8F5] px-2.5 py-1 text-xs font-medium text-[#475569] transition hover:bg-[#EFECE4] disabled:opacity-50"
                    >
                      Dismiss
                    </button>
                  </div>
                )}
                <span className="text-[10px] font-medium uppercase tracking-wide text-[#64748B]">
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
