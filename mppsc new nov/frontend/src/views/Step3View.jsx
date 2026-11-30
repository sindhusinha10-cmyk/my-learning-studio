import React from 'react';

const EXTENDED_SCOPE = [
  {
    title: '2020-2024 + Post-2024 Current Affairs',
    detail:
      'Include 2020-2024 basic current affairs and post-2024-to-today comprehensive current affairs.',
  },
  {
    title: 'MP Facts and MP Current Affairs',
    detail:
      'Include MP-related facts and MP current affairs wherever the chapter context requires local grounding.',
  },
  {
    title: 'SVG & 6-Part Image Blueprints',
    detail:
      'Design Step 3 SVG and 6-part image blueprints before Step 4 assembly.',
  },
];

const CHECKLIST = [
  'Explained teaching view with static, accessible HTML output.',
  'Validation checks and missing facts surfaced before finalization.',
  'MP coverage tracked alongside national and global context.',
  '3-4 modification rounds completed before finalizing the chapter.',
];

export default function Step3View() {
  return (
    <section style={{ padding: 24, background: 'var(--surface)', minHeight: 400 }}>
      <header style={{ marginBottom: 20 }}>
        <p style={{ margin: 0, fontSize: 12, fontWeight: 700, letterSpacing: '0.04em', color: 'var(--muted)', textTransform: 'uppercase' }}>
          Step 3
        </p>
        <h2 style={{ margin: '4px 0 8px', fontSize: 24, fontWeight: 600 }}>Teaching HTML</h2>
        <p style={{ margin: 0, color: 'var(--muted)', maxWidth: 760 }}>
          Build explained teaching chapters with validation checks, missing facts, MP coverage,
          and 3-4 modification rounds before finalizing.
        </p>
      </header>

      <div style={{ display: 'grid', gap: 16, gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))' }}>
        <article style={{ padding: 16, border: '1px solid var(--border)', borderRadius: 12, background: 'var(--surface-2)' }}>
          <h3 style={{ margin: '0 0 10px', fontSize: 16 }}>Step 3 Extended Scope</h3>
          <ul style={{ margin: 0, paddingLeft: 18, display: 'grid', gap: 10 }}>
            {EXTENDED_SCOPE.map((item) => (
              <li key={item.title}>
                <strong>{item.title}:</strong> {item.detail}
              </li>
            ))}
          </ul>
        </article>

        <article style={{ padding: 16, border: '1px solid var(--border)', borderRadius: 12, background: 'var(--surface-2)' }}>
          <h3 style={{ margin: '0 0 10px', fontSize: 16 }}>Step 3 Checklist</h3>
          <ul style={{ margin: 0, paddingLeft: 18, display: 'grid', gap: 10 }}>
            {CHECKLIST.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </article>
      </div>
    </section>
  );
}
