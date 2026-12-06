import React, { useState, useEffect, useContext } from 'react';
import {
  RefreshCw, BookCheck, FileText, Download, ArrowRight,
  AlertTriangle, CheckCircle, X, Layers
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';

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
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadState(); }, []);

  const hasDashViolation = bookTitle.includes('\u2014') || bookTitle.includes('\u2013');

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

      {banner && (
        <div className={`alert alert-${banner.type}`} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <span>{banner.text}</span>
          <button type="button" onClick={() => setBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer' }} aria-label="Dismiss">
            <X size={15} />
          </button>
        </div>
      )}

      {/* Controls Row */}
      <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', marginBottom: 16 }}>
        <div className="card" style={{ padding: 16 }}>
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
        </div>

        <div className="card" style={{ padding: 16 }}>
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
                  <a href="/api/reports/html?step=step4" target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: "none" }}>Open Step 4 Allure Report</a>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Validation & Testing summary */}
      {(validation || testing) && (
        <div className="card" style={{ padding: 16, marginBottom: 16 }}>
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
        </div>
      )}

      {/* Sandboxed Book Preview */}
      <div className="card" style={{ padding: 14 }}>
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
      </div>

      {/* Multi-Option SVG & Image Approval */}
      <div className="card" style={{ padding: 16, marginTop: 16 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, flexWrap: 'wrap', gap: 8 }}>
          <h3 style={{ margin: 0, fontSize: 16 }}>Multi-Option SVG &amp; Image Approval</h3>
          <span className={`badge ${visualLoading ? 'badge-accent' : 'badge-ok'}`}>
            {visualLoading ? 'Loading topics...' : Object.keys(visualTopics).length + ' topic(s)'}
          </span>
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
      </div>
    </section>
  );
}
