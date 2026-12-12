import React, { useCallback, useEffect, useRef, useState } from 'react';
import { postJson, putJson, useLiveJson } from './library.js';
import { ErrorBanner, LoadingRow } from './LiveState.jsx';

// Settings: vault lock/unlock, Internal AI master switch, Skills/MCP registry
// (separate internal and external switches), brand logo and studio guardrails.
// Every value is read from and written to the backend. The vault password only
// travels to POST /api/v2/vault/unlock and is cleared from this component at
// once; plaintext keys never reach the UI.
const BOOLEAN_SETTINGS = [
  ['capture_ai_thinking', 'Capture AI thinking (thought vs delivered)'],
  ['zero_dash_rule', 'Zero en-dash / em-dash rule'],
  ['teaching_standard_strict', 'Strict teaching standard'],
  ['drive_sync_dry_run', 'Drive sync dry-run only (Owner sign-off before any push)'],
];

export default function SettingsView({ apiBase = '' }) {
  const settings = useLiveJson(apiBase, '/api/v2/settings');
  const vault = useLiveJson(apiBase, '/api/v2/vault/status');
  const registry = useLiveJson(apiBase, '/api/v2/registry/skills-mcp');

  const [draft, setDraft] = useState(null);
  const [password, setPassword] = useState('');
  const [notice, setNotice] = useState(null);
  const [busy, setBusy] = useState(null);
  const [logo, setLogo] = useState('');
  const mountedRef = useRef(true);
  useEffect(() => () => { mountedRef.current = false; }, []);

  useEffect(() => {
    const data = settings.data && settings.data.settings;
    if (data && draft === null) setDraft({ ...data });
  }, [settings.data, draft]);

  const reloadAll = useCallback(() => {
    settings.reload();
    vault.reload();
    registry.reload();
  }, [settings.reload, vault.reload, registry.reload]);

  async function act(key, fn) {
    setBusy(key);
    setNotice(null);
    try {
      const result = await fn();
      setNotice({ tone: 'ok', text: result });
      await reloadAll();
    } catch (err) {
      setNotice({ tone: 'error', text: err.message });
    } finally {
      setBusy(null);
    }
  }

  function unlockVault() {
    act('unlock', async () => {
      const res = await postJson(apiBase, '/api/v2/vault/unlock', { password });
      setPassword('');
      return res.vault_unlocked ? 'Vault unlocked for this session.' : 'Unlock request sent.';
    });
  }

  function lockVault() {
    act('lock', async () => {
      const res = await postJson(apiBase, '/api/v2/vault/lock', {});
      return res.vault_unlocked === false ? 'Vault locked and memory wiped.' : 'Lock request sent.';
    });
  }

  function toggleAi(enabled) {
    act('ai', async () => {
      const res = await postJson(apiBase, '/api/v2/vault/toggle-ai', { enabled });
      return 'Internal AI ' + (res.internal_ai_enabled ? 'enabled.' : 'disabled.');
    });
  }

  function saveSettings() {
    if (!draft) return;
    act('save', async () => {
      await putJson(apiBase, '/api/v2/settings', { settings: draft });
      return 'Settings saved.';
    });
  }

  // Reads a picked .svg into the textarea so the Owner can review it before
  // saving. The file never leaves this browser except through Save logo.
  function loadLogoFile(event) {
    const file = event.target.files && event.target.files[0];
    event.target.value = '';
    if (!file) return;
    if (!file.type.includes('svg') && !file.name.toLowerCase().endsWith('.svg')) {
      setNotice({ tone: 'error', text: 'Please pick an .svg file.' });
      return;
    }
    if (file.size > 500000) {
      setNotice({ tone: 'error', text: 'File too large (max 500 KB).' });
      return;
    }
    const reader = new FileReader();
    reader.onload = () => {
      if (mountedRef.current) setLogo(String(reader.result || ''));
    };
    reader.onerror = () => {
      if (mountedRef.current) {
        setLogo('');
        setNotice({ tone: 'error', text: 'Could not read that file.' });
      }
    };
    reader.readAsText(file);
  }

  function saveLogo() {
    act('logo', async () => {
      await postJson(apiBase, '/api/v2/settings/logo', { svg: logo });
      return 'Brand logo saved.';
    });
  }

  function toggleRegistry(entry, field) {
    act('reg_' + entry.id + '_' + field, async () => {
      await putJson(apiBase, '/api/v2/registry/skills-mcp', {
        id: entry.id,
        [field]: !entry[field],
      });
      return entry.name + ' ' + field.replace('_enabled', '') + ' ' + (entry[field] ? 'disabled.' : 'enabled.');
    });
  }

  const vaultData = vault.data || {};
  const unlocked = vaultData.vault_unlocked === true;
  const aiOn = vaultData.internal_ai_enabled === true;
  const entries = Array.isArray(registry.data?.entries) ? registry.data.entries : [];

  return (
    <section className="space-y-4" aria-label="Settings">
      <div>
        <h2 className="text-lg font-bold tracking-tight text-[var(--text)]">Settings</h2>
        <p className="text-xs text-[var(--muted-foreground)]">
          Vault, Internal AI, Skills and MCP registry, brand and studio guardrails.
        </p>
      </div>

      {notice && (
        <p className={`rounded-lg border px-3 py-2 text-xs ${notice.tone === 'error' ? 'border-[var(--danger)] text-[var(--danger)]' : 'border-[var(--success)] text-[var(--success)]'}`}>
          {notice.text}
        </p>
      )}

      {/* Vault and Internal AI */}
      <div className="card space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-sm font-bold text-[var(--text)]">Encrypted Vault</h3>
          <span className={`badge ${unlocked ? 'badge-ok' : 'badge-warn'}`}>
            {unlocked ? 'Unlocked (RAM only)' : 'Locked'}
          </span>
        </div>
        <p className="text-[11px] text-[var(--muted-foreground)]">
          The password decrypts strictly in memory. Locking wipes the keys. The Local Worker stays
          usable while cloud keys are locked.
        </p>
        {!unlocked ? (
          <div className="flex flex-wrap items-end gap-2">
            <div className="min-w-[14rem] flex-1">
              <label htmlFor="vault-password" className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                Vault password
              </label>
              <input
                id="vault-password"
                type="password"
                autoComplete="off"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                onKeyDown={(e) => { if (e.key === 'Enter' && password) unlockVault(); }}
                className="field"
              />
            </div>
            <button type="button" onClick={unlockVault} disabled={!password || busy === 'unlock'} className="btn btn-primary">
              {busy === 'unlock' ? 'Unlocking...' : 'Unlock'}
            </button>
          </div>
        ) : (
          <button type="button" onClick={lockVault} disabled={busy === 'lock'} className="btn btn-danger">
            {busy === 'lock' ? 'Locking...' : 'Lock vault (wipe memory)'}
          </button>
        )}
        <div className="flex flex-wrap items-center justify-between gap-2 border-t border-[var(--border)] pt-3">
          <div>
            <div className="text-xs font-semibold text-[var(--text)]">Internal AI master switch</div>
            <div className="text-[11px] text-[var(--muted-foreground)]">
              CrewAI prompt runs are refused while this is off.
            </div>
          </div>
          <button
            type="button"
            role="switch"
            aria-checked={aiOn}
            onClick={() => toggleAi(!aiOn)}
            disabled={busy === 'ai'}
            className={`btn text-xs ${aiOn ? 'btn-primary' : ''}`}
          >
            {aiOn ? 'On' : 'Off'}
          </button>
        </div>
      </div>

      {/* Skills and MCP registry */}
      <div className="card space-y-2">
        <h3 className="text-sm font-bold text-[var(--text)]">Skills &amp; MCP Registry</h3>
        {registry.loading ? (
          <LoadingRow label="Loading registry..." />
        ) : registry.error ? (
          <ErrorBanner message={registry.error} onRetry={registry.reload} />
        ) : entries.length === 0 ? (
          <p className="text-[11px] text-[var(--muted-foreground)]">No skills or MCP servers registered.</p>
        ) : (
          <ul className="space-y-1.5">
            {entries.map((entry) => (
              <li key={entry.id} className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-[var(--border)] px-2.5 py-1.5">
                <div>
                  <span className="text-xs font-semibold text-[var(--text)]">{entry.name}</span>
                  <span className="ml-1.5 badge">{entry.kind}</span>
                </div>
                <div className="flex items-center gap-1.5">
                  <button
                    type="button"
                    onClick={() => toggleRegistry(entry, 'internal_enabled')}
                    aria-pressed={Boolean(entry.internal_enabled)}
                    className={`btn text-[10px] ${entry.internal_enabled ? 'btn-primary' : ''}`}
                  >
                    Internal
                  </button>
                  <button
                    type="button"
                    onClick={() => toggleRegistry(entry, 'external_enabled')}
                    aria-pressed={Boolean(entry.external_enabled)}
                    className={`btn text-[10px] ${entry.external_enabled ? 'btn-primary' : ''}`}
                  >
                    External
                  </button>
                </div>
              </li>
            ))}
          </ul>
        )}
      </div>

      {/* Publisher imprint and guardrails */}
      <div className="card space-y-3">
        <div className="flex items-center justify-between gap-2">
          <h3 className="text-sm font-bold text-[var(--text)]">Publisher &amp; Studio Guardrails</h3>
          <button type="button" onClick={saveSettings} disabled={!draft || busy === 'save'} className="btn btn-primary text-xs">
            {busy === 'save' ? 'Saving...' : 'Save'}
          </button>
        </div>
        {settings.loading || !draft ? (
          <LoadingRow label="Loading settings..." />
        ) : settings.error ? (
          <ErrorBanner message={settings.error} onRetry={settings.reload} />
        ) : (
          <div className="grid gap-3 md:grid-cols-2">
            <div>
              <label htmlFor="set-publisher" className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                Publisher name
              </label>
              <input
                id="set-publisher"
                className="field"
                value={draft.publisher_name || ''}
                onChange={(e) => setDraft({ ...draft, publisher_name: e.target.value })}
              />
            </div>
            <div>
              <label htmlFor="set-model-route" className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                Model route
              </label>
              <input
                id="set-model-route"
                className="field"
                value={draft.model_route || ''}
                onChange={(e) => setDraft({ ...draft, model_route: e.target.value })}
              />
            </div>
            <div className="md:col-span-2">
              <label htmlFor="set-footer" className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                AI disclosure footer
              </label>
              <textarea
                id="set-footer"
                rows={2}
                className="field"
                value={draft.ai_disclosure_footer || ''}
                onChange={(e) => setDraft({ ...draft, ai_disclosure_footer: e.target.value })}
              />
            </div>
            {BOOLEAN_SETTINGS.map(([key, label]) => (
              <label key={key} className="flex items-center gap-2 text-xs text-[var(--text)]">
                <input
                  type="checkbox"
                  checked={Boolean(draft[key])}
                  onChange={(e) => setDraft({ ...draft, [key]: e.target.checked })}
                />
                {label}
              </label>
            ))}
          </div>
        )}
      </div>

      {/* Brand logo */}
      <div className="card space-y-2">
        <h3 className="text-sm font-bold text-[var(--text)]">Brand Logo (SVG)</h3>
        <textarea
          rows={4}
          aria-label="Logo SVG"
          placeholder="<svg ...>...</svg>"
          className="field text-[11px]"
          value={logo}
          onChange={(e) => setLogo(e.target.value)}
        />
        <div className="flex items-center justify-between gap-2">
          <span className="text-[11px] text-[var(--muted-foreground)]">
            {settings.data?.settings?.logo_svg_path || 'No logo saved yet.'}
          </span>
          <div className="flex items-center gap-2">
            <label
              className="btn cursor-pointer text-xs"
              tabIndex={0}
              onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.currentTarget.querySelector('input').click(); } }}
            >
              Choose .svg
              <input
                type="file"
                accept=".svg,image/svg+xml"
                className="sr-only"
                aria-label="Upload logo SVG file"
                onChange={loadLogoFile}
              />
            </label>
            <button type="button" onClick={saveLogo} disabled={!logo.trim() || busy === 'logo'} className="btn text-xs">
              {busy === 'logo' ? 'Saving...' : 'Save logo'}
            </button>
          </div>
        </div>
      </div>
    </section>
  );
}
