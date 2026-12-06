import React, { useState, useEffect, useContext, useMemo } from 'react';
import {
  AlertTriangle, CheckCircle, GitMerge, RefreshCw, ShieldAlert,
  Hammer, Download, ArrowRight, Search, ChevronRight, X
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';
import { subjectFromPath } from '../lib/subjects.js';

export default function Step1View() {
  const ctx = useContext(ApiContext);
  const setActiveTab = ctx?.setActiveTab;
  const aiInfo = ctx?.aiInfo;

  const [data, setData] = useState(null);
  const [acceptance, setAcceptance] = useState(null);
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null);

  const [selectedBookId, setSelectedBookId] = useState('');
  const [includeAi, setIncludeAi] = useState(false);
  const [model, setModel] = useState('');
  const [acceptedBy, setAcceptedBy] = useState('Owner');
  const [validation, setValidation] = useState(null);
  const [testing, setTesting] = useState(null);
  const [validating, setValidating] = useState(false);
  const [testingStep1, setTestingStep1] = useState(false);
  const [c1Done, setC1Done] = useState(new Set());
  const [nodeSearch, setNodeSearch] = useState('');

  const C1_ITEMS = [
    { id: 'C1-01', text: 'Source PDFs ingested in Step 0' },
    { id: 'C1-02', text: 'TOC extracted for every book' },
    { id: 'C1-03', text: 'Skeleton nodes mapped to the syllabus' },
    { id: 'C1-04', text: 'Uncovered skeleton gaps identified' },
    { id: 'C1-05', text: 'Review packet exported' },
    { id: 'C1-06', text: 'Nodes checked for conflicts' },
    { id: 'C1-07', text: 'Claims extracted per node' },
    { id: 'C1-08', text: 'Deterministic (AI-free) build verified' },
    { id: 'C1-09', text: 'Coverage targets met' },
    { id: 'C1-10', text: 'TOC merged into consolidated skeleton' },
    { id: 'C1-11', text: 'Owner / reviewer name entered' },
    { id: 'C1-12', text: 'TOC explicitly accepted (M4 freeze gate)' },
  ];

  const toggleC1 = (id) => {
    const next = new Set(c1Done);
    if (next.has(id)) next.delete(id); else next.add(id);
    setC1Done(next);
  };

  const c1DoneCount = C1_ITEMS.filter((i) => c1Done.has(i.id)).length;

  const load = async () => {
    setLoading(true);
    try {
      const [st, acc] = await Promise.all([
        api.get('/api/step1/state'),
        api.get('/api/step1/acceptance-status').catch(() => null),
      ]);
      setData(st);
      setAcceptance(acc);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { load(); }, []);

  const blockers = data?.blockers || [];
  const p0Blockers = blockers.filter((b) => b && b.code === 'P0_ENCRYPTED_NEEDS_AUTHORIZED_COPY');
  const isAccepted = Boolean(acceptance?.is_accepted || acceptance?.acceptance_status === 'ACCEPTED_M4');
  const books = data?.books || [];
  // Only books routed to the selected subject are offered here.
  const subjectScope = ctx?.selectedSubject || null;
  const scopedBooks = subjectScope
    ? books.filter((b) => subjectFromPath(b.book_id || b.relative_path || b.title || '') === subjectScope)
    : books;
  const nodes = data?.nodes || [];
  const gaps = data?.gaps || [];
  const coverage = data?.coverage || {};
  const packetFiles = data?.export?.files || [];
  const availableModels = aiInfo?.models?.models || [];

  const filteredNodes = useMemo(() => {
    const q = nodeSearch.trim().toLowerCase();
    if (!q) return nodes;
    return nodes.filter((n) => `${n.id || ''} ${n.title || ''}`.toLowerCase().includes(q));
  }, [nodes, nodeSearch]);

  const runBuild = async () => {
    setLoading(true);
    setBanner(null);
    if (ctx?.setAiStatus) {
      ctx.setAiStatus({
        status: 'running',
        model: includeAi ? (model || 'Step 1 AI') : 'Step 1 Builder',
        task: `Building Step 1 TOC (${selectedBookId || 'all ready books'})...`,
      });
    }
    try {
      const payload = { include_ai: includeAi };
      if (selectedBookId) payload.book_id = selectedBookId;
      if (includeAi && model) payload.model = model;
      const st = await api.post('/api/step1/build', payload);
      setData(st);
      const acc = await api.get('/api/step1/acceptance-status').catch(() => null);
      setAcceptance(acc);
      setBanner({
        type: 'ok',
        text: `Built Step 1 skeleton: ${st.nodes?.length || 0} nodes, ${st.gaps?.length || 0} gap(s).`,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
      if (ctx?.setAiStatus) ctx.setAiStatus({ status: 'idle', model: '', task: '' });
    }
  };

  const merge = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step1/toc/merge', {});
      setBanner({ type: 'ok', text: `Merged TOC (#${res.consolidated_id}). Review nodes & gaps, then accept.` });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const exportPacket = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const pkt = await api.post('/api/step1/export', {});
      setBanner({ type: 'ok', text: `Exported review packet (${(pkt.files || []).length} files).` });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runValidate = async () => {
    setValidating(true);
    setBanner(null);
    try {
      const report = await api.post('/api/step1/validate', {});
      setValidation(report);
      setBanner({
        type: report.ok ? 'ok' : 'warn',
        text: `Step 1 validation ${report.ok ? 'passed' : 'failed'} (${report.checks?.length || 0} checks).`,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setValidating(false);
    }
  };

  const runTest = async () => {
    setTestingStep1(true);
    setBanner(null);
    try {
      const report = await api.post('/api/step1/test', {});
      setTesting(report);
      setBanner({
        type: report.ok ? 'ok' : 'warn',
        text: `Step 1 tests ${report.ok ? 'passed' : 'failed'} (${report.tests?.length || 0} test files).`,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setTestingStep1(false);
    }
  };

  const accept = async () => {
    if (p0Blockers.length) {
      setBanner({ type: 'error', text: p0Blockers[0].message || 'P0 freeze check failed.' });
      return;
    }
    const actor = acceptedBy.trim();
    if (!actor) {
      setBanner({ type: 'warn', text: 'Enter Owner / reviewer name before accepting TOC.' });
      return;
    }
    if (!window.confirm(`Record explicit acceptance by "${actor}"? This unlocks Step 2 Evidence & Placement.`)) return;
    setLoading(true);
    setBanner(null);
    try {
      await api.post('/api/step1/toc/accept', { accepted_by: actor });
      setBanner({ type: 'ok', text: `Consolidated TOC accepted by ${actor}. Step 2 unlocked.` });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  return (
    <section>
      <StepGateBar step="step1" />
      <div className="page-head">
        <div>
          <div className="eyebrow">Step 1 · TOC Extraction, Merge &amp; M4 Freeze Gate</div>
          <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700 }}>TOC &amp; Master Skeleton Builder</h2>
          <p className="muted" style={{ margin: 0 }}>
            Extract book TOCs, map them to the syllabus skeleton, export the review packet, and explicitly freeze TOC acceptance for Step 2.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          <button type="button" className="btn" onClick={load} disabled={loading}>
            <RefreshCw size={14} /> Refresh
          </button>
          {isAccepted && setActiveTab && (
            <button type="button" className="btn btn-success" onClick={() => setActiveTab('step2')}>
              Proceed to Step 2 <ArrowRight size={14} />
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

      {/* P0 Freeze Gate Alert */}
      {p0Blockers.length > 0 && (
        <div className="alert alert-warn" style={{ padding: 14 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 700, marginBottom: 6 }}>
            <ShieldAlert size={16} /> P0 Freeze Blocker Active
          </div>
          {p0Blockers.map((b, i) => (
            <div key={i} style={{ fontSize: 13, marginBottom: 4 }}>
              <strong>{b.filename}</strong> ({b.book_id}) · {b.status}/{b.detail}: {b.message}
            </div>
          ))}
          <div className="muted" style={{ fontSize: 12 }}>
            TOC acceptance remains blocked until an authorized decrypted copy replaces encrypted P0 books.
          </div>
        </div>
      )}

      {/* Status & Actions */}
      <div style={{ display: 'grid', gap: 12, gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', marginBottom: 16 }}>
        <div className="card" style={{ padding: 16 }}>
          <div className="muted" style={{ fontSize: 11, textTransform: 'uppercase', letterSpacing: '0.05em' }}>Workflow Status</div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginTop: 8 }}>
            <span className={`badge ${isAccepted ? 'badge-ok' : 'badge-warn'}`} style={{ fontSize: 12 }}>
              {isAccepted ? 'ACCEPTED_M4 · Step 2 Unlocked' : (acceptance?.acceptance_status || data?.acceptance_status || 'PENDING_M4_REVIEW')}
            </span>
          </div>
          <div className="muted" style={{ fontSize: 12, marginTop: 8 }}>
            {scopedBooks.length} Step-0 book(s) ready in this subject · {nodes.length} skeleton node(s) · {gaps.length} gap(s) ·{' '}
            Coverage: {coverage.nodes_covered ?? 0}/{coverage.nodes_total ?? nodes.length}
          </div>
          {acceptance?.accepted_by && (
            <div style={{ fontSize: 12, marginTop: 6, color: 'var(--success)' }}>
              Accepted by <strong>{acceptance.accepted_by}</strong> on {acceptance.accepted_at}
            </div>
          )}
        </div>

        {/* Step 1 Build Controls */}
        <div className="card" style={{ padding: 16 }}>
          <div style={{ fontWeight: 600, marginBottom: 8 }}>1. Build TOC &amp; Skeleton</div>
          <div style={{ display: 'grid', gap: 8 }}>
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
              <select className="field" value={selectedBookId} onChange={(e) => setSelectedBookId(e.target.value)} style={{ flex: 1, minWidth: 160 }}>
                <option value="">All completed Step-0 books ({scopedBooks.length})</option>
                {scopedBooks.map((b) => (
                  <option key={b.book_id} value={b.book_id}>{b.title || b.book_id}</option>
                ))}
              </select>
            </div>
            <label style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12 }}>
              <input type="checkbox" checked={includeAi} onChange={(e) => setIncludeAi(e.target.checked)} />
              Include free AI skeleton refinement pass
            </label>
            {includeAi && (
              <select className="field" value={model} onChange={(e) => setModel(e.target.value)}>
                <option value="">Auto-select verified free model</option>
                {availableModels.map((m) => (
                  <option key={m.id || m.model} value={m.id || m.model}>{m.label || m.id || m.model}</option>
                ))}
              </select>
            )}
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
              <button type="button" className="btn btn-primary" onClick={runBuild} disabled={loading || books.length === 0}>
                <Hammer size={14} /> Build Skeleton
              </button>
              <button type="button" className="btn" onClick={merge} disabled={loading || nodes.length === 0}>
                <GitMerge size={14} /> Merge TOC
              </button>
              <button type="button" className="btn" onClick={exportPacket} disabled={loading || !data?.has_skeleton}>
                <Download size={14} /> Export Packet
              </button>
              <button type="button" className="btn" onClick={runValidate} disabled={loading || validating}>
                <RefreshCw size={14} /> Validate
              </button>
              <button type="button" className="btn" onClick={runTest} disabled={loading || testingStep1}>
                <CheckCircle size={14} /> Test
              </button>
              <a href="/api/reports/html?step=step1" target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: "none" }}>Open Step 1 Allure Report</a>
            </div>
          </div>
        </div>

        {/* Owner Acceptance Gate */}
        <div className="card" style={{ padding: 16 }}>
          <div style={{ fontWeight: 600, marginBottom: 8 }}>2. Explicit Owner Freeze Acceptance</div>
          <div className="muted" style={{ fontSize: 12, marginBottom: 10 }}>
            Inspect nodes, gaps, and exported coverage before freezing. Never auto-accepted.
          </div>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
            <input
              type="text"
              className="field"
              value={acceptedBy}
              onChange={(e) => setAcceptedBy(e.target.value)}
              placeholder="Reviewer name"
              style={{ flex: 1, minWidth: 120 }}
            />
            <button
              type="button"
              className="btn btn-success"
              onClick={accept}
              disabled={loading || p0Blockers.length > 0 || !acceptance?.has_consolidated}
              title={!acceptance?.has_consolidated ? 'Run Build or Merge TOC first' : p0Blockers.length ? p0Blockers[0].message : 'Freeze consolidated TOC'}
            >
              <CheckCircle size={14} /> Accept TOC
            </button>
          </div>
        </div>
      </div>

      {/* Packet downloads */}
      {packetFiles.length > 0 && (
        <div className="card" style={{ padding: 14, marginBottom: 16 }}>
          <div style={{ fontWeight: 600, marginBottom: 8 }}>Exported Review Packet ({data?.export?.export_dir || 'runtime/step1/export'})</div>
          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
            {packetFiles.map((f) => (
              <a key={f.name} className="btn" href={f.url} download={f.name} style={{ textDecoration: 'none', fontSize: 12 }}>
                <Download size={13} /> {f.name} ({f.bytes} B)
              </a>
            ))}
          </div>
        </div>
      )}

      {/* Blockers & Gaps */}
      {(blockers.length > 0 || gaps.length > 0) && (
        <div style={{ display: 'grid', gap: 12, gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', marginBottom: 16 }}>
          {blockers.length > 0 && (
            <div className="card" style={{ padding: 14 }}>
              <h3 style={{ marginTop: 0, fontSize: 15 }}>Blockers ({blockers.length})</h3>
              <div style={{ display: 'grid', gap: 8 }}>
                {blockers.map((b, i) => (
                  <div key={i} className="card-2" style={{ padding: 10, fontSize: 12 }}>
                    <AlertTriangle size={13} style={{ verticalAlign: 'middle', color: 'var(--warn)', marginRight: 6 }} />
                    <strong>{b.code || 'BLOCKER'}</strong>{b.book_id ? ` [${b.book_id}]` : ''}: {b.message || b.detail}
                  </div>
                ))}
              </div>
            </div>
          )}
          {gaps.length > 0 && (
            <div className="card" style={{ padding: 14 }}>
              <h3 style={{ marginTop: 0, fontSize: 15 }}>Uncovered Skeleton Gaps ({gaps.length})</h3>
              <div style={{ maxHeight: 240, overflow: 'auto', display: 'grid', gap: 6 }}>
                {gaps.map((g, i) => (
                  <div key={i} className="card-2" style={{ padding: 8, fontSize: 12, display: 'flex', justifyContent: 'space-between', gap: 8 }}>
                    <span>{g.detail || g.title || g.reason || 'Uncovered section'}</span>
                    <span className="badge badge-warn" style={{ fontSize: 10, flexShrink: 0 }}>{g.kind || 'GAP'}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
        )}
      {/* Human-Readable Topic & Subtopic TOC */}
      <div className="card" style={{ padding: 16 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 12, flexWrap: 'wrap', marginBottom: 12 }}>
          <div>
            <h3 style={{ margin: 0, fontSize: 16 }}>Table of Contents: Topics &amp; Subtopics ({filteredNodes.length} / {nodes.length})</h3>
            <div className="muted" style={{ fontSize: 11, marginTop: 2 }}>
              Extracted headings from your Markdown books and syllabus outline, indented by Topic / Subtopic level.
            </div>
          </div>
          <div style={{ position: 'relative' }}>
            <Search size={14} style={{ position: 'absolute', left: 9, top: '50%', transform: 'translateY(-50%)', color: 'var(--muted)' }} />
            <input
              type="search"
              className="field"
              value={nodeSearch}
              onChange={(e) => setNodeSearch(e.target.value)}
              placeholder="Search topic or subtopic..."
              style={{ paddingLeft: 28, width: 240 }}
            />
          </div>
        </div>
        {nodes.length === 0 ? (
          <p className="muted" style={{ margin: 0 }}>
            {books.length === 0
              ? 'Complete at least one book extraction in Step 0 first, then return here to build the TOC.'
              : 'Click "Build Skeleton" above to extract TOC headings and generate syllabus topics.'}
          </p>
        ) : (
          <div style={{ maxHeight: 460, overflow: 'auto', display: 'grid', gap: 6 }}>
            {filteredNodes.map((n, idx) => {
              const lvl = Number(n.level || 1);
              const isSub = lvl > 1;
              const statusLabel = n.status === 'COVERED' ? 'Covered in MD' : n.status === 'LEGACY_REFERENCE' ? 'Syllabus Topic' : (n.status || 'Gap');
              const srcCount = (n.source_map || []).length;
              return (
                <div
                  key={n.id || idx}
                  className="card-2"
                  style={{
                    padding: '8px 12px',
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    gap: 10,
                    marginLeft: Math.min(48, Math.max(0, (lvl - 1) * 20)),
                    borderLeft: isSub ? '3px solid var(--accent-2)' : '3px solid var(--accent)',
                  }}
                >
                  <div style={{ minWidth: 0 }}>
                    <div style={{ fontSize: isSub ? 12.5 : 13.5, fontWeight: isSub ? 500 : 700 }}>
                      <ChevronRight size={13} style={{ verticalAlign: 'middle', color: 'var(--muted)' }} /> {n.title || n.id}
                    </div>
                    <div className="muted" style={{ fontSize: 11 }}>
                      {isSub ? `Subtopic (Level ${lvl})` : 'Main Topic'} · {srcCount > 0 ? `${srcCount} MD source section(s)` : 'No MD page range mapped'}
                    </div>
                  </div>
                  <span className={`badge ${n.status === 'COVERED' ? 'badge-ok' : n.status === 'LEGACY_REFERENCE' ? 'badge-accent' : 'badge-warn'}`}>
                    {statusLabel}
                  </span>
                </div>
              );
            })}
          </div>
        )}
      </div>

      {/* Step 1 Validation & Testing Report */}
      {(validation || testing) && (
        <div className="card" style={{ padding: 16, marginBottom: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, gap: 8 }}>
            <h3 style={{ margin: 0, fontSize: 15 }}>Validation &amp; Testing Report</h3>
            <span className={`badge ${(validation?.ok && testing?.ok) ? 'badge-ok' : 'badge-warn'}`}>
              {(validation?.ok ? 'Validation Passed' : 'Validation Failed')} · {(testing?.ok ? 'Tests Passed' : 'Tests Failed')}
            </span>
          </div>
          {validation && (
            <div style={{ marginBottom: 12, padding: 12, background: 'var(--card)', borderRadius: 8, border: '1px solid var(--border)' }}>
              <div style={{ fontWeight: 600, marginBottom: 8 }}>Validation Results ({validation.checks?.length || 0} checks)</div>
              <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))' }}>
                {validation.checks?.map((check, i) => (
                  <div key={i} className="card-2" style={{ padding: 8, fontSize: 12, borderLeft: `4px solid ${check.ok ? 'var(--success)' : 'var(--error)'}` }}>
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
            <div style={{ padding: 12, background: 'var(--card)', borderRadius: 8, border: '1px solid var(--border)' }}>
              <div style={{ fontWeight: 600, marginBottom: 8 }}>Test Results ({testing.tests?.length || 0} test files)</div>
              <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))' }}>
                {testing.tests?.map((test, i) => (
                  <div key={i} className="card-2" style={{ padding: 8, fontSize: 12, borderLeft: `4px solid ${test.ok ? 'var(--success)' : 'var(--error)'}` }}>
                    <div style={{ fontWeight: 600, fontSize: 11 }}>{test.file}</div>
                    <div style={{ fontSize: 11, marginTop: 2, color: test.ok ? 'var(--success)' : 'var(--error)' }}>
                      {test.ok ? 'PASSED' : `FAILED: ${test.error || test.stderr?.slice(0, 100) || 'unknown error'}`}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
      <div className="card" style={{ padding: 14, marginTop: 12 }}>
        {(() => {
          const backendList = Array.isArray(data?.c1_checklist) && data.c1_checklist.length > 0 ? data.c1_checklist : null;
          const passCount = backendList
            ? backendList.filter((c) => String(c.status || '').toUpperCase() === 'PASS').length
            : c1DoneCount;
          const totalCount = backendList ? backendList.length : C1_ITEMS.length;
          const badgeCls = passCount === totalCount ? 'badge-ok' : 'badge-warn';
          return (
            <>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10, gap: 8 }}>
                <h3 style={{ margin: 0, fontSize: 15 }}>Step 1 Checklist (C1-01 to C1-12)</h3>
                <span className={`badge ${badgeCls}`}>
                  {passCount} / {totalCount} PASS
                </span>
              </div>
              {backendList ? (
                <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(240px, 1fr))' }}>
                  {backendList.map((item) => {
                    const st = String(item.status || 'PENDING').toUpperCase();
                    const stCls = st === 'PASS' ? 'badge-ok' : st === 'FAIL' || st === 'BLOCKED' ? 'badge-err' : 'badge-warn';
                    return (
                      <div key={item.id} className="card-2" style={{ padding: 8, fontSize: 12, display: 'flex', flexDirection: 'column', gap: 4 }}>
                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 6 }}>
                          <strong>{item.id} &middot; {item.label || item.name || item.text || ''}</strong>
                          <span className={`badge ${stCls}`}>{st}</span>
                        </div>
                        {(item.reason || item.detail) && (
                          <div style={{ color: 'var(--muted)', fontSize: 11 }}>{item.reason || item.detail}</div>
                        )}
                      </div>
                    );
                  })}
                </div>
              ) : (
                <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(200px, 1fr))' }}>
                  {C1_ITEMS.map((item) => {
                    const done = c1Done.has(item.id);
                    return (
                      <label
                        key={item.id}
                        className="card-2"
                        style={{ padding: 8, display: 'flex', gap: 8, alignItems: 'center', cursor: 'pointer', fontSize: 12 }}
                        onClick={() => toggleC1(item.id)}
                      >
                        <input type="checkbox" checked={done} readOnly />
                        <div style={{ flex: 1, opacity: done ? 0.6 : 1 }}>
                          {item.id} &middot; {item.text}
                        </div>
                      </label>
                    );
                  })}
                </div>
              )}
            </>
          );
        })()}
      </div>
     </section>
  );
}
