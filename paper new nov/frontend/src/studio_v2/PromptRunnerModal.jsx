import React, { useEffect, useState } from 'react';
import { postJson, useLiveJson } from './library.js';

// 1-Click Prompt / CrewAI modal: compose a prompt for a scope, Copy it, or Run
// it as a background CrewAI job. Run returns 202 with a job id; the live dock
// streams it. The runner stops at a pending Owner gate and never signs one.
const SCOPES = [
  ['step1', 'Step 1: Story & TOC'],
  ['blueprint', 'Blueprint (Image, SVG, Writing)'],
  ['full_book', 'Full book'],
];

// Provider routes accepted by POST /api/v2/books/{slug}/crewai/run.
const PROVIDERS = [
  ['freellmapi', 'FreeLLMAPI'],
  ['local', 'Local worker'],
  ['openrouter', 'OpenRouter'],
];

// GET /api/v2/registry/skills-mcp returns { ok, count, entries } where each
// entry carries kind ("skill" or "mcp"), id and name.
const REGISTRY_PATH = '/api/v2/registry/skills-mcp';

function entryKind(entry) {
  if (!entry || typeof entry !== 'object') return '';
  return String(entry.kind || entry.type || '').trim().toLowerCase();
}

function entryKey(entry) {
  if (!entry || typeof entry !== 'object') return '';
  return String(entry.name || entry.id || '').trim();
}

function chipsOfKind(entries, kind) {
  const seen = new Set();
  const out = [];
  for (const entry of entries) {
    if (entryKind(entry) !== kind) continue;
    const key = entryKey(entry);
    if (!key || seen.has(key)) continue;
    seen.add(key);
    out.push(key);
  }
  return out;
}

function ChipRow({ label, names, selected, onToggle, emptyText }) {
  return (
    <div>
      <span className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">{label}</span>
      {names.length === 0 ? (
        <p className="text-[11px] text-[var(--muted-foreground)]">{emptyText}</p>
      ) : (
        <div className="flex flex-wrap gap-1.5">
          {names.map((name) => {
            const on = selected.includes(name);
            return (
              <button
                key={name}
                type="button"
                aria-pressed={on}
                onClick={() => onToggle(name)}
                className={`btn text-[11px] ${on ? 'btn-accent' : ''}`}
              >
                {name}
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}

export default function PromptRunnerModal({
  apiBase = '',
  bookSlug = null,
  bookTitle = '',
  onClose = null,
  onJobStarted = null,
}) {
  const [scope, setScope] = useState('full_book');
  const [provider, setProvider] = useState(PROVIDERS[0][0]);
  const [selectedSkills, setSelectedSkills] = useState([]);
  const [selectedMcps, setSelectedMcps] = useState([]);
  const [prompt, setPrompt] = useState(null);
  const [busy, setBusy] = useState(null);
  const [notice, setNotice] = useState(null);
  const [copied, setCopied] = useState(false);

  const registry = useLiveJson(apiBase, REGISTRY_PATH);
  const registryShapeOk = !registry.data || Array.isArray(registry.data.entries);
  const entries = registry.data && Array.isArray(registry.data.entries) ? registry.data.entries : [];
  const skillChips = chipsOfKind(entries, 'skill');
  const mcpChips = chipsOfKind(entries, 'mcp');

  // Only names that are still offered by the registry can reach a run, so a
  // selection can never silently survive a registry change.
  const activeSkills = selectedSkills.filter((name) => skillChips.includes(name));
  const activeMcps = selectedMcps.filter((name) => mcpChips.includes(name));

  useEffect(() => {
    function onKey(e) {
      if (e.key === 'Escape') onClose && onClose();
    }
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);

  function toggleSkill(name) {
    setSelectedSkills((prev) => (prev.includes(name) ? prev.filter((n) => n !== name) : [...prev, name]));
  }

  function toggleMcp(name) {
    setSelectedMcps((prev) => (prev.includes(name) ? prev.filter((n) => n !== name) : [...prev, name]));
  }

  function onScopeChange(value) {
    setScope(value);
    // A prompt composed for another scope must not be copied or run by mistake.
    setPrompt(null);
    setCopied(false);
    setNotice(null);
  }

  function selectionBlock() {
    return [
      '',
      'Run selection:',
      '- Provider: ' + provider,
      '- Skills: ' + (activeSkills.length ? activeSkills.join(', ') : 'none selected'),
      '- MCP: ' + (activeMcps.length ? activeMcps.join(', ') : 'none selected'),
    ].join('\n');
  }

  const promptText = prompt === null ? null : prompt + '\n' + selectionBlock();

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
    if (!promptText) return;
    try {
      await navigator.clipboard.writeText(promptText);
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
      const res = await postJson(apiBase, `/api/v2/books/${encodeURIComponent(bookSlug)}/crewai/run`, {
        scope,
        provider,
        skills: activeSkills,
        mcps: activeMcps,
      });
      const pending = Array.isArray(res.pending_owner_gates) ? res.pending_owner_gates : [];
      setNotice({
        tone: 'ok',
        text:
          'Run accepted (job ' + res.job_id + ') via ' + provider +
          ' with ' + activeSkills.length + ' skill(s) and ' + activeMcps.length + ' MCP server(s).' +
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
            <select id="prompt-scope" className="field text-xs" value={scope} onChange={(e) => onScopeChange(e.target.value)}>
              {SCOPES.map(([value, label]) => (
                <option key={value} value={value}>{label}</option>
              ))}
            </select>
          </div>
          <div className="min-w-[10rem] flex-1">
            <label htmlFor="prompt-provider" className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
              Provider
            </label>
            <select id="prompt-provider" className="field text-xs" value={provider} onChange={(e) => setProvider(e.target.value)}>
              {PROVIDERS.map(([value, label]) => (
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

        <div className="mb-3 space-y-2">
          {registry.loading ? (
            <p className="text-[11px] text-[var(--muted-foreground)]">Loading skills and MCP registry...</p>
          ) : registry.error ? (
            <p className="text-[11px] text-[var(--danger)]">
              Skills and MCP registry unavailable: {registry.error}. No chips are listed and none are selected.
            </p>
          ) : !registryShapeOk ? (
            <p className="text-[11px] text-[var(--danger)]">
              Registry returned an unexpected shape. No skills or MCP servers are listed.
            </p>
          ) : (
            <>
              <ChipRow
                label="Skills"
                names={skillChips}
                selected={activeSkills}
                onToggle={toggleSkill}
                emptyText="No skills registered."
              />
              <ChipRow
                label="MCP"
                names={mcpChips}
                selected={activeMcps}
                onToggle={toggleMcp}
                emptyText="No MCP servers registered."
              />
            </>
          )}
        </div>

        {notice && (
          <p className={`mb-2 rounded-lg border px-3 py-2 text-[11px] ${notice.tone === 'error' ? 'border-[var(--danger)] text-[var(--danger)]' : 'border-[var(--success)] text-[var(--success)]'}`}>
            {notice.text}
          </p>
        )}

        <pre className="max-h-[45vh] overflow-auto rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] p-3 text-[11px] leading-relaxed text-[var(--text)] whitespace-pre-wrap">
          {promptText === null ? 'Compose a prompt to preview it here.' : promptText}
        </pre>
      </div>
    </div>
  );
}
