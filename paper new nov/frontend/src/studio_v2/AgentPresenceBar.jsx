import React, { useEffect, useRef, useState } from 'react';
import { Pin, Send, Check } from 'lucide-react';
import { postJson, useLiveJson } from './library.js';

// Live agent presence bar. Agent chips come from the canonical presence ledger
// (GET /api/v2/presence): one row per agent and machine, with the backend's own
// effective_status (OFFLINE once the heartbeat is stale). The Owner chip opens
// the pin popover: a note there becomes a Work Inbox item through
// POST /api/v2/work-inbox, which agents claim and complete from their side.
// The popover also lists the book's non-terminal inbox items so the Owner can
// see what is still in flight without leaving the page.

const TASK_TYPES = [
  { id: 'FIX_FACT', label: 'Fix fact' },
  { id: 'STYLE_REWRITE', label: 'Rewrite style' },
  { id: 'CONVERT_TO_VISUAL', label: 'Make visual' },
  { id: 'RESEARCH_TOPIC', label: 'Research' },
];

const TARGET_TYPES = [
  { id: 'chapter', label: 'chapter' },
  { id: 'paragraph', label: 'paragraph' },
  { id: 'toc', label: 'toc' },
  { id: 'claim', label: 'claim' },
  { id: 'svg', label: 'svg' },
  { id: 'map', label: 'map' },
];

const ACTIVE_INBOX_STATUSES = new Set(['OPEN', 'CLAIMED', 'IN_PROGRESS', 'DONE']);

