import React, { useState, useEffect, useContext } from 'react';
import {
  RefreshCw, PenTool, CheckCircle, AlertTriangle, Download,
  ArrowRight, Play, ShieldCheck, X, FileCode, Zap, Edit2, RotateCcw
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';
import { stepReportHref } from '../lib/reports.js';

const EXTENDED_SCOPE = [
  {
    title: '2020-2024 + Post-2024 Current Affairs',
    detail: 'Include 2020-2024 basic current affairs and post-2024-to-today comprehensive current affairs.',
  },
  {
    title: 'MP Facts and MP Current Affairs',
    detail: 'Include MP-related facts and MP current affairs wherever chapter context requires local grounding.',
  },
  {
    title: 'SVG & 6-Part Image Blueprints',
    detail: 'Design Step 3 SVG and 6-part image blueprints cleanly separated from core chapter text.',
  },
  {
    title: 'Section 10 Exam Companion Boundary',
    detail: 'Strictly isolate .exam-companion-boundary / .exam_companion.html from core chapter teaching HTML.',
  },
];

export default function Step3View() {
  const ctx = useContext(ApiContext);
  const setActiveTab = ctx?.setActiveTab;

  const [state, setState] = useState(null);
  const [selectedBook, setSelectedBook] = useState('');
  const [customMode, setCustomMode] = useState(false);
  const [customJson, setCustomJson] = useState(
    JSON.stringify({
      chapter_id: 'ch01_sample',
      title: 'Sample Chapter: MP Heritage',
      summary: 'Teaching chapter overview for Madhya Pradesh culture and history.',
      sections: [
        { type: 'text', title: 'Core Context', content: 'Sanchi and Khajuraho in Madhya Pradesh represent UNESCO heritage traditions.' },
        { type: 'story', title: 'Teaching Narrative', content: 'Follow factual progression across Mauryan and Chandela periods.' },
      ],
      exam_companion: { notes: ['Verify prelims dates against primary source tables.'] },
    }, null, 2)
  );

  const [selectedChapter, setSelectedChapter] = useState('');
  const [previewHtml, setPreviewHtml] = useState('');
  const [previewBytes, setPreviewBytes] = useState(0);
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null);

  /* AI Status & Critique */
  const [aiStatus, setAiStatus] = useState({ configured: false, models: [] });
  const [critique, setCritique] = useState(null);
  const [critiquing, setCritiquing] = useState(false);

  /* AI Proposal Actions */
  const [aiActionLoading, setAiActionLoading] = useState(false);
  const [aiActionBanner, setAiActionBanner] = useState(null);

  /* Revision rounds (Round 1..4) */
  const [revisions, setRevisions] = useState(null);
  const [ownerComment, setOwnerComment] = useState('');
  const [revisionRound, setRevisionRound] = useState(1);
  const [submitting, setSubmitting] = useState(false);

  const loadRevisions = async (name) => {
    if (!name) return;
    try {
      const res = await api.get(`/api/step3/revise?name=${encodeURIComponent(name)}`);
      setRevisions(res.revisions || null);
    } catch (e) {
      setRevisions(null);
    }
  };

  const parseRevisionChapterData = async () => {
    if (customMode) {
      try { return JSON.parse(customJson); } catch { return null; }
    }
    // Strip .html from chapter_id and preserve existing sections when revising.
    const chapter_id = selectedChapter.replace(/\.html$/, '');
    const existing = await loadExistingChapterSections(chapter_id);
    return {
      chapter_id,
      title: selectedChapter.replace(/\.html$/, ''),
      sections: existing || [],
    };
  };

  const loadExistingChapterSections = async (chapter_id) => {
    try {
      const res = await api.get(`/api/step3/chapter?name=${encodeURIComponent(chapter_id)}.html`);
      const html = res.html || '';
      if (!html) return [];
      // Extract section contents from rendered HTML for round-trip revision.
      const doc = new DOMParser().parseFromString(html, 'text/html');
      const sections = [];
      doc.querySelectorAll('.chapter-section, .sec-current-affairs-2020-2024, .sec-current-affairs-post-2024').forEach((el) => {
        const titleEl = el.querySelector('h3, h4');
        const content = el.textContent.trim();
        if (content) {
          sections.push({ type: 'text', title: titleEl ? titleEl.textContent.trim() : 'Section', content });
        }
      });
      // Also grab history_connect
      doc.querySelectorAll('.history-connect, .mp-history-connect').forEach((el) => {
        const content = el.textContent.trim();
        if (content) sections.push({ type: 'history_connect', title: 'Madhya Pradesh History Connect', content });
      });
      return sections.length ? sections : null;
    } catch {
      return null;
    }
  };


  const submitRevision = async () => {
    if (!selectedChapter) {
      setBanner({ type: 'warn', text: 'Select or generate a chapter first.' });
      return;
    }
    const chapter_data = await parseRevisionChapterData();
    if (!chapter_data) {
      setBanner({ type: 'error', text: 'Invalid custom chapter JSON.' });
      return;
    }
    setSubmitting(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step3/revise', {
        name: selectedChapter,
        chapter_data,
        owner_comment: ownerComment.trim(),
        round: revisionRound,
        status: 'draft',
      });
      setBanner({ type: 'ok', text: `Revision ${res.revision.round} (${res.revision.label}) recorded. Checkers ${res.revision.checker_results.ok ? 'passed' : 'held'}.` });
      await loadRevisions(selectedChapter);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setSubmitting(false);
    }
  };

  const loadState = async () => {
    setLoading(true);
    try {
      const [st, ai] = await Promise.all([
        api.get('/api/step3/state'),
        api.get('/api/ai/status').catch(() => ({ configured: false, models: [] })),
      ]);
      setState(st);
      setAiStatus(ai);
      const ready = st?.step2_ready_books || [];
      if (ready.length && !selectedBook) setSelectedBook(ready[0]);
      const chaps = st?.chapters || [];
      if (chaps.length && !selectedChapter) setSelectedChapter(chaps[0].name);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadState(); }, []);

  useEffect(() => {
    if (!selectedChapter) {
      setPreviewHtml('');
      setPreviewBytes(0);
      return;
    }
    api.get(`/api/step3/chapter?name=${encodeURIComponent(selectedChapter)}`)
      .then((res) => {
        setPreviewHtml(res.html || '');
        setPreviewBytes(res.bytes || 0);
      })
      .catch(() => {
        setPreviewHtml('');
        setPreviewBytes(0);
      });
    loadRevisions(selectedChapter);
  }, [selectedChapter]);

  const handleGenerate = async () => {
    setLoading(true);
    setBanner(null);
    try {
      let payload;
      if (customMode) {
        let parsed;
        try {
          parsed = JSON.parse(customJson);
        } catch (err) {
          setBanner({ type: 'error', text: 'Invalid JSON in custom chapter_data: ' + err.message });
          setLoading(false);
          return;
        }
        payload = { chapter_data: parsed, include_ai: aiStatus.configured };
      } else {
        if (!selectedBook) {
          setBanner({ type: 'warn', text: 'Select a Step-2 built book or switch to Custom JSON.' });
          setLoading(false);
          return;
        }
        payload = { book_id: selectedBook, include_ai: aiStatus.configured };
      }
      const res = await api.post('/api/step3/generate', payload);
      const names = res.generated || [];
      setBanner({ type: 'ok', text: `Generated ${names.length} file(s): ${names.join(', ')}` });
      await loadState();
      if (names.length) setSelectedChapter(names[0]);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const handleRunCheckers = async (chapterName = null) => {
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step3/check', chapterName ? { name: chapterName } : {});
      setBanner({
        type: res.ok ? 'ok' : 'warn',
        text: res.ok
          ? 'All Step 3 quality checkers passed!'
          : 'Step 3 checkers completed with held/failed items. Inspect checklist below.',
      });
      await loadState();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runAiAction = async (action) => {
    if (!selectedChapter) {
      setAiActionBanner({ type: 'warn', text: 'Select or generate a chapter first.' });
      return;
    }
    if (!aiStatus.configured || !aiStatus.models?.length) {
      setAiActionBanner({ type: 'error', text: 'AI vault not configured or no free models available.' });
      return;
    }
    const chapter_id = selectedChapter.replace(/\.html$/, '');
    const confirmMsg = {
      approve_ai_proposal: `Accept the AI proposal for "${chapter_id}" and record it as the canonical draft?`,
      edit_spec: `Apply an AI-guided spec edit to "${chapter_id}" and persist the revised chapter?`,
      reideate: `Re-ideate the chapter structure for "${chapter_id}" from the step-2 placements? This will overwrite the current draft.`,
    }[action];
    if (!window.confirm(confirmMsg)) return;

    setAiActionLoading(true);
    setAiActionBanner(null);
    try {
      const res = await api.post('/api/step3/ai-action', { action, chapter_id });
      setAiActionBanner({
        type: res.ok ? 'ok' : 'warn',
        text: res.message || `AI action "${action}" completed.`,
      });
      await loadState();
      if (res.generated?.length) setSelectedChapter(res.generated[0]);
    } catch (e) {
      setAiActionBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setAiActionLoading(false);
    }
  };

  const runCritique = async () => {
    if (!selectedChapter) {
      setBanner({ type: 'warn', text: 'Select or generate a chapter first.' });
      return;
    }
    if (!aiStatus.configured || !aiStatus.models?.length) {
      setBanner({ type: 'error', text: 'AI vault not configured or no free models available.' });
      return;
    }
    setCritiquing(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step3/critique', { chapter_data: { chapter_id: selectedChapter.replace(/\.html$/, '') } });
      setCritique(res.critique_result);
      setBanner({
        type: res.critique_result?.status === 'ok' ? 'ok' : 'warn',
        text: res.critique_result?.critique?.ok ? 'Critique passed' : 'Critique found issues',
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setCritiquing(false);
    }
  };

  const chapters = state?.chapters || [];
  const step2ReadyBooks = state?.step2_ready_books || [];
  const checkerResults = state?.checker_results;
  const checkersList = checkerResults?.checkers || [];

  return (
    <section>
      <StepGateBar step="step3" />
      <div className="page-head">
        <div>
          <div className="eyebrow">Step 3 · Teaching HTML Generation &amp; 5-Checker Validation</div>
          <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700 }}>Teaching Chapters &amp; Quality Checkers</h2>
          <p className="muted" style={{ margin: 0 }}>
            Generate zero-script static teaching HTML chapters from Step 2 placements, validate against 5 deterministic checkers, and preview safely.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          <button type="button" className="btn" onClick={loadState} disabled={loading}>
            <RefreshCw size={14} /> Refresh
          </button>
          <button type="button" className="btn btn-primary" onClick={() => handleRunCheckers()} disabled={loading || chapters.length === 0}>
            <ShieldCheck size={14} /> Run All Checkers
          </button>
          <a href={stepReportHref('step3', ctx?.selectedSubject || null)} target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: "none" }}>Open Step 3 Allure Report</a>
          <button type="button" className="btn" onClick={runCritique} disabled={loading || critiquing || !aiStatus.configured}>
            <ShieldCheck size={14} /> Run Non-Author Critique
          </button>
          <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginTop: 8 }}>
            <button type="button" className="btn" onClick={() => runAiAction('approve_ai_proposal')} disabled={loading || aiActionLoading || !aiStatus.configured || !selectedChapter} title="Accept AI proposal as canonical draft">
              <Zap size={14} /> Approve AI Proposal
            </button>
            <button type="button" className="btn" onClick={() => runAiAction('edit_spec')} disabled={loading || aiActionLoading || !aiStatus.configured || !selectedChapter} title="Apply AI-guided spec edit">
              <Edit2 size={14} /> Edit Spec
            </button>
            <button type="button" className="btn" onClick={() => runAiAction('reideate')} disabled={loading || aiActionLoading || !aiStatus.configured || !selectedChapter} title="Re-ideate chapter from placements">
              <RotateCcw size={14} /> Re-ideate
            </button>
          </div>
          {aiActionBanner && (
            <div className={`alert alert-${aiActionBanner.type}`} style={{ marginTop: 8 }}>
              {aiActionBanner.text}
              <button type="button" onClick={() => setAiActionBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer', marginLeft: 8 }} aria-label="Dismiss"><X size={14} /></button>
            </div>
          )}
          {chapters.length > 0 && setActiveTab && (
            <button type="button" className="btn btn-success" onClick={() => setActiveTab('step4')}>
              Proceed to Step 4 <ArrowRight size={14} />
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

      {/* Generator & Checker Summary Row */}
      <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', marginBottom: 16 }}>
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <h3 style={{ margin: 0, fontSize: 16 }}><PenTool size={15} style={{ verticalAlign: 'middle', marginRight: 6 }} />Generate Chapters</h3>
            <label style={{ fontSize: 12, display: 'flex', alignItems: 'center', gap: 6 }}>
              <input type="checkbox" checked={customMode} onChange={(e) => setCustomMode(e.target.checked)} />
              Custom JSON
            </label>
          </div>
          {!customMode ? (
            <div style={{ display: 'grid', gap: 10 }}>
              <label style={{ fontSize: 12 }}>
                Step 2 Built Book
                <select className="field" value={selectedBook} onChange={(e) => setSelectedBook(e.target.value)} style={{ width: '100%', marginTop: 4 }}>
                  <option value="">-- Select Step-2 ready book ({step2ReadyBooks.length}) --</option>
                  {step2ReadyBooks.map((bid) => <option key={bid} value={bid}>{bid}</option>)}
                </select>
              </label>
              {step2ReadyBooks.length === 0 && (
                <div className="muted" style={{ fontSize: 12 }}>
                  No Step-2 builds found yet. Run a Deterministic Build in Step 2 or toggle "Custom JSON" to test chapter rendering.
                </div>
              )}
              <div>
                <button type="button" className="btn btn-primary" onClick={handleGenerate} disabled={loading || !selectedBook}>
                  <Play size={14} /> Generate Teaching HTML
                </button>
              </div>
            </div>
          ) : (
            <div style={{ display: 'grid', gap: 10 }}>
              <textarea
                className="field"
                rows={7}
                value={customJson}
                onChange={(e) => setCustomJson(e.target.value)}
                style={{ fontFamily: 'monospace', fontSize: 12, width: '100%' }}
              />
              <div>
                <button type="button" className="btn btn-primary" onClick={handleGenerate} disabled={loading}>
                  <FileCode size={14} /> Generate from JSON
                </button>
              </div>
            </div>
          )}
        </div>

        {/* Checkers Panel */}
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <h3 style={{ margin: 0, fontSize: 16 }}>Checker Results</h3>
            {checkerResults ? (
              <span className={`badge ${checkerResults.ok ? 'badge-ok' : 'badge-danger'}`}>
                {checkerResults.ok ? 'ALL CHECKS PASSED' : 'HOLD / ISSUES FOUND'}
              </span>
            ) : (
              <span className="badge">Not Run Yet</span>
            )}
          </div>
          {checkersList.length === 0 ? (
            <p className="muted" style={{ fontSize: 13 }}>
              No persisted checker run found in <code>runtime/step3/checker_results.json</code>. Generate chapters and click "Run All Checkers".
            </p>
          ) : (
            <div style={{ display: 'grid', gap: 8 }}>
              {checkersList.map((chk, idx) => (
                <div key={chk.name || idx} className="card-2" style={{ padding: 10, display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
                  <div>
                    <div style={{ fontWeight: 600, fontSize: 13 }}>{chk.name || chk.checker}</div>
                    {chk.reason || chk.error || (chk.missing_facts?.length ? `${chk.missing_facts.length} missing` : '') ? (
                      <div className="muted" style={{ fontSize: 11 }}>{chk.reason || chk.error || `${chk.missing_facts?.length} missing facts`}</div>
                    ) : null}
                  </div>
                  <span className={`badge ${chk.ok ? 'badge-ok' : 'badge-danger'}`}>
                    {chk.ok ? <><CheckCircle size={11} /> OK</> : <><AlertTriangle size={11} /> FAIL</>}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      {/* AI Status & Non-Author Critique */}
      <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', marginBottom: 16 }}>
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <h3 style={{ margin: 0, fontSize: 15 }}>AI Vault Status</h3>
            <span className={`badge ${aiStatus.configured ? 'badge-ok' : 'badge-warn'}`}>
              {aiStatus.configured ? 'UNLOCKED' : 'LOCKED / NOT CONFIGURED'}
            </span>
          </div>
          <div className="muted" style={{ fontSize: 12, marginBottom: 10 }}>
            {aiStatus.configured 
              ? `${aiStatus.models?.length || 0} free model(s) available for AI-assisted generation & critique.`
              : 'Initialize secrets.enc via AI Vault to unlock free model access.'}
          </div>
          <ul style={{ margin: 0, paddingLeft: 18, fontSize: 12 }}>
            {aiStatus.models?.slice(0, 5).map((m) => (
              <li key={m.id || m.model} style={{ marginBottom: 4 }}>
                <strong>{m.label || m.id || m.model}</strong> ({m.provider || 'unknown'})
              </li>
            ))}
            {aiStatus.models?.length > 5 && <li style={{ color: 'var(--muted)' }}>...and {aiStatus.models.length - 5} more</li>}
          </ul>
        </div>
        
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
            <h3 style={{ margin: 0, fontSize: 15 }}>Non-Author Critique</h3>
            <span className={`badge ${critique?.critique?.ok ? 'badge-ok' : critique ? 'badge-danger' : 'badge-warn'}`}>
              {critique?.critique?.ok ? 'CRITIQUE PASSED' : critique?.critique?.ok === false ? 'ISSUES FOUND' : 'NOT RUN'}
            </span>
          </div>
          {critique ? (
            <div style={{ display: 'grid', gap: 8 }}>
              <div className="card-2" style={{ padding: 10, borderLeft: `4px solid ${critique.critique?.ok ? 'var(--success)' : 'var(--danger)'}` }}>
                <div style={{ fontWeight: 600, fontSize: 11, textTransform: 'uppercase' }}>Overall Verdict</div>
                <div style={{ fontSize: 12, marginTop: 2 }}>
                  {critique.critique?.ok ? 'All quality gates passed.' : `Issues found: ${critique.critique?.issues?.length || 0}`}
                </div>
                <div style={{ marginTop: 6 }}>
                  <span className={`badge ${critique.critique?.ok ? 'badge-ok' : 'badge-danger'}`}>
                    {critique.critique?.ok ? 'PASS' : 'FAIL'}
                  </span>
                </div>
              </div>
              {critique.critique?.issues?.length && (
                <div style={{ display: 'grid', gap: 6 }}>
                  {critique.critique.issues.map((issue, i) => (
                    <div key={i} className="card-2" style={{ padding: 8, fontSize: 11, borderLeft: `4px solid ${issue.severity === 'error' ? 'var(--danger)' : 'var(--warn)'}` }}>
                      <div style={{ fontWeight: 600, fontSize: 10, textTransform: 'uppercase' }}>
                        {issue.severity?.toUpperCase() || 'ISSUE'} at {issue.location || 'unknown'}
                      </div>
                      <div style={{ fontSize: 11, marginTop: 2 }}>{issue.detail}</div>
                    </div>
                  ))}
                </div>
              )}
              <div className="muted" style={{ fontSize: 11, marginTop: 6 }}>
                Critique generated at: {critique.generated_at || 'unknown'}
              </div>
            </div>
          ) : (
            <p className="muted" style={{ fontSize: 12 }}>
              Run Non-Author Critique to get an independent review of generated chapters.
              Requires AI vault to be unlocked with free model access.
            </p>
          )}
        </div>
      </div>
      
      {/* Chapter Explorer & Sandboxed Preview */}
      <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'minmax(250px, 320px) 1fr', marginBottom: 16 }}>
        <div className="card" style={{ padding: 14 }}>
          <div style={{ fontWeight: 600, marginBottom: 10 }}>Generated Chapters ({chapters.length})</div>
          {chapters.length === 0 ? (
            <p className="muted" style={{ fontSize: 12 }}>No chapters generated in <code>runtime/step3/chapters</code>.</p>
          ) : (
            <div style={{ display: 'grid', gap: 8, maxHeight: 500, overflow: 'auto' }}>
              {chapters.map((ch) => {
                const active = ch.name === selectedChapter;
                return (
                  <div
                    key={ch.name}
                    className="card-2"
                    style={{
                      padding: 10,
                      borderColor: active ? 'var(--accent)' : 'var(--border)',
                      background: active ? 'rgba(99,102,241,0.14)' : 'var(--surface-2)',
                    }}
                  >
                    <button
                      type="button"
                      onClick={() => setSelectedChapter(ch.name)}
                      style={{ background: 'none', border: 'none', color: 'var(--text)', fontWeight: 600, fontSize: 13, padding: 0, cursor: 'pointer', textAlign: 'left', width: '100%' }}
                    >
                      {ch.name}
                    </button>
                    <div className="muted" style={{ fontSize: 11, marginTop: 3 }}>
                      {(ch.bytes / 1024).toFixed(1)} KB {ch.has_exam_companion ? '· +Exam Companion' : ''}
                    </div>
                    <div style={{ display: 'flex', gap: 6, marginTop: 6, flexWrap: 'wrap' }}>
                      <button type="button" className="btn" style={{ padding: '3px 7px', fontSize: 11 }} onClick={() => handleRunCheckers(ch.name)}>Check</button>
                      <a className="btn" style={{ padding: '3px 7px', fontSize: 11, textDecoration: 'none' }} href={`/api/step3/chapter?name=${encodeURIComponent(ch.name)}&download=1`} download={ch.name}>
                        <Download size={11} /> HTML
                      </a>
                      {ch.has_exam_companion && ch.exam_companion_name && (
                        <button type="button" className="btn" style={{ padding: '3px 7px', fontSize: 11 }} onClick={() => setSelectedChapter(ch.exam_companion_name)}>
                          Companion
                        </button>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>

        <div className="card" style={{ padding: 14, display: 'flex', flexDirection: 'column' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10, flexWrap: 'wrap', gap: 8 }}>
            <strong>{selectedChapter ? `Preview: ${selectedChapter} (${(previewBytes / 1024).toFixed(1)} KB)` : 'Chapter HTML Preview'}</strong>
            {selectedChapter && (
              <a className="btn" style={{ padding: '4px 10px', fontSize: 12, textDecoration: 'none' }} href={`/api/step3/chapter?name=${encodeURIComponent(selectedChapter)}&raw=1`} target="_blank" rel="noreferrer">
                Open Static Tab
              </a>
            )}
          </div>
          {!previewHtml ? (
            <div className="muted" style={{ padding: 40, textAlign: 'center', border: '1px dashed var(--border)', borderRadius: 8 }}>
              Select or generate a chapter on the left to preview rendered teaching HTML.
            </div>
          ) : (
            <iframe
              title={selectedChapter}
              sandbox=""
              srcDoc={previewHtml}
              style={{ width: '100%', height: 520, border: '1px solid var(--border)', borderRadius: 8, background: 'var(--surface)' }}
            />
          )}
        </div>
      </div>

      {/* Revision Rounds (Round 1-4) */}
      <div className="card" style={{ padding: 16, marginTop: 14 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10, flexWrap: 'wrap', gap: 8 }}>
          <h3 style={{ margin: 0, fontSize: 15 }}>Revision Rounds - {selectedChapter || 'Select a chapter'}</h3>
          <span className={`badge ${revisions ? (revisions.rounds.length ? 'badge-ok' : 'badge-warn') : 'badge-warn'}`}>
            {revisions ? revisions.rounds.length : 0} / 4 rounds
          </span>
        </div>
        <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fill, minmax(220px, 1fr))', marginBottom: 10 }}>
          {[1, 2, 3, 4].map((n) => {
            const roundEntry = revisions?.rounds?.find((r) => r.round === n);
            return (
              <div key={n} className="card-2" style={{ padding: 10, fontSize: 12, textAlign: 'center', opacity: roundEntry ? 1 : 0.45 }}>
                <div style={{ fontWeight: 700, marginBottom: 4 }}>{'Round ' + n}</div>
                {roundEntry ? (
                  <>
                    <div className={`badge ${roundEntry.status === 'accepted' ? 'badge-ok' : roundEntry.status === 'held' ? 'badge-danger' : 'badge-accent'}`} style={{ fontSize: 10, marginBottom: 4 }}>
                      {roundEntry.status}
                    </div>
                    <div className="muted" style={{ fontSize: 11 }}>{(roundEntry.checker_summary?.ok ? 'checkers ok' : 'checkers held')} &middot; {roundEntry.checker_summary?.count ?? 0} checkers</div>
                    <div className="muted" style={{ fontSize: 10, marginTop: 4 }}>{roundEntry.created_at}</div>
                  </>
                ) : (
                  <div className="muted" style={{ fontSize: 11 }}>Not recorded yet</div>
                )}
              </div>
            );
          })}
        </div>
        <div style={{ display: 'grid', gap: 8, gridTemplateColumns: '1fr 220px' }}>
          <div>
            <label style={{ display: 'block', fontSize: 12, marginBottom: 6, fontWeight: 600 }}>Owner Comment</label>
            <textarea
              className="field"
              rows={3}
              value={ownerComment}
              onChange={(e) => setOwnerComment(e.target.value)}
              placeholder="Owner feedback for this round (required before accepting)..."
              style={{ width: '100%', fontSize: 12 }}
            />
            <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 4 }}>
              Round{' '}
              <select className="field" value={revisionRound} onChange={(e) => setRevisionRound(Number(e.target.value))} style={{ width: 70, marginLeft: 6 }}>
                {[1, 2, 3, 4].map((n) => <option key={n} value={n}>{'Round ' + n}</option>)}
              </select>
            </div>
          </div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
            <button type="button" className="btn btn-primary" onClick={submitRevision} disabled={submitting || !selectedChapter || !ownerComment.trim()}>
              {submitting ? 'Recording...' : `Submit Revision Round ${revisionRound}`}
            </button>
            <button type="button" className="btn" onClick={() => setRevisionRound(Math.max(1, revisionRound - 1))} disabled={submitting || revisionRound <= 1} style={{ fontSize: 11, padding: '4px 8px' }}>
              Prev Round
            </button>
            <button type="button" className="btn" onClick={() => setRevisionRound(Math.min(4, revisionRound + 1))} disabled={submitting || revisionRound >= 4} style={{ fontSize: 11, padding: '4px 8px' }}>
              Next Round
            </button>
          </div>
        </div>
        {revisions && revisions.rounds.length > 0 && (
          <div style={{ marginTop: 10, borderTop: '1px solid var(--border)', paddingTop: 10 }}>
            <div style={{ fontSize: 12, fontWeight: 600, marginBottom: 6 }}>Revision History</div>
            <div style={{ display: 'grid', gap: 6, fontSize: 12 }}>
              {[...revisions.rounds].reverse().map((r) => (
                <div key={r.round} className="card-2" style={{ padding: 8, display: 'flex', justifyContent: 'space-between', gap: 10 }}>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontWeight: 600 }}>{r.label} &middot; {r.status}</div>
                    {r.owner_comment ? <div className="muted" style={{ marginTop: 2 }}>&ldquo;{r.owner_comment}&rdquo;</div> : null}
                    <div className="muted" style={{ marginTop: 2, fontSize: 11 }}>
                      {r.created_at} &middot; {r.checker_deltas?.improved?.length ?? 0} improved / {r.checker_deltas?.regressed?.length ?? 0} regressed checkers
                    </div>
                  </div>
                  <span className={`badge ${r.checker_summary?.ok ? 'badge-ok' : 'badge-danger'}`}>
                    {r.checker_summary?.ok ? 'OK' : 'HELD'}
                  </span>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Extended Scope Checklist */}
      <div className="card" style={{ padding: 16 }}>
        <h3 style={{ marginTop: 0, fontSize: 15 }}>Step 3 Extended Scope Reference</h3>
        <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))' }}>
          {EXTENDED_SCOPE.map((item) => (
            <div key={item.title} className="card-2" style={{ padding: 10, fontSize: 12 }}>
              <div style={{ fontWeight: 600, marginBottom: 4 }}>{item.title}</div>
              <div className="muted">{item.detail}</div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
