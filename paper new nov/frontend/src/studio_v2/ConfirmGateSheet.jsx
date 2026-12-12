import React, { useCallback, useEffect, useRef, useState } from 'react';
import { AlertTriangle, ShieldCheck } from 'lucide-react';
import BottomSheet from './BottomSheet.jsx';

// 2-step Owner gate confirmation used on mobile before any manual accept.
// Step 1 shows exactly what is being accepted; step 2 requires a press-and-hold
// (about 1.2s, progress shown through transform/opacity only) or typing
// CONFIRM. It only forwards the user's explicit press - it never signs a gate
// on its own.
const HOLD_MS = 1200;

export default function ConfirmGateSheet({
  isOpen = false,
  onClose = null,
  onConfirm = null,
  gateName = 'Owner gate',
  bookTitle = '',
  tocSha256 = '',
  detail = '',
  holdDisabledReason = '',
}) {
  const [step, setStep] = useState(1);
  const [holdPct, setHoldPct] = useState(0);
  const [typedConfirm, setTypedConfirm] = useState('');
  const timerRef = useRef(null);
  const startedAtRef = useRef(0);

  const stopHold = useCallback(() => {
    if (timerRef.current) {
      clearInterval(timerRef.current);
      timerRef.current = null;
    }
    setHoldPct(0);
  }, []);

  const reset = useCallback(() => {
    stopHold();
    setStep(1);
    setTypedConfirm('');
  }, [stopHold]);

  const close = useCallback(() => {
    reset();
    if (onClose) onClose();
  }, [onClose, reset]);

  const fire = useCallback(() => {
    reset();
    if (onConfirm) onConfirm();
  }, [onConfirm, reset]);

  useEffect(() => () => stopHold(), [stopHold]);

  const startHold = useCallback(() => {
    if (holdDisabledReason || timerRef.current) return;
    startedAtRef.current = Date.now();
    setHoldPct(0);
    timerRef.current = setInterval(() => {
      const pct = Math.min(100, ((Date.now() - startedAtRef.current) / HOLD_MS) * 100);
      setHoldPct(pct);
      if (pct >= 100) {
        stopHold();
        fire();
      }
    }, 40);
  }, [fire, holdDisabledReason, stopHold]);

  const tocShort = tocSha256 ? String(tocSha256) : '';

  return (
    <BottomSheet
      isOpen={isOpen}
      onClose={close}
      title={step === 1 ? 'Confirm Owner gate' : 'Final confirmation'}
      closeLabel="Cancel owner gate confirmation"
    >
      {step === 1 ? (
        <div className="space-y-4">
          <div className="flex items-start gap-2 rounded-lg border border-[var(--warn)]/40 bg-[var(--warn)]/10 p-3">
            <AlertTriangle size={16} className="mt-0.5 flex-shrink-0 text-[var(--warn)]" aria-hidden="true" />
            <p className="text-xs leading-relaxed text-[var(--text)]">
              You are about to accept a manual Owner gate. This is recorded as your decision and
              cannot be undone from the app.
            </p>
          </div>

          <dl className="space-y-2.5 text-xs">
            <div>
              <dt className="font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">Gate</dt>
              <dd className="mt-0.5 font-semibold text-[var(--text)]">{gateName}</dd>
            </div>
            <div>
              <dt className="font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">Book</dt>
              <dd className="mt-0.5 text-[var(--text)]">{bookTitle || 'No book selected'}</dd>
            </div>
            {detail && (
              <div>
                <dt className="font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">Details</dt>
                <dd className="mt-0.5 leading-relaxed text-[var(--text)]">{detail}</dd>
              </div>
            )}
            {tocShort && (
              <div>
                <dt className="font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">TOC sha256</dt>
                <dd className="mt-0.5 break-all font-mono text-[10px] leading-relaxed text-[var(--text)]">{tocShort}</dd>
              </div>
            )}
          </dl>

          <div className="flex gap-2 pt-1">
            <button type="button" onClick={close} className="btn min-h-[44px] flex-1 text-sm">
              Cancel
            </button>
            <button
              type="button"
              onClick={() => setStep(2)}
              className="btn btn-primary min-h-[44px] flex-1 text-sm"
            >
              Continue
            </button>
          </div>
        </div>
      ) : (
        <div className="space-y-4">
          <p className="text-xs leading-relaxed text-[var(--muted-foreground)]">
            Hold the button for about 1.2 seconds, or type <span className="font-mono font-bold text-[var(--text)]">CONFIRM</span>,
            to accept <span className="font-semibold text-[var(--text)]">{gateName}</span> for{' '}
            <span className="font-semibold text-[var(--text)]">{bookTitle || 'this book'}</span>.
          </p>

          {holdDisabledReason && (
            <p className="rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] px-3 py-2 text-[11px] font-semibold text-[var(--muted-foreground)]">
              {holdDisabledReason}
            </p>
          )}

          <button
            type="button"
            onPointerDown={(e) => {
              e.preventDefault();
              startHold();
            }}
            onPointerUp={stopHold}
            onPointerLeave={stopHold}
            onPointerCancel={stopHold}
            disabled={Boolean(holdDisabledReason)}
            aria-label={holdPct > 0 ? `Accepting, ${Math.round(holdPct)} percent held` : 'Press and hold to accept the owner gate'}
            className="relative min-h-[56px] w-full overflow-hidden rounded-xl border border-[var(--danger)] bg-[var(--danger)]/10 px-4 text-sm font-bold text-[var(--danger)] focus-ring disabled:opacity-50 touch-none select-none"
          >
            <span
              aria-hidden="true"
              className="absolute inset-y-0 left-0 bg-[var(--danger)]/30"
              style={{ width: '100%', transform: `scaleX(${holdPct / 100})`, transformOrigin: 'left center', opacity: holdPct > 0 ? 1 : 0 }}
            />
            <span className="relative" style={{ opacity: holdPct > 0 ? 1 - (holdPct / 100) * 0.4 : 1 }}>
              {holdPct > 0 ? `Keep holding... ${Math.round(holdPct)}%` : 'Press and hold to accept'}
            </span>
          </button>

          <div className="flex items-center gap-2">
            <input
              type="text"
              value={typedConfirm}
              onChange={(e) => setTypedConfirm(e.target.value)}
              placeholder="Type CONFIRM"
              autoCapitalize="characters"
              className="field min-h-[44px] flex-1 text-sm"
              aria-label="Type CONFIRM to accept the owner gate"
            />
            <button
              type="button"
              disabled={typedConfirm.trim().toUpperCase() !== 'CONFIRM' || Boolean(holdDisabledReason)}
              onClick={fire}
              className="btn btn-danger min-h-[44px] text-sm"
            >
              <ShieldCheck size={14} aria-hidden="true" /> Accept gate
            </button>
          </div>

          <button type="button" onClick={() => setStep(1)} className="btn min-h-[44px] w-full text-sm">
            Back
          </button>
        </div>
      )}
    </BottomSheet>
  );
}
