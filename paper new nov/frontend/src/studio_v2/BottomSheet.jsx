import React, { useEffect, useRef } from 'react';
import { X } from 'lucide-react';

// Reusable mobile bottom sheet: bottom-anchored dialog with a drag handle,
// close button, Escape and backdrop-click close, and focus moved inside on
// open. The `.bottom-sheet` class is styled by index.css on mobile widths.
export default function BottomSheet({
  isOpen = false,
  onClose = null,
  title = '',
  children = null,
  closeLabel = 'Close sheet',
}) {
  const sheetRef = useRef(null);
  const previousFocus = useRef(null);

  useEffect(() => {
    if (!isOpen) return undefined;
    previousFocus.current = typeof document !== 'undefined' ? document.activeElement : null;
    function handleKeyDown(e) {
      if (e.key === 'Escape' && onClose) {
        e.preventDefault();
        onClose();
      }
    }
    document.addEventListener('keydown', handleKeyDown);
    const timer = setTimeout(() => {
      if (sheetRef.current) sheetRef.current.focus();
    }, 0);
    return () => {
      clearTimeout(timer);
      document.removeEventListener('keydown', handleKeyDown);
      if (previousFocus.current && typeof previousFocus.current.focus === 'function') {
        previousFocus.current.focus();
      }
    };
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50">
      <div
        className="absolute inset-0 bg-black/40 backdrop-blur-sm"
        aria-hidden="true"
        onClick={() => onClose && onClose()}
      />
      <div
        ref={sheetRef}
        tabIndex={-1}
        role="dialog"
        aria-modal="true"
        aria-label={title || 'Bottom sheet'}
        className="bottom-sheet absolute inset-x-0 bottom-0 max-h-[90vh] overflow-y-auto rounded-t-2xl border-t border-[var(--border)] bg-[var(--surface)] shadow-2xl focus:outline-none panel-animate"
      >
        <div className="sticky top-0 z-10 border-b border-[var(--border)] bg-[var(--surface)]">
          <div className="mx-auto mt-2 h-1.5 w-12 rounded-full bg-[var(--muted-foreground)]/30" aria-hidden="true" />
          <div className="flex items-center gap-2 px-3 py-2">
            <h2 className="min-w-0 flex-1 truncate text-sm font-bold text-[var(--text)]">{title}</h2>
            <button
              type="button"
              onClick={() => onClose && onClose()}
              aria-label={closeLabel}
              className="flex h-11 w-11 flex-shrink-0 items-center justify-center rounded-lg text-[var(--muted-foreground)] hover:bg-[var(--muted-bg)] hover:text-[var(--text)] focus-ring"
            >
              <X size={18} aria-hidden="true" />
            </button>
          </div>
        </div>
        <div className="px-4 pb-6 pt-3">{children}</div>
      </div>
    </div>
  );
}
