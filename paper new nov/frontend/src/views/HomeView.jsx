import React, { useContext, useMemo, useState } from 'react';
import {
  Upload, FileText, Sparkles, ArrowRight, FolderPlus, X,
  AlertTriangle, CheckCircle, RefreshCw, BookOpen, Loader2,
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import {
  STEPS, REPORT_KINDS, bucketById, newSubjectId, subjectLabel, totalsFrom,
} from '../lib/subjects.js';

const STEP_TONE = {
  PASSED: { bg: 'var(--success)', fg: '#fff' },
  ACCEPTED: { bg: 'var(--success)', fg: '#fff' },
  FAILED: { bg: 'var(--danger)', fg: '#fff' },
  READY: { bg: 'var(--warn)', fg: '#fff' },
  IN_PROGRESS: { bg: 'var(--warn)', fg: '#fff' },
  MISSING: { bg: 'var(--warn)', fg: '#fff' },
  EMPTY: { bg: 'transparent', fg: 'var(--muted)' },
  NOT_TRACKED: { bg: 'transparent', fg: 'var(--muted)' },
  LOCKED: { bg: 'transparent', fg: 'var(--muted)' },
};

/**
 * The Home intake sub pipeline, drawn as four stages:
 *
 *   Drop or paste source -> AI suggests subject -> Owner confirms target -> Store and index
 *
 * A stage is green only when the work behind it actually happened. The Owner
 * stage is green only when the Owner chose a target, because the app never
 * stores a source under a subject the Owner did not confirm.
 */
const INTAKE_TONE = {
  done: { border: 'var(--success)', color: 'var(--success)' },
  active: { border: 'var(--accent)', color: 'var(--accent-2)' },
  idle: { border: 'var(--border)', color: 'var(--muted)' },
};

function IntakeStages({ stages }) {
  return (
    <div role="list" aria-label="Home intake sub pipeline" style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginBottom: 12 }}>
      {stages.map((stage, index) => {
        const tone = INTAKE_TONE[stage.state] || INTAKE_TONE.idle;
        return (
          <React.Fragment key={stage.id}>
            {index > 0 && (
              <span aria-hidden="true" style={{ display: 'flex', alignItems: 'center', color: 'var(--muted)' }}>
                <ArrowRight size={14} />
              </span>
            )}
            <div
              role="listitem"
              className="card-2"
              title={stage.label + ': ' + stage.detail}
              style={{ flex: '1 1 170px', minWidth: 160, padding: '7px 10px', borderLeft: '3px solid ' + tone.border }}
            >
              <div style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, fontWeight: 700 }}>
                {index + 1}. {stage.label}
              </div>
              <div style={{ fontSize: 11, color: tone.color, marginTop: 2 }}>{stage.detail}</div>
            </div>
          </React.Fragment>
        );
      })}
    </div>
  );
}

function StepStrip({ steps, source }) {
  return (
    <div style={{ display: 'flex', gap: 4 }} role="list" aria-label="Per subject step status">
      {STEPS.map((definition, index) => {
        const view = steps?.[index];
        const status = view?.status || 'NOT_TRACKED';
        const tone = STEP_TONE[status] || STEP_TONE.NOT_TRACKED;
        const dashed = status === 'NOT_TRACKED' || status === 'EMPTY' || status === 'LOCKED';
        const title = definition.short + ' ' + definition.title + ': ' + status
          + (view?.detail ? ' - ' + view.detail : '');
        const tracked = source === 'pipeline' ? 'per-subject gate' : 'derived on the client';
        return (
          <span
            key={definition.id}
            role="listitem"
            title={title + ' (' + tracked + ')'}
            style={{
              fontSize: 10, fontWeight: 700, padding: '2px 5px', borderRadius: 5,
              background: tone.bg, color: tone.fg,
              border: dashed ? '1px dashed var(--border)' : '1px solid transparent',
            }}
          >
            {definition.short}
          </span>
        );
      })}
    </div>
  );
}

