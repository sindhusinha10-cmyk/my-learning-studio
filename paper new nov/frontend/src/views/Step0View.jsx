import React, { useState, useEffect, useRef, useContext, useMemo } from 'react';
import {
  Upload, FileText, ShieldAlert, CheckCircle, AlertTriangle, X,
  RefreshCw, Search, Play, Eye, Image as ImageIcon, Cpu, ArrowRight, Square,
  BookOpen, Layers
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';
import { bookState as getBookState, bucketByKey, isEncryptedBook, subjectFromPath, subjectLabel } from '../lib/subjects.js';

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

// Subject derivation is shared with Home and the header so counts cannot drift.
// subjectFromPath returns a bucket id; getBookSubject keeps the id contract.
function getBookSubject(book) {
  return subjectFromPath(book?.relative_path || book?.path || book?.id || '');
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
  const openSettings = ctx?.openSettings;
  const aiInfo = ctx?.aiInfo;

  const [books, setBooks] = useState([]);
  const [preconverted, setPreconverted] = useState([]);
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null); // { type: 'ok'|'error'|'warn', text }

  const [filter, setFilter] = useState('all');
  // Scoped to the subject selected on Home or in the header. There is no
  // local override, so this view can never show another subject's state.
  const subjectFilter = ctx?.selectedSubject || 'all';
  const setSubjectFilter = (value) => {
    if (ctx?.setSelectedSubject) ctx.setSelectedSubject(value === 'all' ? null : value);
  };
  const [search, setSearch] = useState('');
  const [page, setPage] = useState(0);
  const PAGE_SIZE = 24;
  const [selectedBooks, setSelectedBooks] = useState(new Set());
  const [expandedBookId, setExpandedBookId] = useState('');
  const [pipelineStatus, setPipelineStatus] = useState(null);
  const [allureSummary, setAllureSummary] = useState(null);
  const [validating, setValidating] = useState(false);
  const [validationReport, setValidationReport] = useState(null);
  const [step0Latest, setStep0Latest] = useState({ validation: null, testing: null, loaded: false });

  // Batch / Job execution parameters
  const [action, setAction] = useState('convert');
  const [engine, setEngine] = useState('auto');
  const [language, setLanguage] = useState('eng');
  const [workers, setWorkers] = useState(2);

  // Upload & note form
  // Upload target follows the selected subject so a file cannot silently land
  // in a different subject than the one being worked on.
  const [subject, setSubject] = useState(() => bucketByKey(subjectFilter)?.key || 'modern');
  useEffect(() => {
    const key = bucketByKey(subjectFilter)?.key;
    if (key) setSubject(key);
  }, [subjectFilter]);
  const [uploading, setUploading] = useState(false);
  const fileRef = useRef(null);
  const [pdfPathInput, setPdfPathInput] = useState('');
  const [addingPath, setAddingPath] = useState(false);
  const [noteTitle, setNoteTitle] = useState('');
  const [noteText, setNoteText] = useState('');
  const [savingNote, setSavingNote] = useState(false);
  const [textAnalysis, setTextAnalysis] = useState(null);

  // Step 0 Link Material (Existing Book vs. New Book / Notes / Current Affairs)
  const [linkedMaterialsData, setLinkedMaterialsData] = useState(null);
  const [loadingLinkedMaterials, setLoadingLinkedMaterials] = useState(false);
  const [linkMode, setLinkMode] = useState('link_existing'); // 'link_existing' | 'new_book'
  const [linkTargetBookId, setLinkTargetBookId] = useState('');
  const [linkMaterialType, setLinkMaterialType] = useState('notes'); // 'book' | 'notes' | 'current_affairs'
  const [linkTitle, setLinkTitle] = useState('');
  const [linkContent, setLinkContent] = useState('');
  const [linkSourcePath, setLinkSourcePath] = useState('');
  const [linkingMaterial, setLinkingMaterial] = useState(false);
  const [linkResult, setLinkResult] = useState(null);

  // StudyForge Topic -> Subtopics -> Multi-Prompt Draft
  const [topicName, setTopicName] = useState('');
  const [seedSubtopics, setSeedSubtopics] = useState('');
  const [topicDepth, setTopicDepth] = useState('comprehensive');
  const [discoveringTopic, setDiscoveringTopic] = useState(false);
  const [draftingTopic, setDraftingTopic] = useState(false);
  const [topicScope, setTopicScope] = useState(null);
  const [selectedSubtopics, setSelectedSubtopics] = useState([]);
  const [topicDraftResult, setTopicDraftResult] = useState(null);

  // Inspection / Artifact modal
  const [modal, setModal] = useState(null); // { title, subtitle, kind, text, figures, jobId, checkImages, aiDiff, downloadUrl }
  const [busyBookId, setBusyBookId] = useState('');

  // Escape closes this view's inspection dialog before the shell closes a
  // drawer or leaves the step.
  const registerEscape = ctx?.registerEscape;
  useEffect(() => {
    if (!registerEscape) return undefined;
    return registerEscape(() => {
      if (modal) {
        setModal(null);
        return true;
      }
      return false;
    });
  }, [registerEscape, modal]);

  const loadBooks = async (silent = false) => {
    if (!silent) setLoading(true);
    try {
      const [data, pipeRes, allureRes] = await Promise.all([
        api.get('/api/catalog'),
        api.get('/api/pipeline/status').catch(() => null),
        api.get('/api/testing/allure-summary').catch(() => null),
      ]);
      setBooks(data.books || []);
      setPreconverted(data.preconverted_mds || []);
      if (pipeRes) setPipelineStatus(pipeRes);
      if (allureRes) setAllureSummary(allureRes);
    } catch (e) {
      setBanner({ type: 'error', text: 'Failed to load catalog: ' + (e.message || e) });
    } finally {
      if (!silent) setLoading(false);
    }
  };

  // Re-fetch the latest persisted validation (Det + AI) and testing reports so
  // the Latest Persisted Reports card stays current after any Validate/Test action.
  const loadLatestReports = async (subject) => {
    try {
      const subjectParam = subject && subject !== 'all' ? `?subject=${subject}` : '';
      const latest = await api.get(`/api/step0/latest-reports${subjectParam}`).catch(() => null);
      if (latest && latest.ok) {
        setStep0Latest({ validation: latest.validation ?? null, testing: latest.testing ?? null, loaded: true });
      }
    } catch {
      // Latest reports may not exist yet; disclosed, not a failure.
    }
  };

  useEffect(() => {
    loadBooks();
  }, []);

  // Auto-load the latest persisted Step 0 validation (Det + AI) and testing reports
  // on mount so they stay visible after refresh or tab switching.
  useEffect(() => {
    let cancelled = false;
    const subj = subjectFilter === 'all' ? null : subjectFilter;
    (async () => {
      try {
        const subjectParam = subj ? `?subject=${subj}` : '';
        const latest = await api.get(`/api/step0/latest-reports${subjectParam}`).catch(() => null);
        if (!cancelled && latest && latest.ok) {
          setStep0Latest({ validation: latest.validation ?? null, testing: latest.testing ?? null, loaded: true });
        }
      } catch {
        // Latest reports may not exist yet; disclosed, not a failure.
      }
    })();
    return () => { cancelled = true; };
  }, [subjectFilter]);

  // Poll catalog while jobs are active, only when the reader started Auto check.
  const liveChecks = Boolean(ctx?.liveChecks);
  const lastCheckedAt = ctx?.lastCheckedAt || null;
  const loadBooksRef = useRef(loadBooks);
  loadBooksRef.current = loadBooks;
  const hasRunning = books.some((b) => ['QUEUED', 'RUNNING'].includes(b?.latest?.status || ''));
  useEffect(() => {
    if (!hasRunning || !liveChecks) return undefined;
    const id = setInterval(() => { loadBooksRef.current(true); }, 3500);
    return () => clearInterval(id);
  }, [hasRunning, liveChecks]);

  // The header Check now button refreshes this view too, so a stopped Auto
  // check still shows current books on demand.
  useEffect(() => {
    if (!lastCheckedAt) return;
    loadBooksRef.current(true);
  }, [lastCheckedAt]);

  const subjectStats = useMemo(() => {
    const map = {};
    for (const b of books) {
      const subj = getBookSubject(b);
      const st = getBookState(b);
      if (!map[subj]) map[subj] = { subject: subj, total: 0, ready: 0, pendingIds: [] };
      map[subj].total += 1;
      if (st === 'completed') map[subj].ready += 1;
      else map[subj].pendingIds.push(b.id);
    }
    return Object.values(map)
      .map((x) => {
        const pct = x.total ? Math.round((x.ready / x.total) * 100) : 0;
        return { ...x, pct, accepted90: pct >= 90 };
      })
      .sort((a, b) => a.subject.localeCompare(b.subject));
  }, [books]);

  const counts = useMemo(() => {
    const scopeBooks = subjectFilter === 'all' ? books : books.filter((b) => getBookSubject(b) === subjectFilter);
    const c = {
      all: scopeBooks.length, completed: 0, inspected: 0, not_started: 0, in_progress: 0,
      error: 0, interrupted: 0, not_completed: 0, validated: 0, not_validated: 0, tested: 0, not_tested: 0, encrypted: 0,
    };
    for (const b of scopeBooks) {
      const st = getBookState(b);
      if (isEncryptedBook(b)) c.encrypted += 1;
      if (c[st] !== undefined) c[st] += 1;
      if (st !== 'completed') c.not_completed += 1;
      if (b.validation?.ok) c.validated += 1;
      else if (!isEncryptedBook(b)) c.not_validated += 1;
      if (b.testing?.ok) c.tested += 1;
      else if (!isEncryptedBook(b)) c.not_tested += 1;
    }
    return c;
  }, [books, subjectFilter]);

  const filteredBooks = useMemo(() => {
    const q = search.trim().toLowerCase();
    return books.filter((b) => {
      if (subjectFilter !== 'all' && getBookSubject(b) !== subjectFilter) return false;
      const st = getBookState(b);
      if (filter === 'not_completed' && st === 'completed') return false;
      else if (filter === 'validated' && !b.validation?.ok) return false;
      else if (filter === 'not_validated' && b.validation?.ok) return false;
      else if (filter === 'tested' && !b.testing?.ok) return false;
      else if (filter === 'not_tested' && b.testing?.ok) return false;
      else if (!['all', 'not_completed', 'validated', 'not_validated', 'tested', 'not_tested'].includes(filter) && st !== filter) return false;
      if (q) {
        const hay = `${b.title || ''} ${b.relative_path || ''} ${b.id || ''}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [books, filter, subjectFilter, search]);

  useEffect(() => {
    setPage(0);
  }, [filter, subjectFilter, search]);

  const processSubjectPending = async (subjEntry) => {
    if (!subjEntry?.pendingIds?.length) return;
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/batch-start', {
        book_ids: subjEntry.pendingIds,
        action: 'convert',
        engine: 'auto',
        language: 'eng',
        workers: 2,
      });
      setBanner({ type: 'ok', text: `Queued ${res.started?.length || subjEntry.pendingIds.length} pending/failed book(s) in ${subjectLabel(subjEntry.subject)} for Markdown extraction.` });
      await loadBooks(true);
    } catch (e) {
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
    } finally {
      setLoading(false);
    }
  };

  const runStep0Validation = async (bookIds, mode = 'deterministic', force = false) => {
    setValidating(true);
    setBanner(null);
    if (ctx?.setAiStatus) {
      ctx.setAiStatus({
        status: 'running',
        model: mode === 'both' || mode === 'ai' ? 'Det + AI' : 'Validator',
        task: `Validating ${bookIds.length || 'all'} book(s)...`,
      });
    }
    try {
      const res = await api.post('/api/step0/validate-books', {
        book_ids: bookIds,
        mode,
        force,
      });
      setValidationReport(res);
      const cacheNote = res.cache_hits ? ` (${res.cache_hits}/${res.total} from cache)` : ' (fresh run)';
      setBanner({
        type: res.accepted_90 ? 'ok' : 'warn',
        text: `Step 0 Validation (${mode}): ${res.passed}/${res.total} passed (${res.percent}%)${cacheNote} in ${res.duration_ms || 0} ms.`,
      });
      await loadBooks(true);
      await loadLatestReports(subjectFilter === 'all' ? null : subjectFilter);
    } catch (e) {
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
    } finally {
      setValidating(false);
      if (ctx?.setAiStatus) ctx.setAiStatus({ status: 'idle', model: '', task: '' });
    }
  };

  const runStep0Tests = async (bookIds, force = false) => {
    setValidating(true);
    setBanner(null);
    if (ctx?.setAiStatus) {
      ctx.setAiStatus({
        status: 'running',
        model: 'Step 0 Tests',
        task: `Testing ${bookIds.length || 'all'} book(s)...`,
      });
    }
    try {
      const res = await api.post('/api/step0/test-books', {
        book_ids: bookIds,
        force,
      });
      setValidationReport(res);
      const cacheNote = res.cache_hits ? ` (${res.cache_hits}/${res.total} from cache)` : ' (fresh run)';
      setBanner({
        type: res.accepted_90 ? 'ok' : 'warn',
        text: `Step 0 Testing: ${res.passed}/${res.total} passed (${res.percent}%)${cacheNote} in ${res.duration_ms || 0} ms.`,
      });
      await loadBooks(true);
      await loadLatestReports(subjectFilter === 'all' ? null : subjectFilter);
    } catch (e) {
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setValidating(false);
      if (ctx?.setAiStatus) ctx.setAiStatus({ status: 'idle', model: '', task: '' });
    }
  };

  const openAuditLogs = async () => {
    try {
      const res = await api.get('/api/logs/recent?limit=150');
      const lines = (res.logs || []).map((l) => {
        const ms = l.duration_ms !== undefined ? ` (${l.duration_ms} ms)` : '';
        const det = l.detail ? ` | ${JSON.stringify(l.detail)}` : '';
        return `[${l.ts}] [${l.status}] [${l.category}] ${l.action}${ms}${det}`;
      });
      setModal({
        title: 'Learning Studio Audit Logs',
        subtitle: `${res.count || 0} recent entries from ${res.log_file || 'runtime/logs/factory_audit.jsonl'}`,
        kind: 'text',
        text: lines.length ? lines.join('\n') : '(No audit log entries recorded yet.)',
      });
    } catch (e) {
      setBanner({ type: 'error', text: 'Failed to load audit logs: ' + (e.message || e) });
    }
  };

  const totalPages = Math.max(1, Math.ceil(filteredBooks.length / PAGE_SIZE));
  const safePage = Math.min(page, totalPages - 1);
  const pagedBooks = filteredBooks.slice(safePage * PAGE_SIZE, (safePage + 1) * PAGE_SIZE);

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
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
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
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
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
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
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
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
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
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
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
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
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
      setTextAnalysis(null);
    } catch (e) {
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
    } finally {
      setSavingNote(false);
    }
  };

  const activeLinkSubject = subjectFilter !== 'all' ? subjectFilter : subject;

  const loadLinkedMaterials = async (targetSubject) => {
    const subj = String(targetSubject || '').trim();
    if (!subj || subj === 'all') {
      setLinkedMaterialsData(null);
      return;
    }
    setLoadingLinkedMaterials(true);
    try {
      const res = await api
        .get(`/api/step0/linked-materials?subject=${encodeURIComponent(subj)}`)
        .catch(() => null);
      setLinkedMaterialsData(res || null);
    } finally {
      setLoadingLinkedMaterials(false);
    }
  };

  useEffect(() => {
    loadLinkedMaterials(activeLinkSubject);
  }, [activeLinkSubject]);

  const linkableBooks = useMemo(() => {
    const seen = new Set();
    const out = [];
    const fromApi = Array.isArray(linkedMaterialsData?.books) ? linkedMaterialsData.books : [];
    for (const b of fromApi) {
      const bid = String(b?.book_id || '').trim();
      if (!bid || seen.has(bid)) continue;
      seen.add(bid);
      out.push({
        book_id: bid,
        title: String(b?.title || bid),
        linked_count: Number(b?.linked_count || 0),
        material_type: String(b?.material_type || 'book'),
      });
    }
    const fromCatalog = books.filter((b) => getBookSubject(b) === activeLinkSubject);
    for (const b of fromCatalog) {
      const bid = String(b?.book_id || b?.id || '').trim();
      if (!bid || seen.has(bid)) continue;
      seen.add(bid);
      out.push({
        book_id: bid,
        title: String(b?.title || bid),
        linked_count: 0,
        material_type: 'book',
      });
    }
    return out;
  }, [linkedMaterialsData, books, activeLinkSubject]);

  const submitLinkMaterial = async () => {
    const subj = String(activeLinkSubject || '').trim();
    if (!subj || subj === 'all') {
      setBanner({ type: 'warn', text: 'Select a subject first before linking material.' });
      return;
    }
    if (!linkTitle.trim()) {
      setBanner({ type: 'warn', text: 'Enter a material title before submitting.' });
      return;
    }
    if (linkMode === 'link_existing' && !linkTargetBookId.trim()) {
      setBanner({ type: 'warn', text: 'Select or enter a target_book_id when linking to an existing book.' });
      return;
    }
    if (!linkContent.trim() && !linkSourcePath.trim()) {
      setBanner({ type: 'warn', text: 'Provide material content or an optional source_path.' });
      return;
    }
    setLinkingMaterial(true);
    setBanner(null);
    setLinkResult(null);
    try {
      const payload = {
        subject: subj,
        mode: linkMode,
        title: linkTitle.trim(),
        content: linkContent,
        source_path: linkSourcePath.trim(),
        target_book_id: linkMode === 'link_existing' ? linkTargetBookId.trim() : '',
        material_type: linkMode === 'new_book' ? linkMaterialType : 'notes',
      };
      const res = await api.post('/api/step0/link-material', payload);
      if (res?.ok === false) {
        setBanner({ type: 'error', text: res.error || 'Failed to link material.' });
        return;
      }
      setLinkResult(res);
      const destPath = res?.supplement_path || res?.book_dir || '';
      setBanner({
        type: 'ok',
        text: `Material linked (${res?.mode || linkMode}) at ${destPath || subj}. Requires Delta Match (Frozen TOC stays locked).`,
      });
      setLinkTitle('');
      setLinkContent('');
      setLinkSourcePath('');
      await Promise.all([
        loadLinkedMaterials(subj),
        loadBooks(true),
      ]);
      refreshGlobal?.();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLinkingMaterial(false);
    }
  };

  const addPdfByPath = async () => {
    if (!pdfPathInput.trim()) {
      setBanner({ type: 'warn', text: 'Enter a local PDF, MD, or TXT file path.' });
      return;
    }
    setAddingPath(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step0/add-pdf-path', {
        path: pdfPathInput.trim(),
        subject: subject || 'auto',
      });
      setBanner({ type: 'ok', text: `Added ${res.filename} (${res.subject}) to ${res.relative_path} and rescanned catalog.` });
      setPdfPathInput('');
      await loadBooks(true);
    } catch (e) {
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
    } finally {
      setAddingPath(false);
    }
  };

  const analyzeNoteText = async () => {
    if (!noteText.trim()) {
      setBanner({ type: 'warn', text: 'Paste text first to auto-detect subject and key topics.' });
      return;
    }
    setBanner(null);
    try {
      const res = await api.post('/api/step0/analyze-text', { text: noteText, title: noteTitle });
      setTextAnalysis(res);
      if (res.subject && SUBJECTS.some(([val]) => val === res.subject)) {
        setSubject(res.subject);
      }
      if (!noteTitle.trim() && res.suggested_title) {
        setNoteTitle(res.suggested_title);
      }
      setBanner({ type: 'ok', text: `Detected subject: ${res.subject} (confidence ${Math.round((res.confidence || 0) * 100)}%).` });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    }
  };

  const discoverTopic = async () => {
    if (!topicName.trim()) {
      setBanner({ type: 'warn', text: 'Enter a topic name first.' });
      return;
    }
    setDiscoveringTopic(true);
    setBanner(null);
    setTopicDraftResult(null);
    try {
      const seeds = seedSubtopics.split(/[\n,]+/).map((s) => s.trim()).filter(Boolean);
      const res = await api.post('/api/step0/topic-discover', {
        topic: topicName.trim(),
        subtopics: seeds,
        depth: topicDepth,
        exam_context: 'MPPSC / UPSC',
      });
      setTopicScope(res);
      if (res.subject && SUBJECTS.some(([val]) => val === res.subject)) {
        setSubject(res.subject);
      }
      const sc = res.scope || {};
      const initial = [
        ...(sc.guaranteed_topics || []),
        ...(sc.suggested_essential || []),
        ...(sc.current_topics || []),
      ].map((x) => x.title).filter(Boolean);
      setSelectedSubtopics(initial);
      setBanner({ type: 'ok', text: `Discovered ${initial.length} subtopics for "${res.topic}" (subject: ${res.subject}, mode: ${res.mode}).` });
    } catch (e) {
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
    } finally {
      setDiscoveringTopic(false);
    }
  };

  const toggleSubtopic = (title) => {
    setSelectedSubtopics((prev) => (prev.includes(title) ? prev.filter((t) => t !== title) : [...prev, title]));
  };

  const draftTopic = async () => {
    if (!topicName.trim()) return;
    setDraftingTopic(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step0/topic-draft', {
        topic: topicName.trim(),
        subtopics: selectedSubtopics,
        depth: topicDepth,
        exam_context: 'MPPSC / UPSC',
        subject: topicScope?.subject || subject,
        save: true,
      });
      setTopicDraftResult(res);
      setBanner({
        type: 'ok',
        text: `Drafted ${res.subtopics?.length || 0} subtopics (${res.mode}) and saved to ${res.saved?.relative_path || 'sources/notes'}.`,
      });
      await loadBooks(true);
    } catch (e) {
      setValidationReport(null);
      setBanner({ type: 'error', text: e.message || String(e) });
      if (mode in { ai: 1, both: 1 } && openSettings) openSettings();
    } finally {
      setDraftingTopic(false);
    }
  };

  const filterChips = [
    { key: 'all', label: 'All', count: counts.all },
    { key: 'completed', label: 'Ready', count: counts.completed },
    { key: 'not_completed', label: 'Not Ready', count: counts.not_completed },
    { key: 'validated', label: 'Validated', count: counts.validated },
    { key: 'not_validated', label: 'Not Validated', count: counts.not_validated },
    { key: 'tested', label: 'Tested', count: counts.tested },
    { key: 'not_tested', label: 'Not Tested', count: counts.not_tested },
    { key: 'not_started', label: 'Not Started', count: counts.not_started },
    { key: 'inspected', label: 'Inspected', count: counts.inspected },
    { key: 'in_progress', label: 'Running/Queued', count: counts.in_progress },
    { key: 'interrupted', label: 'Interrupted', count: counts.interrupted },
    { key: 'error', label: 'Error', count: counts.error },
  ].filter((c) => !['interrupted', 'error', 'inspected'].includes(c.key) || c.count > 0);

  function reportCard(kind, report) {
    if (!report) return null;
    // The persisted pillar report carries `counts` and `checks` (or `tests`).
    // It never carries `results`, which is what this card used to read, so the
    // card rendered 0/0 and 0% while the top bar correctly showed PASSED.
    const rows = Array.isArray(report.results) ? report.results
      : Array.isArray(report.checks) ? report.checks
      : Array.isArray(report.tests) ? report.tests
      : [];
    const counts = (report.counts && typeof report.counts === 'object') ? report.counts : {};
    const passed = rows.length
      ? rows.filter((r) => r.status === 'PASS' || r.ok === true).length
      : Number(counts.passed || 0);
    const failed = rows.length
      ? rows.filter((r) => r.status === 'FAIL' || (r.ok === false && r.status !== 'PASS')).length
      : Number(counts.failed || 0);
    const total = rows.length || Number(counts.total || 0);
    const pct = total ? Math.round((passed / total) * 100) : 0;
    const advisories = rows.flatMap((r) => Array.isArray(r.advisory_warnings) ? r.advisory_warnings : []).slice(0, 6);
    const failures = rows.flatMap((r) => (r.status === 'FAIL' ? [r.title || r.book_id || 'book'] : []));
    const model = rows.find((r) => r.ai_diff && r.ai_diff.model_used)?.ai_diff?.model_used || '';
    const detail = typeof report.detail === 'string' ? report.detail : '';
    const recordedAt = report.recorded_at || report.generated_at || '';
    const htmlReport = report.html_report || report.html_latest || '';
    return (
      <article style={{ marginBottom: 10, padding: '12px 14px', border: '1px solid #cbd5e1', borderRadius: 8, background: '#fff' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', gap: 8, marginBottom: 6 }}>
            <strong style={{ fontSize: 15 }}>{kind}</strong>
          <span style={{ fontSize: 13, fontWeight: 700, color: failed ? '#b91c1c' : (total && passed === total) ? '#166534' : '#b45309' }}>
            {passed}/{total} passed · {pct}%
          </span>
        </div>
        {detail && <div style={{ fontSize: 12, color: '#334155', marginBottom: 6 }}>{detail}</div>}
        {recordedAt && <div style={{ fontSize: 11, color: '#64748b', marginBottom: 6 }}>Recorded: {recordedAt}</div>}
        {htmlReport && (
          <div style={{ fontSize: 12, marginBottom: 6 }}>
            <a href={`/api/reports/html?step=step0&subject=${encodeURIComponent(report.subject_slug || report.subject || '')}`} target="_blank" rel="noreferrer">
              Open Allure report
            </a>
          </div>
        )}
        {model && <div style={{ fontSize: 12, color: '#475569', marginBottom: 6 }}>AI model: {model}</div>}
        {advisories.length > 0 && (
          <div style={{ fontSize: 12, color: '#b45309', marginBottom: 6 }}>
            <strong>Advisories:</strong> {advisories.join('; ')}
          </div>
        )}
        {failures.length > 0 && (
          <div style={{ fontSize: 12, color: '#b91c1c', marginBottom: 6 }}>
            <strong>Failures:</strong> {failures.join('; ')}
          </div>
        )}
        {rows.length > 0 && (
          <div style={{ fontSize: 12, color: '#334155', lineHeight: 1.5 }}>
            {rows.map((r, i) => (
              <div key={r.book_id || r.title || r.check || r.file || i} style={{ marginBottom: 4 }}>
                {String(r.title || r.book_id || r.check || r.file || 'check')} - <strong>{r.status || (r.ok ? 'PASS' : 'FAIL')}</strong>
                {r.detail ? ` · ${String(r.detail).slice(0, 160)}` : ''}
                {r.reasons && r.reasons.length ? ` · ${r.reasons.join('; ')}` : ''}
              </div>
            ))}
          </div>
        )}
      </article>
    );
  }

  return (
    <section>
      <StepGateBar step="step0" />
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
          {counts.completed > 0 && setActiveTab && (() => {
            const eligible = Math.max(1, counts.all - counts.encrypted);
            const detOk = counts.validated > 0 && counts.tested > 0 && (counts.validated / eligible) >= 0.9 && (counts.tested / eligible) >= 0.9;
            return (
              <button
                type="button"
                className="btn btn-success"
                disabled={!detOk}
                title={detOk ? 'Deterministic validation & testing >=90% passed. Ready for Step 1.' : 'Complete Validate (Det) AND Test Selected (>=90% passed) before proceeding to Step 1.'}
                onClick={() => setActiveTab('step1')}
              >
                Continue to Step 1 <ArrowRight size={14} />
              </button>
            );
          })()}
        </div>
      </div>

      {step0Latest.loaded && (
        <section style={{ margin: '18px 0 10px', padding: '16px', border: '1px solid var(--border)', borderRadius: 10, background: 'var(--surface)' }}>
          <div className="eyebrow" style={{ fontSize: 12, marginBottom: 8 }}>Step 0 - Latest Persisted Reports (auto-loaded on mount)</div>
          <h3 style={{ margin: '0 0 10px', fontSize: 17, fontWeight: 700 }}>Validation (Det + AI) &amp; Testing</h3>
          <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap', marginBottom: 10 }}>
            {reportCard('Validation', step0Latest.validation)}
            {reportCard('Testing', step0Latest.testing)}
          </div>
        </section>
      )}

      {banner && (
        <div className={`alert alert-${banner.type}`} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 12 }}>
          <span>{banner.text}</span>
          <button type="button" onClick={() => setBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer' }} aria-label="Dismiss message">
            <X size={15} />
          </button>
        </div>
      )}

      {/* Pipeline & Allure Validation Tracker */}
      {pipelineStatus && (
        <div className="card" style={{ padding: 14, marginBottom: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 10, marginBottom: 10 }}>
            <div>
              <div style={{ fontWeight: 700, fontSize: 14 }}>
                Pipeline Validation &amp; Testing Status (run-wide, all subjects){subjectFilter !== 'all' ? ' - hidden for the selected subject' : ''}
              </div>
              <div className="muted" style={{ fontSize: 12 }}>
                {subjectFilter !== 'all'
                  ? `Hidden while ${subjectLabel(subjectFilter)} is selected: /api/pipeline/status computes one global step state, so it says nothing about this subject. Choose All Subjects to inspect the run-wide view.`
                  : pipelineStatus.resume_step
                    ? `Next / Resume Point: ${pipelineStatus.resume_reason}`
                    : 'The run-wide tracker reports no pending resume point.'}
              </div>
            </div>
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
              <span className={`badge ${aiInfo?.models?.configured ? 'badge-ok' : 'badge-warn'}`}>
                {aiInfo?.models?.configured
                  ? 'AI Vault: Unlocked'
                  : aiInfo?.vault?.configured
                    ? 'AI Vault: Locked (Unlock in Settings)'
                    : 'AI Vault: Not Configured'}
              </span>
              {allureSummary?.allure?.total !== undefined && (
                <span className="badge badge-ok">
                  Allure: {allureSummary.allure.passed || 0} passed / {allureSummary.allure.failed || 0} failed / {allureSummary.allure.skipped || 0} skipped
                </span>
              )}
              {allureSummary?.allure_html_url && (
                <a className="btn" href={allureSummary.allure_html_url} target="_blank" rel="noreferrer" style={{ textDecoration: 'none', fontSize: 12 }}>
                  Open Allure Report
                </a>
              )}
              <button type="button" className="btn" style={{ fontSize: 12 }} onClick={openAuditLogs}>
                View Audit Logs
              </button>
              {subjectFilter === 'all' && pipelineStatus.resume_step && setActiveTab && (
                <button type="button" className="btn btn-primary" style={{ fontSize: 12 }} onClick={() => setActiveTab(pipelineStatus.resume_step)}>
                  Resume at {pipelineStatus.resume_step.toUpperCase()} <ArrowRight size={13} />
                </button>
              )}
            </div>
          </div>
          {subjectFilter === 'all' && (
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', gap: 8 }}>
            {(pipelineStatus.steps || []).map((st) => (
              <button
                key={st.step}
                type="button"
                onClick={() => {
                  if (st.status === 'LOCKED') {
                    setBanner({ type: 'warn', text: `${st.label} is locked: ${st.detail}` });
                  } else if (setActiveTab) {
                    setActiveTab(st.step);
                  }
                }}
                className="card-2"
                style={{
                  textAlign: 'left',
                  cursor: st.status === 'LOCKED' ? 'not-allowed' : 'pointer',
                  opacity: st.status === 'LOCKED' ? 0.72 : 1,
                  padding: '8px 10px',
                  borderColor: st.status === 'DONE' ? 'var(--success)' : st.status === 'FAILED' ? 'var(--danger)' : 'var(--border)',
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 4 }}>
                  <span style={{ fontSize: 11, fontWeight: 700 }}>{st.label}</span>
                  <span className={`badge ${st.status === 'DONE' ? 'badge-ok' : st.status === 'FAILED' ? 'badge-danger' : ''}`} style={{ fontSize: 10 }}>
                    {st.status}
                  </span>
                </div>
                <div className="muted" style={{ fontSize: 11, marginTop: 3 }}>{st.detail}</div>
              </button>
            ))}
          </div>
          )}
        </div>
      )}

      {/* Subject Filter & Step 0 >=90% Gate */}
      {subjectStats.length > 0 && (
        <div className="card" style={{ padding: 12, marginBottom: 12 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8, marginBottom: 8 }}>
            <span style={{ fontSize: 12, fontWeight: 700 }}>Filter by Subject (Finish one subject at a time, 90%+ accepted)</span>
            {subjectFilter !== 'all' && (() => {
              const cur = subjectStats.find((s) => s.subject === subjectFilter);
              if (!cur) return null;
              return (
                <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
                  <span className={`badge ${cur.accepted90 ? 'badge-ok' : 'badge-warn'}`}>
                    {subjectLabel(cur.subject)}: {cur.ready}/{cur.total} ({cur.pct}%) {cur.accepted90 ? '- Step 0 Accepted (>=90%)' : '- Needs Extraction'}
                  </span>
                  {cur.pendingIds.length > 0 && (
                    <button type="button" className="btn btn-primary" style={{ padding: '4px 10px', fontSize: 12 }} onClick={() => processSubjectPending(cur)} disabled={loading}>
                      <Play size={12} /> Process Remaining {cur.pendingIds.length} in {subjectLabel(cur.subject)}
                    </button>
                  )}
                </div>
              );
            })()}
          </div>
          <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
            <button
              type="button"
              className="btn"
              onClick={() => setSubjectFilter('all')}
              style={{
                padding: '4px 10px',
                fontSize: 12,
                background: subjectFilter === 'all' ? 'var(--accent)' : 'var(--surface-2)',
                color: subjectFilter === 'all' ? '#fff' : 'var(--text)',
                borderColor: subjectFilter === 'all' ? 'var(--accent)' : 'var(--border)',
              }}
            >
              All Subjects ({books.length})
            </button>
            {subjectStats.map((s) => {
              const active = subjectFilter === s.subject;
              return (
                <button
                  key={s.subject}
                  type="button"
                  className="btn"
                  onClick={() => setSubjectFilter(s.subject)}
                  style={{
                    padding: '4px 10px',
                    fontSize: 12,
                    background: active ? 'var(--accent)' : 'var(--surface-2)',
                    color: active ? '#fff' : 'var(--text)',
                    borderColor: active ? 'var(--accent)' : s.accepted90 ? 'var(--success)' : 'var(--border)',
                  }}
                >
                  {subjectLabel(s.subject)} ({s.ready}/{s.total} · {s.pct}%)
                </button>
              );
            })}
          </div>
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
              <button type="button" className="btn" onClick={() => runStep0Validation(Array.from(selectedBooks), 'deterministic', false)} disabled={validating}>
                <CheckCircle size={14} /> {validating ? 'Working...' : 'Validate (Det)'}
              </button>
              <button type="button" className="btn" onClick={() => runStep0Validation(Array.from(selectedBooks), 'deterministic', true)} disabled={validating} title="Bypass cache and re-run deterministic validation">
                <RefreshCw size={14} /> Revalidate
              </button>
              <button type="button" className="btn" onClick={() => runStep0Validation(Array.from(selectedBooks), 'both', false)} disabled={validating}>
                <Cpu size={14} /> Validate (Det + AI)
              </button>
              <button type="button" className="btn" onClick={() => runStep0Tests(Array.from(selectedBooks), false)} disabled={validating}>
                <CheckCircle size={14} /> Test Selected
              </button>
              <button type="button" className="btn" onClick={() => runStep0Tests(Array.from(selectedBooks), true)} disabled={validating} title="Bypass cache and re-run tests">
                <RefreshCw size={14} /> Retest
              </button>
              <a href={`/api/reports/html?step=step0${subjectFilter !== 'all' ? `&subject=${encodeURIComponent(subjectFilter)}` : ''}`} target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: "none" }}>Open Step 0 Allure Report</a>
            </div>
          </div>
          {banner && (
            <div className={`alert alert-${banner.type}`} style={{ marginTop: 10, marginBottom: 0, display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 12 }}>
              <span>{banner.text}</span>
              <button type="button" onClick={() => setBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer' }} aria-label="Dismiss message">
                <X size={15} />
              </button>
            </div>
          )}
        </div>
      )}

      {validationReport && (
        <div className="card" style={{ padding: 14, marginBottom: 12, borderColor: validationReport.accepted_90 ? 'var(--success)' : 'var(--warn)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8, marginBottom: 8 }}>
            <div style={{ fontWeight: 700, fontSize: 13 }}>
              Step 0 {validationReport.kind === 'testing' ? 'Testing' : 'Validation'} Report ({validationReport.mode}): {validationReport.passed}/{validationReport.total} Passed ({validationReport.percent}%) · {validationReport.duration_ms || 0} ms
              {validationReport.cache_hits > 0 && ` · ${validationReport.cache_hits} from cache`}
            </div>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
              <span className={`badge ${validationReport.accepted_90 ? 'badge-ok' : 'badge-warn'}`}>
                {validationReport.accepted_90 ? 'Accepted (>=90%)' : 'Needs Attention (<90%)'}
              </span>
              <button type="button" className="btn" style={{ padding: '2px 8px', fontSize: 11 }} onClick={openAuditLogs}>
                View Audit Logs
              </button>
              <button type="button" className="btn" style={{ padding: '2px 8px', fontSize: 11 }} onClick={() => setValidationReport(null)}>
                Dismiss
              </button>
            </div>
          </div>
          {validationReport.failed > 0 && (
            <div style={{ fontSize: 12, marginBottom: 8 }}>
              <strong>Failed books ({validationReport.failed}):</strong>
              <ul style={{ margin: '4px 0 0', paddingLeft: 18 }}>
                {(validationReport.results || []).filter((r) => !r.ok).map((r) => (
                  <li key={r.book_id}>
                    <strong>{r.title}</strong>
                    {r.ai_diff?.model_used ? ` [${[r.ai_diff.provider, r.ai_diff.model_used].filter(Boolean).join(' / ')}]` : ''}: {(r.reasons || []).join('; ')}
                  </li>
                ))}
              </ul>
            </div>
          )}
          <div style={{ maxHeight: 190, overflow: 'auto', border: '1px solid var(--border)', borderRadius: 8, padding: 8, fontSize: 11, background: 'var(--surface-2)' }}>
            {(validationReport.results || []).map((r) => (
              <div key={r.book_id} style={{ display: 'flex', justifyContent: 'space-between', gap: 8, padding: '3px 0', borderBottom: '1px solid var(--border)' }}>
                <span style={{ fontWeight: 600 }}>{r.title}</span>
                <span className="muted">
                  {r.status}
                  {r.ai_diff?.model_used ? ` · AI: ${[r.ai_diff.provider, r.ai_diff.model_used].filter(Boolean).join('/')}` : ''}
                  {' · '}{r.from_cache ? 'FROM CACHE' : 'FRESH'} · {fmtBytes(r.bytes)} · {r.duration_ms || 0} ms
                </span>
              </div>
            ))}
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
          <>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10, fontSize: 12 }} className="muted">
            <span>
              Showing {safePage * PAGE_SIZE + 1}-{Math.min((safePage + 1) * PAGE_SIZE, filteredBooks.length)} of {filteredBooks.length} books
            </span>
            {totalPages > 1 && (
              <div style={{ display: 'flex', gap: 6, alignItems: 'center' }}>
                <button type="button" className="btn" style={{ padding: '4px 10px', fontSize: 12 }} disabled={safePage === 0} onClick={() => setPage((p) => Math.max(0, p - 1))}>
                  Prev
                </button>
                <span>Page {safePage + 1} / {totalPages}</span>
                <button type="button" className="btn" style={{ padding: '4px 10px', fontSize: 12 }} disabled={safePage >= totalPages - 1} onClick={() => setPage((p) => Math.min(totalPages - 1, p + 1))}>
                  Next
                </button>
              </div>
            )}
          </div>
          <div style={{ display: 'grid', gap: 12, gridTemplateColumns: 'repeat(auto-fill, minmax(330px, 1fr))' }}>
            {pagedBooks.map((book) => {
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
                    {book.validation && (
                      <span
                        className={`badge ${book.validation.ok ? 'badge-ok' : 'badge-danger'}`}
                        title={`Mode: ${book.validation.mode} | At: ${book.validation.ts}`}
                      >
                        {book.validation.ok ? 'Validated' : 'Val Failed'}{book.validation.from_cache ? ' (Cached)' : ''}
                      </span>
                    )}
                    {book.testing && (
                      <span
                        className={`badge ${book.testing.ok ? 'badge-ok' : 'badge-danger'}`}
                        title={`Tested at: ${book.testing.ts}`}
                      >
                        {book.testing.ok ? 'Tested' : 'Test Failed'}{book.testing.from_cache ? ' (Cached)' : ''}
                      </span>
                    )}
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

                  {st !== 'completed' && book.latest?.error && (
                    <div style={{ fontSize: 11, color: 'var(--danger)', wordBreak: 'break-word' }}>
                      {book.latest.error.slice(0, 140)}
                    </div>
                  )}

                  {/* Per-book actions (simplified primary actions + More toggle) */}
                  <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', marginTop: 'auto', paddingTop: 4 }} onClick={(e) => e.stopPropagation()}>
                    {st === 'in_progress' && activeJobId ? (
                      <button type="button" className="btn btn-warn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => handleCancel(activeJobId, book.title || book.id)}>
                        <Square size={11} /> Cancel
                      </button>
                    ) : st === 'completed' ? (
                      <>
                        {hasGeneratedMd && (
                          <button type="button" className="btn btn-primary" style={{ padding: '4px 9px', fontSize: 11 }} onClick={() => openArtifact(book, 'md')}>
                            View Markdown
                          </button>
                        )}
                        {!hasGeneratedMd && hasLinkedMd && (
                          <button type="button" className="btn btn-primary" style={{ padding: '4px 9px', fontSize: 11 }} onClick={() => openArtifact(book, 'linked_md')}>
                            View Markdown
                          </button>
                        )}
                      </>
                    ) : (
                      <button type="button" className="btn btn-primary" style={{ padding: '4px 9px', fontSize: 11 }} disabled={busyBookId === book.id || book.missing} onClick={() => handleSingleStart(book, 'convert')}>
                        <Play size={11} /> {st === 'error' || st === 'interrupted' ? 'Resume Extraction' : 'Extract to Markdown'}
                      </button>
                    )}
                    {!book.missing && (
                      <a className="btn" style={{ padding: '4px 8px', fontSize: 11, textDecoration: 'none' }} href={`/api/book-pdf?book_id=${encodeURIComponent(book.id)}`} target="_blank" rel="noreferrer">
                        PDF
                      </a>
                    )}
                    <button
                      type="button"
                      className="btn"
                      style={{ padding: '4px 8px', fontSize: 11 }}
                      onClick={() => setExpandedBookId((prev) => (prev === book.id ? '' : book.id))}
                    >
                      {expandedBookId === book.id ? 'Less' : 'More'}
                    </button>
                    {expandedBookId === book.id && (
                      <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', width: '100%', paddingTop: 4, borderTop: '1px dashed var(--border)' }}>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={validating} onClick={() => runStep0Validation([book.id], 'deterministic', true)}>
                          <CheckCircle size={11} /> Revalidate
                        </button>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={validating} onClick={() => runStep0Tests([book.id], true)}>
                          <RefreshCw size={11} /> Retest
                        </button>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id || book.missing} onClick={() => handleSingleStart(book, 'inspect')}>
                          <Eye size={11} /> Inspect
                        </button>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id || book.missing} onClick={() => handleSingleStart(book, 'convert')}>
                          <RefreshCw size={11} /> Re-extract
                        </button>
                        <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id || book.missing} onClick={() => handleCheckImages(book)}>
                          <ImageIcon size={11} /> Images
                        </button>
                        {(hasGeneratedMd || hasLinkedMd) && (
                          <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} disabled={busyBookId === book.id} onClick={() => handleAiDiffCheck(book)}>
                            <Cpu size={11} /> AI Diff
                          </button>
                        )}
                        {hasGeneratedMd && (
                          <>
                            <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'pages')}>Pages</button>
                            <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'figures')}>Figures</button>
                          </>
                        )}
                        {activeJobId && (
                          <button type="button" className="btn" style={{ padding: '4px 8px', fontSize: 11 }} onClick={() => openArtifact(book, 'log')}>Log</button>
                        )}
                      </div>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
          </>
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
            <div style={{ borderTop: '1px solid var(--border)', paddingTop: 10, marginTop: 4, display: 'grid', gap: 8 }}>
              <div className="muted" style={{ fontSize: 12, fontWeight: 600 }}>Or Choose PDF / Note by Local File Path</div>
              <input
                type="text"
                className="field"
                value={pdfPathInput}
                onChange={(e) => setPdfPathInput(e.target.value)}
                placeholder="e.g., C:\\Users\\...\\Modern_History.pdf"
              />
              <div>
                <button type="button" className="btn" onClick={addPdfByPath} disabled={addingPath || !pdfPathInput.trim()}>
                  {addingPath ? 'Adding...' : 'Add PDF by Path & Rescan'}
                </button>
              </div>
            </div>
          </div>
        </div>

        <div className="card" style={{ padding: 18 }}>
          <h3 style={{ marginTop: 0, display: 'flex', alignItems: 'center', gap: 8 }}>
            <FileText size={16} /> Paste Text (Auto-Detect Subject &amp; Save)
          </h3>
          <div style={{ display: 'grid', gap: 10 }}>
            <input
              type="text"
              className="field"
              value={noteTitle}
              onChange={(e) => setNoteTitle(e.target.value)}
              placeholder="Note title (optional, auto-suggested on detect)"
            />
            <textarea
              className="field"
              value={noteText}
              onChange={(e) => setNoteText(e.target.value)}
              rows={5}
              placeholder="Paste coaching notes, factual tables, or study text..."
              style={{ width: '100%', resize: 'vertical' }}
            />
            {textAnalysis && (
              <div className="card-2" style={{ padding: 10, fontSize: 12 }}>
                <strong>Detected:</strong> {textAnalysis.subject} ({Math.round((textAnalysis.confidence || 0) * 100)}%)
                {textAnalysis.key_topics?.length > 0 && (
                  <div className="muted" style={{ marginTop: 4 }}>Key topics: {textAnalysis.key_topics.join(', ')}</div>
                )}
                {textAnalysis.year_markers?.length > 0 && (
                  <div className="muted" style={{ marginTop: 2 }}>Years: {textAnalysis.year_markers.join(', ')}</div>
                )}
              </div>
            )}
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
              <button type="button" className="btn" onClick={analyzeNoteText} disabled={!noteText.trim()}>
                <Search size={14} /> Auto-Detect Subject &amp; Topics
              </button>
              <button type="button" className="btn btn-primary" onClick={saveNote} disabled={savingNote || !noteText.trim()}>
                {savingNote ? 'Saving...' : 'Save Note to Sources'}
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Link Material (Existing Book vs. New Book) */}
      <div className="card" style={{ padding: 18, marginTop: 16 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 10, marginBottom: 10 }}>
          <div>
            <h3 style={{ margin: 0, display: 'flex', alignItems: 'center', gap: 8 }}>
              <BookOpen size={16} /> Link Material (Existing Book vs. New Book)
            </h3>
            <p className="muted" style={{ fontSize: 12, margin: '4px 0 0' }}>
              Attach supplementary notes to an existing canonical book or register a new Book / Notes / Current Affairs source for <strong>{subjectLabel(activeLinkSubject)}</strong> without unlocking any frozen Step 1 TOC.
            </p>
          </div>
          <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap', alignItems: 'center' }}>
            <span className="badge">Subject: {activeLinkSubject}</span>
            {linkedMaterialsData && (
              <>
                <span className="badge badge-ok">
                  Books: {Array.isArray(linkedMaterialsData.books) ? linkedMaterialsData.books.length : 0}
                </span>
                <span className="badge">
                  Linked Supplements: {linkedMaterialsData.linked_count ?? 0}
                </span>
                <span className="badge">
                  Current Affairs: {linkedMaterialsData.current_count ?? 0}
                </span>
              </>
            )}
            <button
              type="button"
              className="btn"
              style={{ padding: '4px 9px', fontSize: 11 }}
              onClick={() => loadLinkedMaterials(activeLinkSubject)}
              disabled={loadingLinkedMaterials}
            >
              <RefreshCw size={12} /> {loadingLinkedMaterials ? 'Loading...' : 'Refresh'}
            </button>
          </div>
        </div>

        {/* Mode Toggle */}
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginBottom: 12 }}>
          <button
            type="button"
            className="btn"
            onClick={() => setLinkMode('link_existing')}
            style={{
              fontSize: 12,
              background: linkMode === 'link_existing' ? 'var(--accent)' : 'var(--surface-2)',
              color: linkMode === 'link_existing' ? '#fff' : 'var(--text)',
              borderColor: linkMode === 'link_existing' ? 'var(--accent)' : 'var(--border)',
            }}
          >
            Link to Existing Book
          </button>
          <button
            type="button"
            className="btn"
            onClick={() => setLinkMode('new_book')}
            style={{
              fontSize: 12,
              background: linkMode === 'new_book' ? 'var(--accent)' : 'var(--surface-2)',
              color: linkMode === 'new_book' ? '#fff' : 'var(--text)',
              borderColor: linkMode === 'new_book' ? 'var(--accent)' : 'var(--border)',
            }}
          >
            Create New Book / Notes / Current Affairs
          </button>
        </div>

        <div style={{ display: 'grid', gap: 10 }}>
          {linkMode === 'link_existing' ? (
            <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))' }}>
              <label style={{ fontSize: 12 }}>
                Existing Book (from Step 0 subject books)
                <select
                  className="field"
                  value={linkableBooks.some((b) => b.book_id === linkTargetBookId) ? linkTargetBookId : ''}
                  onChange={(e) => setLinkTargetBookId(e.target.value)}
                  style={{ width: '100%', marginTop: 4 }}
                >
                  <option value="">-- Select existing book --</option>
                  {linkableBooks.map((b) => (
                    <option key={b.book_id} value={b.book_id}>
                      {b.title} ({b.book_id}){b.linked_count > 0 ? ` [${b.linked_count} linked]` : ''}
                    </option>
                  ))}
                </select>
              </label>
              <label style={{ fontSize: 12 }}>
                Target Book ID (or type canonical slug)
                <input
                  type="text"
                  className="field"
                  value={linkTargetBookId}
                  onChange={(e) => setLinkTargetBookId(e.target.value)}
                  placeholder="e.g., ramesh_singh_indian_economy"
                  style={{ width: '100%', marginTop: 4 }}
                />
              </label>
            </div>
          ) : (
            <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))' }}>
              <label style={{ fontSize: 12 }}>
                Material Type
                <select
                  className="field"
                  value={linkMaterialType}
                  onChange={(e) => setLinkMaterialType(e.target.value)}
                  style={{ width: '100%', marginTop: 4 }}
                >
                  <option value="book">Book (canonical books/&lt;slug&gt;/)</option>
                  <option value="notes">Notes (canonical books/&lt;slug&gt;/)</option>
                  <option value="current_affairs">Current Affairs (current/&lt;slug&gt;.md)</option>
                </select>
              </label>
            </div>
          )}

          <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))' }}>
            <label style={{ fontSize: 12 }}>
              Title
              <input
                type="text"
                className="field"
                value={linkTitle}
                onChange={(e) => setLinkTitle(e.target.value)}
                placeholder={linkMode === 'link_existing' ? 'e.g., Budget 2026 Supplement' : 'e.g., MP Economic Survey 2025-26'}
                style={{ width: '100%', marginTop: 4 }}
              />
            </label>
            <label style={{ fontSize: 12 }}>
              Optional Source Path
              <input
                type="text"
                className="field"
                value={linkSourcePath}
                onChange={(e) => setLinkSourcePath(e.target.value)}
                placeholder="Optional provenance path (e.g., sources/economy/survey.pdf)"
                style={{ width: '100%', marginTop: 4 }}
              />
            </label>
          </div>

          <label style={{ fontSize: 12 }}>
            Content (Markdown or plain text)
            <textarea
              className="field"
              rows={4}
              value={linkContent}
              onChange={(e) => setLinkContent(e.target.value)}
              placeholder="Paste Markdown or study notes content to link..."
              style={{ width: '100%', marginTop: 4, resize: 'vertical' }}
            />
          </label>

          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
            <button
              type="button"
              className="btn btn-primary"
              onClick={submitLinkMaterial}
              disabled={linkingMaterial || !linkTitle.trim()}
            >
              <Layers size={14} />{' '}
              {linkingMaterial
                ? 'Linking...'
                : linkMode === 'link_existing'
                  ? 'Link Supplement to Existing Book'
                  : 'Create New Material Entry'}
            </button>
            <span className="muted" style={{ fontSize: 11 }}>
              Writes canonical Step 0 artifacts and keeps any frozen Step 1 TOC locked.
            </span>
          </div>

          {linkResult && (
            <div
              className="card-2"
              style={{
                padding: 12,
                borderLeft: '4px solid var(--success)',
                display: 'grid',
                gap: 6,
                fontSize: 12,
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8 }}>
                <strong>
                  {linkResult.mode === 'link_existing'
                    ? `Linked Supplement -> ${linkResult.target_book_id}`
                    : `Created ${linkResult.material_type || 'material'} -> ${linkResult.book_slug}`}
                </strong>
                <span className="badge badge-warn" style={{ display: 'inline-flex', alignItems: 'center', gap: 4 }}>
                  <AlertTriangle size={11} /> Requires Delta Match (Frozen TOC stays locked)
                </span>
              </div>
              <div>
                <strong>Canonical Path:</strong>{' '}
                <code>{linkResult.supplement_path || linkResult.book_dir || 'N/A'}</code>
              </div>
              {linkResult.sha256 && (
                <div className="muted" style={{ fontSize: 11 }}>
                  SHA-256: <code>{String(linkResult.sha256).slice(0, 16)}</code> | TOC Unlocked: <code>{String(Boolean(linkResult.toc_unlocked))}</code>
                </div>
              )}
            </div>
          )}
        </div>
      </div>

      {/* StudyForge Topic -> Auto Subtopics -> Multi-Prompt Draft */}
      <div className="card" style={{ padding: 18, marginTop: 16 }}>
        <h3 style={{ marginTop: 0, display: 'flex', alignItems: 'center', gap: 8 }}>
          <Cpu size={16} /> Topic to Subtopics &amp; Multi-Prompt Study Material (StudyForge Pattern)
        </h3>
        <p className="muted" style={{ fontSize: 13, marginTop: 0 }}>
          Enter any topic to automatically discover essential/optional/current subtopics (`AI_01A`) and draft structured source material using multi-prompt expansion (`AI_01B`, `MP_CONNECT`, `CURRENT_AFFAIRS`).
        </p>
        <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))' }}>
          <input
            type="text"
            className="field"
            value={topicName}
            onChange={(e) => setTopicName(e.target.value)}
            placeholder="Topic (e.g., Revolt of 1857 in MP, National Income)"
          />
          <input
            type="text"
            className="field"
            value={seedSubtopics}
            onChange={(e) => setSeedSubtopics(e.target.value)}
            placeholder="Optional seed subtopics (comma-separated)"
          />
          <select className="field" value={topicDepth} onChange={(e) => setTopicDepth(e.target.value)}>
            <option value="comprehensive">Depth: Comprehensive</option>
            <option value="medium">Depth: Medium</option>
            <option value="concise">Depth: Concise</option>
          </select>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', marginTop: 10 }}>
          <button type="button" className="btn btn-primary" onClick={discoverTopic} disabled={discoveringTopic || !topicName.trim()}>
            {discoveringTopic ? 'Discovering...' : 'Discover Subtopics & Prompts'}
          </button>
          {topicScope && (
            <button type="button" className="btn btn-success" onClick={draftTopic} disabled={draftingTopic || selectedSubtopics.length === 0}>
              {draftingTopic ? 'Drafting...' : `Draft & Save Material (${selectedSubtopics.length} subtopics)`}
            </button>
          )}
        </div>
        {topicScope && (
          <div className="card-2" style={{ padding: 12, marginTop: 12 }}>
            <div style={{ fontSize: 12, marginBottom: 8 }}>
              <strong>Subject:</strong> {topicScope.subject} | <strong>Mode:</strong> {topicScope.mode}
            </div>
            <div style={{ display: 'grid', gap: 6 }}>
              {[
                ...(topicScope.scope?.guaranteed_topics || []).map((x) => ({ ...x, tier: 'Guaranteed' })),
                ...(topicScope.scope?.suggested_essential || []).map((x) => ({ ...x, tier: 'Essential' })),
                ...(topicScope.scope?.suggested_optional || []).map((x) => ({ ...x, tier: 'Optional' })),
                ...(topicScope.scope?.current_topics || []).map((x) => ({ ...x, tier: 'Current' })),
              ].map((item, idx) => (
                <label key={`${item.title}-${idx}`} style={{ display: 'flex', gap: 8, alignItems: 'flex-start', fontSize: 13, cursor: 'pointer' }}>
                  <input
                    type="checkbox"
                    checked={selectedSubtopics.includes(item.title)}
                    onChange={() => toggleSubtopic(item.title)}
                    style={{ marginTop: 3 }}
                  />
                  <span>
                    <strong>[{item.tier}] {item.title}</strong>
                    {item.reason && <span className="muted"> - {item.reason}</span>}
                  </span>
                </label>
              ))}
            </div>
            {topicScope.prompts && (
              <details style={{ marginTop: 10, fontSize: 12 }}>
                <summary style={{ cursor: 'pointer', fontWeight: 600 }}>
                  Inspect Rendered Multi-Prompts ({Object.keys(topicScope.prompts).join(', ')})
                </summary>
                <div style={{ display: 'grid', gap: 8, marginTop: 8 }}>
                  {Object.entries(topicScope.prompts).map(([k, v]) => (
                    <div key={k}>
                      <div style={{ fontWeight: 700, fontSize: 11 }}>{k}</div>
                      <pre style={{ margin: '4px 0 0', maxHeight: 140, overflow: 'auto', background: 'var(--bg)', padding: 8, borderRadius: 6, whiteSpace: 'pre-wrap' }}>{v}</pre>
                    </div>
                  ))}
                </div>
              </details>
            )}
          </div>
        )}
        {topicDraftResult && (
          <div className="card-2" style={{ padding: 12, marginTop: 12 }}>
            <div style={{ fontSize: 12, marginBottom: 6 }}>
              <strong>Saved:</strong> {topicDraftResult.saved?.relative_path || 'Draft preview'} | <strong>Prompts:</strong> {(topicDraftResult.prompts_used || []).join(', ')}
            </div>
            <pre style={{ margin: 0, maxHeight: 220, overflow: 'auto', fontSize: 12, whiteSpace: 'pre-wrap' }}>
              {topicDraftResult.content}
            </pre>
          </div>
        )}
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
