import React, { useEffect, useState } from 'react';
import { Cpu, X } from 'lucide-react';
import { api } from '../lib/api.js';

// Reuses the model catalog that SettingsDrawer already consumes
// (/api/ai-review/models). No separate provider configuration is introduced.
export default function ModelPickerModal({ open, onClose, onConfirm, step, subjectDisplay }) {
  const [modelsData, setModelsData] = useState(null);
  const [choice, setChoice] = useState('auto');
  const [useOrchestrator, setUseOrchestrator] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!open) return;
    let alive = true;
    api.get('/api/ai-review/models')
      .then((data) => { if (alive) setModelsData(data); })
      .catch((e) => { if (alive) setError(e.message || 'Could not load free models'); });
    return () => { alive = false; };
  }, [open]);

  if (!open) return null;
  const models = (modelsData && modelsData.models) || [];

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="AI model selection"
      style={{
        position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.55)',
        display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 60,
      }}
      onClick={onClose}
    >
      <div
        className="card"
        style={{ width: 520, maxWidth: '92vw', padding: 20, background: 'var(--surface)' }}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between mb-3">
          <div className="flex items-center gap-2">
            <Cpu size={16} />
            <strong>AI advisory model</strong>
          </div>
          <button type="button" className="btn" onClick={onClose} aria-label="Close model picker">
            <X size={14} />
          </button>
        </div>

        <p className="muted" style={{ fontSize: 12, marginTop: 0 }}>
          Deterministic checks decide PASS or FAIL for {subjectDisplay || 'this subject'} at {step}.
          The model below only writes an advisory note attached to the report.
        </p>

        <label className="block text-sm mb-2" htmlFor="model-choice">Model</label>
        <select
          id="model-choice"
          className="input w-full mb-3"
          value={choice}
          onChange={(e) => setChoice(e.target.value)}
        >
          <option value="auto">Auto (recommended): router picks a verified free model</option>
          {models.map((m) => (
            <option key={m.selector} value={m.selector}>{m.label || m.selector}</option>
          ))}
        </select>

        <label className="flex items-center gap-2 text-sm mb-3">
          <input
            type="checkbox"
            checked={useOrchestrator}
            onChange={(e) => setUseOrchestrator(e.target.checked)}
          />
          <span>Use the internal orchestrator (max 3 concurrent calls, guarded output)</span>
        </label>

        {modelsData && !modelsData.configured && (
          <p className="text-xs" style={{ color: 'var(--warn)' }}>
            {modelsData.reason || 'Unlock the AI vault in Settings to list free models. Auto still works when keys are present.'}
          </p>
        )}
        {error && <p className="text-xs" style={{ color: 'var(--danger)' }}>{error}</p>}

        <div className="flex justify-end gap-2 mt-4">
          <button type="button" className="btn" onClick={onClose}>Cancel</button>
          <button
            type="button"
            className="btn btn-primary"
            onClick={() => onConfirm({
              mode: 'ai',
              model: choice === 'auto' ? null : choice,
              useOrchestrator,
            })}
          >
            Run AI advisory
          </button>
        </div>
      </div>
    </div>
  );
}
