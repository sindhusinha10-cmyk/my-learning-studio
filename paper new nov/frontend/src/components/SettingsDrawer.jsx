import React, { useState, useEffect, useContext } from 'react';
import { X, Lock, Unlock, Cpu, RefreshCw, Play, Terminal, Sliders, KeyRound } from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';

const PROVIDER_PRESETS = [
  { key: 'OPENROUTER_API_KEY', label: 'OpenRouter', endpoint: 'https://openrouter.ai/api/v1/chat/completions' },
  { key: 'GROQ_API_KEY', label: 'Groq', endpoint: 'https://api.groq.com/openai/v1/chat/completions' },
  { key: 'GEMINI_API_KEY', label: 'Google Gemini', endpoint: 'https://generativelanguage.googleapis.com/v1beta/models' },
  { key: 'COARENA_API_KEY', label: 'Coarena', endpoint: 'https://coarena.ai/api/v1/chat/completions' },
  { key: 'COMETAPI_API_KEY', label: 'CometAPI', endpoint: 'https://api.cometapi.com/v1/chat/completions' },
  { key: 'ORCAROUTER_API_KEY', label: 'OrcaRouter', endpoint: 'https://api.orcarouter.ai/v1/chat/completions' },
  { key: 'OPENCODE_API_KEY', label: 'OpenCode', endpoint: 'https://opencode.ai/inference/openai/v1/chat/completions' },
  { key: 'FREEPI_API_KEY', label: 'FreePi', endpoint: 'https://api.freepi.ai/v1/chat/completions' },
  { key: 'CLINE_API_KEY', label: 'Cline', endpoint: '' },
  { key: 'DEEPAI_API_KEY', label: 'DeepAI', endpoint: '' },
  { key: 'RUNCRATE_API_KEY', label: 'RunCrate', endpoint: '' },
  { key: 'CUSTOM_AI_API_KEY', label: 'Custom / Manual Provider', endpoint: '' },
];

