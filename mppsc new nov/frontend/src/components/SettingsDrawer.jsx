import React, { useState, useEffect, useContext } from 'react';
import { X, Lock, Unlock, Cpu, RefreshCw, Play, Terminal, Sliders, KeyRound } from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';

export default function SettingsDrawer({ open, onClose }) {
  const ctx = useContext(ApiContext) || {};
  const { state, refresh, aiInfo, refreshAiStatus } = ctx;

  const [unlockMode, setUnlockMode] = useState('passphrase');
  const [pass, setPass] = useState('');
  const [slotId, setSlotId] = useState('');
  const [slotAnswer, setSlotAnswer] = useState('');

  const [showInit, setShowInit] = useState(false);
  const [initPass, setInitPass] = useState('');
  const [openrouterKey, setOpenrouterKey] = useState('');
  const [groqKey, setGroqKey] = useState('');
  const [geminiKey, setGeminiKey] = useState('');
  const [extraKeys, setExtraKeys] = useState({});

  const [modelsData, setModelsData] = useState(null);
  const [selectedModel, setSelectedModel] = useState('');
  const [autoModel, setAutoModel] = useState(true);
  const [queueSize, setQueueSize] = useState(2);
  const [ideTargets, setIdeTargets] = useState([]);
  const [testOutput, setTestOutput] = useState(null);
  const [runningTests, setRunningTests] = useState(false);

  const [msg, setMsg] = useState('');
  const [err, setErr] = useState('');
  const [busy, setBusy] = useState(false);

  const vault = aiInfo?.vault || {};
  const questions = Array.isArray(vault.questions) ? vault.questions : [];

  useEffect(() => {
    if (!open) return;
    if (state?.max_book_workers) setQueueSize(state.max_book_workers);
    if (aiInfo?.ai_config) {
      setAutoModel(aiInfo.ai_config.auto !== false);
      setSelectedModel(aiInfo.ai_config.model || '');
    }
    if (questions.length && !slotId) setSlotId(questions[0].slot_id);
    api.get('/api/ai-review/models').then(setModelsData).catch(() => {});
    api.get('/api/ide/targets').then(res => setIdeTargets(res.targets || res || [])).catch(() => {});
  }, [open, state?.max_book_workers]);

  useEffect(() => {
    if (!open) return;
    const onKey = (e) => { if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, onClose]);

  if (!open) return null;

  const clearFeedback = () => { setMsg(''); setErr(''); };

  const handleUnlock = async (e) => {
    e.preventDefault();
    clearFeedback();
    setBusy(true);
    try {
      const payload = unlockMode === 'passphrase'
        ? { passphrase: pass }
        : { slot_id: slotId, slot_answer: slotAnswer };
      const res = await api.post('/api/vault/unlock', payload);
      setPass('');
      setSlotAnswer('');
      setMsg(`Vault unlocked in server RAM (${(res.entries || []).length} key(s) loaded).`);
      if (refreshAiStatus) await refreshAiStatus();
      setModelsData(await api.get('/api/ai-review/models').catch(() => null));
    } catch (error) {
      setErr(error.message || 'Unlock failed');
    } finally {
      setBusy(false);
    }
  };

  const handleLock = async () => {
    clearFeedback();
    setBusy(true);
    try {
      await api.post('/api/vault/lock', {});
      setMsg('Vault locked. Keys cleared from server memory.');
      if (refreshAiStatus) await refreshAiStatus();
      setModelsData(await api.get('/api/ai-review/models').catch(() => null));
    } catch (error) {
      setErr(error.message || 'Lock failed');
    } finally {
      setBusy(false);
    }
  };

  const handleInitVault = async (e) => {
    e.preventDefault();
    clearFeedback();
    const values = {};
    if (openrouterKey.trim()) values.OPENROUTER_API_KEY = openrouterKey.trim();
    if (groqKey.trim()) values.GROQ_API_KEY = groqKey.trim();
    if (geminiKey.trim()) values.GEMINI_API_KEY = geminiKey.trim();
    for (const [k, v] of Object.entries(extraKeys)) {
      if (String(v || '').trim()) values[k] = String(v).trim();
    }
    if (!Object.keys(values).length) {
      setErr('Enter at least one provider API key.');
      return;
    }
    setBusy(true);
    try {
      await api.post('/api/vault/init', { passphrase: initPass, values });
      setInitPass('');
      setOpenrouterKey('');
      setGroqKey('');
      setGeminiKey('');
      setExtraKeys({});
      setShowInit(false);
      setMsg('Vault initialized (secrets.enc). Now unlock it with your passphrase.');
      if (refreshAiStatus) await refreshAiStatus();
    } catch (error) {
      setErr(error.message || 'Vault initialization failed');
    } finally {
      setBusy(false);
    }
  };

  const handleSaveAiConfig = async () => {
    clearFeedback();
    setBusy(true);
    try {
      await api.post('/api/ai/config', {
        auto: autoModel,
        model: selectedModel || null,
        provider: selectedModel ? selectedModel.split('::')[0] : null,
      });
      setMsg('AI preference saved.');
      if (refreshAiStatus) await refreshAiStatus();
    } catch (error) {
      setErr(error.message || 'Failed to save AI config');
    } finally {
      setBusy(false);
    }
  };

  const handleQueueSize = async (val) => {
    clearFeedback();
    const size = Number(val);
    setQueueSize(size);
    try {
      await api.post('/api/queue-size', { size });
      setMsg(`Book concurrency set to ${size} worker(s). Applies on next scheduling pass.`);
      if (refresh) await refresh();
    } catch (error) {
      setErr(error.message || 'Failed to update queue size');
    }
  };

  const handleRunTests = async () => {
    clearFeedback();
    setRunningTests(true);
    try {
      const res = await api.post('/api/tests/run', {});
      setTestOutput(res);
    } catch (error) {
      setErr(error.message || 'Pytest run failed');
    } finally {
      setRunningTests(false);
    }
  };

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="Settings and AI Tools"
      onClick={(e) => { if (e.target === e.currentTarget) onClose(); }}
      style={{ position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.55)', display: 'flex', justifyContent: 'flex-end', zIndex: 50 }}
    >
      <div style={{ width: 460, maxWidth: '100%', background: 'var(--surface)', borderLeft: '1px solid var(--border)', padding: 20, overflowY: 'auto' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
          <div>
            <div className="eyebrow">Control Panel</div>
            <h3 style={{ margin: '2px 0 0', fontSize: 18 }}>Settings, Vault &amp; Diagnostics</h3>
          </div>
          <button type="button" className="btn" onClick={onClose} aria-label="Close settings" style={{ padding: 6 }}><X size={16} /></button>
        </div>

        {err && <div className="alert alert-error">{err}</div>}
        {msg && <div className="alert alert-success">{msg}</div>}

        {/* Secret Vault */}
        <section className="card-2" style={{ marginBottom: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
              <KeyRound size={16} color="var(--accent-2)" />
              <strong>Encrypted Secret Vault</strong>
            </div>
            <span className={`badge ${vault.unlocked ? 'badge-ok' : vault.configured ? 'badge-warn' : ''}`}>
              {vault.unlocked ? 'Unlocked (RAM)' : vault.configured ? 'Locked' : 'Not Configured'}
            </span>
          </div>

          {vault.configured && (
            <p className="muted" style={{ fontSize: 12, margin: '0 0 10px' }}>
              Stored entries: {(vault.entries || []).join(', ') || 'none'}
            </p>
          )}

          {vault.configured && !vault.unlocked && (
            <form onSubmit={handleUnlock} style={{ display: 'grid', gap: 8 }}>
              {questions.length > 0 && (
                <div style={{ display: 'flex', gap: 6 }}>
                  <button type="button" className={`btn ${unlockMode === 'passphrase' ? 'btn-primary' : ''}`} style={{ flex: 1, fontSize: 12 }} onClick={() => setUnlockMode('passphrase')}>Passphrase</button>
                  <button type="button" className={`btn ${unlockMode === 'slot' ? 'btn-primary' : ''}`} style={{ flex: 1, fontSize: 12 }} onClick={() => setUnlockMode('slot')}>Question Slot</button>
                </div>
              )}
              {unlockMode === 'passphrase' ? (
                <input type="password" className="field" value={pass} onChange={e => setPass(e.target.value)} placeholder="Vault passphrase" required />
              ) : (
                <>
                  <select className="field" value={slotId} onChange={e => setSlotId(e.target.value)}>
                    {questions.map(q => (
                      <option key={q.slot_id} value={q.slot_id}>{q.prompt_label || q.slot_id}</option>
                    ))}
                  </select>
                  <input type="password" className="field" value={slotAnswer} onChange={e => setSlotAnswer(e.target.value)} placeholder="Question answer" required />
                </>
              )}
              <button type="submit" className="btn btn-primary" disabled={busy}><Unlock size={14} /> Unlock Vault</button>
            </form>
          )}

          {vault.unlocked && (
            <button type="button" className="btn btn-warn" onClick={handleLock} disabled={busy} style={{ width: '100%' }}>
              <Lock size={14} /> Lock Vault (Clear RAM)
            </button>
          )}

          {!vault.configured && (
            <div>
              <button type="button" className="btn btn-primary" onClick={() => setShowInit(v => !v)} style={{ width: '100%' }}>
                {showInit ? 'Cancel Setup' : 'Initialize secrets.enc'}
              </button>
              {showInit && (
                <form onSubmit={handleInitVault} style={{ display: 'grid', gap: 8, marginTop: 10 }}>
                  <input type="password" className="field" value={initPass} onChange={e => setInitPass(e.target.value)} placeholder="New passphrase (min 8 chars)" minLength={8} required />
                  <input type="password" className="field" value={openrouterKey} onChange={e => setOpenrouterKey(e.target.value)} placeholder="OPENROUTER_API_KEY (optional)" />
                  <input type="password" className="field" value={groqKey} onChange={e => setGroqKey(e.target.value)} placeholder="GROQ_API_KEY (optional)" />
                  <input type="password" className="field" value={geminiKey} onChange={e => setGeminiKey(e.target.value)} placeholder="GEMINI_API_KEY (optional)" />
                  {[
                    'COARENA_API_KEY',
                    'COMETAPI_API_KEY',
                    'ORCAROUTER_API_KEY',
                    'OPENCODE_API_KEY',
                    'FREEPI_API_KEY',
                    'CLINE_API_KEY',
                    'DEEPAI_API_KEY',
                    'RUNCRATE_API_KEY',
                  ].map((k) => (
                    <input
                      key={k}
                      type="password"
                      className="field"
                      value={extraKeys[k] || ''}
                      onChange={e => setExtraKeys(prev => ({ ...prev, [k]: e.target.value }))}
                      placeholder={`${k} (optional)`}
                    />
                  ))}
                  <button type="submit" className="btn btn-success" disabled={busy}>Seal Vault</button>
                </form>
              )}
            </div>
          )}
        </section>

        {/* Zero-cost AI models */}
        <section className="card-2" style={{ marginBottom: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
              <Cpu size={16} color="var(--accent-2)" />
              <strong>Free-Only Model Pool</strong>
            </div>
            <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 12 }} onClick={() => api.get('/api/ai-review/models').then(setModelsData).catch(e => setErr(e.message))}>
              <RefreshCw size={12} /> Refresh
            </button>
          </div>
          <p className="muted" style={{ fontSize: 12, margin: '0 0 8px' }}>
            {modelsData?.reason || `${(modelsData?.models || []).length} verified zero-cost model(s) ready.`}
          </p>
          <select className="field" style={{ width: '100%', marginBottom: 8 }} value={selectedModel} onChange={e => setSelectedModel(e.target.value)}>
            <option value="">Auto-select verified free model</option>
            {(modelsData?.models || []).map(m => (
              <option key={m.selector} value={m.selector}>{m.label || m.selector}</option>
            ))}
          </select>
          <label style={{ display: 'flex', alignItems: 'center', gap: 8, fontSize: 12, marginBottom: 10, cursor: 'pointer' }}>
            <input type="checkbox" checked={autoModel} onChange={e => setAutoModel(e.target.checked)} />
            Allow automatic zero-cost model fallback
          </label>
          <button type="button" className="btn" onClick={handleSaveAiConfig} disabled={busy} style={{ width: '100%' }}>
            Save AI Preference
          </button>
        </section>

        {/* Queue Workers */}
        <section className="card-2" style={{ marginBottom: 14 }}>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 8 }}>
            <Sliders size={16} color="var(--accent-2)" />
            <strong>Book Worker Queue Limit</strong>
          </div>
          <div style={{ display: 'flex', gap: 6 }}>
            {[1, 2, 3, 4].map(n => (
              <button key={n} type="button" className={`btn ${queueSize === n ? 'btn-primary' : ''}`} style={{ flex: 1 }} onClick={() => handleQueueSize(n)}>
                {n} {n === 1 ? 'book' : 'books'}
              </button>
            ))}
          </div>
        </section>

        {/* Desktop IDE Targets */}
        <section className="card-2" style={{ marginBottom: 14 }}>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 8 }}>
            <Terminal size={16} color="var(--accent-2)" />
            <strong>Desktop IDE Bridge Targets (Lane B)</strong>
          </div>
          {Array.isArray(ideTargets) && ideTargets.length > 0 ? (
            <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
              {ideTargets.map((t, i) => (
                <span key={i} className={`badge ${t.available ? 'badge-ok' : ''}`}>
                  {t.label || t.id || t.name} {t.available ? 'ready' : 'offline'}
                </span>
              ))}
            </div>
          ) : (
            <p className="muted" style={{ fontSize: 12, margin: 0 }}>No desktop IDE targets reported.</p>
          )}
        </section>

        {/* Test Runner */}
        <section className="card-2">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
            <strong>Regression Test Runner</strong>
            <button type="button" className="btn btn-primary" onClick={handleRunTests} disabled={runningTests} style={{ padding: '5px 10px', fontSize: 12 }}>
              <Play size={12} /> {runningTests ? 'Running pytest...' : 'Run Pytest'}
            </button>
          </div>
          {testOutput && (
            <div style={{ marginTop: 8 }}>
              <span className={`badge ${testOutput.exit_code === 0 ? 'badge-ok' : 'badge-danger'}`}>
                exit {testOutput.exit_code}
              </span>
              <a href="/api/tests/report" target="_blank" rel="noreferrer" className="muted" style={{ fontSize: 12, marginLeft: 10 }}>
                View JUnit XML
              </a>
              <pre style={{ background: 'var(--bg)', padding: 8, borderRadius: 6, fontSize: 11, overflow: 'auto', maxHeight: 160, marginTop: 6 }}>
                {testOutput.stdout || testOutput.stderr || '(no output)'}
              </pre>
            </div>
          )}
        </section>
      </div>
    </div>
  );
}