function SubjectCard({ summary, steps, source, onOpen }) {
  const isEmpty = summary.total === 0;
  const runningJobs = summary.running + summary.queued;
  // The strip above already reads the per-subject report ledger, so the badge
  // must read the same thing. It used to come from the 90 percent book count
  // and claimed S0 ACCEPTED while the strip showed S0 red.
  const step0 = steps && steps[0] ? steps[0] : null;
  const ledgerAccepted = step0 ? step0.status === 'PASSED' : null;
  const accepted = ledgerAccepted === null ? Boolean(summary.accepted90) : ledgerAccepted;
  const step0Detail = step0 && step0.detail ? step0.detail : '';
  const step0Reports = step0 && step0.reports
    ? REPORT_KINDS.map((kind) => {
      const entry = step0.reports[kind.id] || {};
      const counts = entry.counts || {};
      if (entry.status === 'MISSING') return kind.id + ' not run';
      return kind.id + ' ' + Number(counts.passed || 0) + '/' + Number(counts.total || 0);
    }).join(' | ')
    : '';
  return (
    <article
      className="card"
      style={{ padding: 14, display: 'flex', flexDirection: 'column', gap: 10, borderStyle: isEmpty ? 'dashed' : 'solid' }}
    >
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8 }}>
        <div>
          <h3 style={{ margin: 0, fontSize: 15, fontWeight: 700 }}>{summary.label}</h3>
          <div className="muted" style={{ fontSize: 11, marginTop: 2 }}>
            {isEmpty ? 'No books routed to this subject yet' : 'Subject scoped counts only'}
          </div>
        </div>
        {!isEmpty && accepted ? (
          <span className="badge badge-ok" style={{ fontSize: 10 }}>
            <CheckCircle size={10} /> S0 ACCEPTED
          </span>
        ) : !isEmpty && ledgerAccepted === false ? (
          <span className="badge badge-warn" style={{ fontSize: 10 }} title={step0Detail}>
            <AlertTriangle size={10} /> S0 NOT ACCEPTED
          </span>
        ) : null}
      </div>

      <div style={{ display: 'flex', gap: 14, flexWrap: 'wrap', fontSize: 12, alignItems: 'baseline' }}>
        <span>
          <strong style={{ fontSize: 18 }}>{summary.ready}</strong>
          <span className="muted"> / {summary.eligible} MDs ready</span>
        </span>
        <span className="muted">
          {summary.total} source{summary.total === 1 ? '' : 's'}
          {summary.encrypted > 0 ? ' (' + summary.encrypted + ' encrypted, excluded)' : ''}
        </span>
        {runningJobs > 0 && (
          <span className="badge badge-accent" style={{ fontSize: 10 }}>
            <RefreshCw size={10} /> {summary.running} running, {summary.queued} queued
          </span>
        )}
        {summary.error > 0 && (
          <span className="badge badge-danger" style={{ fontSize: 10 }}>
            <AlertTriangle size={10} /> {summary.error} error
          </span>
        )}
      </div>

      {!isEmpty && !accepted && step0Reports && (
        <div className="muted" style={{ fontSize: 11, marginTop: -4 }} title={step0Detail}>
          S0 reports: {step0Reports}{step0Detail ? '. ' + step0Detail : ''}
        </div>
      )}

      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
        <StepStrip steps={steps} source={source} />
        <button type="button" className="btn btn-primary" style={{ padding: '5px 11px', fontSize: 12 }} onClick={onOpen}>
          Open Pipeline <ArrowRight size={13} />
        </button>
      </div>
    </article>
  );
}

/**
 * POST /api/intake/suggest-subject (step0/intake_assist.py) answers with a
 * validated subject id, an advisory reason, and the method that produced it.
 * The free model route is optional, so method tells the user whether a model
 * actually answered or the keyword fallback did.
 */
function normalizeIntakeSuggestion(res) {
  const id = res?.suggested_subject || res?.subject_id || res?.subject || '';
  return {
    subjectId: id,
    label: id ? subjectLabel(id) : '',
    confidence: typeof res?.confidence === 'number' ? res.confidence : null,
    reason: String(res?.reason || ''),
    method: String(res?.method || 'unknown'),
    model: String(res?.model || ''),
    provider: String(res?.provider || ''),
    topics: Array.isArray(res?.key_topics) ? res.key_topics : [],
    words: Number(res?.word_count || 0),
    legacy: false,
  };
}