export default function SettingsDrawer({ open, mode = 'ai', onClose }) {
  const ctx = useContext(ApiContext) || {};
  const { state, refresh, aiInfo, refreshAiStatus } = ctx;
  const [panel, setPanel] = useState(mode);
  useEffect(() => {
    if (open) setPanel(mode || 'ai');
  }, [open, mode]);

  const [unlockMode, setUnlockMode] = useState('passphrase');
  const [pass, setPass] = useState('');
  const [slotId, setSlotId] = useState('');
  const [slotAnswer, setSlotAnswer] = useState('');

  const [showInit, setShowInit] = useState(true);
  const [initPass, setInitPass] = useState('');
  const [openrouterKey, setOpenrouterKey] = useState('');
  const [groqKey, setGroqKey] = useState('');
  const [geminiKey, setGeminiKey] = useState('');
  const [extraKeys, setExtraKeys] = useState({});
  const [providerPick, setProviderPick] = useState('OPENROUTER_API_KEY');
  const [providerEndpoint, setProviderEndpoint] = useState('https://openrouter.ai/api/v1/chat/completions');
  const [customModel, setCustomModel] = useState('');
  const [providerKeyInput, setProviderKeyInput] = useState('');
  const [questionSlots, setQuestionSlots] = useState([
    { question_id: 'q1', prompt_label: 'Who is your best friend?', answer: '' },
    { question_id: 'q2', prompt_label: 'Who is your trusted office colleague?', answer: '' },
    { question_id: 'q3', prompt_label: 'What is your favorite city or hobby?', answer: '' },
  ]);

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
    if (questions.length && !slotId) {
      setSlotId(questions[0].slot_id);
      setUnlockMode('slot');
    }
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
        : { slot_id: slotId || questions[0]?.slot_id || 'q1', slot_answer: slotAnswer };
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
    if (providerKeyInput.trim()) values[providerPick] = providerKeyInput.trim();
    if (providerPick === 'CUSTOM_AI_API_KEY') {
      if (providerEndpoint.trim()) values.CUSTOM_AI_ENDPOINT = providerEndpoint.trim();
      if (customModel.trim()) values.CUSTOM_AI_MODEL = customModel.trim();
    }
    if (!Object.keys(values).length) {
      setErr('Add at least one provider API key.');
      return;
    }
    const questionsPayload = questionSlots
      .map((q, idx) => ({
        question_id: `q${idx + 1}`,
        prompt_label: String(q.prompt_label || '').trim(),
        answer: String(q.answer || ''),
      }))
      .filter((q) => q.prompt_label && q.answer);
    setBusy(true);
    try {
      await api.post('/api/vault/init', {
        passphrase: initPass,
        values,
        questions: questionsPayload.length ? questionsPayload : undefined,
      });
      setInitPass('');
      setOpenrouterKey('');
      setGroqKey('');
      setGeminiKey('');
      setExtraKeys({});
      setProviderKeyInput('');
      setQuestionSlots([{ question_id: 'q1', prompt_label: '', answer: '' }]);
      setShowInit(false);
      setMsg('Vault initialized (secrets.enc). Now unlock it with any Security Question or your passphrase.');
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
      className="drawer-backdrop"
      onClick={(e) => { if (e.target === e.currentTarget) onClose(); }}
    >
      <div className="drawer-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
          <div>
            <div className="eyebrow">{panel === 'ai' ? 'AI Configuration' : 'System Settings'}</div>
            <h3 style={{ margin: '2px 0 0', fontSize: 18 }}>
              {panel === 'ai' ? 'AI Vault & Free Models' : 'Queue, IDE & Tests'}
            </h3>
          </div>
          <button type="button" className="btn" onClick={onClose} aria-label="Close settings" style={{ padding: 6 }}><X size={16} /></button>
        </div>

        <div style={{ display: 'flex', gap: 6, marginBottom: 14 }}>
          <button
            type="button"
            className={`btn ${panel === 'ai' ? 'btn-primary' : ''}`}
            style={{ flex: 1, fontSize: 12 }}
            onClick={() => setPanel('ai')}
          >
            <KeyRound size={13} /> AI Vault
          </button>
          <button
            type="button"
            className={`btn ${panel === 'settings' ? 'btn-primary' : ''}`}
            style={{ flex: 1, fontSize: 12 }}
            onClick={() => setPanel('settings')}
          >
            <Sliders size={13} /> Settings
          </button>
        </div>

        {err && <div className="alert alert-error">{err}</div>}
        {msg && <div className="alert alert-success">{msg}</div>}

        {panel === 'ai' && (
          <div className="panel-animate">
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
                <form onSubmit={handleInitVault} style={{ display: 'grid', gap: 10, marginTop: 10 }}>
                  <div style={{ fontSize: 12, fontWeight: 700 }}>1. Backup Master Passphrase (fallback if you forget answers)</div>
                  <input type="password" className="field" value={initPass} onChange={e => setInitPass(e.target.value)} placeholder="Backup master passphrase (min 8 chars)" minLength={8} required />

                  <div style={{ fontSize: 12, fontWeight: 700, marginTop: 2 }}>2. Security Questions (answer any 1 to unlock all keys)</div>
                  {questionSlots.map((q, idx) => (
                    <div key={q.question_id} style={{ display: 'grid', gap: 6, padding: 8, borderRadius: 8, border: '1px solid var(--border)', background: 'var(--bg)' }}>
                      <input
                        type="text"
                        className="field"
                        value={q.prompt_label}
                        onChange={e => setQuestionSlots(prev => prev.map((it, i) => (i === idx ? { ...it, prompt_label: e.target.value } : it)))}
                        placeholder={`Question ${idx + 1} (e.g., First school name?)`}
                      />
                      <input
                        type="password"
                        className="field"
                        value={q.answer}
                        onChange={e => setQuestionSlots(prev => prev.map((it, i) => (i === idx ? { ...it, answer: e.target.value } : it)))}
                        placeholder={`Answer ${idx + 1} (encryption key)`}
                      />
                    </div>
                  ))}
                  <button
                    type="button"
                    className="btn"
                    style={{ fontSize: 11, padding: '4px 8px' }}
                    onClick={() => setQuestionSlots(prev => [...prev, { question_id: `q${prev.length + 1}`, prompt_label: '', answer: '' }])}
                  >
                    + Add Another Question
                  </button>

                  <div style={{ fontSize: 12, fontWeight: 700, marginTop: 2 }}>3. Configure AI Provider (auto-fills endpoint, or choose Custom / Manual)</div>
                  <div style={{ display: 'grid', gap: 6 }}>
                    <select
                      className="field"
                      value={providerPick}
                      onChange={e => {
                        const nextKey = e.target.value;
                        setProviderPick(nextKey);
                        const preset = PROVIDER_PRESETS.find(p => p.key === nextKey);
                        setProviderEndpoint(preset ? preset.endpoint : '');
                      }}
                    >
                      {PROVIDER_PRESETS.map(p => (
                        <option key={p.key} value={p.key}>{p.label} ({p.key})</option>
                      ))}
                    </select>
                    <input
                      type="text"
                      className="field"
                      value={providerEndpoint}
                      onChange={e => setProviderEndpoint(e.target.value)}
                      placeholder="Endpoint URL (auto-filled for known providers, or enter manually)"
                    />
                    {providerPick === 'CUSTOM_AI_API_KEY' && (
                      <input
                        type="text"
                        className="field"
                        value={customModel}
                        onChange={e => setCustomModel(e.target.value)}
                        placeholder="Custom Model ID (optional, e.g., llama-3.3-70b)"
                      />
                    )}
                    <div style={{ display: 'flex', gap: 6 }}>
                      <input
                        type="password"
                        className="field"
                        style={{ flex: 1 }}
                        value={providerKeyInput}
                        onChange={e => setProviderKeyInput(e.target.value)}
                        placeholder={`Paste ${providerPick}`}
                      />
                      <button
                        type="button"
                        className="btn"
                        disabled={!providerKeyInput.trim()}
                        onClick={() => {
                          const next = { ...extraKeys, [providerPick]: providerKeyInput.trim() };
                          if (providerPick === 'CUSTOM_AI_API_KEY') {
                            if (providerEndpoint.trim()) next.CUSTOM_AI_ENDPOINT = providerEndpoint.trim();
                            if (customModel.trim()) next.CUSTOM_AI_MODEL = customModel.trim();
                          }
                          setExtraKeys(next);
                          setProviderKeyInput('');
                        }}
                      >
                        Add Key
                      </button>
                    </div>
                    {Object.keys(extraKeys).length > 0 && (
                      <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                        {Object.keys(extraKeys).map(k => (
                          <span key={k} className="badge badge-ok">{k}</span>
                        ))}
                      </div>
                    )}
                  </div>
                  <button type="submit" className="btn btn-success" disabled={busy}>Seal Vault (secrets.enc)</button>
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
          {(() => {
            const grouped = {};
            for (const m of (modelsData?.models || [])) {
              const prov = m.provider || (m.selector ? m.selector.split('::')[0] : 'unknown');
              if (!grouped[prov]) grouped[prov] = [];
              grouped[prov].push(m);
            }
            const provList = Object.entries(grouped);
            if (!provList.length) return null;
            return (
              <div style={{ display: 'grid', gap: 6, marginBottom: 8, maxHeight: 150, overflow: 'auto', padding: 8, borderRadius: 8, border: '1px solid var(--border)', background: 'var(--bg)' }}>
                {provList.map(([prov, items]) => (
                  <div key={prov} style={{ fontSize: 11 }}>
                    <strong style={{ textTransform: 'uppercase' }}>{prov}</strong> ({items.length} free):{' '}
                    <span className="muted">{items.slice(0, 6).map(x => x.model || x.label || x.selector).join(', ')}{items.length > 6 ? ` (+${items.length - 6} more)` : ''}</span>
                  </div>
                ))}
              </div>
            );
          })()}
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
          </div>
        )}

        {panel === 'settings' && (
          <div className="panel-animate">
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
        )}
      </div>
    </div>
  );
}
