import React, { useState, useEffect, useContext, useMemo } from 'react';
import {
  RefreshCw, ShieldAlert, Play, Download, Cpu, Terminal, CheckSquare,
  ArrowRight, AlertTriangle, X, Layers, CheckCircle
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';
import { stepReportHref } from '../lib/reports.js';
import { subjectFromPath } from '../lib/subjects.js';

export default function Step2View() {
  const ctx = useContext(ApiContext);
  const setActiveTab = ctx?.setActiveTab;
  const aiInfo = ctx?.aiInfo;

  const [books, setBooks] = useState([]);
  const [bookId, setBookId] = useState('');
  const [acceptance, setAcceptance] = useState(null);

  const [state, setState] = useState(null);
  const [tree, setTree] = useState([]);
  const [gateBlocked, setGateBlocked] = useState('');

  // Book options are limited to the subject selected on Home or in the header.
  const subjectScope = ctx?.selectedSubject || null;
  const scopedBooks = useMemo(() => {
    if (!subjectScope) return books;
    return books.filter((b) => subjectFromPath(b.book_id || b.relative_path || b.title || '') === subjectScope);
  }, [books, subjectScope]);

  // A book outside the selected subject must not stay loaded.
  useEffect(() => {
    if (!subjectScope || !bookId) return;
    if (scopedBooks.some((b) => b.book_id === bookId)) return;
    setBookId('');
    setState(null);
    setTree([]);
    setSelectedNodeId('');
    setNodeData(null);
  }, [subjectScope, scopedBooks, bookId]);

  const [selectedNodeId, setSelectedNodeId] = useState('');
  const [nodeData, setNodeData] = useState(null);
  const [nodeTab, setNodeTab] = useState('placements'); // placements | claims | tables | figures

  const [proposals, setProposals] = useState([]);
  const [selectedProposals, setSelectedProposals] = useState(new Set());
  const [conflicts, setConflicts] = useState([]);
  const [omissions, setOmissions] = useState([]);

  // AI Lane A & B state
  const [modelOptions, setModelOptions] = useState([]);
  const [ideTargets, setIdeTargets] = useState({ tool_available: false, targets: [], reason: '' });
  const [lane, setLane] = useState('A');
  const [disclosureApproved, setDisclosureApproved] = useState(false);
  const [preferredModel, setPreferredModel] = useState('');
  const [promptText, setPromptText] = useState('');
  const [ideTarget, setIdeTarget] = useState('');
  const [ideMode, setIdeMode] = useState('file');
  const [ideNote, setIdeNote] = useState('');

  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null);
  const [rightTab, setRightTab] = useState('node'); // node | conflicts | omissions | ai
  const [c2Done, setC2Done] = useState(new Set());
  const [validation, setValidation] = useState(null);
  const [testing, setTesting] = useState(null);
  const [validating, setValidating] = useState(false);
  const [testingStep2, setTestingStep2] = useState(false);

  const C2_ITEMS = [
    { id: 'C2-01', text: 'Step 1 TOC acceptance gate passed' },
    { id: 'C2-02', text: 'Book selected for Step 2 extraction' },
    { id: 'C2-03', text: 'Deterministic build completed' },
    { id: 'C2-04', text: 'Placements reviewed per node' },
    { id: 'C2-05', text: 'Claims verified against source pages' },
    { id: 'C2-06', text: 'Conflicts identified and resolved' },
    { id: 'C2-07', text: 'Omissions documented' },
    { id: 'C2-08', text: 'Lane A / Lane B mapping reviewed' },
    { id: 'C2-09', text: 'AI proposals applied or rejected' },
    { id: 'C2-10', text: 'Tables and figures mapped' },
    { id: 'C2-11', text: 'Station packet exported' },
    { id: 'C2-12', text: 'Ready for Step 3 chapter generation' },
  ];

  const toggleC2 = (id) => {
    const next = new Set(c2Done);
    if (next.has(id)) next.delete(id); else next.add(id);
    setC2Done(next);
  };

  const c2DoneCount = C2_ITEMS.filter((i) => c2Done.has(i.id)).length;

  // Real backend C2 verdicts from /api/step2/state (c2_checklist), falling back to
  // the local manual set only when no backend record exists yet.
  const c2List = useMemo(() => {
    const backend = Array.isArray(state?.c2_checklist) ? state.c2_checklist : null;
    if (backend) return backend;
    return C2_ITEMS.map((i) => ({ id: i.id, text: i.text, status: c2Done.has(i.id) ? 'PASS' : 'PENDING' }));
  }, [state, c2Done]);
  const c2Total = c2List.length;
  const c2PassCount = c2List.filter((i) => String(i.status || '').toUpperCase() === 'PASS').length;

  // Pre-existing defect: the Full HTML Preview toggle was rendered without
  // ever declaring this state, so rendering Step 2 threw a ReferenceError and
  // unmounted the whole app. Declared here together with its data holders.
  const [fullHtmlPreview, setFullHtmlPreview] = useState(false);
  const [htmlPreviewLoading, setHtmlPreviewLoading] = useState(false);
  const [step2Html, setStep2Html] = useState('');

  const loadHtmlPreview = async () => {
    if (!bookId) return;
    setHtmlPreviewLoading(true);
    try {
      const res = await api.get(`/api/step2/html?book_id=${encodeURIComponent(bookId)}`);
      setStep2Html(typeof res === 'string' ? res : res.html || '');
    } catch (e) {
      setBanner({ type: 'error', text: 'Full HTML preview unavailable: ' + (e.message || String(e)) });
    } finally {
      setHtmlPreviewLoading(false);
    }
  };

  const runValidate = async () => {
    if (!bookId) return;
    setValidating(true);
    setBanner(null);
    try {
      const report = await api.post('/api/step2/validate', { book_id: bookId });
      setValidation(report);
      await loadBookData(bookId);
      setBanner({
        type: report.ok ? 'ok' : 'warn',
        text: `Step 2 validation ${report.ok ? 'passed' : 'failed'} (${report.checks?.length || 0} checks).`,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setValidating(false);
    }
  };

  const runTest = async () => {
    if (!bookId) return;
    setTestingStep2(true);
    setBanner(null);
    try {
      const report = await api.post('/api/step2/test', { book_id: bookId });
      setTesting(report);
      await loadBookData(bookId);
      setBanner({
        type: report.ok ? 'ok' : 'warn',
        text: `Step 2 tests ${report.ok ? 'passed' : 'failed'} (${report.tests?.length || 0} test files).`,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setTestingStep2(false);
    }
  };

  const loadBootstrap = async () => {
    setLoading(true);
    try {
      const subjectParam = subjectScope ? `?subject=${encodeURIComponent(subjectScope)}` : '';
      const [s1, acc, ide, mods] = await Promise.all([
        api.get(`/api/step1/state${subjectParam}`).catch(() => ({ books: [] })),
        api.get(`/api/step1/acceptance-status${subjectParam}`).catch(() => null),
        api.get('/api/ide/targets').catch(() => ({ tool_available: false, targets: [] })),
        api.get('/api/ai-review/models').catch(() => ({ models: [] })),
      ]);
      const bookList = s1?.books || [];
      setBooks(bookList);
      setAcceptance(acc);
      setIdeTargets(ide || { tool_available: false, targets: [] });
      setModelOptions(mods?.models || aiInfo?.models?.models || []);
      const scopedList = subjectScope
        ? bookList.filter((b) => subjectFromPath(b.book_id || b.relative_path || b.title || '') === subjectScope)
        : bookList;
      const firstId = bookId || scopedList[0]?.book_id || '';
      if (firstId && !bookId) setBookId(firstId);
      if (firstId) await loadBookData(firstId);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const loadBookData = async (bid) => {
    if (!bid) return;
    setGateBlocked('');
    try {
        const st = await api.get(`/api/step2/state?book_id=${encodeURIComponent(bid)}`);
        setState(st);
        if (st.validation) setValidation(st.validation);
        if (st.testing) setTesting(st.testing);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    }

    try {
      const [tr, props, conf, omis] = await Promise.all([
        api.get(`/api/step2/tree?book_id=${encodeURIComponent(bid)}`),
        api.get(`/api/step2/proposals?book_id=${encodeURIComponent(bid)}`),
        api.get(`/api/step2/conflicts?book_id=${encodeURIComponent(bid)}`),
        api.get(`/api/step2/omissions?book_id=${encodeURIComponent(bid)}`),
      ]);
      const nodes = tr?.nodes || [];
      setTree(nodes);
      setProposals(props?.proposals || []);
      setConflicts(conf?.conflicts || []);
      setOmissions(omis?.omissions || []);
      if (nodes.length && !nodes.some((n) => n.node_id === selectedNodeId)) {
        setSelectedNodeId(nodes[0].node_id);
      }
    } catch (e) {
      setTree([]);
      setProposals([]);
      setConflicts([]);
      setOmissions([]);
      setGateBlocked(e.message || String(e));
    }
  };

  useEffect(() => { loadBootstrap(); }, []);

  useEffect(() => {
    if (bookId) loadBookData(bookId);
  }, [bookId]);

  useEffect(() => {
    if (!bookId || !selectedNodeId || gateBlocked) {
      setNodeData(null);
      return;
    }
    api.get(`/api/step2/node?book_id=${encodeURIComponent(bookId)}&node_id=${encodeURIComponent(selectedNodeId)}&limit=50&offset=0`)
      .then(setNodeData)
      .catch(() => setNodeData(null));
  }, [bookId, selectedNodeId, gateBlocked]);

  const runDeterministicBuild = async () => {
    if (!bookId) return;
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step2/run-build', { book_id: bookId });
      setBanner({
        type: 'ok',
        text: `Deterministic build ${res.build_id} finished (verified=${String(res.verified)}, placements=${res.total_placements ?? res.placements_count ?? 'ok'}).`,
      });
      await loadBookData(bookId);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runExport = async () => {
    if (!bookId) return;
    setLoading(true);
    setBanner(null);
    try {
      await api.post('/api/step2/export', { book_id: bookId });
      setBanner({ type: 'ok', text: `Exported station packet for ${bookId}. Download files below.` });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runAiMap = async () => {
    if (!bookId) return;
    if (lane === 'A' && !disclosureApproved) {
      setBanner({ type: 'warn', text: 'Explicitly confirm the external free-model disclosure checkbox before running Lane A.' });
      return;
    }
    setLoading(true);
    setBanner(null);
    try {
      const payload = lane === 'A'
        ? {
            book_id: bookId,
            lane: 'A',
            prompt_text: promptText || `Suggest evidence placement refinements for node ${selectedNodeId || 'all'}.`,
            disclosure_approved: disclosureApproved,
            preferred_model: preferredModel || undefined,
            node_excerpts: (nodeData?.placements || []).slice(0, 5),
          }
        : {
            book_id: bookId,
            lane: 'B',
            node_id: selectedNodeId || '',
            prompt_kind: 'step2-placement',
            mode: ideMode,
            target: ideTarget,
            note: ideNote,
          };
      const res = await api.post('/api/step2/ai-place', payload);
      setBanner({ type: 'ok', text: `Created Lane ${lane} proposal (${res.proposal_id || 'saved'}). Review & apply below.` });
      await loadBookData(bookId);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const applySelectedProposals = async () => {
    const ids = Array.from(selectedProposals);
    if (!bookId || !ids.length) return;
    if (!window.confirm(`Apply ${ids.length} selected AI proposal(s) to placement overlays?`)) return;
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step2/apply-ai', { book_id: bookId, proposal_ids: ids });
      setBanner({ type: 'ok', text: `Applied ${res.applied || 0} proposal(s), skipped ${res.skipped || 0}.` });
      setSelectedProposals(new Set());
      await loadBookData(bookId);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const step1Unlocked = !gateBlocked && (acceptance?.is_accepted || tree.length > 0);
  const builtReady = state?.status === 'COMPLETED' && (state?.total_passages || 0) > 0;

  return (
    <section>
      <StepGateBar step="step2" />
      <div className="page-head">
        <div>
          <div className="eyebrow">Step 2 · Deterministic Extraction, Placement &amp; Registers</div>
          <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700 }}>Evidence Placement &amp; AI Mapping</h2>
          <p className="muted" style={{ margin: 0 }}>
            Run lossless passage extraction, inspect claims, conflicts, and omissions per TOC node, and optionally apply AI Lane A/B overlays.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
          <select className="field" value={bookId} onChange={(e) => setBookId(e.target.value)} aria-label="Select book">
            <option value="">-- Select completed Step-0 book --</option>
            {scopedBooks.map((b) => (
              <option key={b.book_id} value={b.book_id}>{b.title || b.book_id}</option>
            ))}
          </select>
          <button type="button" className="btn" onClick={() => bookId ? loadBookData(bookId) : loadBootstrap()} disabled={loading}>
            <RefreshCw size={14} /> Refresh
          </button>
          <button type="button" className="btn btn-primary" onClick={runDeterministicBuild} disabled={loading || !bookId || Boolean(gateBlocked)}>
            <Play size={14} /> Run Deterministic Build
          </button>
          <button type="button" className="btn" onClick={runValidate} disabled={loading || validating || !builtReady}>
            <RefreshCw size={14} /> Validate
          </button>
          <button type="button" className="btn" onClick={runTest} disabled={loading || testingStep2 || !builtReady}>
            <CheckCircle size={14} /> Test
          </button>
          <a href={stepReportHref('step2', subjectScope)} target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: "none" }}>Open Step 2 Allure Report</a>
          <button type="button" className="btn" onClick={() => { setFullHtmlPreview(!fullHtmlPreview); if (!fullHtmlPreview) loadHtmlPreview(); }} disabled={loading || !bookId || !builtReady}>
            {fullHtmlPreview ? 'Hide' : 'Full HTML Preview'}
          </button>
          <button type="button" className="btn" onClick={runExport} disabled={loading || !builtReady}>
            <Download size={14} /> Export Packet
          </button>
          {builtReady && setActiveTab && (
            <button type="button" className="btn btn-success" onClick={() => setActiveTab('step3')}>
              Proceed to Step 3 <ArrowRight size={14} />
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

      {/* Gate blocker */}
      {gateBlocked && (
        <div className="alert alert-warn" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 12, flexWrap: 'wrap' }}>
          <div>
            <ShieldAlert size={16} style={{ verticalAlign: 'middle', marginRight: 6 }} />
            <strong>Step 1 Gate Blocked:</strong> {gateBlocked}
          </div>
          {setActiveTab && (
            <button type="button" className="btn btn-primary" onClick={() => setActiveTab('step1')}>
              Go to Step 1 &amp; Accept TOC
            </button>
          )}
        </div>
      )}

      {!bookId && (
        <div className="card" style={{ padding: 24, textAlign: 'center' }}>
          <p className="muted" style={{ margin: 0 }}>
            {scopedBooks.length === 0
              ? 'No completed Step 0 books found. Complete Step 0 extraction and Step 1 TOC acceptance first.'
              : 'Select a book above to inspect its Step 2 extraction state.'}
          </p>
        </div>
      )}

      {bookId && state && (
        <>
          {/* Metrics row */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', gap: 10, marginBottom: 14 }}>
            <div className="card-2" style={{ padding: 12 }}>
              <div className="muted" style={{ fontSize: 11 }}>Build Status</div>
              <div style={{ fontSize: 18, fontWeight: 700, color: builtReady ? 'var(--success)' : 'var(--muted)' }}>{state.status || 'IDLE'}</div>
            </div>
            <div className="card-2" style={{ padding: 12 }}>
              <div className="muted" style={{ fontSize: 11 }}>Passages</div>
              <div style={{ fontSize: 22, fontWeight: 700 }}>{state.total_passages || 0}</div>
            </div>
            <div className="card-2" style={{ padding: 12 }}>
              <div className="muted" style={{ fontSize: 11 }}>Claims</div>
              <div style={{ fontSize: 22, fontWeight: 700 }}>{state.total_claims || 0}</div>
            </div>
            <div className="card-2" style={{ padding: 12 }}>
              <div className="muted" style={{ fontSize: 11 }}>Conflicts</div>
              <div style={{ fontSize: 22, fontWeight: 700, color: state.total_conflicts > 0 ? 'var(--warn)' : 'inherit' }}>{state.total_conflicts || 0}</div>
            </div>
            <div className="card-2" style={{ padding: 12 }}>
              <div className="muted" style={{ fontSize: 11 }}>Omissions</div>
              <div style={{ fontSize: 22, fontWeight: 700, color: state.total_omissions > 0 ? 'var(--danger)' : 'inherit' }}>{state.total_omissions || 0}</div>
            </div>
          </div>

          {/* Packet downloads if built */}
          {builtReady && (
            <div className="card" style={{ padding: 12, marginBottom: 14, display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
              <span className="muted" style={{ fontSize: 12 }}>Artifacts for {bookId}:</span>
              {['our_data.json', 'placement.md', 'passages.jsonl', 'station-packet.json'].map((fname) => (
                <a
                  key={fname}
                  className="btn"
                  style={{ padding: '4px 10px', fontSize: 12, textDecoration: 'none' }}
                  href={`/api/step2/file?book_id=${encodeURIComponent(bookId)}&name=${encodeURIComponent(fname)}`}
                  download={fname}
                >
                  <Download size={12} /> {fname}
                </a>
              ))}
            </div>
          )}

          {/* Split explorer: Left TOC tree | Right Detail Tabs */}
          {step1Unlocked && (
            <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'minmax(260px, 340px) 1fr' }}>
              {/* Tree */}
              <div className="card" style={{ padding: 14, maxHeight: 580, overflow: 'auto' }}>
                <div style={{ fontWeight: 600, marginBottom: 10, display: 'flex', alignItems: 'center', gap: 6 }}>
                  <Layers size={15} /> Nodes ({tree.length})
                </div>
                {tree.length === 0 ? (
                  <p className="muted" style={{ fontSize: 12 }}>No skeleton nodes loaded.</p>
                ) : (
                  <div style={{ display: 'grid', gap: 6 }}>
                    {tree.map((n) => {
                      const active = n.node_id === selectedNodeId;
                      return (
                        <button
                          key={n.node_id}
                          type="button"
                          onClick={() => { setSelectedNodeId(n.node_id); setRightTab('node'); }}
                          style={{
                            textAlign: 'left',
                            padding: '8px 10px',
                            borderRadius: 8,
                            border: `1px solid ${active ? 'var(--accent)' : 'var(--border)'}`,
                            background: active ? 'rgba(99,102,241,0.16)' : 'var(--surface-2)',
                            color: 'var(--text)',
                            cursor: 'pointer',
                          }}
                        >
                          <div style={{ fontSize: 13, fontWeight: 600 }}>{n.title || n.node_id}</div>
                          <div style={{ display: 'flex', gap: 6, marginTop: 4, flexWrap: 'wrap' }}>
                            <span className="badge">{n.placement_count || 0} placed</span>
                            {n.has_conflicts && <span className="badge badge-warn">conflict</span>}
                            {n.gap && <span className="badge badge-danger">gap</span>}
                          </div>
                        </button>
                      );
                    })}
                  </div>
                )}
              </div>

              {/* Right Workspace */}
              <div className="card" style={{ padding: 16 }}>
                <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', borderBottom: '1px solid var(--border)', paddingBottom: 10, marginBottom: 12 }}>
                  {[
                    ['node', `Node Evidence`],
                    ['conflicts', `Conflicts (${conflicts.length})`],
                    ['omissions', `Omissions (${omissions.length})`],
                    ['ai', `AI Mapping & Proposals (${proposals.length})`],
                  ].map(([k, lbl]) => (
                    <button
                      key={k}
                      type="button"
                      className="btn"
                      onClick={() => setRightTab(k)}
                      style={{
                        padding: '5px 12px',
                        fontSize: 12,
                        background: rightTab === k ? 'var(--accent)' : 'var(--surface-2)',
                        color: 'var(--text)',
                      }}
                    >
                      {lbl}
                    </button>
                  ))}
                </div>

                {rightTab === 'node' && (
                  <div>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10, flexWrap: 'wrap', gap: 8 }}>
                      <strong>{selectedNodeId || 'Select a node'}</strong>
                      <div style={{ display: 'flex', gap: 6 }}>
                        {['placements', 'claims', 'tables', 'figures'].map((sub) => (
                          <button
                            key={sub}
                            type="button"
                            className="btn"
                            onClick={() => setNodeTab(sub)}
                            style={{ padding: '3px 9px', fontSize: 11, background: nodeTab === sub ? 'var(--accent)' : 'var(--surface-2)' }}
                          >
                            {sub} ({(nodeData?.[sub] || []).length})
                          </button>
                        ))}
                      </div>
                    </div>
                    {!nodeData || !(nodeData[nodeTab] || []).length ? (
                      <p className="muted" style={{ fontSize: 13 }}>
                        {builtReady ? `No ${nodeTab} mapped to this node.` : 'Click "Run Deterministic Build" to populate node placements, claims, tables, and figures.'}
                      </p>
                    ) : (
                      <div style={{ maxHeight: 460, overflow: 'auto', display: 'grid', gap: 8 }}>
                        {(nodeData[nodeTab] || []).map((item, idx) => (
                          <div key={idx} className="card-2" style={{ padding: 10, fontSize: 12 }}>
                            {item.text || item.claim_text ? (
                              <>
                                <div style={{ fontWeight: 600, marginBottom: 4 }}>
                                  {item.placement_id || item.claim_id || `Item ${idx + 1}`}
                                  {item.page_no ? ` · p.${item.page_no}` : ''}
                                </div>
                                <div style={{ whiteSpace: 'pre-wrap' }}>{item.text || item.claim_text}</div>
                              </>
                            ) : (
                              <pre style={{ margin: 0, whiteSpace: 'pre-wrap' }}>{JSON.stringify(item, null, 2)}</pre>
                            )}
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                )}

                {rightTab === 'conflicts' && (
                  <div style={{ maxHeight: 460, overflow: 'auto', display: 'grid', gap: 8 }}>
                    {conflicts.length === 0 ? (
                      <p className="muted">No conflicts recorded.</p>
                    ) : conflicts.map((c, idx) => (
                      <div key={idx} className="card-2" style={{ padding: 10, fontSize: 12 }}>
                        <AlertTriangle size={13} style={{ verticalAlign: 'middle', color: 'var(--warn)', marginRight: 6 }} />
                        <strong>{c.conflict_id || `Conflict #${idx + 1}`}</strong>: {c.description || c.reason || JSON.stringify(c)}
                      </div>
                    ))}
                  </div>
                )}

                {rightTab === 'omissions' && (
                  <div style={{ maxHeight: 460, overflow: 'auto', display: 'grid', gap: 8 }}>
                    {omissions.length === 0 ? (
                      <p className="muted">No omissions recorded.</p>
                    ) : omissions.map((o, idx) => (
                      <div key={idx} className="card-2" style={{ padding: 10, fontSize: 12 }}>
                        <strong>{o.omission_id || `Omission #${idx + 1}`}</strong>: {o.description || o.reason || JSON.stringify(o)}
                      </div>
                    ))}
                  </div>
                )}

                {rightTab === 'ai' && (
                  <div style={{ display: 'grid', gap: 14 }}>
                    <div className="card-2" style={{ padding: 12 }}>
                      <div style={{ display: 'flex', gap: 8, marginBottom: 10 }}>
                        <button type="button" className={`btn ${lane === 'A' ? 'btn-primary' : ''}`} onClick={() => setLane('A')} style={{ fontSize: 12 }}>
                          <Cpu size={13} /> Lane A: Free API Model
                        </button>
                        <button type="button" className={`btn ${lane === 'B' ? 'btn-primary' : ''}`} onClick={() => setLane('B')} style={{ fontSize: 12 }}>
                          <Terminal size={13} /> Lane B: Desktop IDE Bridge
                        </button>
                      </div>

                      {lane === 'A' ? (
                        <div style={{ display: 'grid', gap: 8 }}>
                          <label style={{ fontSize: 12 }}>
                            Free Model ({modelOptions.length} configured)
                            <select className="field" value={preferredModel} onChange={(e) => setPreferredModel(e.target.value)} style={{ width: '100%', marginTop: 4 }}>
                              <option value="">Auto-select verified free model</option>
                              {modelOptions.map((m) => (
                                <option key={m.id || m.model} value={m.id || m.model}>{m.label || m.id || m.model}</option>
                              ))}
                            </select>
                          </label>
                          <textarea
                            className="field"
                            rows={3}
                            value={promptText}
                            onChange={(e) => setPromptText(e.target.value)}
                            placeholder="Optional instructions for mapping uncertain blocks to syllabus nodes..."
                          />
                          <label style={{ display: 'flex', gap: 8, alignItems: 'flex-start', fontSize: 12 }}>
                            <input type="checkbox" checked={disclosureApproved} onChange={(e) => setDisclosureApproved(e.target.checked)} style={{ marginTop: 2 }} />
                            <span>I explicitly approve sending bounded node excerpts to the free external API provider (cost=0).</span>
                          </label>
                          <div>
                            <button type="button" className="btn btn-primary" onClick={runAiMap} disabled={loading || !disclosureApproved}>
                              Run Lane A Proposal
                            </button>
                          </div>
                        </div>
                      ) : (
                        <div style={{ display: 'grid', gap: 8 }}>
                          {!ideTargets.tool_available && (
                            <div className="alert alert-warn" style={{ marginBottom: 4, fontSize: 12 }}>
                              {ideTargets.reason || 'Desktop IDE bridge tool unavailable; mode="file" still writes prompt files locally.'}
                            </div>
                          )}
                          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
                            <select className="field" value={ideMode} onChange={(e) => setIdeMode(e.target.value)}>
                              <option value="file">Write prompt file only</option>
                              <option value="draft">Draft to IDE</option>
                              <option value="send">Send to IDE</option>
                            </select>
                            <select className="field" value={ideTarget} onChange={(e) => setIdeTarget(e.target.value)} style={{ flex: 1 }}>
                              <option value="">Default / File target</option>
                              {(ideTargets.targets || []).map((t) => (
                                <option key={t.id} value={t.id}>{t.label || t.id}</option>
                              ))}
                            </select>
                          </div>
                          <input className="field" value={ideNote} onChange={(e) => setIdeNote(e.target.value)} placeholder="Short note for IDE prompt..." />
                          <div>
                            <button type="button" className="btn btn-primary" onClick={runAiMap} disabled={loading}>
                              Dispatch Lane B Prompt
                            </button>
                          </div>
                        </div>
                      )}
                    </div>

                    {/* Proposals review */}
                    <div>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                        <strong style={{ fontSize: 14 }}>Proposals ({proposals.length})</strong>
                        {selectedProposals.size > 0 && (
                          <button type="button" className="btn btn-success" style={{ padding: '4px 10px', fontSize: 12 }} onClick={applySelectedProposals} disabled={loading}>
                            <CheckCircle size={13} /> Apply Selected ({selectedProposals.size})
                          </button>
                        )}
                      </div>
                      {proposals.length === 0 ? (
                        <p className="muted" style={{ fontSize: 12 }}>No AI proposals stored yet.</p>
                      ) : (
                        <div style={{ maxHeight: 240, overflow: 'auto', display: 'grid', gap: 8 }}>
                          {proposals.map((p) => {
                            const pid = p.proposal_id || p.id;
                            const checked = selectedProposals.has(pid);
                            return (
                              <label key={pid} className="card-2" style={{ padding: 10, display: 'flex', gap: 10, cursor: 'pointer', fontSize: 12 }}>
                                <input
                                  type="checkbox"
                                  checked={checked}
                                  disabled={p.applied}
                                  onChange={() => {
                                    const next = new Set(selectedProposals);
                                    if (next.has(pid)) next.delete(pid); else next.add(pid);
                                    setSelectedProposals(next);
                                  }}
                                />
                                <div style={{ flex: 1 }}>
                                  <div style={{ fontWeight: 600 }}>
                                    Lane {p.lane || '?'} · {pid} {p.applied ? <span className="badge badge-ok">Applied</span> : null}
                                  </div>
                                  <div className="muted" style={{ marginTop: 2 }}>{p.summary || p.prompt_path || JSON.stringify(p.items || p).slice(0, 160)}</div>
                                </div>
                              </label>
                            );
                          })}
                        </div>
                      )}
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}
          </>
        )}

        {/* Full HTML Preview panel */}
        {fullHtmlPreview && bookId && (
          <div className="card" style={{ padding: 0, marginBottom: 16 }}>
            <div style={{ padding: 10, borderBottom: '1px solid var(--border)', display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
              <strong>Full HTML Preview - Step 2 Evidence ({bookId})</strong>
              <button type="button" className="btn" onClick={loadHtmlPreview} disabled={htmlPreviewLoading} style={{ fontSize: 11, padding: '4px 8px' }}>
                {htmlPreviewLoading ? 'Loading...' : 'Refresh Preview'}
              </button>
            </div>
            <div style={{ padding: 10, minHeight: 300 }}>
              {step2Html ? (
                <iframe
                  title="Step 2 Full HTML Preview"
                  sandbox=""
                  srcDoc={step2Html}
                  style={{ width: '100%', height: 520, border: '1px solid var(--border)', borderRadius: 8, background: 'var(--surface)' }}
                />
              ) : (
                <p className="muted" style={{ margin: 0, padding: 20, textAlign: 'center' }}>
                  Click "Full HTML Preview" to fetch the rendered Step 2 evidence HTML from the server.
                </p>
              )}
            </div>
          </div>
        )}

        {/* Step 2 Validation & Testing Report */}
        {(validation || testing) && (
          <div className="card" style={{ padding: 16, marginBottom: 16 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, gap: 8 }}>
              <h3 style={{ margin: 0, fontSize: 15 }}>Validation &amp; Testing Report</h3>
              <span className={`badge ${(validation?.ok && testing?.ok) ? 'badge-ok' : 'badge-warn'}`}>
                {(validation?.ok ? 'Validation Passed' : 'Validation Failed')} · {(testing?.ok ? 'Tests Passed' : 'Tests Failed')}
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
                      <div className={`badge ${check.ok ? 'badge-ok' : 'badge-error'}`} style={{ fontSize: 10, marginTop: 4, alignSelf: 'flex-start' }}>
                        {check.ok ? 'PASS' : 'FAIL'}
                      </div>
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
        {/* Step 2 Checklist C2-01 .. C2-12 (real backend verdicts) */}
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10, gap: 8 }}>
            <h3 style={{ margin: 0, fontSize: 15 }}>Step 2 Checklist</h3>
            <span className={`badge ${c2PassCount === c2Total && c2Total ? 'badge-ok' : 'badge-warn'}`}>
              {c2PassCount} / {c2Total}
            </span>
          </div>
          <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(200px, 1fr))' }}>
            {c2List.map((item) => {
              const status = String(item.status || 'PENDING').toUpperCase();
              return (
                <div
                  key={item.id}
                  className="card-2"
                  style={{ padding: 8, display: 'flex', gap: 8, alignItems: 'center', fontSize: 12 }}
                >
                  <span className={`badge ${status === 'PASS' ? 'badge-ok' : 'badge-warn'}`} style={{ fontSize: 10 }}>
                    {status}
                  </span>
                  <div style={{ flex: 1, opacity: status === 'PASS' ? 0.6 : 1 }}>{item.id} &middot; {item.text || item.question || ''}</div>
                </div>
              );
            })}
          </div>
        </div>
      </section>
  );
}
