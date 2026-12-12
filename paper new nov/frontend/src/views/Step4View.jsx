import React, { useState, useEffect, useContext } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  RefreshCw, BookCheck, FileText, Download, ArrowRight,
  AlertTriangle, CheckCircle, X, Layers, Images, Copy, Lock, Unlock, Sparkles, ThumbsUp,
  Sparkle, ShieldAlert, Map, LayoutDashboard
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';
import { stepReportHref } from '../lib/reports.js';
import ChoroplethTimelineMap from '../components/ChoroplethTimelineMap.jsx';
import InteractiveDiagramHost from '../components/InteractiveDiagramHost.jsx';

/* Step tracker: Steps 0-5 pipeline nodes rendered horizontally, wrapping on narrow widths. */
const PIPELINE_STEPS = [0, 1, 2, 3, 4, 5];

const fadeUp = {
  initial: { opacity: 0, y: 10 },
  animate: { opacity: 1, y: 0 },
  transition: { duration: 0.35, ease: 'easeOut' },
};

function PipelineTracker({ pipeline, pipelineRunning }) {
  const stepMap = {};
  for (const s of pipeline?.steps || []) stepMap[s.step] = s;
  const anyRun = !!pipeline;

  return (
    <div
      style={{ display: 'flex', flexWrap: 'wrap', alignItems: 'stretch', gap: 10 }}
      role="list"
      aria-label="Pipeline steps 0 through 5"
    >
      {PIPELINE_STEPS.map((n, i) => {
        const step = stepMap[n];
        const status = pipelineRunning ? 'RUNNING' : step?.status;
        const isOwnerGate = status !== 'PASS' && status !== 'FAIL' && !!step?.gate;
        const tone = status === 'PASS'
          ? { color: 'var(--success)', badge: 'badge-ok', label: 'PASS' }
          : status === 'FAIL'
            ? { color: 'var(--danger)', badge: 'badge-danger', label: 'FAIL' }
            : status === 'RUNNING'
              ? { color: 'var(--accent)', badge: 'badge-accent', label: 'RUNNING' }
              : isOwnerGate
                ? { color: 'var(--warn)', badge: 'badge-warn', label: 'OWNER GATE' }
                : { color: 'var(--muted)', badge: '', label: step ? step.status : 'NOT RUN' };
        const score = typeof step?.score === 'number' ? step.score : null;
        return (
          <React.Fragment key={n}>
            {i > 0 && (
              <div
                aria-hidden="true"
                style={{
                  alignSelf: 'center', width: 18, height: 2, borderRadius: 2,
                  background: 'var(--border)', flex: '0 0 auto',
                }}
              />
            )}
            <motion.div
              role="listitem"
              initial={{ opacity: 0, scale: 0.96 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.3, delay: i * 0.04, ease: 'easeOut' }}
              className="card-2"
              aria-label={`Step ${n}: ${tone.label}${score !== null ? `, score ${score} percent` : ''}`}
              style={{
                flex: '1 1 150px', minWidth: 148, maxWidth: 240, padding: 10,
                border: `1px solid ${status === 'PASS' || status === 'FAIL' || status === 'RUNNING' ? tone.color : 'var(--border)'}`,
                borderRadius: 10, background: 'var(--surface)', display: 'flex', flexDirection: 'column', gap: 6,
              }}
            >
              <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                <span
                  aria-hidden="true"
                  style={{
                    width: 22, height: 22, borderRadius: '50%', flex: '0 0 auto',
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                    background: status === 'PASS' || status === 'FAIL' || status === 'RUNNING' ? tone.color : 'var(--surface-2)',
                    color: status === 'PASS' || status === 'FAIL' || status === 'RUNNING' ? 'var(--surface)' : 'var(--muted)',
                    fontSize: 11, fontWeight: 700,
                  }}
                >
                  {n}
                </span>
                <strong style={{ fontSize: 12 }}>Step {n}</strong>
                {status === 'RUNNING' ? (
                  <motion.span
                    aria-hidden="true"
                    animate={{ opacity: [1, 0.35, 1] }}
                    transition={{ duration: 1.2, repeat: Infinity, repeatDelay: 0.3, ease: 'easeInOut' }}
                    style={{ width: 8, height: 8, borderRadius: '50%', background: 'var(--accent)', marginLeft: 'auto' }}
                  />
                ) : (
                  <span className={`badge ${tone.badge}`} style={{ fontSize: 9, marginLeft: 'auto', padding: '1px 6px' }}>
                    {tone.label}
                  </span>
                )}
              </div>
              <div style={{ display: 'flex', alignItems: 'baseline', gap: 6, fontSize: 11 }}>
                <span className="muted">{anyRun && step ? (score !== null ? `${score}% score` : 'no score yet') : 'awaiting run'}</span>
                {step?.gate && (
                  <span className="muted" style={{ fontSize: 10 }} title="Owner gate, never auto-accepted">
                    <ShieldAlert size={10} style={{ verticalAlign: 'middle' }} /> gate
                  </span>
                )}
              </div>
              {(step?.substeps || []).length > 0 && (
                <div style={{ display: 'flex', gap: 4, flexWrap: 'wrap' }} aria-label={`Step ${n} substeps`}>
                  {step.substeps.map((sub, j) => (
                    <span
                      key={j}
                      className="badge"
                      title={`${sub.substep}: ${sub.status}${typeof sub.score === 'number' && sub.score > 0 ? ` (${sub.score}%)` : ''}`}
                      style={{
                        fontSize: 9, padding: '1px 5px',
                        background: sub.status === 'PASS' ? 'rgba(34,197,94,0.15)' : sub.status === 'FAIL' ? 'rgba(239,68,68,0.15)' : 'var(--surface-2)',
                        color: sub.status === 'PASS' ? 'var(--success)' : sub.status === 'FAIL' ? 'var(--danger)' : 'var(--muted)',
                      }}
                    >
                      {sub.substep}
                    </span>
                  ))}
                </div>
              )}
            </motion.div>
          </React.Fragment>
        );
      })}
    </div>
  );
}

