// Warm Editorial Desk palette for Studio v2.
// These values are fixed on purpose so the studio keeps its own identity
// inside the legacy app, which uses the cooler slate theme.
export const DESK = {
  bg: '#FAF8F5',
  text: '#1E293B',
  surface: '#FFFFFF',
  surface2: '#F3EEE6',
  border: '#D9D2C6',
  muted: '#5B6675',
  accent: '#8A5A2B',
  accent2: '#B45309',
  ok: '#1E6B45',
  warn: '#8A5A10',
  danger: '#9B2C2C',
};

export const deskStyle = {
  background: DESK.bg,
  color: DESK.text,
  minHeight: '100%',
};

export const cardStyle = {
  background: DESK.surface,
  border: `1px solid ${DESK.border}`,
  borderRadius: 12,
  padding: 16,
};

export function btnStyle(kind = 'default', disabled = false) {
  const base = {
    display: 'inline-flex',
    alignItems: 'center',
    gap: 6,
    padding: '6px 11px',
    borderRadius: 8,
    border: `1px solid ${DESK.border}`,
    background: DESK.surface2,
    color: DESK.text,
    fontSize: 12,
    fontWeight: 600,
    cursor: disabled ? 'not-allowed' : 'pointer',
    opacity: disabled ? 0.5 : 1,
  };
  if (kind === 'primary') {
    return { ...base, background: DESK.accent, borderColor: DESK.accent, color: '#FFFFFF' };
  }
  if (kind === 'danger') {
    return { ...base, background: '#F7E3E0', borderColor: '#C0847C', color: DESK.danger };
  }
  return base;
}

export const tiny = { fontSize: 11, color: DESK.muted };
