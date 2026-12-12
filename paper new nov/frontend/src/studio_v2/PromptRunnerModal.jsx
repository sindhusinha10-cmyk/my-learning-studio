import React, { useEffect, useState } from 'react';
import { postJson } from './library.js';

// 1-Click Prompt / CrewAI modal: compose a prompt for a scope, Copy it, or Run
// it as a background CrewAI job. Run returns 202 with a job id; the live dock
// streams it. The runner stops at a pending Owner gate and never signs one.
const SCOPES = [
  ['step1', 'Step 1: Story & TOC'],
  ['blueprint', 'Blueprint (Image, SVG, Writing)'],
  ['full_book', 'Full book'],
];

export default function PromptRunnerModal({
  apiBase = '',
  bookSlug = null,
  bookTitle = '',
  onClose = null,
  onJobStarted = null,
}) {
  const [scope, setScope] = useState('full_book');
  const [prompt, setPrompt] = useState(null);
  const [busy, setBusy] = useState(null);
  const [notice, setNotice] = useState(null);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    function onKey(e) {
      if (e.key === 'Escape') onClose && onClose();
    }
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);

  async function compose() {
    if (!bookSlug) return;
    setBusy('compose');
    setNotice(null);
    try {
      const res = await postJson(apiBase, `/api/v2/books/${encodeURIComponent(bookSlug)}/prompt`, { scope });
      setPrompt(res.prompt || '');
      setCopied(false);
    } catch (err) {
      setNotice({ tone: 'error', text: err.message });
    } finally {
      setBusy(null);
    }
  }

  async function copy() {
    if (!prompt) return;
    try {
      await navigator.clipboard.writeText(prompt);
      setCopied(true);
    } catch (_err) {
      setNotice({ tone: 'error', text: 'Clipboard is unavailable in this browser.' });
    }
  }

  async function run() {
    if (!bookSlug) return;
    setBusy('run');
    setNotice(null);
    try {
      const res = await postJson(apiBase, `/api/v2/books/${encodeURIComponent(bookSlug)}/crewai/run`, { scope });
      const pending = Array.isArray(res.pending_owner_gates) ? res.pending_owner_gates : [];
      setNotice({
        tone: 'ok',
        text:
          'Run accepted (job ' + res.job_id + ').' +
          (pending.length
            ? ' It will pause at the Owner gate: ' + pending.map((g) => g.label || g.gate).join(', ') + '.'
            : ''),
      });
      if (onJobStarted) onJobStarted(res);
    } catch (err) {
      setNotice({ tone: 'error', text: err.message });
    } finally {
      setBusy(null);
    }
  }

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="AI Prompt and CrewAI runner"
      className="fixed inset-0 z-50 flex items-start justify-center bg-[var(--bg)]/40 p-4 pt-20 backdrop-blur-xs"
      onClick={() => onClose && onClose()}
    >
      <div
        className="w-full max-w-2xl rounded-2xl border border-[var(--border)] bg-[var(--surface)] p-4 shadow-2xl panel-animate"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="mb-3 flex items-center justify-between gap-2">
          <div>
            <h3 className="text-sm font-bold text-[var(--text)]">AI Prompt &amp; CrewAI</h3>
            <p className="text-[11px] text-[var(--muted-foreground)]">{bookTitle || bookSlug || 'No book selected'}</p>
          </div>
          <button type="button" onClick={() => onClose && onClose()} className="btn text-xs">ESC</button>
        </div>

        <div className="mb-3 flex flex-wrap items-end gap-2">
          <div className="min-w-[12rem] flex-1">
            <label htmlFor="prompt-scope" className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
              Scope
            </label>
            <select id="prompt-scope" className="field text-xs" value={scope} onChange={(e) => setScope(e.target.value)}>
              {SCOPES.map(([value, label]) => (
                <option key={value} value={value}>{label}</option>
              ))}
            </select>
          </div>
          <button type="button" onClick={compose} disabled={!bookSlug || busy === 'compose'} className="btn text-xs">
            {busy === 'compose' ? 'Composing...' : 'Compose prompt'}
          </button>
          <button type="button" onClick={copy} disabled={!prompt} className="btn text-xs">
            {copied ? 'Copied' : 'Copy'}
          </button>
          <button type="button" onClick={run} disabled={!bookSlug || busy === 'run'} className="btn btn-primary text-xs">
            {busy === 'run' ? 'Starting...' : 'Run (CrewAI)'}
          </button>
        </div>

        {notice && (
          <p className={`mb-2 rounded-lg border px-3 py-2 text-[11px] ${notice.tone === 'error' ? 'border-[var(--danger)] text-[var(--danger)]' : 'border-[var(--success)] text-[var(--success)]'}`}>
            {notice.text}
          </p>
        )}

        <pre className="max-h-[45vh] overflow-auto rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] p-3 text-[11px] leading-relaxed text-[var(--text)] whitespace-pre-wrap">
          {prompt === null ? 'Compose a prompt to preview it here.' : prompt}
        </pre>
      </div>
    </div>
  );
}