function normalizeLegacySuggestion(res) {
  const id = res?.subject || '';
  return {
    subjectId: id,
    label: id ? subjectLabel(id) : '',
    confidence: typeof res?.confidence === 'number' ? res.confidence : null,
    reason: reasonFromSuggestion(res, id),
    method: 'keyword classifier (/api/step0/analyze-text)',
    model: '',
    provider: '',
    topics: Array.isArray(res?.key_topics) ? res.key_topics : [],
    words: Number(res?.word_count || 0),
    legacy: true,
  };
}

function reasonFromSuggestion(suggestion, subjectKey) {
  if (!suggestion) return '';
  const scores = suggestion.scores || {};
  const hits = scores[subjectKey] || 0;
  const others = [];
  for (const key of Object.keys(scores)) {
    if (key !== subjectKey) others.push([key, scores[key]]);
  }
  others.sort((a, b) => b[1] - a[1]);
  const parts = [];
  if (hits) parts.push('matched ' + hits + ' keyword group(s) for ' + subjectKey);
  else parts.push('no keyword hit for any subject bucket');
  if (others.length) parts.push('runner up ' + others.slice(0, 2).map((pair) => pair[0] + '=' + pair[1]).join(', '));
  if (suggestion.suggested_title) parts.push('title candidate "' + suggestion.suggested_title + '"');
  return parts.join('. ') + '.';
}

