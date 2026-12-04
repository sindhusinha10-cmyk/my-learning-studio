import React, { useState, useEffect, useRef, useContext, useMemo } from 'react';
import {
  Upload, FileText, ShieldAlert, CheckCircle, AlertTriangle, X,
  RefreshCw, Search, Play, Eye, Image as ImageIcon, Cpu, ArrowRight, Square
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';

const SUBJECTS = [
  ['modern', 'Modern History'],
  ['ancient', 'Ancient History'],
  ['medieval', 'Medieval History'],
  ['polity', 'Polity & Governance'],
  ['economy', 'Economy'],
  ['geography', 'Geography'],
  ['science', 'Science & Tech'],
  ['language', 'Language & Literature'],
  ['exam', 'Exam / PYQ'],
  ['other', 'Other'],
];

function getBookState(book) {
  const s = book?.latest?.status || '';
  if (s === 'QUEUED' || s === 'RUNNING') return 'in_progress';
  if (s === 'INTERRUPTED') return 'interrupted';
  if (s === 'ERROR') return 'error';
  if (s === 'COMPLETED' || book?.md || book?.linked_md) return 'completed';
  if (s === 'INSPECTED' || book?.inspected) return 'inspected';
  return 'not_started';
}

function fmtBytes(n) {
  if (!n || n <= 0) return '0 B';
  if (n < 1024) return `${n} B`;
  if (n < 1048576) return `${(n / 1024).toFixed(1)} KB`;
  return `${(n / 1048576).toFixed(1)} MB`;
}

export default function Step0View() {
  const ctx = useContext(ApiContext);
  const refreshGlobal = ctx?.refresh;
  const setActiveTab = ctx?.setActiveTab;
  const aiInfo = ctx?.aiInfo;

  const [books, setBooks] = useState([]);
  const [preconverted, setPreconverted] = useState([]);
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null); // { type: 'ok'|'error'|'warn', text }

  const [filter, setFilter] = useState('all');
  const [search, setSearch] = useState('');
  const [selectedBooks, setSelectedBooks] = useState(new Set());

  // Batch / Job execution parameters
  const [action, setAction] = useState('convert');
  const [engine, setEngine] = useState('auto');
  const [language, setLanguage] = useState('eng');
  const [workers, setWorkers] = useState(2);

  // Upload & note form
  const [subject, setSubject] = useState('modern');
  const [uploading, setUploading] = useState(false);
  const fileRef = useRef(null);
  const [noteTitle, setNoteTitle] = useState('');
  const [noteText, setNoteText] = useState('');
  const [savingNote, setSavingNote] = useState(false);

  // Inspection / Artifact modal
  const [modal, setModal] = useState(null); // { title, subtitle, kind, text, figures, jobId, checkImages, aiDiff, downloadUrl }
  const [busyBookId, setBusyBookId] = useState('');

  const loadBooks = async (silent = false) => {
    if (!silent) setLoading(true);
    try {
      const data = await api.get('/api/catalog');
      setBooks(data.books || []);
      setPreconverted(data.preconverted_mds || []);
    } catch (e) {
      setBanner({ type: 'error', text: 'Failed to load catalog: ' + (e.message || e) });
    } finally {
      if (!silent) setLoading(false);
    }
  };

  useEffect(() => {
    loadBooks();
  }, []);

  // Poll catalog while jobs are active
  const hasRunning = books.some((b) => ['QUEUED', 'RUNNING'].includes(b?.latest?.status || ''));
  useEffect(() => {
    if (!hasRunning) return undefined;
    const id = setInterval(() => { loadBooks(true); }, 3500);
    return () => clearInterval(id);
  }, [hasRunning]);

  const counts = useMemo(() => {
    const c = { all: books.length, completed: 0, inspected: 0, not_started: 0, in_progress: 0, error: 0, interrupted: 0, not_completed: 0 };
    for (const b of books) {
      const st = getBookState(b);
      if (c[st] !== undefined) c[st] += 1;
      if (st !== 'completed') c.not_completed += 1;
    }
    return c;
  }, [books]);

  const filteredBooks = useMemo(() => {
    const q = search.trim().toLowerCase();
    return books.filter((b) => {
      const st = getBookState(b);
      if (filter === 'not_completed' && st === 'completed') return false;
      if (filter !== 'all' && filter !== 'not_completed' && st !== filter) return false;
      if (q) {
        const hay = `${b.title || ''} ${b.relative_path || ''} ${b.id || ''}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [books, filter, search]);

  const selectedFilteredCount = filteredBooks.filter((b) => selectedBooks.has(b.id)).length;

  const toggleSelect = (id) => {
    const next = new Set(selectedBooks);
    if (next.has(id)) next.delete(id);
    else next.add(id);
    setSelectedBooks(next);
  };

  const handleScan = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/scan', {});
      setBanner({ type: 'ok', text: `Source folders rescanned (${res.books_found ?? books.length} books indexed).` });
      await loadBooks(true);
      refreshGlobal?.();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const handleTextOnly = async (dryRun) => {
    if (!dryRun && !window.confirm('Queue conversion for all eligible text-only PDFs without existing MDs?')) return;
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/convert-text-only', { dry_run: dryRun });
      const candidates = res.eligible_count ?? res.candidates?.length ?? res.queued ?? 0;
      setBanner({
        type: 'ok',
        text: dryRun
          ? `Dry run: ${candidates} text-only book(s) ready for fast native conversion.`
          : `Queued ${res.queued ?? candidates} text-only conversion job(s) (${(res.skipped || []).length} skipped).`,
      });
      if (!dryRun) {
        await loadBooks(true);
        refreshGlobal?.();
      }
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const handleBatchStart = async () => {
    const bookIds = Array.from(selectedBooks);
    if (!bookIds.length) return;
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/batch-start', {
        book_ids: bookIds,
        action,
        engine,
        language,
        workers: Number(workers) || 2,
      });
      setBanner({
        type: 'ok',
        text: `Batch "${action}" started: ${res.queued || 0} queued, ${(res.skipped || []).length} skipped.`,
      });
      setSelectedBooks(new Set());
      await loadBooks(true);
      refreshGlobal?.();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const handleSingleStart = async (book, jobAction) => {
    setBusyBookId(book.id);
    setBanner(null);
    try {
      const res = await api.post('/api/start', {
        book_id: book.id,
        action: jobAction,
        engine,
        language,
        workers: Number(workers) || 2,
      });
      setBanner({ type: 'ok', text: `Started ${jobAction} for "${book.title || book.id}" (job ${res.job_id}).` });
      await loadBooks(true);
      refreshGlobal?.();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setBusyBookId('');
    }
  };

  const handleCancel = async (jobId, title) => {
    setBanner(null);
    try {
      await api.post('/api/cancel', { job_id: jobId });
      setBanner({ type: 'warn', text: `Cancelled job for "${title}".` });
      await loadBooks(true);
      refreshGlobal?.();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    }
  };

  const handleCheckImages = async (book) => {
    setBusyBookId(book.id);
    setBanner(null);
    try {
      const res = await api.post('/api/check-images', { book_id: book.id });
      setModal({
        kind: 'check_images',
        title: `Image & Layout Check: ${book.title || book.id}`,
        subtitle: `${res.status} · ${res.page_count} pages`,
        checkImages: res,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setBusyBookId('');
    }
  };

  const handleAiDiffCheck = async (book) => {
    setBusyBookId(book.id);
    setBanner(null);
    try {
      const preferred = aiInfo?.ai_config?.model || undefined;
      const res = await api.post('/api/ai-diff-check', { book_id: book.id, preferred_model: preferred });
      setModal({
        kind: 'ai_diff',
        title: `AI Diff Check: ${book.title || book.id}`,
        subtitle: `${res.label || 'AI_DIFF_CHECK'} · ${res.model_used || res.provider || 'Free router'}`,
        aiDiff: res,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setBusyBookId('');
    }
  };

  const openArtifact = async (book, kind) => {
    const jobId = book?.md?.id || book?.latest?.id;
    try {
      if (kind === 'linked_md' && book?.linked_md?.relative_path) {
        const res = await api.get(`/api/existing-md?path=${encodeURIComponent(book.linked_md.relative_path)}`);
        setModal({
          kind: 'text',
          title: `Linked MD: ${book.title}`,
          subtitle: `${book.linked_md.relative_path} (${fmtBytes(res.bytes)}${res.truncated ? ', preview truncated' : ''})`,
          text: res.text,
          downloadUrl: `/api/existing-md?path=${encodeURIComponent(book.linked_md.relative_path)}&download=1`,
        });
        return;
      }
      if (!jobId) return;
      if (kind === 'figures') {
        const res = await api.get(`/api/artifact?job=${encodeURIComponent(jobId)}&kind=figures`);
        setModal({
          kind: 'figures',
          title: `Extracted Figures: ${book.title}`,
          subtitle: `${(res.figures || []).length} image(s) extracted`,
          jobId,
          figures: res.figures || [],
          note: res.note || '',
        });
        return;
      }
      const res = await api.get(`/api/artifact?job=${encodeURIComponent(jobId)}&kind=${kind}`);
      setModal({
        kind: 'text',
        title: `${kind.toUpperCase()} Preview: ${book.title}`,
        subtitle: `${fmtBytes(res.bytes)}${res.truncated ? ' (preview truncated to 750 KB)' : ''}`,
        text: res.text,
        downloadUrl: `/api/artifact?job=${encodeURIComponent(jobId)}&kind=${kind}&download=1`,
      });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    }
  };

  const uploadFiles = async () => {
    const files = Array.from(fileRef.current?.files || []);
    if (!files.length) {
      setBanner({ type: 'warn', text: 'Select one or more .pdf, .md, or .txt files first.' });
      return;
    }
    setUploading(true);
    setBanner(null);
    let okCount = 0;
    const errors = [];
    for (const file of files) {
      const form = new FormData();
      form.append('subject', subject);
      form.append('file', file);
      try {
        await api.post('/api/step0/ingest', form, true);
        okCount += 1;
      } catch (e) {
        errors.push(`${file.name}: ${e.message || e}`);
      }
    }
    setUploading(false);
    if (fileRef.current) fileRef.current.value = '';
    if (errors.length) {
      setBanner({ type: okCount ? 'warn' : 'error', text: `Uploaded ${okCount}/${files.length}. Errors: ${errors.join(' | ')}` });
    } else {
      setBanner({ type: 'ok', text: `Uploaded ${okCount} file(s) under subject "${subject}" and rescanned sources.` });
    }
    await loadBooks(true);
    refreshGlobal?.();
  };

  const saveNote = async () => {
    if (!noteText.trim()) {
      setBanner({ type: 'warn', text: 'Enter coaching note text before saving.' });
      return;
    }
    setSavingNote(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step0/note', {
        title: noteTitle.trim() || `${subject}_note`,
        text: noteText,
        subject,
      });
      setBanner({ type: 'ok', text: `Saved note (${res.bytes || noteText.length} bytes) to ${res.relative_path || 'sources/notes'}.` });
      setNoteTitle('');
      setNoteText('');
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setSavingNote(false);
    }
  };

  const filterChips = [
    { key: 'all', label: 'All', count: counts.all },
    { key: 'completed', label: 'Ready', count: counts.completed },
    { key: 'not_completed', label: 'Not Ready', count: counts.not_completed },
    { key: 'not_started', label: 'Not Started', count: counts.not_started },
    { key: 'inspected', label: 'Inspected', count: counts.inspected },
    { key: 'in_progress', label: 'Running/Queued', count: counts.in_progress },
    { key: 'interrupted', label: 'Interrupted', count: counts.interrupted },
    { key: 'error', label: 'Error', count: counts.error },
  ].filter((c) => !['interrupted', 'error', 'inspected'].includes(c.key) || c.count > 0);

  return (
    <section>
      <div className="page-head">
        <div>
          <div className="eyebrow">Step 0 · Local Intake &amp; Extraction</div>
          <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700 }}>Intake, OCR &amp; Book Inspection</h2>
          <p className="muted" style={{ margin: 0 }}>
            Inspect PDFs, run deterministic OCR/native Markdown extraction, verify page counts, or upload new sources &amp; notes.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          <button type="button" className="btn" onClick={handleScan} disabled={loading}>
            <RefreshCw size={14} /> Rescan Sources
          </button>
          <button type="button" className="btn" onClick={() => handleTextOnly(true)} disabled={loading} title="Preview how many un-converted books are pure text PDFs">
            Text-Only Dry Run
          </button>
          <button type="button" className="btn btn-primary" onClick={() => handleTextOnly(false)} disabled={loading}>
            <Play size={14} /> Convert Text-Only
          </button>
          {counts.completed > 0 && setActiveTab && (
            <button type="button" className="btn btn-success" onClick={() => setActiveTab('step1')}>
              Continue to Step 1 <ArrowRight size={14} />
            </button>
          )}
        </div>
      </div>

      {banner && (
        <div className={`alert alert-${banner.type}`} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 12 }}>
          <span>{banner.text}</span>
          <button type="button" onClick={() => setBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer' }} aria-label="Dismiss message">
            <X size={15} />
          </button>
        </div>
      )}

      {/* Summary metrics */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', gap: 10, marginBottom: 14 }}>
        <div className="card-2" style={{ padding: 12 }}>
          <div className="muted" style={{ fontSize: 11 }}>Total Books</div>
          <div style={{ fontSize: 22, fontWeight: 700 }}>{counts.all}</div>
        </div>
        <div className="card-2" style={{ padding: 12 }}>
          <div className="muted" style={{ fontSize: 11 }}>Ready (MD / Linked)</div>
          <div style={{ fontSize: 22, fontWeight: 700, color: 'var(--success)' }}>{counts.completed}</div>
        </div>
        <div className="card-2" style={{ padding: 12 }}>
          <div className="muted" style={{ fontSize: 11 }}>Running / Queued</div>
          <div style={{ fontSize: 22, fontWeight: 700, color: 'var(--accent-2)' }}>{counts.in_progress}</div>
        </div>
        <div className="card-2" style={{ padding: 12 }}>
          <div className="muted" style={{ fontSize: 11 }}>Errors / Interrupted</div>
          <div style={{ fontSize: 22, fontWeight: 700, color: counts.error + counts.interrupted > 0 ? 'var(--danger)' : 'var(--muted)' }}>
            {counts.error + counts.interrupted}
          </div>
        </div>
        <div className="card-2" style={{ padding: 12 }}>
          <div className="muted" style={{ fontSize: 11 }}>Pre-converted MDs</div>
          <div style={{ fontSize: 22, fontWeight: 700 }}>{preconverted.length}</div>
        </div>
      </div>

      {/* Filter & Search Toolbar */}
      <div className="card" style={{ padding: 12, marginBottom: 12 }}>
        <div style={{ display: 'flex', gap: 10, alignItems: 'center', flexWrap: 'wrap', justifyContent: 'space-between' }}>
          <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', alignItems: 'center' }}>
            {filterChips.map((chip) => {
              const active = filter === chip.key;
              return (
                <button
                  key={chip.key}
                  type="button"
                  onClick={() => setFilter(chip.key)}
                  className="btn"
                  style={{
                    padding: '4px 10px',
                    fontSize: 12,
                    background: active ? 'var(--accent)' : 'var(--surface-2)',
                    color: active ? '#fff' : 'var(--text)',
                    borderColor: active ? 'var(--accent)' : 'var(--border)',
                  }}
                >
                  {chip.label} ({chip.count})
                </button>
              );
            })}
          </div>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
            <div style={{ position: 'relative' }}>
              <Search size={14} style={{ position: 'absolute', left: 9, top: '50%', transform: 'translateY(-50%)', color: 'var(--muted)' }} />
              <input
                type="search"
                className="field"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search title or path..."
                style={{ paddingLeft: 28, width: 210 }}
              />
            </div>
            <button type="button" className="btn" style={{ padding: '5px 10px', fontSize: 12 }} onClick={() => setSelectedBooks(new Set(filteredBooks.map((b) => b.id)))}>
              Select filtered
            </button>
            <button type="button" className="btn" style={{ padding: '5px 10px', fontSize: 12 }} onClick={() => setSelectedBooks(new Set())} disabled={selectedBooks.size === 0}>
              Clear ({selectedBooks.size})
            </button>
          </div>
        </div>
      </div>

      {/* Batch Execution Bar */}
      {selectedBooks.size > 0 && (
        <div className="card" style={{ padding: 12, marginBottom: 12, borderColor: 'var(--accent)' }}>
          <div style={{ display: 'flex', gap: 10, alignItems: 'center', flexWrap: 'wrap', justifyContent: 'space-between' }}>
            <div style={{ fontSize: 13, fontWeight: 600 }}>
              {selectedBooks.size} selected ({selectedFilteredCount} in current view)
            </div>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
              <label style={{ fontSize: 12 }}>
                Action{' '}
                <select className="field" value={action} onChange={(e) => setAction(e.target.value)}>
                  <option value="convert">Convert to MD</option>
                  <option value="inspect">Inspect Only</option>
                </select>
              </label>
              <label style={{ fontSize: 12 }}>
                Engine{' '}
                <select className="field" value={engine} onChange={(e) => setEngine(e.target.value)}>
                  <option value="auto">Auto</option>
                  <option value="pypdf">PyPDF (native text)</option>
                  <option value="pymupdf4llm">PyMuPDF4LLM (layout)</option>
                  <option value="pdfplumber">PDFPlumber (tables)</option>
                  <option value="rapidocr">RapidOCR</option>
                  <option value="tesseract">Tesseract</option>
                </select>
              </label>
              <label style={{ fontSize: 12 }}>
                Lang{' '}
                <select className="field" value={language} onChange={(e) => setLanguage(e.target.value)}>
                  <option value="eng">English</option>
                  <option value="hin">Hindi</option>
                  <option value="hin+eng">Hindi + English</option>
                </select>
              </label>
              <label style={{ fontSize: 12 }}>
                Page workers{' '}
                <select className="field" value={workers} onChange={(e) => setWorkers(Number(e.target.value))}>
                  {[1, 2, 3, 4].map((w) => <option key={w} value={w}>{w}</option>)}
                </select>
              </label>
              <button type="button" className="btn btn-primary" onClick={handleBatchStart} disabled={loading}>
                <Play size={14} /> Run Batch ({selectedBooks.size})
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Book Catalog Grid */}
      <div className="card" style={{ padding: 14, marginBottom: 16 }}>
        {loading && books.length === 0 ? (
          <p className="muted" style={{ textAlign: 'center', padding: 24 }}>Loading book catalog...</p>
        ) : filteredBooks.length === 0 ? (
          <p className="muted" style={{ textAlign: 'center', padding: 24 }}>
            {books.length === 0
              ? 'No books discovered yet. Upload PDFs below or click "Rescan Sources".'
              : 'No books match the current filter/search.'}
          </p>
        ) : (
          <div style={{ display: 'grid', gap: 12, gridTemplateColumns: 'repeat(auto-fill, minmax(330px, 1fr))' }}>
            {filteredBooks.map((book) => {
              const st = getBookState(book);
              const isSelected = selectedBooks.has(book.id);
              const progress = book.latest?.progress;
              const borderColor = isSelected
                ? 'var(--accent)'
                : st === 'error'
                  ? 'var(--danger)'
                  : st === 'interrupted'
                    ? 'var(--warn)'
                    : 'var(--border)';
              const statusBadge = {
                completed: { cls: 'badge-ok', text: book.md ? 'MD Ready' : 'Linked MD' },
                inspected: { cls: 'badge-accent', text: 'Inspected' },
                in_progress: { cls: 'badge-accent', text: book.latest?.status || 'Running' },
                interrupted: { cls: 'badge-warn', text: 'Interrupted' },
                error: { cls: 'badge-danger', text: 'Error' },
                not_started: { cls: 'badge', text: 'Not Started' },
              }[st];

              const hasGeneratedMd = Boolean(book.md?.id);
              const hasLinkedMd = Boolean(book.linked_md?.relative_path);
              const activeJobId = book.latest?.id;

              return (
                <div
                  key={book.id}
                  onClick={() => toggleSelect(book.id)}
                  style={{
                    border: `1px solid ${borderColor}`,
                    borderRadius: 10,
                    background: 'var(--surface-2)',
                    padding: 13,
                    cursor: 'pointer',
                    display: 'flex',
                    flexDirection: 'column',
                    gap: 8,
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8 }}>
                    <div style={{ minWidth: 0, flex: 1 }}>
                      <div style={{ fontWeight: 600, fontSize: 14, wordBreak: 'break-word' }}>
                        {book.title || book.id}
                      </div>
                      <div className="muted" style={{ fontSize: 11, marginTop: 2, wordBreak: 'break-all' }}>
                        {book.relative_path || book.id} · {fmtBytes(book.bytes)}
                      </div>
                    </div>
                    <input
                      type="checkbox"
                      checked={isSelected}
                      onChange={() => {}}
                      aria-label={`Select ${book.title || book.id}`}
                      style={{ transform: 'scale(1.15)', marginTop: 3 }}
                    />
                  </div>

                  <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', alignItems: 'center' }}>
                    <span className={`badge ${statusBadge.cls}`}>{statusBadge.text}</span>
                    {book.missing && <span className="badge badge-danger">Source Missing</span>}
                    {book.source_changed && !book.missing && <span className="badge badge-warn">Source Changed</span>}
                    {book.prior_md_stale && <span className="badge badge-warn">Stale MD</span>}
                    {book.language && book.language !== 'unknown' && <span className="badge">{book.language}</span>}
                  </div>

                  {st === 'in_progress' && progress && (
                    <div>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11, marginBottom: 3 }}>
                        <span>{progress.done_pages || 0} done{progress.working_pages?.length ? ` · active p.${progress.working_pages.join(',')}` : ''}</span>
                        <span>{progress.percent || 0}%</span>
                      </div>
                      <div style={{ height: 6, borderRadius: 4, background: 'var(--bg)', overflow: 'hidden' }}>
                        <div style={{ width: `${progress.percent || 0}%`, height: '100%', background: 'var(--accent)' }} />
                      </div>
                    </div>
                  )}

                  {book.latest?.error && (
                    <div style={{ fontSize: 11, color: 'var(--danger)', wordBreak: 'break-word' }}>
                      {book.latest.error.slice(0, 140)}
                    </div>
                  )}

                  {/* Per-book actions */}
                  <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginTop: 'auto', paddingTop: 4 }} onClick={(e) => e.stopPropagation()}>
                    {st === 'in_progress' && activeJobId ? (
                      <button type="button" className="btn btn-warn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => handleCancel(activeJobId, book.title || book.id)}>
                        <Square size={11} /> Cancel
                      </button>
                    ) : (
                      <>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id || book.missing} onClick={() => handleSingleStart(book, 'inspect')}>
                          <Eye size={11} /> Inspect
                        </button>
                        <button type="button" className="btn btn-primary" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id || book.missing} onClick={() => handleSingleStart(book, 'convert')}>
                          <Play size={11} /> Convert
                        </button>
                      </>
                    )}
                    <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id || book.missing} onClick={() => handleCheckImages(book)}>
                      <ImageIcon size={11} /> Images
                    </button>
                    {(hasGeneratedMd || hasLinkedMd) && (
                      <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id} onClick={() => handleAiDiffCheck(book)} title="Compare PDF sample against Markdown using configured free model">
                        <Cpu size={11} /> AI Diff
                      </button>
                    )}
                    {hasGeneratedMd && (
                      <>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'md')}>MD</button>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'pages')}>Pages</button>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'figures')}>Figures</button>
                      </>
                    )}
                    {!hasGeneratedMd && hasLinkedMd && (
                      <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'linked_md')}>Linked MD</button>
                    )}
                    {activeJobId && (
                      <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'log')}>Log</button>
                    )}
                    {!book.missing && (
                      <a className="btn" style={{ padding: '4px 8px', fontSize: 11, textDecoration: 'none' }} href={`/api/book-pdf?book_id=${encodeURIComponent(book.id)}`} target="_blank" rel="noreferrer">
                        PDF
                      </a>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>

      {/* Upload & Notes Row */}
      <div style={{ display: 'grid', gap: 16, gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))' }}>
        <div className="card" style={{ padding: 18 }}>
          <h3 style={{ marginTop: 0, display: 'flex', alignItems: 'center', gap: 8 }}>
            <Upload size={16} /> Upload PDFs or Notes (.pdf, .md, .txt)
          </h3>
          <div style={{ display: 'grid', gap: 10 }}>
            <label style={{ fontSize: 13 }}>
              Subject
              <select className="field" value={subject} onChange={(e) => setSubject(e.target.value)} style={{ width: '100%', marginTop: 4 }}>
                {SUBJECTS.map(([val, label]) => <option key={val} value={val}>{label}</option>)}
              </select>
            </label>
            <input ref={fileRef} type="file" multiple accept=".pdf,.md,.txt" className="field" />
            <div>
              <button type="button" className="btn btn-primary" onClick={uploadFiles} disabled={uploading}>
                <Upload size={14} /> {uploading ? 'Uploading...' : 'Upload & Rescan'}
              </button>
            </div>
          </div>
        </div>

        <div className="card" style={{ padding: 18 }}>
          <h3 style={{ marginTop: 0, display: 'flex', alignItems: 'center', gap: 8 }}>
            <FileText size={16} /> Paste Coaching Note
          </h3>
          <div style={{ display: 'grid', gap: 10 }}>
            <input
              type="text"
              className="field"
              value={noteTitle}
              onChange={(e) => setNoteTitle(e.target.value)}
              placeholder="Note title (optional, defaults to subject_note)"
            />
            <textarea
              className="field"
              value={noteText}
              onChange={(e) => setNoteText(e.target.value)}
              rows={5}
              placeholder="Paste coaching notes, factual tables, or errata..."
              style={{ width: '100%', resize: 'vertical' }}
            />
            <div>
              <button type="button" className="btn btn-primary" onClick={saveNote} disabled={savingNote || !noteText.trim()}>
                {savingNote ? 'Saving...' : 'Save Note to Sources'}
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Inspection / Artifact Preview Modal */}
      {modal && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={modal.title}
          style={{
            position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.65)', zIndex: 80,
            display: 'flex', alignItems: 'center', justifyContent: 'center', padding: 20,
          }}
          onClick={() => setModal(null)}
        >
          <div
            className="card"
            style={{ width: '100%', maxWidth: 880, maxHeight: '86vh', display: 'flex', flexDirection: 'column', padding: 18 }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, marginBottom: 10 }}>
              <div>
                <h3 style={{ margin: 0 }}>{modal.title}</h3>
                {modal.subtitle && <div className="muted" style={{ fontSize: 12, marginTop: 2 }}>{modal.subtitle}</div>}
              </div>
              <div style={{ display: 'flex', gap: 8 }}>
                {modal.downloadUrl && (
                  <a className="btn" href={modal.downloadUrl} download style={{ textDecoration: 'none' }}>Download Full</a>
                )}
                <button type="button" className="btn" onClick={() => setModal(null)} aria-label="Close modal">
                  <X size={15} />
                </button>
              </div>
            </div>

            <div style={{ overflow: 'auto', flex: 1 }}>
              {modal.kind === 'text' && (
                <pre style={{ margin: 0, background: 'var(--bg)', padding: 12, borderRadius: 8, fontSize: 12, whiteSpace: 'pre-wrap' }}>
                  {modal.text || '(empty)'}
                </pre>
              )}

              {modal.kind === 'figures' && (
                <div>
                  {modal.note && <p className="muted" style={{ marginTop: 0 }}>{modal.note}</p>}
                  {!modal.figures?.length ? (
                    <p className="muted">No figures extracted for this job.</p>
                  ) : (
                    <div style={{ display: 'grid', gap: 12, gridTemplateColumns: 'repeat(auto-fill, minmax(220px, 1fr))' }}>
                      {modal.figures.map((fig) => {
                        const fileName = String(fig.file || '').split('/').pop();
                        const src = `/api/artifact?job=${encodeURIComponent(modal.jobId)}&kind=figure&name=${encodeURIComponent(fileName)}`;
                        return (
                          <div key={fig.file} className="card-2" style={{ padding: 10 }}>
                            <img src={src} alt={`Page ${fig.page}`} style={{ width: '100%', borderRadius: 6, background: '#fff' }} />
                            <div style={{ fontSize: 11, marginTop: 6, display: 'flex', justifyContent: 'space-between' }}>
                              <span>Page {fig.page}</span>
                              <a href={src + '&download=1'} style={{ color: 'var(--accent-2)' }}>Download</a>
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  )}
                </div>
              )}

              {modal.kind === 'check_images' && modal.checkImages && (
                <div style={{ display: 'grid', gap: 12 }}>
                  <div className="card-2" style={{ padding: 12 }}>
                    <div style={{ fontWeight: 600, marginBottom: 4 }}>{modal.checkImages.recommended_framework}</div>
                    <div style={{ fontSize: 13 }}>{modal.checkImages.suggestion}</div>
                  </div>
                  <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(140px, 1fr))', gap: 8 }}>
                    <div className="card-2" style={{ padding: 10 }}><div className="muted" style={{ fontSize: 11 }}>Pages</div><strong>{modal.checkImages.page_count}</strong></div>
                    <div className="card-2" style={{ padding: 10 }}><div className="muted" style={{ fontSize: 11 }}>Native Text</div><strong>{modal.checkImages.native_pages}</strong></div>
                    <div className="card-2" style={{ padding: 10 }}><div className="muted" style={{ fontSize: 11 }}>Low-Text / Scanned</div><strong>{modal.checkImages.low_text_pages}</strong></div>
                    <div className="card-2" style={{ padding: 10 }}><div className="muted" style={{ fontSize: 11 }}>Embedded Images</div><strong>{modal.checkImages.images_found}</strong></div>
                  </div>
                  <div className="card-2" style={{ padding: 12 }}>
                    <div style={{ fontWeight: 600, marginBottom: 6 }}>Installed Frameworks</div>
                    {(modal.checkImages.frameworks || []).map((fw) => (
                      <div key={fw.name} style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, padding: '4px 0', borderTop: '1px solid var(--border)' }}>
                        <span><strong>{fw.name}</strong> · <span className="muted">{fw.role}</span></span>
                        <span className={`badge ${fw.installed ? 'badge-ok' : 'badge-warn'}`}>{fw.installed ? 'Installed' : 'Missing'}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {modal.kind === 'ai_diff' && modal.aiDiff && (
                <div style={{ display: 'grid', gap: 12 }}>
                  {modal.aiDiff.reason && (
                    <div className="alert alert-warn" style={{ marginBottom: 0 }}>
                      {modal.aiDiff.reason}
                    </div>
                  )}
                  <div className="card-2" style={{ padding: 12 }}>
                    <div style={{ fontWeight: 600, marginBottom: 6 }}>Summary</div>
                    <div style={{ fontSize: 13, whiteSpace: 'pre-wrap' }}>{modal.aiDiff.summary || 'No model summary returned.'}</div>
                  </div>
                  <div className="card-2" style={{ padding: 12 }}>
                    <div style={{ fontWeight: 600, marginBottom: 6 }}>Deterministic &amp; AI Findings ({(modal.aiDiff.differences || []).length})</div>
                    <ul style={{ margin: 0, paddingLeft: 18, fontSize: 13, display: 'grid', gap: 4 }}>
                      {(modal.aiDiff.differences || []).map((d, i) => <li key={i}>{d}</li>)}
                    </ul>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