export default function Step4View() {
  const ctx = useContext(ApiContext);
  const setActiveTab = ctx?.setActiveTab;
  const subject = ctx?.selectedSubject || null;

  const [state, setState] = useState(null);
  const [bookTitle, setBookTitle] = useState('MPPSC Comprehensive Study Book');
  const [bookHtml, setBookHtml] = useState('');
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null);

  /* Validation & Testing */
  const [validation, setValidation] = useState(null);
  const [testing, setTesting] = useState(null);
  const [validating, setValidating] = useState(false);
  const [testingStep4, setTestingStep4] = useState(false);

  /* Multi-option SVG / image approval */
  const [visualTopics, setVisualTopics] = useState({});
  const [visualDecisions, setVisualDecisions] = useState({});
  const [topicDraft, setTopicDraft] = useState({}); // topic_id -> {mode, selected_ids, comment}
  const [visualLoading, setVisualLoading] = useState(false);
  const [approvingTopic, setApprovingTopic] = useState(null);

  /* Image Prompt Manager (Step 4) */
  const [ipmOpen, setIpmOpen] = useState(false);
  const [ipmState, setIpmState] = useState(null);
  const [ipmLoading, setIpmLoading] = useState(false);
  const [ipmBusy, setIpmBusy] = useState(null); // prompt id currently acting on
  const [ipmCopied, setIpmCopied] = useState(null); // prompt id showing green tick
  const [ipmGenerating, setIpmGenerating] = useState(null); // prompt id generating
  const [ipmArena, setIpmArena] = useState(null); // arena prompt record
  const [ipmArenaBusy, setIpmArenaBusy] = useState(false);
  const [ipmError, setIpmError] = useState(null);
  const [ipmSaved, setIpmSaved] = useState(false);

  /* Single end-to-end pipeline (Steps 0-5) */
  const [pipeline, setPipeline] = useState(null);
  const [pipelineRunning, setPipelineRunning] = useState(false);

  const loadPipeline = async () => {
    try {
      const res = await api.get('/api/pipeline/latest');
      setPipeline(res && res.status !== 'NO_RUNS' ? res : null);
    } catch { /* pipeline info is optional on this view */ }
  };

  const runPipeline = async () => {
    setPipelineRunning(true);
    setIpmError(null);
    try {
      const res = await api.post('/api/pipeline/run', { subject: subject || 'modern-history' });
      setPipeline(res);
    } catch (e) {
      setIpmError('Pipeline run failed: ' + (e.message || String(e)));
    } finally {
      setPipelineRunning(false);
    }
  };

  const loadImagePrompts = async () => {
    setIpmLoading(true);
    setIpmError(null);
    try {
      const res = await api.get('/api/step4/image-prompts?subject=' + encodeURIComponent(subject || 'default'));
      setIpmState(res);
      setIpmArena(res.arena_prompt || null);
    } catch (e) {
      setIpmError(e.message || String(e));
    } finally {
      setIpmLoading(false);
    }
  };

  const ipmMutate = async (path, body) => {
    setIpmError(null);
    try {
      const res = await api.post(path, body);
      setIpmState(res.state || res);
      setIpmSaved(true);
      setTimeout(() => setIpmSaved(false), 1500);
      return res;
    } catch (e) {
      setIpmError(e.message || String(e));
      throw e;
    }
  };

  const ipmEnsure = async () => {
    const total = ipmState ? (ipmState.batches || []).reduce((n, b) => n + (b.prompts || []).length, 0) : 0;
    if (total >= 100) return;
    const next = Math.min(100, total + 20);
    await ipmMutate('/api/step4/image-prompts', { subject: subject || 'default', count: next });
  };

  const ipmCopy = async (promptId, text) => {
    try {
      await navigator.clipboard.writeText(text || '');
    } catch { /* clipboard may be blocked; still record the copy */ }
    setIpmCopied(promptId);
    setTimeout(() => setIpmCopied((cur) => (cur === promptId ? null : cur)), 2000);
    try {
      await ipmMutate('/api/step4/image-prompts/copy', { subject: subject || 'default', id: promptId });
    } catch { /* non-fatal */ }
  };

  const ipmDone = async (promptId) => {
    setIpmBusy(promptId);
    try {
      await ipmMutate('/api/step4/image-prompts/done', { subject: subject || 'default', id: promptId });
    } catch { /* surfaced via ipmError */ } finally {
      setIpmBusy(null);
    }
  };

  const ipmReject = async (promptId) => {
    setIpmBusy(promptId);
    try {
      await ipmMutate('/api/step4/image-prompts/reject', { subject: subject || 'default', id: promptId });
    } catch { /* surfaced via ipmError */ } finally {
      setIpmBusy(null);
    }
  };

  const ipmSaveText = async (promptId, text, topic) => {
    try {
      await ipmMutate('/api/step4/image-prompts/text', { subject: subject || 'default', id: promptId, text, topic });
    } catch { /* dash violation surfaced via ipmError */ }
  };

  const ipmGenerate = async (promptId, via) => {
    setIpmGenerating(promptId);
    setIpmError(null);
    try {
      await ipmMutate('/api/step4/image-prompts/generate', { subject: subject || 'default', id: promptId, via });
    } catch (e) {
      setIpmError(e.message || String(e));
    } finally {
      setIpmGenerating(null);
    }
  };

  const ipmArenaPrompt = async () => {
    setIpmArenaBusy(true);
    setIpmError(null);
    try {
      const res = await api.post('/api/step4/image-prompts/arena', { subject: subject || 'default' });
      setIpmArena(res.arena_prompt || null);
    } catch (e) {
      setIpmError(e.message || String(e));
    } finally {
      setIpmArenaBusy(false);
    }
  };

  const loadVisualOptions = async () => {
    setVisualLoading(true);
    try {
      const res = await api.get('/api/step4/visual-options');
      setVisualTopics(res.topics || {});
      setVisualDecisions(res.decisions || {});
      // seed drafts from existing decisions
      const drafts = {};
      for (const [topic, decision] of Object.entries(res.decisions || {})) {
        drafts[topic] = {
          mode: decision.mode || 'pick',
          selected_ids: decision.selected_ids || [],
          comment: decision.comment || '',
        };
      }
      setTopicDraft(drafts);
    } catch (e) {
      setBanner({ type: 'error', text: 'Visual options unavailable: ' + (e.message || String(e)) });
    } finally {
      setVisualLoading(false);
    }
  };

  const setDraftField = (topicId, field, value) => {
    const next = { ...topicDraft };
    next[topicId] = { ...(next[topicId] || {}), [field]: value };
    setTopicDraft(next);
  };

  const toggleOption = (topicId, optionId) => {
    const cur = (topicDraft[topicId] && topicDraft[topicId].selected_ids) || [];
    const next = cur.includes(optionId) ? cur.filter((id) => id !== optionId) : [...cur, optionId];
    setDraftField(topicId, 'mode', 'pick');
    setDraftField(topicId, 'selected_ids', next);
  };

  const approveTopic = async (topicId) => {
    const draft = topicDraft[topicId];
    if (!draft) return;
    setApprovingTopic(topicId);
    setBanner(null);
    try {
      const res = await api.post('/api/step4/select-visuals', {
        topic_id: topicId,
        selected_ids: draft.mode === 'keep' ? undefined : draft.selected_ids,
        comment: draft.comment || '',
        mode: draft.mode,
      });
      setBanner({ type: 'ok', text: `Visual decision recorded for ${topicId} (${res.decision.mode}, ${res.decision.selected_ids.length} option(s)).` });
      await loadVisualOptions();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setApprovingTopic(null);
    }
  };

  const loadState = async () => {
    setLoading(true);
    try {
      const st = await api.get('/api/step4/state' + (subject ? '?subject=' + encodeURIComponent(subject) : ''));
      setState(st);
      if (st?.book?.exists) {
        const res = await api.get('/api/step4/book').catch(() => null);
        if (res?.html) setBookHtml(res.html);
      } else {
        setBookHtml('');
      }
      await loadVisualOptions();
      await loadImagePrompts();
      await loadPipeline();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadState(); }, []);

  // Code-point check so the bundle never carries literal en/em dash characters.
  const hasDashViolation = [...bookTitle].some((ch) => ch.codePointAt(0) === 0x2013 || ch.codePointAt(0) === 0x2014);

  const handleAssemble = async () => {
    if (hasDashViolation) {
      setBanner({ type: 'error', text: 'Book title must not contain em-dash or en-dash characters.' });
      return;
    }
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step4/assemble', { book_title: bookTitle.trim() || 'MPPSC Book' });
      setBanner({ type: 'ok', text: `Assembled runtime/step4/book.html (${res.bytes} bytes, sha256 ${res.sha256?.slice(0, 12)}...).` });
      await loadState();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const handlePdfProof = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step4/pdf-proof', {});
      setBanner({ type: 'ok', text: `Generated proof PDF (${res.bytes} bytes).` });
      await loadState();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runValidate = async () => {
    if (!book.exists) return;
    setValidating(true);
    setBanner(null);
    try {
      const report = await api.post('/api/step4/validate', {});
      setValidation(report);
      await loadState();
      setBanner({ type: report.ok ? 'ok' : 'warn', text: `Step 4 validation ${report.ok ? 'passed' : 'failed'} (${report.checks?.length || 0} checks).` });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setValidating(false);
    }
  };

  const runTest = async () => {
    if (!book.exists) return;
    setTestingStep4(true);
    setBanner(null);
    try {
      const report = await api.post('/api/step4/test', {});
      setTesting(report);
      await loadState();
      setBanner({ type: report.ok ? 'ok' : 'warn', text: `Step 4 tests ${report.ok ? 'passed' : 'failed'} (${report.tests?.length || 0} test files).` });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setTestingStep4(false);
    }
  };

  const book = state?.book || {};
  const pdf = state?.pdf || {};
  const chapterCount = state?.chapter_count || 0;

  return (
    <section>
      <StepGateBar step="step4" />
      <div className="page-head">
        <div>
          <div className="eyebrow">Step 4 · Deterministic Book Assembly &amp; PDF Proof</div>
          <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700 }}>Book Assembly &amp; Proof Rendering</h2>
          <p className="muted" style={{ margin: 0 }}>
            Combine Step 3 teaching chapters (excluding exam companion boundary files) into a clean static book HTML and optional WeasyPrint PDF proof.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          <button type="button" className="btn" onClick={() => { setIpmOpen(true); loadImagePrompts(); }} disabled={loading}>
            <Images size={14} /> All Image Prompts
          </button>
          <button type="button" className="btn" onClick={loadState} disabled={loading}>
            <RefreshCw size={14} /> Refresh
          </button>
          {book.exists && (
            <>
              <button type="button" className="btn" onClick={runValidate} disabled={loading || validating}>
                <RefreshCw size={14} /> Validate
              </button>
              <button type="button" className="btn" onClick={runTest} disabled={loading || testingStep4}>
                <CheckCircle size={14} /> Test
              </button>
            </>
          )}
          {book.exists && setActiveTab && (
            <button type="button" className="btn btn-success" onClick={() => setActiveTab('step5')}>
              Proceed to Step 5 <ArrowRight size={14} />
            </button>
          )}
        </div>
      </div>

      <AnimatePresence>
        {banner && (
          <motion.div
            key="banner"
            initial={{ opacity: 0, y: -6 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -6 }}
            transition={{ duration: 0.25, ease: 'easeOut' }}
            className={`alert alert-${banner.type}`}
            style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}
          >
            <span>{banner.text}</span>
            <button type="button" onClick={() => setBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer' }} aria-label="Dismiss">
              <X size={15} />
            </button>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Section: Single End-to-End Pipeline (Steps 0-5) */}
      <motion.div className="card" style={{ padding: 16, marginBottom: 16 }} {...fadeUp}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10, flexWrap: 'wrap', gap: 8 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
            <h3 style={{ margin: 0, fontSize: 16 }}>Single End-to-End Pipeline (Steps 0-5)</h3>
            <span
              className="badge badge-accent"
              title="AI steps use free models only. Deterministic validation and testing checks never call AI."
              style={{ fontSize: 10 }}
            >
              <Sparkle size={10} style={{ verticalAlign: 'middle' }} /> AI: free models only
            </span>
          </div>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
            {pipeline && (
              <span className={`badge ${pipeline.status === 'COMPLETE_PENDING_OWNER_SIGNOFF' ? 'badge-ok' : pipeline.status === 'OWNER_GATE_REQUIRED' ? 'badge-warn' : 'badge-danger'}`}>
                {String(pipeline.status || '').replace(/_/g, ' ')}
              </span>
            )}
            <button type="button" className="btn btn-primary" onClick={runPipeline} disabled={pipelineRunning}>
              <RefreshCw size={13} /> {pipelineRunning ? 'Running pipeline...' : 'Run Pipeline'}
            </button>
          </div>
        </div>
        <p className="muted" style={{ fontSize: 12, marginBottom: 12 }}>
          One pipeline runs every step with per-step sub-steps. A step passes only when its validation and testing both score at least 90 percent. Owner gates (Accept TOC, Final Sign-Off) are never auto-accepted. AI steps use free models only; deterministic checks never call AI.
        </p>
        <PipelineTracker pipeline={pipeline} pipelineRunning={pipelineRunning} />
        {pipeline && (
          <div className="muted" style={{ fontSize: 11, marginTop: 10 }}>
            Run {pipeline.run_id} | subject {pipeline.subject} | finished {pipeline.finished_at}
          </div>
        )}
        {/* Reports quick links: one Allure-style HTML report per step */}
        <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginTop: 12 }} aria-label="Per-step reports">
          <span className="muted" style={{ fontSize: 11, alignSelf: 'center', marginRight: 2 }}>Reports:</span>
          {['step0', 'step1', 'step2', 'step3', 'step4', 'step5'].map((s) => (
            <a
              key={s}
              href={stepReportHref(s, subject)}
              target="_blank"
              rel="noreferrer"
              className="btn"
              style={{ padding: '3px 8px', fontSize: 11, textDecoration: 'none' }}
              aria-label={`Open report for ${s.replace('step', 'Step ')}`}
            >
              {s.replace('step', 'Step ')}
            </a>
          ))}
        </div>
      </motion.div>

      {/* Section: Assembly and PDF proof */}
      <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', marginBottom: 16 }}>
        <motion.div className="card" style={{ padding: 16 }} {...fadeUp}>
          <h3 style={{ marginTop: 0, fontSize: 16 }}><Layers size={15} style={{ verticalAlign: 'middle', marginRight: 6 }} />1. Assemble Book HTML</h3>
          <div className="muted" style={{ fontSize: 12, marginBottom: 10 }}>
            {chapterCount} eligible Step 3 chapter HTML file(s) ready in <code>runtime/step3/chapters</code>.
          </div>
          <div style={{ display: 'grid', gap: 8 }}>
            <label style={{ fontSize: 12 }}>
              Book Title
              <input
                type="text"
                className="field"
                value={bookTitle}
                onChange={(e) => setBookTitle(e.target.value)}
                style={{ width: '100%', marginTop: 4 }}
              />
            </label>
            {hasDashViolation && (
              <div style={{ color: 'var(--danger)', fontSize: 12 }}>
                <AlertTriangle size={12} style={{ verticalAlign: 'middle' }} /> Em-dash and en-dash characters are disallowed; use ASCII hyphens.
              </div>
            )}
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
              <button type="button" className="btn btn-primary" onClick={handleAssemble} disabled={loading || chapterCount === 0 || hasDashViolation}>
                <BookCheck size={14} /> Assemble Book
              </button>
              {book.exists && (
                <a className="btn" href="/api/step4/book?download=1" download="book.html" style={{ textDecoration: 'none' }}>
                  <Download size={14} /> Download HTML
                </a>
              )}
            </div>
          </div>
        </motion.div>

        <motion.div className="card" style={{ padding: 16 }} {...fadeUp}>
          <h3 style={{ marginTop: 0, fontSize: 16 }}><FileText size={15} style={{ verticalAlign: 'middle', marginRight: 6 }} />2. Integrity &amp; Proof PDF</h3>
          {!book.exists ? (
            <p className="muted" style={{ fontSize: 13 }}>Assemble <code>runtime/step4/book.html</code> first to inspect checksums and generate PDF proofs.</p>
          ) : (
            <div style={{ display: 'grid', gap: 8, fontSize: 12 }}>
              <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                <span className="badge badge-ok"><CheckCircle size={11} /> Book Ready ({(book.bytes / 1024).toFixed(1)} KB)</span>
                <span className={`badge ${book.dashes_ok ? 'badge-ok' : 'badge-danger'}`}>
                  {book.dashes_ok ? 'Zero Dash Violation' : 'Dash Violation Detected'}
                </span>
                <span className={`badge ${pdf.engine_available ? 'badge-ok' : 'badge-warn'}`}>
                  {pdf.engine_available ? 'WeasyPrint Installed' : 'WeasyPrint Not Installed'}
                </span>
              </div>
              <div className="muted" style={{ wordBreak: 'break-all' }}>
                SHA-256: <code>{book.sha256}</code>
              </div>
              <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginTop: 4 }}>
                <button type="button" className="btn btn-primary" onClick={handlePdfProof} disabled={loading || !pdf.engine_available} title={!pdf.engine_available ? 'Install weasyprint to enable PDF proof rendering' : 'Render book_proof.pdf'}>
                  Render PDF Proof
                </button>
                {pdf.exists && (
                  <a className="btn btn-success" href="/api/step4/pdf?download=1" download="book_proof.pdf" style={{ textDecoration: 'none' }}>
                    <Download size={14} /> Download Proof PDF ({(pdf.bytes / 1024).toFixed(1)} KB)
                  </a>
                  )}
                  <a href={stepReportHref('step4', subject)} target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: "none" }}>Open Step 4 Allure Report</a>
              </div>
            </div>
          )}
        </motion.div>
      </div>

      {/* Section: Progressive Hydration Visual Hosts (Step 4 rendering demo) */}
      <motion.div className="card" style={{ padding: 16, marginBottom: 16 }} {...fadeUp}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, flexWrap: 'wrap', gap: 8 }}>
          <h3 style={{ margin: 0, fontSize: 16 }}>Progressive Hydration Visual Hosts</h3>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
            <span className="badge badge-accent" style={{ fontSize: 10 }}>
              <Sparkle size={10} /> Static-first, print-safe
            </span>
          </div>
        </div>
        <p className="muted" style={{ fontSize: 12, marginBottom: 14 }}>
          Two hydration hosts are now wired into Step 4 book rendering. They keep a static figure (SVG + .sr-only twin + figcaption.svg-story) as the canonical layer, and add scrubber/step controls as a progressive enhancement hidden in print via <code>.no-print</code> / <code>@media print</code> rules in <code>index.css</code>.
        </p>
        <div style={{ display: 'grid', gap: 16, gridTemplateColumns: 'repeat(auto-fit, minmax(420px, 1fr))' }}>
          {/* ChoroplethTimelineMap demo */}
          <ChoroplethTimelineMap
            title="Madhya Pradesh District Reorganisation Timeline (1956-2023)"
            caption="District count evolution across 10 divisions. Interactive scrubber is a progressive enhancement; print shows static final frame with full .sr-only text twin."
            spec={{
              tier: 'data_bound_map',
              title: 'Madhya Pradesh District Reorganisation Timeline (1956-2023)',
              caption: 'District count evolution across 10 divisions. Interactive scrubber is a progressive enhancement; print shows static final frame with full .sr-only text twin.',
              text_twin: '1956: MP formed with 43 districts. 1972: Bhopal, Rajnandgaon added (45). 1998: 16 districts added (61). 2000: Chhattisgarh carved out (45). 2003: Ashoknagar, Anuppur, Burhanpur (48). 2008: Alirajpur, Singrauli (50). 2013: Agar Malwa (51). 2018: Niwari (52). 2023: Mauganj, Maihar, Pandhurna (55).',
              frames: [
                { label: '1956 Formation', year: 1956, regions: [
                  { name: 'MP (1956)', value: 43, fill: '#4f46e5' },
                  { name: '43 Districts', value: 43, fill: '#6366f1' },
                ]},
                { label: '1972 Bhopal/Rajnandgaon', year: 1972, regions: [
                  { name: 'Bhopal', value: 1, fill: '#8b5cf6' },
                  { name: 'Rajnandgaon', value: 1, fill: '#a855f7' },
                  { name: 'Total', value: 45, fill: '#4f46e5' },
                ]},
                { label: '1998 Singhdeo/Dubey', year: 1998, regions: [
                  { name: 'New Districts', value: 16, fill: '#ec4899' },
                  { name: 'Total', value: 61, fill: '#4f46e5' },
                ]},
                { label: '2000 Chhattisgarh Carve-out', year: 2000, regions: [
                  { name: 'Chhattisgarh', value: 16, fill: '#ef4444' },
                  { name: 'MP Remaining', value: 45, fill: '#4f46e5' },
                ]},
                { label: '2003 Three New', year: 2003, regions: [
                  { name: 'Ashoknagar', value: 1, fill: '#f97316' },
                  { name: 'Anuppur', value: 1, fill: '#fb923c' },
                  { name: 'Burhanpur', value: 1, fill: '#fdba74' },
                  { name: 'Total', value: 48, fill: '#4f46e5' },
                ]},
                { label: '2008 Two New', year: 2008, regions: [
                  { name: 'Alirajpur', value: 1, fill: '#14b8a6' },
                  { name: 'Singrauli', value: 1, fill: '#0d9488' },
                  { name: 'Total', value: 50, fill: '#4f46e5' },
                ]},
                { label: '2013 Agar Malwa', year: 2013, regions: [
                  { name: 'Agar Malwa', value: 1, fill: '#22c55e' },
                  { name: 'Total', value: 51, fill: '#4f46e5' },
                ]},
                { label: '2018 Niwari', year: 2018, regions: [
                  { name: 'Niwari', value: 1, fill: '#eab308' },
                  { name: 'Total', value: 52, fill: '#4f46e5' },
                ]},
                { label: '2023 Three New', year: 2023, regions: [
                  { name: 'Mauganj', value: 1, fill: '#06b6d4' },
                  { name: 'Maihar', value: 1, fill: '#0891b2' },
                  { name: 'Pandhurna', value: 1, fill: '#0e7490' },
                  { name: 'Total', value: 55, fill: '#4f46e5' },
                ]},
              ],
            }}
          />

          {/* InteractiveDiagramHost demo */}
          <InteractiveDiagramHost
            title="KBLP Hydrological Flow: Ken to Betwa Basin Transfer"
            caption="Step-through diagram of the Ken-Betwa Link Project. Static schematic shown first; step controls are a progressive enhancement hidden in print."
            spec={{
              tier: 'interactive_spec',
              title: 'KBLP Hydrological Flow: Ken to Betwa Basin Transfer',
              caption: 'Step-through diagram of the Ken-Betwa Link Project. Static schematic shown first; step controls are a progressive enhancement hidden in print.',
              text_twin: 'Nodes: Ken Basin (surplus), Daudhan Dam, Link Canal (216.465 km), Barua Sagar, Betwa Basin (deficit). Connections: Ken Basin to Daudhan Dam, Daudhan Dam to Link Canal, Link Canal to Barua Sagar, Barua Sagar to Betwa Basin. Walkthrough: Step 1 - Ken basin monsoon surplus identified. Step 2 - Daudhan Dam (96.7 m) regulates flow. Step 3 - Link canal transfers surplus across inter-basin divide. Step 4 - Barua Sagar near Jhansi receives flow. Step 5 - Betwa basin deficit relieved via integrated sub-projects.',
              nodes: [
                { id: 'ken', label: 'Ken Basin\n(Surplus)', x: 80, y: 100 },
                { id: 'dam', label: 'Daudhan Dam\n(96.7 m)', x: 260, y: 100 },
                { id: 'canal', label: 'Link Canal\n(216.5 km)', x: 440, y: 100 },
                { id: 'barua', label: 'Barua Sagar\n(near Jhansi)', x: 620, y: 100 },
                { id: 'betwa', label: 'Betwa Basin\n(Deficit)', x: 800, y: 100 },
              ],
              edges: [
                { from: 'ken', to: 'dam', label: 'Regulated' },
                { from: 'dam', to: 'canal', label: 'Transfers' },
                { from: 'canal', to: 'barua', label: 'Flows to' },
                { from: 'barua', to: 'betwa', label: 'Relieves' },
              ],
              steps: [
                { id: 's1', title: 'Monsoon Surplus Identification', body: 'Hydrological balance studies identify the Ken basin as water-surplus during monsoon peaks over the Bundelkhand crystalline plateau.', highlight: ['ken'] },
                { id: 's2', title: 'Daudhan Dam Regulation', body: 'The 96.7-meter-high composite dam on the Ken River in Panna/Chhatarpur regulates monsoon flows and generates hydropower.', highlight: ['dam'] },
                { id: 's3', title: 'Inter-Basin Transfer', body: 'The 216.465 km link canal transfers surplus water across the inter-basin divide from Daudhan toward the Betwa system.', highlight: ['canal'] },
                { id: 's4', title: 'Barua Sagar Confluence', body: 'Water reaches Barua Sagar near Jhansi, entering the Betwa system through the engineered confluence.', highlight: ['barua'] },
                { id: 's5', title: 'Betwa Basin Relief', body: 'Integrated sub-projects (Lower Orr, Kotha Barrage, Bina Complex) plus pressurized micro-irrigation reduce conveyance losses 30-50%.', highlight: ['betwa'] },
              ],
            }}
          />
        </div>
      </motion.div>

      {/* Section: Validation & Testing summary */}
      {(validation || testing) && (
        <motion.div className="card" style={{ padding: 16, marginBottom: 16 }} {...fadeUp}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, gap: 8 }}>
            <h3 style={{ margin: 0, fontSize: 15 }}>Validation &amp; Testing Report</h3>
            <span className={`badge ${(validation?.ok && testing?.ok) ? 'badge-ok' : 'badge-warn'}`}>
              {(validation?.ok ? 'Validation Passed' : 'Validation Failed')} &middot; {(testing?.ok ? 'Tests Passed' : 'Tests Failed')}
            </span>
          </div>
          {validation && (
            <div style={{ marginBottom: 12, padding: 12, background: 'var(--surface-2)', borderRadius: 8, border: '1px solid var(--border)' }}>
              <div style={{ fontWeight: 600, marginBottom: 8 }}>Validation Results ({validation.checks?.length || 0} checks)</div>
              <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))' }}>
                {validation.checks?.map((check, i) => (
                  <div key={i} className="card-2" style={{ padding: 8, fontSize: 12, borderLeft: `4px solid ${check.ok ? 'var(--success)' : 'var(--danger)'}` }}>
                    <div style={{ fontWeight: 600, fontSize: 11, textTransform: 'uppercase' }}>{check.check}</div>
                    <div style={{ fontSize: 11, marginTop: 2 }}>{check.detail}</div>
                  </div>
                ))}
              </div>
            </div>
          )}
          {testing && (
            <div style={{ padding: 12, background: 'var(--surface-2)', borderRadius: 8, border: '1px solid var(--border)' }}>
              <div style={{ fontWeight: 600, marginBottom: 8 }}>Test Results ({testing.tests?.length || 0} test files)</div>
              <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))' }}>
                {testing.tests?.map((test, i) => (
                  <div key={i} className="card-2" style={{ padding: 8, fontSize: 12, borderLeft: `4px solid ${test.ok ? 'var(--success)' : 'var(--danger)'}` }}>
                    <div style={{ fontWeight: 600, fontSize: 11 }}>{test.file}</div>
                    <div style={{ fontSize: 11, marginTop: 2, color: test.ok ? 'var(--success)' : 'var(--danger)' }}>
                      {test.ok ? 'PASSED' : `FAILED: ${test.error || test.stderr?.slice(0, 100) || 'unknown error'}`}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </motion.div>
      )}

      {/* Section: Visuals and images (approval grid + prompts drawer trigger) */}
      <motion.div className="card" style={{ padding: 16, marginBottom: 16 }} {...fadeUp}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, flexWrap: 'wrap', gap: 8 }}>
          <h3 style={{ margin: 0, fontSize: 16 }}>Multi-Option SVG &amp; Image Approval</h3>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
            <span className={`badge ${visualLoading ? 'badge-accent' : 'badge-ok'}`}>
              {visualLoading ? 'Loading topics...' : Object.keys(visualTopics).length + ' topic(s)'}
            </span>
            <button type="button" className="btn" onClick={() => { setIpmOpen(true); loadImagePrompts(); }} aria-label="Open all image prompts drawer">
              <Images size={14} /> All Image Prompts
            </button>
          </div>
        </div>
        <p className="muted" style={{ fontSize: 12, marginBottom: 10 }}>
          For each topic: pick one option, keep all options, or add a comment to revise. Decisions are persisted to runtime/step4/visual_decisions.json.
        </p>
        {Object.keys(visualTopics).length === 0 ? (
          <p className="muted" style={{ fontSize: 13 }}>No visual topics found. Generate Step 3 chapters first; topics come from chapter names.</p>
        ) : (
          <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'repeat(auto-fill, minmax(340px, 1fr))' }}>
            {Object.entries(visualTopics).map(([topicId, options]) => {
              const decision = visualDecisions[topicId];
              const draft = topicDraft[topicId] || { mode: 'pick', selected_ids: [], comment: '' };
              const isImage = (kind) => kind === 'image';
              return (
                <div key={topicId} className="card" style={{ padding: 12, fontSize: 12 }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 8 }}>
                    <div style={{ fontWeight: 700 }}>{topicId}</div>
                    {decision && (
                      <span className={`badge ${decision.mode === 'keep' ? 'badge-ok' : decision.mode === 'revise' ? 'badge-warn' : 'badge-accent'}`}>
                        Approved: {decision.mode}
                      </span>
                    )}
                  </div>
                  <div style={{ display: 'grid', gap: 8, gridTemplateColumns: '1fr 1fr', marginBottom: 8 }}>
                    {options.map((opt) => {
                      const selected = draft.selected_ids.includes(opt.id);
                      return (
                        <div
                          key={opt.id}
                          className="card-2"
                          style={{
                            padding: 8,
                            border: `1px solid ${selected ? 'var(--accent)' : 'var(--border)'}`,
                            background: selected ? 'rgba(99,102,241,0.1)' : 'var(--surface-2)',
                            display: 'flex',
                            flexDirection: 'column',
                            gap: 6,
                          }}
                        >
                          <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
                            <input
                              type="radio"
                              name={`opt-${topicId}`}
                              checked={selected}
                              onChange={() => toggleOption(topicId, opt.id)}
                              disabled={draft.mode === 'keep'}
                            />
                            <span style={{ fontWeight: 600, fontSize: 12 }}>{opt.title}</span>
                            <span className={`badge`} style={{ fontSize: 10, marginLeft: 'auto' }}>{opt.kind}</span>
                          </div>
                          <div style={{ height: 90, border: '1px dashed var(--border)', borderRadius: 6, display: 'flex', alignItems: 'center', justifyContent: 'center', overflow: 'hidden', background: 'var(--surface)' }}>
                            {isImage(opt.kind) ? (
                              <img
                                src={opt.src}
                                alt={opt.title}
                                style={{ maxWidth: '100%', maxHeight: '100%', display: 'block' }}
                              />
                            ) : (
                              <div style={{ fontSize: 11, color: 'var(--muted)', textAlign: 'center', padding: 6 }}>
                                {opt.kind === 'svg' ? 'SVG preview (inline render)' : 'Visual preview'}
                                <div style={{ fontSize: 10, marginTop: 4 }}>{opt.src}</div>
                              </div>
                            )}
                          </div>
                          <div className="muted" style={{ fontSize: 10, lineHeight: 1.3 }}>{opt.caption || ''}</div>
                          <div className="muted" style={{ fontSize: 9, fontStyle: 'italic' }}>{opt.note || ''}</div>
                        </div>
                      );
                    })}
                  </div>
                  <div style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 8, flexWrap: 'wrap' }}>
                    <label style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, cursor: 'pointer' }}>
                      <input type="checkbox" checked={draft.mode === 'keep'} onChange={() => setDraftField(topicId, 'mode', draft.mode === 'keep' ? 'pick' : 'keep')} />
                      Keep all options
                    </label>
                    {decision && (
                      <span className="muted" style={{ fontSize: 11 }}>{decision.selected_ids.length} option(s) selected &middot; {decision.decided_at}</span>
                    )}
                  </div>
                  <label style={{ display: 'block', fontSize: 12, marginBottom: 4, fontWeight: 600 }}>Comment (to revise)</label>
                  <textarea
                    className="field"
                    rows={2}
                    value={draft.comment || ''}
                    onChange={(e) => setDraftField(topicId, 'comment', e.target.value)}
                    placeholder="Comment to revise these visuals..."
                    style={{ width: '100%', fontSize: 12, marginBottom: 6 }}
                  />
                  <button
                    type="button"
                    className="btn btn-primary"
                    onClick={() => approveTopic(topicId)}
                    disabled={approvingTopic === topicId || visualLoading}
                  >
                    {approvingTopic === topicId ? 'Saving...' : 'Approve Selection'}
                  </button>
                </div>
              );
            })}
          </div>
        )}
      </motion.div>

      {/* Section: Sandboxed book preview */}
      <motion.div className="card" style={{ padding: 14 }} {...fadeUp}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
          <strong>Assembled Book Preview</strong>
          {book.exists && (
            <a className="btn" style={{ padding: '4px 10px', fontSize: 12, textDecoration: 'none' }} href="/api/step4/book?raw=1" target="_blank" rel="noreferrer">
              Open Static Tab
            </a>
          )}
        </div>
        {!bookHtml ? (
          <div className="muted" style={{ padding: 40, textAlign: 'center', border: '1px dashed var(--border)', borderRadius: 8 }}>
            No assembled book HTML yet. Generate Step 3 chapters and click "Assemble Book" above.
          </div>
        ) : (
          <iframe
            title="Assembled Book Preview"
            sandbox=""
            srcDoc={bookHtml}
            style={{ width: '100%', height: 540, border: '1px solid var(--border)', borderRadius: 8, background: 'var(--surface)' }}
          />
        )}
      </motion.div>

      {/* All Image Prompts drawer */}
      <AnimatePresence>
        {ipmOpen && (
          <motion.div
            key="ipm-drawer"
            role="dialog"
            aria-label="All Image Prompts"
            aria-modal="true"
            initial={{ x: '100%' }}
            animate={{ x: 0 }}
            exit={{ x: '100%' }}
            transition={{ duration: 0.28, ease: 'easeOut' }}
            style={{
              position: 'fixed', top: 0, right: 0, bottom: 0, width: 'min(560px, 96vw)',
              background: 'var(--surface)', borderLeft: '1px solid var(--border)',
              boxShadow: '-8px 0 24px rgba(0,0,0,0.25)', zIndex: 60,
              display: 'flex', flexDirection: 'column', padding: 16, gap: 12, overflowY: 'auto',
            }}
          >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <strong style={{ fontSize: 16 }}><Images size={15} style={{ verticalAlign: 'middle', marginRight: 6 }} />All Image Prompts</strong>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
              {ipmSaved && <span className="badge badge-ok">Saved</span>}
              <button type="button" className="btn" onClick={() => setIpmOpen(false)} aria-label="Close image prompts drawer"><X size={14} /></button>
            </div>
          </div>
          <div className="muted" style={{ fontSize: 12 }}>
            Batches of up to 20 prompts each, maximum 100 per step. Every change saves automatically to runtime/step4/image_prompts.json.
          </div>
          {ipmError && <div className="alert alert-error" style={{ fontSize: 12 }}>{ipmError}</div>}

          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
            <button type="button" className="btn btn-primary" onClick={ipmEnsure} disabled={ipmLoading || (ipmState?.batches || []).reduce((n, b) => n + (b.prompts || []).length, 0) >= 100}>
              <Images size={13} /> Add 20 Prompts
            </button>
            <button type="button" className="btn" onClick={ipmArenaPrompt} disabled={ipmArenaBusy}>
              <Sparkles size={13} /> {ipmArenaBusy ? 'Building...' : 'Dynamic Arena / Flow Prompt'}
            </button>
          </div>

          {ipmArena && (
            <div className="card" style={{ padding: 12 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                <strong style={{ fontSize: 13 }}>Arena prompt ({ipmArena.targets?.length || 0} rejected/missing image(s))</strong>
                <button
                  type="button"
                  className="btn"
                  style={{ padding: '3px 8px', fontSize: 11 }}
                  onClick={async () => {
                    try { await navigator.clipboard.writeText(ipmArena.text || ''); } catch { /* ignore */ }
                    setIpmCopied('arena');
                    setTimeout(() => setIpmCopied((cur) => (cur === 'arena' ? null : cur)), 2000);
                  }}
                >
                  {ipmCopied === 'arena' ? <><CheckCircle size={12} color="var(--success)" /> Copied</> : <><Copy size={12} /> Copy</>}
                </button>
              </div>
              <textarea className="field" rows={8} readOnly value={ipmArena.text || ''} style={{ width: '100%', fontSize: 11 }} />
              <div className="muted" style={{ fontSize: 10, marginTop: 4 }}>Generated {ipmArena.generated_at}. Covers camera angle, Indian-style anime for persons, clearest info layout, paired inline SVG plus sr-only context.</div>
            </div>
          )}

          {ipmLoading && <div className="muted" style={{ fontSize: 12 }}>Loading prompts...</div>}
          {!ipmLoading && (ipmState?.batches || []).length === 0 && (
            <div className="muted" style={{ fontSize: 13, padding: 20, textAlign: 'center', border: '1px dashed var(--border)', borderRadius: 8 }}>
              No prompts yet. Click "Add 20 Prompts" to create the first batch.
            </div>
          )}

          {(ipmState?.batches || []).map((batch) => (
            <div key={batch.batch} className="card" style={{ padding: 12 }}>
              <div style={{ fontWeight: 700, fontSize: 13, marginBottom: 8 }}>Batch {batch.batch}</div>
              <div style={{ display: 'grid', gap: 8 }}>
                {(batch.prompts || []).map((prompt, idx) => {
                  const locked = prompt.locked_next && idx > 0;
                  const isCopied = ipmCopied === prompt.id;
                  return (
                    <div key={prompt.id} className="card-2" style={{ padding: 10, fontSize: 12, opacity: locked ? 0.55 : 1, border: `1px solid ${prompt.status === 'done' ? 'var(--success)' : prompt.status === 'rejected' ? 'var(--danger)' : 'var(--border)'}` }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 6, flexWrap: 'wrap' }}>
                        <span style={{ fontWeight: 600 }}>#{idx + 1}</span>
                        <span className={`badge ${prompt.status === 'done' ? 'badge-ok' : prompt.status === 'rejected' ? 'badge-danger' : prompt.status === 'copied' ? 'badge-accent' : ''}`}>{prompt.status}</span>
                        {locked && <span className="muted" style={{ fontSize: 10 }}><Lock size={10} /> locked until previous prompt is done</span>}
                        {prompt.generated_via && <span className="badge" style={{ fontSize: 10 }}>via {prompt.generated_via}</span>}
                      </div>
                      <textarea
                        className="field"
                        rows={2}
                        value={prompt.text || ''}
                        placeholder="Prompt text for this illustration..."
                        disabled={locked}
                        onChange={(e) => {
                          const next = { ...ipmState };
                          const batches = next.batches.map((b) => b.batch === batch.batch ? { ...b, prompts: b.prompts.map((p) => p.id === prompt.id ? { ...p, text: e.target.value } : p) } : b);
                          setIpmState({ ...next, batches });
                        }}
                        onBlur={(e) => ipmSaveText(prompt.id, e.target.value, prompt.topic)}
                        style={{ width: '100%', fontSize: 11, marginBottom: 6 }}
                      />
                      <input
                        className="field"
                        type="text"
                        value={prompt.topic || ''}
                        placeholder="Topic (optional)"
                        disabled={locked}
                        onChange={(e) => {
                          const next = { ...ipmState };
                          const batches = next.batches.map((b) => b.batch === batch.batch ? { ...b, prompts: b.prompts.map((p) => p.id === prompt.id ? { ...p, topic: e.target.value } : p) } : b);
                          setIpmState({ ...next, batches });
                        }}
                        onBlur={(e) => ipmSaveText(prompt.id, prompt.text, e.target.value)}
                        style={{ width: '100%', fontSize: 11, marginBottom: 6 }}
                      />
                      <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                        <button type="button" className="btn" disabled={locked} onClick={() => ipmCopy(prompt.id, prompt.text)} style={{ fontSize: 11, padding: '3px 8px' }}>
                          {isCopied ? <><CheckCircle size={12} color="var(--success)" /> Copied</> : <><Copy size={12} /> Copy</>}
                        </button>
                        <button type="button" className="btn btn-success" disabled={locked || prompt.status === 'done' || ipmBusy === prompt.id} onClick={() => ipmDone(prompt.id)} style={{ fontSize: 11, padding: '3px 8px' }}>
                          <ThumbsUp size={12} /> Done / Attach Image
                        </button>
                        <button type="button" className="btn" disabled={locked || ipmGenerating === prompt.id} onClick={() => ipmGenerate(prompt.id, 'perchance')} style={{ fontSize: 11, padding: '3px 8px' }} title="Generate via Perchance (Playwright Edge)">
                          {ipmGenerating === prompt.id ? 'Generating...' : 'Perchance'}
                        </button>
                        <button type="button" className="btn" disabled={locked || ipmGenerating === prompt.id} onClick={() => ipmGenerate(prompt.id, 'cloudflare')} style={{ fontSize: 11, padding: '3px 8px' }} title="Generate via Cloudflare Workers AI">
                          Cloudflare
                        </button>
                        <button type="button" className="btn" disabled={locked || prompt.status === 'rejected' || ipmBusy === prompt.id} onClick={() => ipmReject(prompt.id)} style={{ fontSize: 11, padding: '3px 8px' }} title="Reject: feeds the Dynamic Arena prompt">
                          Reject
                        </button>
                      </div>
                      {prompt.image_path && (
                        <div className="muted" style={{ fontSize: 10, marginTop: 6, wordBreak: 'break-all' }}>
                          <Unlock size={10} /> {prompt.image_path}{prompt.provenance?.style_applied ? ` (${prompt.provenance.style_applied})` : ''}
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          ))}
          </motion.div>
        )}
      </AnimatePresence>
    </section>
  );
}