export default function HomeView() {
  const ctx = useContext(ApiContext);
  const summaries = ctx?.subjects || [];
  const byId = ctx?.subjectData?.byId || {};
  const setSelectedSubject = ctx?.setSelectedSubject;
  const setActiveTab = ctx?.setActiveTab;
  const refreshSubjectData = ctx?.refreshSubjectData;

  const [mode, setMode] = useState('pdf');
  const [file, setFile] = useState(null);
  const [text, setText] = useState('');
  const [title, setTitle] = useState('');
  const [dragging, setDragging] = useState(false);
  const [suggesting, setSuggesting] = useState(false);
  const [suggestion, setSuggestion] = useState(null);
  const [suggestionError, setSuggestionError] = useState('');
  const [decision, setDecision] = useState('');
  const [chosenId, setChosenId] = useState('');
  const [newName, setNewName] = useState('');
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');
  // Set once the running backend answers 404 for /api/intake/*, so the form
  // keeps working against the older /api/step0 endpoints instead of failing.
  const [legacyOnly, setLegacyOnly] = useState(false);

  const totals = useMemo(() => totalsFrom(summaries), [summaries]);
  // The headline states one subject's numbers, never an all-subjects total.
  const selected = ctx?.selectedSubject
    ? summaries.find((s) => s.id === ctx.selectedSubject) || null
    : null;
  const populated = summaries.filter((s) => s.total > 0);
  const unpopulated = summaries.filter((s) => s.total === 0);
  const suggestedId = suggestion?.subjectId || '';
  const newId = newName.trim() ? newSubjectId(newName) : '';
  const newIdIsTaken = Boolean(newId) && summaries.some((s) => s.id === newId);
  const hasInput = mode === 'pdf' ? Boolean(file) : Boolean(text.trim());

  const resetIntake = () => {
    setFile(null); setText(''); setTitle(''); setSuggestion(null);
    setSuggestionError(''); setDecision(''); setResult(null); setError('');
  };

  const pickFile = (picked) => {
    if (!picked) return;
    setFile(picked);
    setMode('pdf');
    setTitle((current) => current || picked.name.replace(/\.[^.]+$/, ''));
    setSuggestion(null);
    setDecision('');
  };

  const suggestSubject = async () => {
    setSuggesting(true);
    setSuggestionError('');
    setSuggestion(null);
    try {
      if (!hasInput) {
        setSuggestionError('Add a PDF or paste text first.');
        return;
      }
      let normalized = null;
      if (!legacyOnly) {
        try {
          if (mode === 'pdf') {
            // multipart so the backend samples real pages with
            // extract_sample_bytes instead of guessing from the file name.
            const form = new FormData();
            form.append('file', file);
            form.append('title', title || file.name.replace(/\.[^.]+$/, ''));
            normalized = normalizeIntakeSuggestion(await api.post('/api/intake/suggest-subject', form, true));
          } else {
            normalized = normalizeIntakeSuggestion(await api.post('/api/intake/suggest-subject', { text, title }));
          }
        } catch (e) {
          if (e && e.status === 404) setLegacyOnly(true);
          else throw e;
        }
      }
      if (!normalized) {
        const legacy = await api.post('/api/step0/analyze-text', {
          text: mode === 'pdf' ? file.name : text,
          title: title || (file ? file.name : ''),
        });
        normalized = normalizeLegacySuggestion(legacy);
      }
      setSuggestion(normalized);
      if (normalized.subjectId) setChosenId(normalized.subjectId);
    } catch (e) {
      setSuggestionError(e.message || String(e));
    } finally {
      setSuggesting(false);
    }
  };

  /**
   * Store the current PDF or note under one subject id.
   * target.create marks Create New Subject, which sends label so that
   * POST /api/intake/assign registers the new subject instead of rejecting it.
   */
  const submit = async (target) => {
    setError('');
    setResult(null);
    const subjectId = String(target?.subjectId || '').trim();
    if (!subjectId) { setError('Choose a subject first.'); return; }
    if (mode === 'pdf' && !file) { setError('Drop or choose a PDF first.'); return; }
    if (mode === 'text' && !text.trim()) { setError('Paste text or notes first.'); return; }
    setBusy(true);
    try {
      let res = null;
      let usedLegacy = legacyOnly;
      if (!usedLegacy) {
        try {
          if (mode === 'pdf') {
            const form = new FormData();
            form.append('file', file);
            form.append('subject_id', subjectId);
            if (title) form.append('title', title);
            if (target.create) form.append('label', String(target.label || '').trim());
            res = await api.post('/api/intake/assign', form, true);
          } else {
            const body = { text, title: title || 'note', subject_id: subjectId };
            if (target.create) body.label = String(target.label || '').trim();
            res = await api.post('/api/intake/assign', body);
          }
        } catch (e) {
          if (e && e.status === 404) { setLegacyOnly(true); usedLegacy = true; }
          else throw e;
        }
      }
      if (usedLegacy) {
        const legacyKey = bucketById(subjectId)?.key;
        if (!legacyKey) {
          throw new Error(
            'This backend has no /api/intake/assign endpoint and no legacy upload key for '
            + subjectLabel(subjectId) + '.');
        }
        if (mode === 'pdf') {
          const form = new FormData();
          form.append('file', file);
          form.append('subject', legacyKey);
          res = await api.post('/api/step0/ingest', form, true);
        } else {
          res = await api.post('/api/step0/note', { text, title: title || 'note', subject: legacyKey });
        }
      }
      const storedId = String(res?.subject_id || subjectId);
      setResult({
        subjectId: storedId,
        label: subjectLabel(storedId),
        path: res?.artifact?.relative_path || res?.relative_path || res?.path || '',
        sha256: res?.artifact?.sha256 || res?.sha256 || '',
        legacy: usedLegacy,
        created: Boolean(target.create),
        note: target.create ? String(target.label || '') : '',
      });
      if (refreshSubjectData) refreshSubjectData();
      setChosenId(storedId);
    } catch (e) {
      setError(e.message || String(e));
    } finally {
      setBusy(false);
    }
  };

  const openStepZero = (subjectId) => {
    if (setSelectedSubject) setSelectedSubject(subjectId);
    if (setActiveTab) setActiveTab('step0');
  };

  const renderCard = (summary) => {
    const state = byId[summary.id];
    return (
      <SubjectCard
        key={summary.id}
        summary={summary}
        steps={state?.steps || []}
        source={state?.source || 'derived'}
        onOpen={() => openStepZero(summary.id)}
      />
    );
  };

  const encryptedNote = (selected || totals).encrypted > 0
    ? ' (' + (selected || totals).encrypted + ' encrypted source(s) excluded from the denominator)'
    : '';

  const confirmedTarget = Boolean(result) || (decision === 'existing' && Boolean(chosenId));
  const intakeStages = [
    {
      id: 'source',
      label: 'Drop or paste source',
      state: hasInput ? 'done' : 'active',
      detail: hasInput
        ? (file ? file.name : text.trim().slice(0, 34) + (text.trim().length > 34 ? '...' : ''))
        : 'Waiting for a PDF or notes',
    },
    {
      id: 'suggest',
      label: 'AI suggests subject',
      state: suggestedId ? 'done' : (hasInput ? 'active' : 'idle'),
      detail: suggestedId ? suggestion.label : 'Not suggested yet',
    },
    {
      id: 'confirm',
      label: 'Owner confirms target',
      state: confirmedTarget ? 'done' : (suggestedId ? 'active' : 'idle'),
      detail: confirmedTarget
        ? 'Target: ' + (result ? result.label : subjectLabel(chosenId))
        : 'You choose the subject. A suggestion is never stored on its own.',
    },
    {
      id: 'store',
      label: 'Store and index',
      state: result ? 'done' : (confirmedTarget ? 'active' : 'idle'),
      detail: result
        ? (result.sha256 ? 'Stored, sha256 ' + String(result.sha256).slice(0, 12) : 'Stored under ' + result.label)
        : 'Not stored yet',
    },
  ];


  return (
    <section>
      <div className="page-head">
        <div>
          <div className="eyebrow">Home / Smart Intake and Subject Hub</div>
          <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700 }}>Add a source, then open its subject pipeline</h2>
          <p className="muted" style={{ margin: 0 }}>
            {selected
              ? selected.ready + ' of ' + selected.eligible + ' eligible sources have Markdown for ' + subjectLabel(selected.id) + encryptedNote + '. Every card below is scoped to one subject.'
              : 'Every card below is scoped to one subject. Open a subject card to run its Step 0 to Step 5 pipeline.'}
          </p>
        </div>
      </div>

      <div className="card" style={{ marginBottom: 18, padding: 16 }}>
        <IntakeStages stages={intakeStages} />
        <div style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 12, flexWrap: 'wrap' }}>
          <Sparkles size={16} color="var(--accent-2)" />
          <strong style={{ fontSize: 14 }}>Smart intake</strong>
          <span className="muted" style={{ fontSize: 12 }}>Drop a PDF, or paste text and notes.</span>
          <div style={{ marginLeft: 'auto', display: 'flex', gap: 6 }}>
            <button type="button" className="btn" onClick={() => setMode('pdf')} style={{ padding: '4px 10px', fontSize: 12, background: mode === 'pdf' ? 'var(--accent)' : 'var(--surface-2)', color: mode === 'pdf' ? '#fff' : 'var(--text)' }}>
              <Upload size={12} /> PDF
            </button>
            <button type="button" className="btn" onClick={() => setMode('text')} style={{ padding: '4px 10px', fontSize: 12, background: mode === 'text' ? 'var(--accent)' : 'var(--surface-2)', color: mode === 'text' ? '#fff' : 'var(--text)' }}>
              <FileText size={12} /> Text / notes
            </button>
          </div>
        </div>

        {mode === 'pdf' ? (
          <label
            onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
            onDragLeave={() => setDragging(false)}
            onDrop={(e) => { e.preventDefault(); setDragging(false); pickFile(e.dataTransfer.files && e.dataTransfer.files[0]); }}
            style={{
              display: 'block', padding: '22px 16px', textAlign: 'center', cursor: 'pointer',
              border: '2px dashed ' + (dragging ? 'var(--accent)' : 'var(--border)'),
              borderRadius: 10, background: dragging ? 'var(--surface-2)' : 'transparent',
            }}
          >
            <input type="file" accept=".pdf,.md,.txt" style={{ display: 'none' }} onChange={(e) => pickFile(e.target.files && e.target.files[0])} />
            <Upload size={20} color="var(--muted)" />
            <div style={{ fontSize: 13, marginTop: 6 }}>
              {file ? <strong>{file.name}</strong> : 'Drop a PDF here, or click to choose one'}
            </div>
            <div className="muted" style={{ fontSize: 11, marginTop: 2 }}>
              {file ? Math.max(1, Math.round(file.size / 1024)) + ' KB. Choose another file to replace it.' : 'PDF, Markdown or text up to 100 MB'}
            </div>
          </label>
        ) : (
          <div>
            <input
              className="field"
              value={title}
              onChange={(e) => { setTitle(e.target.value); setSuggestion(null); setDecision(''); }}
              placeholder="Title, for example Narmada basin notes"
              aria-label="Note title"
              style={{ width: '100%', marginBottom: 8 }}
            />
            <textarea
              className="field"
              value={text}
              onChange={(e) => { setText(e.target.value); setSuggestion(null); setDecision(''); }}
              placeholder="Paste notes, headings or exam material here"
              aria-label="Paste notes"
              rows={7}
              style={{ width: '100%', resize: 'vertical', fontFamily: 'inherit' }}
            />
          </div>
        )}

        <div style={{ display: 'flex', gap: 8, marginTop: 12, flexWrap: 'wrap', alignItems: 'center' }}>
          <button type="button" className="btn btn-primary" onClick={suggestSubject} disabled={suggesting}>
            {suggesting ? <Loader2 size={14} className="animate-spin" /> : <Sparkles size={14} />}
            Suggest Subject with AI
          </button>
          {(file || text) && (
            <button type="button" className="btn" onClick={resetIntake} disabled={busy}>
              <X size={13} /> Clear
            </button>
          )}
        </div>
        <p className="muted" style={{ fontSize: 11, margin: '8px 0 0' }}>
          Method disclosure: the suggestion comes from POST /api/intake/suggest-subject, which samples real pages of a PDF server side and asks a free admitted model route. The reply states its own method, model and provider, and falls back to a keyword classifier when no free model is admitted. The suggestion is advisory: you choose where the source is stored.
        </p>

        {legacyOnly && (
          <p className="muted" style={{ fontSize: 11, margin: '6px 0 0' }}>
            This backend answered 404 for /api/intake, so the form fell back to /api/step0/analyze-text and /api/step0/ingest, which use the older fixed subject keys.
          </p>
        )}

        {suggestionError && (
          <div className="alert alert-error" style={{ marginTop: 12 }}>
            <AlertTriangle size={14} /> <span>{suggestionError}</span>
          </div>
        )}

        {suggestion && (
          <div className="card-2" style={{ marginTop: 12 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
              <span className={'badge ' + (suggestedId ? 'badge-ok' : 'badge-warn')}>
                Suggested: {suggestedId ? suggestion.label : 'no subject'}{suggestedId ? ' (' + suggestedId + ')' : ''}
              </span>
              {suggestion.confidence != null && (
                <span className="muted" style={{ fontSize: 12 }}>
                  confidence {Math.round(suggestion.confidence * 100)} percent
                </span>
              )}
              {suggestion.words > 0 && (
                <span className="muted" style={{ fontSize: 12 }}>{suggestion.words} words scanned</span>
              )}
            </div>
            <p style={{ margin: '8px 0 0', fontSize: 12, color: 'var(--muted)' }}>
              Reason: {suggestion.reason || 'the backend returned no reason'}
            </p>
            <p className="muted" style={{ margin: '4px 0 0', fontSize: 11 }}>
              Method: {suggestion.method}
              {suggestion.model ? ' via ' + suggestion.model : ''}
              {suggestion.provider ? ' (' + suggestion.provider + ')' : ''}
            </p>
            {suggestion.topics.length > 0 && (
              <div style={{ display: 'flex', gap: 5, flexWrap: 'wrap', marginTop: 8 }}>
                {suggestion.topics.slice(0, 6).map((topic) => (
                  <span key={topic} className="badge" style={{ fontSize: 10 }}>{topic}</span>
                ))}
              </div>
            )}
            {!suggestedId && (
              <p style={{ margin: '8px 0 0', fontSize: 12, color: 'var(--warn)' }}>
                No subject was returned. Choose an existing subject or create one below.
              </p>
            )}
          </div>
        )}

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 10, marginTop: 14 }}>
          <div className="card-2" style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
            <strong style={{ fontSize: 12 }}>1. Proceed with AI Suggestion</strong>
            <span className="muted" style={{ fontSize: 11 }}>
              {suggestedId ? 'Stores under ' + subjectLabel(suggestedId) + '.' : 'Run the suggestion first.'}
            </span>
            <button
              type="button"
              className="btn btn-primary"
              disabled={!suggestedId || busy || !hasInput}
              onClick={() => submit({ subjectId: suggestedId, label: suggestion?.label || '' })}
              title={hasInput ? 'Store the source under the suggested subject' : 'Add a PDF or paste text first'}
            >
              {busy ? <Loader2 size={13} className="animate-spin" /> : <ArrowRight size={13} />} Accept and store
            </button>
          </div>

          <div className="card-2" style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
            <strong style={{ fontSize: 12 }}>2. Select Existing Subject</strong>
            <select
              className="field"
              value={decision === 'existing' ? chosenId : ''}
              onChange={(e) => { setChosenId(e.target.value); setDecision('existing'); }}
              aria-label="Select existing subject"
            >
              <option value="">-- choose a subject --</option>
              {summaries.map((s) => (
                <option key={s.id} value={s.id}>{s.label}</option>
              ))}
            </select>
            <button
              type="button"
              className="btn"
              disabled={decision !== 'existing' || !chosenId || busy || !hasInput}
              onClick={() => submit({ subjectId: chosenId, label: subjectLabel(chosenId) })}
            >
              Store under {chosenId ? subjectLabel(chosenId) : 'chosen subject'}
            </button>
          </div>

          <div className="card-2" style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
            <strong style={{ fontSize: 12 }}>3. Create New Subject</strong>
            <input
              className="field"
              value={newName}
              onChange={(e) => { setNewName(e.target.value); setDecision('new'); }}
              placeholder="For example MP GK"
              aria-label="New subject name"
            />
            <span className="muted" style={{ fontSize: 11 }}>
              {!newName.trim()
                ? 'Type a name and the registry id is derived from it.'
                : newId
                  ? 'Registry id ' + newId + (newIdIsTaken ? ', already in the registry.' : ', created on first store.')
                  : 'That name produces no valid id. Use letters and digits.'}
            </span>
            <button
              type="button"
              className="btn"
              disabled={!newId || busy || !hasInput}
              onClick={() => submit({ subjectId: newId, label: newName.trim(), create: true })}
            >
              <FolderPlus size={13} /> Create and store
            </button>
          </div>
        </div>

        {!hasInput && (
          <p className="muted" style={{ fontSize: 11, margin: '8px 0 0' }}>
            Add a PDF or paste text before storing; the three buttons above stay disabled until then.
          </p>
        )}

        {error && (
          <div className="alert alert-error" style={{ marginTop: 12 }}>
            <AlertTriangle size={14} /> <span>{error}</span>
          </div>
        )}

        {result && (
          <div className="alert alert-ok" style={{ marginTop: 12, display: 'flex', justifyContent: 'space-between', gap: 10, flexWrap: 'wrap' }}>
            <span style={{ display: 'flex', gap: 8, alignItems: 'flex-start' }}>
              <CheckCircle size={15} />
              <span>
                Stored under {result.label} ({result.subjectId})
                {result.created && result.note ? ', created for ' + result.note : ''}.
                {result.path ? ' Path: ' + result.path + '.' : ''}
                {result.sha256 ? ' sha256 ' + String(result.sha256).slice(0, 12) + '.' : ''}
                {result.legacy ? ' Stored through the legacy /api/step0 route.' : ''}
              </span>
            </span>
            <button type="button" className="btn btn-success" style={{ padding: '4px 10px', fontSize: 12 }} onClick={() => openStepZero(result.subjectId)}>
              Open {result.label} pipeline <ArrowRight size={12} />
            </button>
          </div>
        )}
      </div>

      <div style={{ display: 'flex', alignItems: 'baseline', gap: 8, margin: '0 0 10px', flexWrap: 'wrap' }}>
        <BookOpen size={15} color="var(--accent-2)" />
        <h3 style={{ margin: 0, fontSize: 16, fontWeight: 700 }}>Existing subjects and real progress</h3>
        <span className="muted" style={{ fontSize: 12 }}>
          {populated.length} of {summaries.length} buckets hold sources. Percentages use eligible sources only and never hide encrypted ones.
        </span>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: 12 }}>
        {populated.map(renderCard)}
      </div>

      {unpopulated.length > 0 && (
        <>
          <h4 style={{ margin: '20px 0 10px', fontSize: 13, fontWeight: 700, color: 'var(--muted)' }}>
            Empty buckets: no sources routed yet, shown as zero rather than hidden
          </h4>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: 12 }}>
            {unpopulated.map(renderCard)}
          </div>
        </>
      )}

      <p className="muted" style={{ fontSize: 11, marginTop: 16 }}>
        Strip legend: {STEPS.map((s) => s.short).join(', ')}. Each cell is that subject's own gate from
        GET /api/pipeline/subject-status, which reads the per-subject report ledger: a step turns green only
        when its implementation, testing and validation reports are all PASSED. A dashed cell means no
        per-subject status exists, and nothing is borrowed from another subject.
      </p>
    </section>
  );
}
