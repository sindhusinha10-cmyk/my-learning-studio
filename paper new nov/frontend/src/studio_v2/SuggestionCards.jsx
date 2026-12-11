import React, { useMemo, useState } from 'react';
import { ChevronDown, ChevronRight, Lightbulb } from 'lucide-react';
import { DESK, btnStyle, cardStyle, tiny } from './theme.js';

const MAX_VISIBLE = 4; // top of the required 3 to 5 window

function impactOf(item) {
  const n = Number(item?.impact);
  return Number.isFinite(n) ? n : 0;
}

/**
 * Show only the highest-impact OPEN suggestions for a step, and keep the rest
 * behind a collapsed drawer. A closed drawer renders no cards, so a long
 * backlog cannot push the teaching canvas off screen.
 */
export default function SuggestionCards({
  suggestions = [],
  step = '',
  onApprove,
  onReject,
  maxVisible = MAX_VISIBLE,
}) {
  const [open, setOpen] = useState(false);
  const limit = Math.min(5, Math.max(3, Number(maxVisible) || MAX_VISIBLE));

  const ranked = useMemo(() => {
    const rows = (Array.isArray(suggestions) ? suggestions : [])
      .filter((item) => item && item.status !== 'CLOSED')
      .filter((item) => !step || !item.step || item.step === step);
    return rows
      .map((item, index) => ({ item, index }))
      .sort((a, b) => impactOf(b.item) - impactOf(a.item) || a.index - b.index)
      .map((row) => row.item);
  }, [suggestions, step]);

  const visible = ranked.slice(0, limit);
  const hidden = ranked.slice(limit);

  if (ranked.length === 0) {
    return (
      <section style={cardStyle} aria-label="Suggestions">
        <h3 style={{ margin: 0, fontSize: 14 }}>Suggestions</h3>
        <p style={{ ...tiny, margin: '6px 0 0' }}>No open suggestions for this step.</p>
      </section>
    );
  }

  return (
    <section style={cardStyle} aria-label="Suggestions">
      <header style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
        <h3 style={{ margin: 0, fontSize: 14, display: 'flex', alignItems: 'center', gap: 6 }}>
          <Lightbulb size={15} color={DESK.accent} />
          Top {visible.length} suggestions
        </h3>
        <span style={{ ...tiny }}>{ranked.length} open</span>
      </header>

      <ul style={{ listStyle: 'none', padding: 0, margin: '10px 0 0' }}>
        {visible.map((item) => (
          <SuggestionRow key={item.id || item.title} item={item} onApprove={onApprove} onReject={onReject} />
        ))}
      </ul>

      {hidden.length > 0 && (
        <>
          <button
            type="button"
            onClick={() => setOpen((value) => !value)}
            style={{ ...btnStyle(), marginTop: 10 }}
            aria-expanded={open}
          >
            {open ? <ChevronDown size={13} /> : <ChevronRight size={13} />}
            {open ? 'Hide' : `View ${hidden.length} lower-priority ${hidden.length === 1 ? 'suggestion' : 'suggestions'}`}
          </button>
          {open && (
            <ul style={{ listStyle: 'none', padding: 0, margin: '10px 0 0' }}>
              {hidden.map((item) => (
                <SuggestionRow key={item.id || item.title} item={item} onApprove={onApprove} onReject={onReject} />
              ))}
            </ul>
          )}
        </>
      )}
    </section>
  );
}

function SuggestionRow({ item, onApprove, onReject }) {
  return (
    <li
      style={{
        borderTop: `1px solid ${DESK.border}`,
        padding: '8px 0',
        display: 'flex',
        gap: 8,
        alignItems: 'flex-start',
        justifyContent: 'space-between',
      }}
    >
      <div style={{ minWidth: 0 }}>
        <p style={{ margin: 0, fontSize: 13, fontWeight: 600 }}>{item.title || 'Suggestion'}</p>
        {item.detail && <p style={{ ...tiny, margin: '3px 0 0' }}>{item.detail}</p>}
        <p style={{ ...tiny, margin: '3px 0 0' }}>
          Impact {impactOf(item)} | {item.step || 'any step'}
        </p>
      </div>
      <div style={{ display: 'flex', gap: 6, flexShrink: 0 }}>
        <button type="button" style={btnStyle('primary')} onClick={() => onApprove?.(item)}>Approve</button>
        <button type="button" style={btnStyle()} onClick={() => onReject?.(item)}>Dismiss</button>
      </div>
    </li>
  );
}
