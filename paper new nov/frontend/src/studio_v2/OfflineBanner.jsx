import { useOnline } from './useOnline';

export function OfflineBanner() {
  const online = useOnline();

  if (online) return null;

  return (
    <div
      style={{
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        zIndex: 9999,
        backgroundColor: '#1A1A1A',
        color: '#F7F5F0',
        padding: '8px 16px',
        fontSize: '13px',
        fontWeight: 500,
        textAlign: 'center',
        fontFamily: 'system-ui, -apple-system, sans-serif',
        boxShadow: '0 2px 8px rgba(0,0,0,0.3)',
        borderBottom: '1px solid #3D6B5E',
      }}
      role="status"
      aria-live="polite"
    >
      <span style={{ display: 'inline-flex', alignItems: 'center', gap: '8px' }}>
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#C2654A" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" style={{ flexShrink: 0 }}>
          <line x1="1" y1="1" x2="23" y2="23"></line>
          <path d="M16.72 11.06A10.94 10.94 0 0 1 19 12.55"></path>
          <path d="M5 12.55a10.94 10.94 0 0 1 5.17-2.39"></path>
          <path d="M10.71 5.05A16 16 0 0 1 22.58 9"></path>
          <path d="M1.42 9a15.91 15.91 0 0 1 4.7-2.88"></path>
          <path d="M8.53 16.11a6 6 0 0 1 6.95 0"></path>
          <line x1="12" y1="20" x2="12.01" y2="20"></line>
        </svg>
        Offline - Read Only
      </span>
      <span style={{ marginLeft: '16px', opacity: 0.8, fontWeight: 400 }}>
        Changes are disabled until the connection returns.
      </span>
    </div>
  );
}