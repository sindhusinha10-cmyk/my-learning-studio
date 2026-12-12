import React, { useState } from 'react';
import { useLiveJson, postJson } from './library.js';
import { ErrorBanner, LoadingRow, EmptyState } from './LiveState.jsx';

// Live proactive suggestions for one subject. Rows come straight from
// GET /api/v2/subjects/{slug}/suggestions; apply/dismiss hit the backend and a
// failure is shown verbatim, never reported as a local success.
export default function SuggestionCards({
  subject = null,
  apiBase = '',
  onApplied = null,
  onDismissed = null,
}) {
  const path = subject
    ? `/api/v2/subjects/${encodeURIComponent(subject)}/suggestions?status=OPEN`
    : null;
  const { data, error, loading, reload } = useLiveJson(apiBase, path);
  const [busyId, setBusyId] = useState(null);
  const [actionError, setActionError] = useState(null);
  const [resolved, setResolved] = useState({});

  const items = Array.isArray(data?.suggestions) ? data.suggestions : [];

  async function handleAction(id, action) {
    setBusyId(id);
    setActionError(null);
    try {
      await postJson(apiBase, `/api/v2/suggestions/${encodeURIComponent(id)}/${action}`, {
        suggestion_id: id,
        action,
      });
      setResolved((prev) => ({ ...prev, [id]: action === 'apply' ? 'applied' : 'dismissed' }));
      if (action === 'apply' && onApplied) onApplied(id);
      if (action === 'dismiss' && onDismissed) onDismissed(id);
      reload();
    } catch (err) {
      setActionError(`${action} failed for ${id}: ${err.message}`);
    } finally {
      setBusyId(null);
    }
  }

  return (
    <section aria-label="Proactive Suggestions" className="space-y-2">
      <div className="flex items-center justify-between">
        <h3 className="text-xs font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
          Proactive Suggestions ({items.length})
        </h3>
        <span className="text-[11px] text-[var(--muted-foreground)]">
          GET /api/v2/subjects/&#123;slug&#125;/suggestions
        </span>
      </div>

      {loading && <LoadingRow label="Loading suggestions..." />}
      {error && <ErrorBanner message={error} onRetry={reload} />}
      {actionError && <ErrorBanner message={actionError} />}
      {!loading && !error && items.length === 0 && (
        <EmptyState
          title="No open suggestions"
          detail="The backend has no OPEN suggestions for this subject right now."
        />
      )}

      {items.length > 0 && (
        <div className="card-grid stagger-in">
          {items.map((item, idx) => {
            const isBusy = busyId === item.id;
            const outcome = resolved[item.id];
            const payload =
              typeof item.payload === 'string' ? item.payload : JSON.stringify(item.payload || {});
            return (
              <article
                key={item.id}
                className="card flex flex-col justify-between panel-animate hover:shadow-lg hover:-translate-y-0.5 transition-all duration-200"
                style={{ animationDelay: `${idx * 80}ms` }}
              >
                <div>
                  <div className="mb-1.5 flex flex-wrap items-center justify-between gap-2">
                    <span className="badge">{item.step || 'step'}</span>
                    <span className="badge">{item.category || 'general'}</span>
                  </div>
                  <p className="break-words font-mono text-[11px] leading-relaxed text-[var(--muted-foreground)]">
                    {payload.length > 220 ? `${payload.slice(0, 220)}...` : payload}
                  </p>
                  <p className="mt-1 font-mono text-[10px] text-[var(--muted-foreground)]">
                    {item.id} | {item.status} | {item.created_at}
                  </p>
                </div>

                <div className="mt-3 flex items-center justify-between gap-2 border-t border-[var(--border)] pt-2.5">
                  {outcome ? (
                    <span className="text-xs font-semibold text-[var(--success)]">
                      {outcome === 'applied' ? 'Applied' : 'Dismissed'} (server confirmed)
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
                </div>
              </article>
            );
          })}
        </div>
      )}
    </section>
  );
}
