import React from 'react';
import { CheckCircle2, Circle, Loader2, XCircle } from 'lucide-react';
import { DESK, tiny } from './theme.js';

const ICONS = {
  PASS: CheckCircle2,
  DONE: CheckCircle2,
  RUNNING: Loader2,
  FAIL: XCircle,
  BLOCKED: XCircle,
  NOT_RUN: Circle,
  PENDING: Circle,
};

const COLORS = {
  PASS: DESK.ok,
  DONE: DESK.ok,
  RUNNING: DESK.accent2,
  FAIL: DESK.danger,
  BLOCKED: DESK.danger,
  NOT_RUN: DESK.muted,
  PENDING: DESK.muted,
};

/** Draw one compact track for the inline substeps of the open step. */
export default function SubstepPipelineTrack({ substeps = [], title = 'Substeps' }) {
  const rows = Array.isArray(substeps) ? substeps : [];
  if (rows.length === 0) return null;
  return (
    <section aria-label={title} style={{ marginTop: 10 }}>
      <ol style={{ listStyle: 'none', margin: 0, padding: 0, display: 'flex', gap: 6, flexWrap: 'wrap' }}>
        {rows.map((row) => {
          const state = String(row.state || 'NOT_RUN').toUpperCase();
          const Icon = ICONS[state] || Circle;
          const color = COLORS[state] || DESK.muted;
          return (
            <li
              key={row.id || row.label}
              title={row.detail || row.label}
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: 5,
                padding: '4px 8px',
                borderRadius: 999,
                border: `1px solid ${DESK.border}`,
                background: DESK.surface,
                ...tiny,
                color: DESK.text,
              }}
            >
              <Icon size={12} color={color} />
              <span>{row.label}</span>
            </li>
          );
        })}
      </ol>
    </section>
  );
}