export default function AgentPresenceBar({
  apiBase = '',
  subject = null,
  onFeedbackSaved = null,
}) {
  const presenceQuery = subject ? `/api/v2/presence?subject=${encodeURIComponent(subject)}` : '/api/v2/presence';
  const inboxQuery = subject ? `/api/v2/work-inbox?subject=${encodeURIComponent(subject)}` : null;
  const presence = useLiveJson(apiBase, presenceQuery);
  const inbox = useLiveJson(apiBase, inboxQuery);
  const [pinned, setPinned] = useState(null);
  const [flipDown, setFlipDown] = useState(false);
  const [draft, setDraft] = useState('');
  const [taskType, setTaskType] = useState('FIX_FACT');
  const [targetType, setTargetType] = useState('chapter');
  const [saving, setSaving] = useState(false);
  const [notice, setNotice] = useState(null);
  const popoverRef = useRef(null);

  const agents = Array.isArray(presence.data?.agents) ? presence.data.agents : [];
  const inboxItems = (Array.isArray(inbox.data?.items) ? inbox.data.items : []).filter((it) =>
    ACTIVE_INBOX_STATUSES.has(String(it.status || '').toUpperCase())
  );

  // The popover opens upward by default; near the top of the page there is no
  // room above the chip, so it flips below instead of rendering off-screen.
  useEffect(() => {
    if (!pinned) {
      setFlipDown(false);
      return undefined;
    }
    const anchor = popoverRef.current && popoverRef.current.parentElement;
    if (!anchor) return undefined;
    const rect = anchor.getBoundingClientRect();
    const needed = popoverRef.current.offsetHeight + 12;
    setFlipDown(rect.top < needed && window.innerHeight - rect.bottom > needed);
    return undefined;
  }, [pinned]);

  useEffect(() => {
    if (!pinned) return undefined;
    function onKey(e) {
      if (e.key === 'Escape') setPinned(null);
    }
    function onClick(e) {
      if (popoverRef.current && !popoverRef.current.contains(e.target)) setPinned(null);
    }
    window.addEventListener('keydown', onKey);
    window.addEventListener('pointerdown', onClick);
    return () => {
      window.removeEventListener('keydown', onKey);
      window.removeEventListener('pointerdown', onClick);
    };
  }, [pinned]);

  async function pinNote() {
    const note = draft.trim();
    if (!note || !subject) {
      if (!subject) setNotice({ tone: 'error', text: 'Open a book first: a pin belongs to one subject.' });
      return;
    }
    setSaving(true);
    setNotice(null);
    try {
      await postJson(apiBase, '/api/v2/work-inbox', {
        subject,
        task_type: taskType,
        target_type: targetType,
        target_id: 'studio',
        owner_note: note,
      });
      setNotice({ tone: 'ok', text: 'Pinned to the Work Inbox. An agent can claim it.' });
      setDraft('');
      if (inbox.reload) inbox.reload();
      if (onFeedbackSaved) onFeedbackSaved();
    } catch (err) {
      setNotice({ tone: 'error', text: err.message });
    } finally {
      setSaving(false);
    }
  }

  function dotClass(agent) {
    const status = String(agent.effective_status || agent.status || 'IDLE').toUpperCase();
    if (status === 'ACTIVE') return 'presence-dot presence-dot--busy';
    if (status === 'OFFLINE') return 'presence-dot presence-dot--offline';
    return 'presence-dot presence-dot--idle';
  }

  return (
    <div className="relative flex flex-wrap items-center gap-3">
      <div className="presence-bar" role="status" aria-label="Live agent presence">
        <span className="text-[10px] font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
          Present
        </span>
        {agents.length === 0 ? (
          <span className="text-[11px] text-[var(--muted-foreground)]">No agent heartbeat yet.</span>
        ) : (
          agents.map((agent) => (
            <span
              key={`${agent.agent_name}:${agent.machine_id}`}
              className="presence-chip"
              title={`${agent.effective_status || agent.status} | ${agent.current_action || 'idle'} | ${agent.last_heartbeat_at || ''}`}
            >
              <span className={dotClass(agent)} aria-hidden="true" />
              {agent.agent_name}
              {agent.step && <span className="badge text-[9px]">{agent.step}</span>}
            </span>
          ))
        )}
        <button
          type="button"
          onClick={() => setPinned((v) => !v)}
          aria-expanded={Boolean(pinned)}
          className="presence-chip presence-chip--action"
          title="Pin a note for the agent, mark it, and move on"
        >
          <span className="presence-dot presence-dot--owner" aria-hidden="true" />
          Owner
          <Pin size={11} aria-hidden="true" />
        </button>
      </div>

      {pinned && (
        <div
          ref={popoverRef}
          className={`pin-popover${flipDown ? ' pin-popover--below' : ''}`}
          role="dialog"
          aria-label="Pin a Work Inbox item"
        >
          <div className="mb-2 flex items-center justify-between gap-2">
            <span className="text-xs font-bold text-[var(--text)]">Mark, feedback &amp; move on</span>
            <button type="button" onClick={() => setPinned(null)} className="text-[11px] text-[var(--muted-foreground)] hover:text-[var(--text)]">
              ESC
            </button>
          </div>
          <p className="mb-2 text-[11px] leading-relaxed text-[var(--muted-foreground)]">
            Pinned to <span className="font-semibold text-[var(--text)]">{subject || 'no book selected'}</span>.
            Goes to the Work Inbox for an agent to claim, never to a gate.
          </p>

          {inboxItems.length > 0 && (
            <ul className="pin-inbox" aria-label="Open work inbox items">
              {inboxItems.map((item) => (
                <li key={item.id}>
                  <span className="pin-inbox__status">{item.status}</span>
                  <span className="truncate" title={item.owner_note || ''}>
                    {item.task_type} | {item.owner_note || item.target_id}
                  </span>
                </li>
              ))}
            </ul>
          )}

          <div className="mb-1.5 flex flex-wrap gap-1.5">
            {TASK_TYPES.map((t) => (
              <button
                key={t.id}
                type="button"
                onClick={() => setTaskType(t.id)}
                aria-pressed={taskType === t.id}
                className={`btn text-[10px] ${taskType === t.id ? 'btn-accent' : ''}`}
              >
                {t.label}
              </button>
            ))}
          </div>
          <div className="mb-2 flex flex-wrap gap-1.5">
            {TARGET_TYPES.map((t) => (
              <button
                key={t.id}
                type="button"
                onClick={() => setTargetType(t.id)}
                aria-pressed={targetType === t.id}
                className={`btn text-[10px] ${targetType === t.id ? 'btn-accent' : ''}`}
              >
                {t.label}
              </button>
            ))}
          </div>

          <textarea
            rows={3}
            value={draft}
            onChange={(e) => setDraft(e.target.value)}
            placeholder="What should the agent keep, fix or drop?"
            className="field w-full text-xs"
            aria-label="Pin note"
          />
          <div className="mt-2 flex items-center justify-between gap-2">
            <span className="text-[10px] text-[var(--muted-foreground)]">{draft.trim().length} chars</span>
            <button
              type="button"
              onClick={pinNote}
              disabled={saving || !draft.trim()}
              className="btn btn-primary text-[11px]"
            >
              {saving ? 'Pinning...' : <><Send size={11} aria-hidden="true" /> Pin &amp; move on</>}
            </button>
          </div>
          {notice && (
            <p className={`mt-2 flex items-center gap-1 text-[11px] ${notice.tone === 'error' ? 'text-[var(--danger)]' : 'text-[var(--success)]'}`}>
              {notice.tone !== 'error' && <Check size={11} aria-hidden="true" />}
              {notice.text}
            </p>
          )}
        </div>
      )}
    </div>
  );
}
