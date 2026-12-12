import React, { useEffect, useMemo, useState } from 'react';
import { BookOpen, Code2, Newspaper, Library, X, Lock, ScanEye, Pin } from 'lucide-react';
import {
  useLiveJson,
  postJson,
  postForm,
  formatBytes,
  computeBookProgress,
} from './library.js';
import { ErrorBanner, LoadingRow, EmptyState } from './LiveState.jsx';
import ConfirmGateSheet from './ConfirmGateSheet.jsx';
import SuggestionCards from './SuggestionCards.jsx';
import Step1EvidencePanel from './Step1EvidencePanel.jsx';
import TocSourceTree from './TocSourceTree.jsx';
import { useOnline } from './useOnline.js';

/* ============================================================================
 * Shared hooks
 * ============================================================================ */
function useEscapeKey(openFlags, onClose) {
  useEffect(() => {
    function handleKeyDown(e) {
      if (e.key === 'Escape') {
        const anyOpen = Object.values(openFlags).some(Boolean);
        if (anyOpen) {
          e.preventDefault();
          onClose();
        }
      }
    }
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [openFlags, onClose]);
}

// Matches the media query index.css uses for the mobile layout (max-width 767px).
function useIsMobile() {
  const [isMobile, setIsMobile] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia('(max-width: 767px)');
    setIsMobile(mq.matches);
    const handler = (e) => setIsMobile(e.matches);
    mq.addEventListener('change', handler);
    return () => mq.removeEventListener('change', handler);
  }, []);
  return isMobile;
}

function stepDotClass(status) {
  if (status === 'PASSED') return 'bg-[var(--success)]';
  if (status === 'FAILED') return 'bg-[var(--danger)]';
  if (status === 'LOCKED') return 'bg-[var(--accent)]';
  return 'bg-[var(--muted-foreground)]/40';
}

function GateDots({ steps }) {
  const list = Array.isArray(steps) ? steps : [];
  if (!list.length) return null;
  return (
    <span className="flex items-center gap-1" aria-label="Gate states">
      {list.map((s) => (
        <span
          key={s.step}
          title={`${s.label || s.step}: ${s.status}`}
          className={`h-1.5 w-1.5 rounded-full ${stepDotClass(s.status)}`}
        />
      ))}
    </span>
  );
}

/* ============================================================================
 * 1. WorkspaceHome (Level 1 Library Shelf)
 * ============================================================================ */
// One shelf section per domain_profile. Order is fixed so the shelf reads the
// same on every load; a profile the backend adds later still renders, at the end,
// under its raw id.
const DOMAIN_SECTIONS = [
  { id: 'exam_psc', label: 'PSC Exam Preparation', icon: BookOpen, hint: 'Syllabus-driven books for competitive exams' },
  { id: 'technical_comic', label: 'Technical Comics', icon: Code2, hint: 'Illustrated technical explainers' },
  { id: 'current_affairs', label: 'Current Affairs', icon: Newspaper, hint: 'Live and time-bound material' },
  { id: 'general', label: 'General Library', icon: Library, hint: 'Everything else in the corpus' },
];

function domainSectionFor(book) {
  const profile = String(book.domainProfile || 'general');
  return DOMAIN_SECTIONS.find((s) => s.id === profile) || {
    id: profile,
    label: profile.replace(/_/g, ' '),
    icon: Library,
    hint: '',
  };
}

// Progress ring: a single SVG circle whose dash offset is the progress percent.
// Only the offset transitions, so the animation stays on the GPU.
function ProgressRing({ percent = 0, health = 'healthy', size = 44 }) {
  const pct = Math.max(0, Math.min(100, Number(percent) || 0));
  const stroke = 4;
  const r = (size - stroke) / 2;
  const c = 2 * Math.PI * r;
  const ringColor = health === 'error' ? 'var(--danger)' : health === 'owner' ? 'var(--warn)' : health === 'running' ? 'var(--accent)' : 'var(--success)';
  return (
    <span className="progress-ring" style={{ width: size, height: size }} aria-hidden="true">
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="var(--muted-bg)" strokeWidth={stroke} />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke={ringColor}
          strokeWidth={stroke}
          strokeLinecap="round"
          strokeDasharray={c}
          strokeDashoffset={c - (pct / 100) * c}
          transform={`rotate(-90 ${size / 2} ${size / 2})`}
          style={{ transition: 'stroke-dashoffset 420ms cubic-bezier(0.16, 1, 0.3, 1)' }}
        />
      </svg>
      <span className="progress-ring__label">{pct}%</span>
    </span>
  );
}

export function WorkspaceHome({
  books = [],
  activeBookSlug = null,
  onSelectBook = null,
  acceptanceBySlug = {},
  wizardSignal = 0,
  apiBase = '',
}) {
  const [wizardOpen, setWizardOpen] = useState(false);
  const [title, setTitle] = useState('');
  const [slug, setSlug] = useState('');
  const [profile, setProfile] = useState('exam_psc');
  const [seriesId, setSeriesId] = useState('');
  const [repoInput, setRepoInput] = useState('');
  const [codeRepoLinks, setCodeRepoLinks] = useState([]);
  const [downloaded, setDownloaded] = useState(false);

  useEscapeKey({ wizardOpen }, () => setWizardOpen(false));

  // The Topbar "+ New Book" raises wizardSignal instead of reaching into this
  // workspace, so the wizard still lives in one place.
  useEffect(() => {
    if (wizardSignal > 0) setWizardOpen(true);
  }, [wizardSignal]);

  const yamlPreview = useMemo(() => {
    const safeSlug =
      slug ||
      title
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-|-$/g, '') ||
      'untitled-book';
    const reposYaml = codeRepoLinks.length ? codeRepoLinks.map((r) => `  - "${r}"`).join('\n') : '  []';
    return [
      `slug: "${safeSlug}"`,
      `title: "${title || 'Untitled Book'}"`,
      `profile: "${profile}"`,
      `series_id: "${seriesId}"`,
      'code_repo_links:',
      reposYaml,
      'owner_gates:',
      '  toc_freeze: manual',
      '  release_signoff: manual',
    ].join('\n');
  }, [title, slug, profile, seriesId, codeRepoLinks]);

  function addRepoLink() {
    const trimmed = repoInput.trim();
    if (!trimmed) return;
    setCodeRepoLinks((prev) => [...prev, trimmed]);
    setRepoInput('');
  }

  function removeRepoLink(idx) {
    setCodeRepoLinks((prev) => prev.filter((_, i) => i !== idx));
  }

  // The backend exposes no subject-creation endpoint, so the wizard drafts the
  // profile file only. It never fabricates a book card in the Library.
  function downloadProfile() {
    const blob = new Blob([`${yamlPreview}\n`], { type: 'text/yaml' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'book_profile.yaml';
    a.click();
    URL.revokeObjectURL(url);
    setDownloaded(true);
  }

  const visibleBooks = useMemo(
    () => books.filter((book) => book.slug !== 'gate-a-409-subject' && !(book.slug === 'other' && book.booksTotal === 0)),
    [books]
  );
  const sections = useMemo(() => {
    const grouped = new Map();
    for (const book of visibleBooks) {
      const section = domainSectionFor(book);
      if (!grouped.has(section.id)) grouped.set(section.id, { ...section, books: [] });
      grouped.get(section.id).books.push(book);
    }
    // Known sections keep their fixed order and render only when populated;
    // unknown profiles follow in first-seen order.
    const ordered = [];
    for (const known of DOMAIN_SECTIONS) {
      if (grouped.has(known.id)) ordered.push(grouped.get(known.id));
      grouped.delete(known.id);
    }
    for (const rest of grouped.values()) ordered.push(rest);
    return ordered;
  }, [visibleBooks]);

  return (
    <div className="space-y-5">
      <div className="shelf-head panel-animate">
        <div>
          <span className="eyebrow">Library</span>
          <h2 className="text-xl font-bold tracking-tight text-[var(--text)]">
            Book &amp; Series Shelf
          </h2>
          <p className="text-xs text-[var(--muted-foreground)]">
            {visibleBooks.length} book{visibleBooks.length === 1 ? '' : 's'} across {sections.length || 0} shelf
            {sections.length === 1 ? '' : 'ves'}. A book opens at its latest workspace.
          </p>
        </div>
        {/* The only New Book CTA on the Library view. The Topbar "+ New Book"
            raises wizardSignal and reuses this same wizard. */}
        <button type="button" onClick={() => setWizardOpen(true)} className="btn btn-primary">
          + New Book
        </button>
      </div>

      {wizardOpen && (
        <div
          className="drawer-backdrop"
          role="dialog"
          aria-modal="true"
          aria-label="New Book Wizard"
          onClick={(e) => {
            if (e.target === e.currentTarget) setWizardOpen(false);
          }}
        >
          <form
            onSubmit={(e) => {
              e.preventDefault();
              downloadProfile();
            }}
            className="drawer-panel space-y-3"
          >
            <div className="flex items-center justify-between gap-2">
              <h3 className="text-sm font-bold text-[var(--text)]">New Book (book_profile.yaml)</h3>
              <button type="button" onClick={() => setWizardOpen(false)} className="btn text-[11px]" aria-label="Close new book wizard">
                <X size={13} /> Close
              </button>
            </div>
            <div>
              <label className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                Book Title
              </label>
              <input
                type="text"
                required
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                placeholder="e.g. Modern Indian History Mains 2026"
                className="field"
              />
            </div>

            <div className="grid grid-cols-2 gap-2.5">
              <div>
                <label className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                  Slug
                </label>
                <input
                  type="text"
                  value={slug}
                  onChange={(e) => setSlug(e.target.value)}
                  placeholder="auto-generated-slug"
                  className="field text-xs"
                />
              </div>
              <div>
                <label className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                  Profile
                </label>
                <select value={profile} onChange={(e) => setProfile(e.target.value)} className="field">
                  <option value="exam_psc">exam_psc</option>
                  <option value="technical">technical</option>
                  <option value="general">general</option>
                  <option value="current_affairs">current_affairs</option>
                </select>
              </div>
            </div>

            <div>
              <label className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                series_id
              </label>
              <input
                type="text"
                value={seriesId}
                onChange={(e) => setSeriesId(e.target.value)}
                placeholder="optional series id"
                className="field text-xs"
              />
            </div>

            <div>
              <label className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                code_repo_links
              </label>
              <div className="flex gap-2">
                <input
                  type="url"
                  value={repoInput}
                  onChange={(e) => setRepoInput(e.target.value)}
                  placeholder="https://github.com/org/repo"
                  className="field text-xs flex-1"
                />
                <button type="button" onClick={addRepoLink} className="btn btn-accent text-xs">
                  Add
                </button>
              </div>
              <ul className="mt-2 space-y-1 stagger-in">
                {codeRepoLinks.map((link, idx) => (
                  <li
                    key={`${link}-${idx}`}
                    className="flex items-center justify-between rounded bg-[var(--muted-bg)] px-2 py-1 text-[11px] text-[var(--muted-foreground)] stagger-item"
                  >
                    <span className="truncate">{link}</span>
                    <button
                      type="button"
                      onClick={() => removeRepoLink(idx)}
                      className="ml-2 text-[var(--danger)] hover:underline"
                    >
                      Remove
                    </button>
                  </li>
                ))}
              </ul>
            </div>

            <div className="card-2 flex flex-col">
              <span className="mb-1.5 text-[11px] font-semibold text-[var(--muted-foreground)]">
                Live Preview: book_profile.yaml
              </span>
              <pre className="max-h-52 flex-1 overflow-auto rounded bg-[var(--text)] p-3 text-[11px] leading-relaxed text-[var(--on-primary)]">
                {yamlPreview}
              </pre>
            </div>

            <div className="space-y-1.5">
              <button type="submit" className="btn btn-success w-full min-h-[44px]">
                Download book_profile.yaml
              </button>
              <p className="text-[11px] text-[var(--muted-foreground)]">
                The backend has no subject-creation endpoint yet, so this wizard only drafts the
                profile file. Hand it to the Owner to register the subject; it appears in the
                Library after the next scan.
              </p>
              {downloaded && (
                <p className="text-[11px] font-semibold text-[var(--success)]">
                  book_profile.yaml downloaded.
                </p>
              )}
            </div>
          </form>
        </div>
      )}

      {visibleBooks.length === 0 ? (
        <EmptyState
          title="No subjects registered"
          detail="The backend registry returned no subjects. Ingest a source under Step 0 or register a subject, then reload."
        />
      ) : (
        sections.map((section) => {
          const SectionIcon = section.icon;
          return (
            <section key={section.id} aria-label={section.label} className="shelf-section">
              <div className="shelf-section__head">
                <SectionIcon size={15} aria-hidden="true" />
                <h3 className="text-sm font-bold tracking-tight text-[var(--text)]">{section.label}</h3>
                <span className="badge">{section.books.length}</span>
                {section.hint && (
                  <span className="shelf-section__hint text-[11px] text-[var(--muted-foreground)]">
                    {section.hint}
                  </span>
                )}
              </div>
              <div className="shelf-row stagger-in">
                {section.books.map((book) => {
                  const isCurrent = book.slug === activeBookSlug;
                  const acceptance = acceptanceBySlug[book.slug] || null;
                  const progress = computeBookProgress(book, acceptance);
                  const healthState = book.healthState || 'healthy';
                  const ringPct = Math.max(0, Math.min(100, Number(book.progressPct || progress.percent || 0)));
                  return (
                    <article
                      key={book.slug}
                      data-health={healthState}
                      onClick={() => onSelectBook && onSelectBook(book.slug)}
                      onKeyDown={(e) => {
                        if (e.key === 'Enter' || e.key === ' ') {
                          e.preventDefault();
                          if (onSelectBook) onSelectBook(book.slug);
                        }
                      }}
                      role="button"
                      tabIndex={0}
                      className={`card shelf-card cursor-pointer transition focus-ring ${
                        isCurrent ? 'ring-2 ring-[var(--ring)]' : 'hover:border-[var(--accent-2)] hover:shadow-md'
                      }`}
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div className="min-w-0">
                          <h4 className="truncate text-sm font-bold leading-snug text-[var(--text)]">{book.title}</h4>
                          {book.description && (
                            <p className="mt-0.5 line-clamp-2 text-[11px] leading-relaxed text-[var(--muted-foreground)]">
                              {book.description}
                            </p>
                          )}
                        </div>
                        <ProgressRing percent={ringPct} health={healthState} />
                      </div>

                      <div className="mt-2 flex flex-wrap items-center gap-1.5">
                        <span className="badge book-health-badge" data-health={healthState}>
                          {healthState === 'error' ? 'ERROR' : healthState === 'owner' ? 'NEEDS OWNER' : healthState === 'running' ? 'RUNNING' : 'HEALTHY'}
                        </span>
                        <span className="badge">
                          {book.mdReady}/{book.booksTotal} sources with MD
                        </span>
                        {book.running > 0 && <span className="badge badge-warn">Running: {book.running}</span>}
                        {book.errors > 0 && <span className="badge badge-danger">Errors: {book.errors}</span>}
                      </div>

                      <div className="mt-2.5 flex items-center justify-between gap-2 text-[10px] text-[var(--muted-foreground)]">
                        <span className="truncate">{progress.stage}</span>
                        <span className="flex items-center gap-1.5">
                          <GateDots steps={book.steps} />
                          <span>{progress.tocAccepted ? 'TOC accepted' : 'Awaiting Owner'}</span>
                        </span>
                      </div>
                    </article>
                  );
                })}
              </div>
            </section>
          );
        })
      )}
    </div>
  );
}

/* ============================================================================
 * 2. WorkspaceSources (Step 0)
 * ============================================================================ */
export function WorkspaceSources({ subject = null, apiBase = '' }) {
  const online = useOnline();
  const linked = useLiveJson(
    apiBase,
    subject ? `/api/step0/linked-materials?subject=${encodeURIComponent(subject)}` : null
  );
  const quarantine = useLiveJson(
    apiBase,
    subject ? `/api/v2/subjects/${encodeURIComponent(subject)}/quarantine` : null
  );
  const ocrHealth = useLiveJson(
    apiBase,
    subject ? `/api/step0/ocr-health?subject=${encodeURIComponent(subject)}` : null
  );
  const [uploadState, setUploadState] = useState({ busy: false, error: null, message: '' });
  const [dragging, setDragging] = useState(false);
  const [actionState, setActionState] = useState({ ticketId: null, busy: false, error: null, message: '' });

  const ocr = ocrHealth.data || null;
  const ocrStatus = ocr?.status || null;
  const ocrBadgeClass =
    ocrStatus === 'CLEAN'
      ? 'badge badge-ok'
      : ocrStatus === 'POISON'
        ? 'badge badge-danger'
        : ocrStatus === 'WARN'
          ? 'badge badge-warn'
          : 'badge';

  async function runQuarantineAction(ticket, action) {
    if (!ticket?.ticket_id) return;
    setActionState({ ticketId: ticket.ticket_id, busy: true, error: null, message: '' });
    try {
      await postJson(apiBase, `/api/step0/quarantine/${encodeURIComponent(ticket.ticket_id)}/action`, {
        action,
        note: `Owner action from Studio UI: ${action}`,
      });
      setActionState({
        ticketId: ticket.ticket_id,
        busy: false,
        error: null,
        message: `${ticket.ticket_id}: ${action} recorded`,
      });
      quarantine.reload();
    } catch (err) {
      setActionState({
        ticketId: ticket.ticket_id,
        busy: false,
        error: `Quarantine action failed: ${err.message}`,
        message: '',
      });
    }
  }

  const books = Array.isArray(linked.data?.books) ? linked.data.books : [];
  const mdReady = books.filter((b) => b.md_ready).length;
  const tickets = Array.isArray(quarantine.data?.tickets) ? quarantine.data.tickets : [];

  async function ingestFiles(fileList) {
    if (!subject || !fileList || !fileList.length) return;
    setUploadState({ busy: true, error: null, message: '' });
    const messages = [];
    let lastError = null;
    for (const file of Array.from(fileList)) {
      const form = new FormData();
      form.append('subject', subject);
      form.append('file', file);
      try {
        const res = await postForm(apiBase, '/api/step0/ingest', form);
        const scan = res.scan || {};
        messages.push(`${file.name}: ${res.ok === false ? res.error || 'rejected' : 'ingested'}${scan.books_total !== undefined ? ` (library now ${scan.books_total} books)` : ''}`);
      } catch (err) {
        lastError = `${file.name}: ${err.message}`;
      }
    }
    setUploadState({ busy: false, error: lastError, message: messages.join(' | ') });
    linked.reload();
    quarantine.reload();
  }

  async function rescan() {
    setUploadState({ busy: true, error: null, message: '' });
    try {
      const scan = await postJson(apiBase, '/api/scan', {});
      setUploadState({
        busy: false,
        error: null,
        message: `Scan complete: ${scan.books_total ?? 0} books, ${scan.subjects_total ?? scan.subjects?.length ?? 0} subjects.`,
      });
      linked.reload();
    } catch (err) {
      setUploadState({ busy: false, error: `Rescan failed: ${err.message}`, message: '' });
    }
  }

  return (
    <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
      <div className="space-y-4 lg:col-span-2">
        <div
          onDragOver={(e) => {
            e.preventDefault();
            setDragging(true);
          }}
          onDragLeave={() => setDragging(false)}
          onDrop={(e) => {
            e.preventDefault();
            setDragging(false);
            ingestFiles(e.dataTransfer?.files);
          }}
          className={`flex flex-col items-center justify-center rounded-xl border-2 border-dashed p-6 text-center transition duration-200 ${
            dragging
              ? 'border-[var(--primary)] bg-[var(--muted-bg)] scale-[1.01]'
              : 'border-[var(--border)] bg-[var(--surface)] hover:border-[var(--muted-foreground)]'
          }`}
        >
          <p className="text-sm font-bold text-[var(--text)]">Step 0 Drag &amp; Drop Source Ingest</p>
          <p className="mt-1 text-xs text-[var(--muted-foreground)]">
            Drop PDF, Markdown, DOCX, or JSON reference packs for Local Worker OCR and checksum
            verification. Ingest is written to the backend for {subject || 'no subject selected'}.
          </p>
          <label
            className={`mt-3 cursor-pointer btn btn-primary ${uploadState.busy || !online ? 'opacity-50' : ''}`}
            title={!online ? 'Offline: reconnect to ingest sources' : undefined}
          >
            {uploadState.busy ? 'Ingesting...' : 'Browse Local Files'}
            <input
              type="file"
              multiple
              className="hidden"
              disabled={uploadState.busy || !subject || !online}
              onChange={(e) => ingestFiles(e.target.files)}
            />
          </label>
          {uploadState.message && (
            <p className="mt-2 text-[11px] text-[var(--success)]">{uploadState.message}</p>
          )}
          {uploadState.error && (
            <div className="mt-2 w-full">
              <ErrorBanner message={uploadState.error} />
            </div>
          )}
        </div>

        <div className="card panel-animate">
          <div className="mb-2 flex flex-wrap items-center gap-2">
            <span className="text-[10px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
              OCR / CMap Health
            </span>
            {ocrHealth.loading && <span className="badge">checking...</span>}
            {ocrHealth.error && (
              <span className="badge badge-danger" title={ocrHealth.error}>
                OCR health unavailable
              </span>
            )}
            {ocr && (
              <>
                <span className={ocrBadgeClass}>{ocrStatus}</span>
                <span className="badge">
                  {ocr.files_scanned}/{ocr.files_total} files scanned
                </span>
                <span className="badge">
                  broken glyphs {ocr.broken_glyph_count} ({ocr.broken_glyph_ratio_per_1k}/1k)
                </span>
                <span className="badge">
                  unreadable tokens {ocr.unreadable_token_count} ({Math.round((ocr.unreadable_token_ratio || 0) * 1000) / 10}%)
                </span>
                <span className="text-[10px] text-[var(--muted-foreground)]">
                  read-only scan{ocr.note ? ` - ${ocr.note}` : ''}
                </span>
              </>
            )}
          </div>
          <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
            <h3 className="text-sm font-bold text-[var(--text)]">
              Linked Corpus ({books.length} books, {mdReady} with MD text)
            </h3>
            <button
              type="button"
              onClick={rescan}
              disabled={uploadState.busy || !online}
              title={!online ? 'Offline: reconnect to rescan the library' : undefined}
              className="btn text-xs min-h-[44px] md:min-h-0"
            >
              Rescan Library
            </button>
          </div>
          {linked.loading && <LoadingRow label="Loading linked materials..." />}
          {linked.error && <ErrorBanner message={linked.error} onRetry={linked.reload} />}
          {!linked.loading && !linked.error && books.length === 0 && (
            <EmptyState title="No linked materials" detail="The backend reports no source books for this subject yet." />
          )}
          {books.length > 0 && (
            <div className="table-wrapper">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-[var(--border)] text-[11px] uppercase text-[var(--muted-foreground)]">
                    <th className="py-2 pr-3">Source Book</th>
                    <th className="py-2 pr-3">Type</th>
                    <th className="py-2 pr-3">MD Ready</th>
                    <th className="py-2">Linked</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--border)]">
                  {books.map((b) => (
                    <tr key={b.book_id}>
                      <td className="py-2 pr-3 font-medium text-[var(--text)]">{b.title}</td>
                      <td className="py-2 pr-3 text-[var(--muted-foreground)]">{b.material_type}</td>
                      <td className="py-2 pr-3">
                        <span className={b.md_ready ? 'badge badge-ok' : 'badge badge-warn'}>
                          {b.md_ready ? 'ready' : 'missing'}
                        </span>
                      </td>
                      <td className="py-2  text-[var(--muted-foreground)]">{b.linked_count}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>

      <aside className="card panel-animate" style={{ borderColor: 'var(--danger)', backgroundColor: 'color-mix(in srgb, var(--danger) 5%, var(--surface))' }}>
        <div className="mb-3 flex items-center justify-between">
          <h3 className="text-sm font-bold" style={{ color: 'var(--danger)' }}>
            Quarantine Inbox ({tickets.length})
          </h3>
          <span className="badge badge-danger">Step 0D Gate</span>
        </div>
        {quarantine.loading && <LoadingRow label="Loading quarantine..." />}
        {quarantine.error && <ErrorBanner message={quarantine.error} onRetry={quarantine.reload} />}
        {!quarantine.loading && !quarantine.error && tickets.length === 0 && (
          <p className="text-xs text-[var(--muted-foreground)]">Quarantine Inbox is clear.</p>
        )}
        {actionState.error && <div className="mb-2"><ErrorBanner message={actionState.error} /></div>}
        {actionState.message && (
          <p className="mb-2 text-[11px] text-[var(--success)]">{actionState.message}</p>
        )}
        <ul className="space-y-2.5">
          {tickets.map((t) => {
            const busy = actionState.busy && actionState.ticketId === t.ticket_id;
            return (
              <li key={t.ticket_id} className="rounded-lg border bg-[var(--surface)] p-3 text-xs" style={{ borderColor: 'var(--danger)' }}>
                <div className="font-semibold text-[var(--text)]">{t.file_path}</div>
                <div className="mt-1 text-[11px]" style={{ color: 'var(--danger)' }}>
                  {t.reason_code} | {t.status}
                </div>
                {t.detail && <p className="mt-1 text-[11px] text-[var(--muted-foreground)]">{t.detail}</p>}
                <div className="mt-1  text-[10px] text-[var(--muted-foreground)]">
                  {t.ticket_id} | {t.created_at}
                </div>
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {[
                    ['re_ocr', 'Re-OCR'],
                    ['mark_unreadable', 'Mark Unreadable'],
                    ['ignore', 'Ignore'],
                  ].map(([action, label]) => (
                    <button
                      key={action}
                      type="button"
                      disabled={busy || !online}
                      title={!online ? 'Offline: reconnect to record a quarantine decision' : undefined}
                      onClick={() => runQuarantineAction(t, action)}
                      className={`btn text-[11px] min-h-[44px] md:min-h-0 ${action === 'ignore' ? '' : action === 're_ocr' ? 'btn-warn' : 'btn-danger'}`}
                    >
                      {busy ? '...' : label}
                    </button>
                  ))}
                </div>
              </li>
            );
          })}
        </ul>
      </aside>
    </div>
  );
}

/* ============================================================================
 * 3. WorkspaceStoryToc (Step 1)
 * ============================================================================ */
export function WorkspaceStoryToc({ subject = null, apiBase = '' }) {
  const online = useOnline();
  const isMobile = useIsMobile();
  const q = subject ? `?subject=${encodeURIComponent(subject)}` : '';
  const state = useLiveJson(apiBase, subject ? `/api/step1/state${q}` : null);
  const prepared = useLiveJson(apiBase, subject ? `/api/step1/prepared-toc${q}` : null);
  const acceptance = useLiveJson(apiBase, subject ? `/api/step1/acceptance-status${q}` : null);
  const evidence = useLiveJson(
    apiBase,
    subject ? `/api/v2/subjects/${encodeURIComponent(subject)}/step1/evidence` : null
  );
  const [selectedTocNode, setSelectedTocNode] = useState(null);
  const [signer, setSigner] = useState('');
  const [acknowledge, setAcknowledge] = useState(false);
  const [acceptState, setAcceptState] = useState({ busy: false, error: null, message: '' });
  const [confirmOpen, setConfirmOpen] = useState(false);

  const nodes = Array.isArray(state.data?.nodes) ? state.data.nodes : [];
  const topNodes = nodes.filter((n) => n.level === 1);
  const acc = acceptance.data || null;
  // Evidence tree keyed by node id: the same skeleton ids the state uses, so a
  // node can show its real child count, source books and unit count instead of
  // a bare "0 children".
  const evidenceById = useMemo(() => {
    const out = {};
    const walk = (list) => {
      for (const n of Array.isArray(list) ? list : []) {
        if (!n || typeof n !== 'object') continue;
        out[String(n.id)] = n;
        walk(n.children);
      }
    };
    walk(evidence.data?.tree);
    return out;
  }, [evidence.data]);

  async function acceptToc() {
    if (!subject || !signer.trim()) return;
    setAcceptState({ busy: true, error: null, message: '' });
    try {
      const res = await postJson(apiBase, '/api/step1/prepared-toc/accept', {
        subject,
        accepted_by: signer.trim(),
        acknowledge_blockers: acknowledge,
      });
      setAcceptState({
        busy: false,
        error: null,
        message: `TOC accepted (${res.status || 'accepted'}) by ${signer.trim()}.`,
      });
      acceptance.reload();
      state.reload();
    } catch (err) {
      setAcceptState({ busy: false, error: `Accept failed: ${err.message}`, message: '' });
    }
  }

  return (
    <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
      <div className="space-y-4 lg:col-span-2">
        <div className="card panel-animate">
          <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
            <h3 className="text-sm font-bold text-[var(--text)]">Step 1 TOC State</h3>
            <span className="badge">{state.data?.acceptance_status || 'loading'}</span>
          </div>
          {state.loading && <LoadingRow label="Loading Step 1 state..." />}
          {state.error && <ErrorBanner message={state.error} onRetry={state.reload} />}
          {state.data && (
            <>
              <p className="text-xs text-[var(--muted-foreground)]">
                Nodes: {nodes.length} ({topNodes.length} top level) | consolidated id:{' '}
                {state.data.consolidated_id ?? 'none'} | generated {state.data.generated_at}
              </p>
              <ul className="mt-3 max-h-80 space-y-1 overflow-y-auto text-xs">
                {topNodes.map((n) => {
                  const children = nodes.filter((c) => c.parent_id === n.id);
                  const ev = evidenceById[String(n.id)] || {};
                  const childCount = Number.isFinite(Number(ev.child_count))
                    ? Number(ev.child_count)
                    : children.length;
                  const passages = Array.isArray(ev.passages) ? ev.passages : [];
                  const unitCount = Array.isArray(ev.coverage_units) ? ev.coverage_units.length : 0;
                  return (
                    <li key={n.id} className="rounded border border-[var(--border)] px-2.5 py-1.5">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <span className="font-semibold text-[var(--text)]">{n.title}</span>
                        <span className="flex flex-wrap items-center gap-1">
                          {childCount > 0 && (
                            <span className="text-[10px] text-[var(--muted-foreground)]">
                              {childCount} children
                            </span>
                          )}
                          {passages.length > 0 && (
                            <span className="badge text-[9px]" title={passages.map((p) => p.book_title || p.book_id).join(', ')}>
                              {passages.length} source{passages.length === 1 ? '' : 's'}
                            </span>
                          )}
                          {unitCount > 0 && <span className="badge text-[9px]">{unitCount} units</span>}
                          {ev.ca_applicable === true && <span className="badge badge-accent text-[9px]">CA</span>}
                        </span>
                      </div>
                      {passages.length > 0 && (
                        <p className="mt-0.5 text-[10px] text-[var(--muted-foreground)]">
                          {passages
                            .slice(0, 3)
                            .map((p) => `${p.book_title || p.book_id}${p.sheet_start != null ? ` (sheet ${p.sheet_start}${p.sheet_end != null && p.sheet_end !== p.sheet_start ? `-${p.sheet_end}` : ''})` : ''}`)
                            .join(' | ')}
                          {passages.length > 3 ? ` | +${passages.length - 3} more` : ''}
                        </p>
                      )}
                    </li>
                  );
                })}
              </ul>
            </>
          )}
        </div>

        <div className="card panel-animate">
          <h3 className="mb-2 text-sm font-bold text-[var(--text)]">Prepared TOC</h3>
          {prepared.loading && <LoadingRow label="Loading prepared TOC..." />}
          {prepared.error && <ErrorBanner message={prepared.error} onRetry={prepared.reload} />}
          {prepared.data && (
            <dl className="grid grid-cols-1 gap-1.5 text-xs sm:grid-cols-2">
              <div>
                <dt className="text-[var(--muted-foreground)]">Books in TOC</dt>
                <dd className="font-semibold text-[var(--text)]">{prepared.data.book_count}</dd>
              </div>
              <div>
                <dt className="text-[var(--muted-foreground)]">TOC sha256</dt>
                <dd className="truncate  text-[11px] text-[var(--text)]">
                  {prepared.data.prepared_toc_sha256}
                </dd>
              </div>
              <div className="sm:col-span-2">
                <dt className="text-[var(--muted-foreground)]">Path</dt>
                <dd className="text-[11px] text-[var(--text)]">{prepared.data.prepared_toc_path}</dd>
              </div>
            </dl>
          )}
        </div>

        <Step1EvidencePanel subject={subject} apiBase={apiBase} />

        <div className="card panel-animate">
          <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
            <h3 className="text-sm font-bold text-[var(--text)]">TOC to Book Passage</h3>
            <span className="text-[10px] text-[var(--muted-foreground)]">
              Click a node to expand its source book and matched units
            </span>
          </div>
          {evidence.loading && <LoadingRow label="Loading TOC linkage..." />}
          {evidence.error && <ErrorBanner message={evidence.error} onRetry={evidence.reload} />}
          {evidence.data && (
            <TocSourceTree
              tree={evidence.data.tree || []}
              units={evidence.data.coverage?.rows || []}
              onSelectNode={setSelectedTocNode}
            />
          )}
          {selectedTocNode && (
            <p className="mt-1.5 text-[10px] text-[var(--muted-foreground)]">
              Selected: {selectedTocNode.title || selectedTocNode.id}
            </p>
          )}
        </div>
      </div>

      <aside className="space-y-4">
        <div className="card panel-animate" style={{ borderColor: 'var(--primary)', backgroundColor: 'color-mix(in srgb, var(--primary) 5%, var(--surface))' }}>
          <h3 className="text-sm font-bold text-[var(--text)]">Acceptance Status</h3>
          {acceptance.loading && <LoadingRow label="Loading acceptance..." />}
          {acceptance.error && <ErrorBanner message={acceptance.error} onRetry={acceptance.reload} />}
          {acc && (
            <div className="mt-2 space-y-1 text-xs">
              <div className="flex items-center justify-between">
                <span className="text-[var(--muted-foreground)]">Status</span>
                <span className={acc.is_accepted ? 'badge badge-ok' : 'badge badge-warn'}>
                  {acc.acceptance_status}
                </span>
              </div>
              <div className="flex items-center justify-between">
                <span className="text-[var(--muted-foreground)]">Accepted</span>
                <span className="text-[var(--text)]">{String(acc.is_accepted)}</span>
              </div>
              {acc.is_stale && (
                <p className="rounded bg-[var(--warn)]/10 px-2 py-1 text-[11px] text-[var(--warn)]">
                  Stale: {acc.staleness_reason || 'the consolidated TOC no longer matches the prepared TOC'}
                </p>
              )}
              {acc.accepted_by && (
                <p className="text-[11px] text-[var(--muted-foreground)]">
                  Accepted by {acc.accepted_by} at {acc.accepted_at}
                </p>
              )}
            </div>
          )}
        </div>

        <div className="card panel-animate" style={{ borderColor: 'var(--primary)', backgroundColor: 'color-mix(in srgb, var(--primary) 5%, var(--surface))' }}>
          <h3 className="text-sm font-bold text-[var(--text)]">Manual Accept &amp; Freeze TOC (Step 1F)</h3>
          <p className="mt-1 text-xs text-[var(--muted-foreground)]">
            Freezing locks chapter IDs and dispatches Step 2 claim extraction. This is a manual Owner
            gate and is never auto-signed.
          </p>
          <div className="mt-3 space-y-2">
            <input
              type="text"
              value={signer}
              onChange={(e) => setSigner(e.target.value)}
              placeholder="Owner name / initials"
              className="field text-xs"
            />
            <label className="flex items-start gap-2 text-[11px] text-[var(--muted-foreground)]">
              <input
                type="checkbox"
                checked={acknowledge}
                onChange={(e) => setAcknowledge(e.target.checked)}
                className="mt-0.5"
              />
              <span>Acknowledge blockers (only when the backend reports open blockers).</span>
            </label>
            <button
              type="button"
              disabled={acceptState.busy || !signer.trim() || !online}
              title={!online ? 'Offline: reconnect to accept the TOC gate' : undefined}
              onClick={() => {
                // Mobile: 2-step confirmation before the real accept fires.
                if (isMobile) setConfirmOpen(true);
                else acceptToc();
              }}
              className="btn btn-success w-full text-xs min-h-[44px] md:min-h-0"
            >
              {acceptState.busy ? 'Accepting...' : 'Accept & Freeze TOC'}
            </button>
            {acceptState.message && (
              <p className="text-[11px] font-semibold text-[var(--success)]">{acceptState.message}</p>
            )}
            {acceptState.error && <ErrorBanner message={acceptState.error} />}
          </div>
        </div>
      </aside>

      {/* Mobile: 2-step confirmation before the Step 1 Owner accept fires. */}
      <ConfirmGateSheet
        isOpen={confirmOpen}
        onClose={() => setConfirmOpen(false)}
        onConfirm={() => {
          setConfirmOpen(false);
          acceptToc();
        }}
        gateName="Step 1 TOC freeze"
        bookTitle={subject || ''}
        tocSha256={prepared.data?.prepared_toc_sha256 || ''}
        detail="Freezing locks chapter IDs and dispatches Step 2 claim extraction."
        holdDisabledReason={!online ? 'Offline: reconnect before accepting an Owner gate.' : ''}
      />
    </div>
  );
}

/* ----------------------------------------------------------------------------
 * Step 2 shared registers (claims pilot and pilot calibration)
 * ------------------------------------------------------------------------- */
function verdictBadgeClass(verdict) {
  if (verdict === 'PASS') return 'badge badge-ok';
  if (verdict === 'FAIL' || verdict === 'BLOCKED') return 'badge badge-danger';
  return 'badge badge-warn';
}

// Small labeled definition list for the real fields of one register item. Empty
// values are dropped so a missing field never renders as a blank row.
function KeyValueList({ fields }) {
  const rows = (fields || []).filter(
    (f) => f && f.value !== undefined && f.value !== null && f.value !== ''
  );
  if (!rows.length) return null;
  return (
    <dl className="mt-1.5 grid grid-cols-1 gap-x-3 gap-y-0.5 text-[10px] sm:grid-cols-2">
      {rows.map((f) => (
        <div key={f.label} className="flex min-w-0 gap-1.5">
          <dt className="flex-shrink-0 text-[var(--muted-foreground)]">{f.label}</dt>
          <dd className="truncate text-[var(--text)]" title={String(f.value)}>
            {String(f.value)}
          </dd>
        </div>
      ))}
    </dl>
  );
}

// C2-01..C2-12 checklist, shared by Step 2 and Step 2.5 so both read the same
// verdict vocabulary and badge colors.
function C2Checklist({ items }) {
  if (items.length === 0) {
    return <EmptyState title="No checklist" detail="The backend returned no C2 checklist for this subject." />;
  }
  return (
    <ul className="space-y-2 text-xs">
      {items.map((item) => (
        <li key={item.id} className="card-2">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="font-semibold text-[var(--text)]">
              {item.id}: {item.question}
            </span>
            <span className={verdictBadgeClass(item.verdict)}>{item.verdict}</span>
          </div>
          <div className="mt-1 text-[11px] text-[var(--muted-foreground)]">
            Required evidence: {item.evidence_required}
          </div>
          <div className="mt-1 text-[11px] text-[var(--muted-foreground)]">{item.evidence}</div>
        </li>
      ))}
    </ul>
  );
}

// One structured card per proposal, conflict or omission. Fields mirror the
// payloads returned by GET /api/step2/proposals, /conflicts and /omissions.
function RegisterItemCard({ kind, item, onApply, applying, applyDisabledReason }) {
  if (typeof item === 'string') {
    return (
      <li className="rounded border border-[var(--border)] bg-[var(--muted-bg)] p-2 text-[10px] text-[var(--muted-foreground)]">
        {item}
      </li>
    );
  }
  const nested = Array.isArray(item.proposals) && item.proposals[0] ? item.proposals[0] : {};
  let title = '';
  let primary = '';
  let badge = 'badge';
  let badgeText = '';
  let fields = [];
  if (kind === 'proposals') {
    title = item.proposal_id || 'proposal';
    primary = nested.rationale || item.reason || 'No rationale recorded.';
    badgeText = item.applied ? 'APPLIED' : String(item.status || 'unknown').toUpperCase();
    badge = item.applied || item.status === 'ok'
      ? 'badge badge-ok'
      : item.status === 'failed'
      ? 'badge badge-danger'
      : 'badge badge-warn';
    fields = [
      { label: 'Lane', value: item.lane },
      { label: 'Model', value: [item.provider, item.model_used].filter(Boolean).join(' / ') },
      { label: 'Confidence', value: nested.confidence },
      { label: 'Node', value: nested.node_id },
      { label: 'Block', value: nested.block_id },
      { label: 'Created', value: item.created_at },
    ];
  } else if (kind === 'conflicts') {
    title = item.conflict_id || 'conflict';
    primary = `${item.entity || 'Entity'}: ${item.value_1 ?? '?'} vs ${item.value_2 ?? '?'}`;
    badgeText = 'CONFLICT';
    badge = 'badge badge-warn';
    fields = [
      { label: 'Field', value: item.conflicting_field },
      { label: 'Claim 1', value: item.claim_id_1 },
      { label: 'Claim 2', value: item.claim_id_2 },
      { label: 'Node', value: item.node_id },
      { label: 'Page 1', value: item.page_1 },
      { label: 'Page 2', value: item.page_2 },
    ];
  } else {
    title = item.omission_id || 'omission';
    primary = item.reason || 'Omission recorded.';
    badgeText = String(item.type || 'OMISSION').toUpperCase();
    badge = 'badge badge-warn';
    fields = [
      { label: 'Type', value: item.type },
      { label: 'Block', value: item.block_id },
      { label: 'Node', value: item.node_id },
    ];
  }
  return (
    <li className="rounded border border-[var(--border)] bg-[var(--surface)] p-2">
      <div className="flex flex-wrap items-center justify-between gap-1.5">
        <span className="truncate text-[10px] font-semibold text-[var(--muted-foreground)]" title={title}>
          {title}
        </span>
        <span className={badge}>{badgeText}</span>
      </div>
      <p className="mt-1 text-[11px] leading-relaxed text-[var(--text)]">{primary}</p>
      <KeyValueList fields={fields} />
      {kind === 'proposals' ? (
        <div className="mt-1.5 flex flex-wrap items-center gap-1.5">
          <button
            type="button"
            onClick={() => onApply && onApply(item)}
            disabled={Boolean(applying) || Boolean(applyDisabledReason) || Boolean(item.applied)}
            title={applyDisabledReason || (item.applied ? 'This proposal is already applied.' : undefined)}
            className="btn btn-primary text-[10px] min-h-[44px] md:min-h-0"
          >
            {applying ? 'Applying...' : 'Apply'}
          </button>
          <button
            type="button"
            disabled
            title="Not available: the Step 2 backend has no dismiss endpoint for proposals."
            className="btn text-[10px] min-h-[44px] md:min-h-0"
          >
            Dismiss
          </button>
        </div>
      ) : (
        <p className="mt-1 text-[10px] text-[var(--muted-foreground)]">
          Read-only: the backend exposes no resolve endpoint for {kind}.
        </p>
      )}
    </li>
  );
}

/* ============================================================================
 * 4. WorkspaceClaimsPilot (Step 2)
 * ============================================================================ */
export function WorkspaceClaimsPilot({ subject = null, apiBase = '' }) {
  const online = useOnline();
  const q = subject ? `?subject=${encodeURIComponent(subject)}` : '';
  const bookQ = subject ? `?book_id=${encodeURIComponent(subject)}` : '';
  const state = useLiveJson(apiBase, subject ? `/api/step2/state${q}` : null);
  const proposals = useLiveJson(apiBase, subject ? `/api/step2/proposals${bookQ}` : null);
  const conflicts = useLiveJson(apiBase, subject ? `/api/step2/conflicts${bookQ}` : null);
  const omissions = useLiveJson(apiBase, subject ? `/api/step2/omissions${bookQ}` : null);
  const [applyState, setApplyState] = useState({ busyId: null, error: null, message: '' });

  const checklist = Array.isArray(state.data?.c2_checklist) ? state.data.c2_checklist : [];
  const lists = [
    { key: 'proposals', title: 'Claim Proposals', res: proposals, items: proposals.data?.proposals },
    { key: 'conflicts', title: 'Conflicts', res: conflicts, items: conflicts.data?.conflicts },
    { key: 'omissions', title: 'Omissions', res: omissions, items: omissions.data?.omissions },
  ];

  // POST /api/step2/apply-ai maps to Step2Service.apply_ai_maps: it applies only
  // proposals whose status is ok and skips already-applied ones.
  async function applyProposal(item) {
    if (!subject || !item || !item.proposal_id) return;
    setApplyState({ busyId: item.proposal_id, error: null, message: '' });
    try {
      const res = await postJson(apiBase, '/api/step2/apply-ai', {
        book_id: subject,
        proposal_ids: [item.proposal_id],
        subject,
      });
      setApplyState({
        busyId: null,
        error: null,
        message: `Applied ${res?.applied ?? 0}, skipped ${res?.skipped ?? 0}.`,
      });
      proposals.reload();
    } catch (err) {
      setApplyState({ busyId: null, error: `Apply failed: ${err.message}`, message: '' });
    }
  }

  const applyDisabledReason = !online
    ? 'Offline: reconnect before applying a proposal.'
    : !subject
    ? 'Select a book before applying a proposal.'
    : '';

  return (
    <div className="space-y-4">
      <div className="card panel-animate">
        <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-sm font-bold text-[var(--text)]">Step 2 Claim Extraction State</h3>
          <span className="badge">{state.data?.status || 'loading'}</span>
        </div>
        {state.loading && <LoadingRow label="Loading Step 2 state..." />}
        {state.error && <ErrorBanner message={state.error} onRetry={state.reload} />}
        {state.data && (
          <p className="text-xs text-[var(--muted-foreground)]">
            Passages: {state.data.total_passages} | Claims: {state.data.total_claims} | Conflicts:{' '}
            {state.data.total_conflicts} | Omissions: {state.data.total_omissions}
          </p>
        )}
      </div>

      <div className="card panel-animate">
        <h3 className="mb-2 text-sm font-bold text-[var(--text)]">C2 Claim Checklist</h3>
        {state.loading ? (
          <LoadingRow label="Loading C2 checklist..." />
        ) : (
          <C2Checklist items={checklist} />
        )}
      </div>

      {applyState.message && (
        <p className="text-[11px] font-semibold text-[var(--success)]">{applyState.message}</p>
      )}
      {applyState.error && <ErrorBanner message={applyState.error} />}

      <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
        {lists.map((l) => {
          const items = Array.isArray(l.items) ? l.items : [];
          return (
            <div key={l.key} className="card panel-animate">
              <div className="mb-2 flex items-center justify-between">
                <h3 className="text-sm font-bold text-[var(--text)]">{l.title}</h3>
                <span className="badge">{items.length}</span>
              </div>
              {l.res.loading && <LoadingRow label={`Loading ${l.title.toLowerCase()}...`} />}
              {l.res.error && <ErrorBanner message={l.res.error} onRetry={l.res.reload} />}
              {!l.res.loading && !l.res.error && items.length === 0 && (
                <p className="text-xs text-[var(--muted-foreground)]">Nothing recorded.</p>
              )}
              <ul className="max-h-64 space-y-1.5 overflow-y-auto">
                {items.map((item, idx) => (
                  <RegisterItemCard
                    key={(item && (item.id || item.proposal_id || item.conflict_id || item.omission_id)) || idx}
                    kind={l.key}
                    item={item}
                    onApply={applyProposal}
                    applying={applyState.busyId === (item && item.proposal_id)}
                    applyDisabledReason={applyDisabledReason}
                  />
                ))}
              </ul>
            </div>
          );
        })}
      </div>
    </div>
  );
}

/* ============================================================================
 * 4b. WorkspacePilotCalibration (Step 2.5)
 * ============================================================================ */
const PILOT_GATE_LABEL = 'pilot_calibration';

// Owner gate state for the pilot calibration gate, read from the gate ledger
// (/api/pipeline/gates?subject=) and the subject payload (/api/subjects gates).
// The gate is displayed as PENDING_M4_REVIEW unless the backend reports it
// ACCEPTED. Nothing here can sign it.
function ownerGateBadge(status) {
  const value = String(status || '').toUpperCase();
  if (value === 'ACCEPTED') return { className: 'badge badge-ok', text: 'ACCEPTED' };
  if (value === 'REJECTED') return { className: 'badge badge-danger', text: 'REJECTED' };
  if (value === 'PENDING_M4_REVIEW' || value === 'PENDING') {
    return { className: 'badge badge-warn', text: 'PENDING_M4_REVIEW' };
  }
  return { className: 'badge badge-warn', text: 'PENDING_M4_REVIEW' };
}

export function WorkspacePilotCalibration({ subject = null, apiBase = '', book = null }) {
  const online = useOnline();
  const q = subject ? `?subject=${encodeURIComponent(subject)}` : '';
  const state = useLiveJson(apiBase, subject ? `/api/step2/state${q}` : null);
  const gates = useLiveJson(apiBase, subject ? `/api/pipeline/gates?subject=${encodeURIComponent(subject)}` : null);
  const subjects = useLiveJson(apiBase, '/api/subjects');
  const calibration = useLiveJson(
    apiBase,
    subject ? `/api/v2/subjects/${encodeURIComponent(subject)}/pilot-calibration` : null
  );
  const [dryRun, setDryRun] = useState({ busy: false, error: null, result: null });

  async function runDryRun() {
    if (!subject) return;
    setDryRun({ busy: true, error: null, result: null });
    try {
      const res = await postJson(
        apiBase,
        `/api/v2/subjects/${encodeURIComponent(subject)}/pilot-calibration/dry-run`,
        {}
      );
      setDryRun({ busy: false, error: null, result: res });
      calibration.reload();
    } catch (err) {
      setDryRun({ busy: false, error: `Dry-run failed: ${err.message}`, result: null });
    }
  }

  const cal = calibration.data || null;
  const calChecks = Array.isArray(dryRun.result?.checks)
    ? dryRun.result.checks
    : Array.isArray(cal?.checks)
      ? cal.checks
      : [];

  const checklist = Array.isArray(state.data?.c2_checklist) ? state.data.c2_checklist : [];
  // First 2 chapters of the pilot sample: the checklist order is the backend's
  // canonical C2 order, so the first two items are the pilot pair.
  const pilotChecklist = checklist.slice(0, 2);

  // Gate status: the /api/pipeline/gates step view for step2 carries
  // locked/accepted; the DB subject payload carries the owner_gates map.
  const subjectEntry = useMemo(() => {
    const list = Array.isArray(subjects.data?.subjects) ? subjects.data.subjects : [];
    return list.find((s) => s.subject_id === subject) || null;
  }, [subjects.data, subject]);
  const dbGate = subjectEntry?.gates?.[PILOT_GATE_LABEL] || null;
  const gateSteps = Array.isArray(gates.data?.steps) ? gates.data.steps : [];
  const step2View =
    gateSteps.find((s) => s.step === 'step2') ||
    (Array.isArray(book?.steps) ? book.steps.find((s) => s.step === 'step2') : null) ||
    null;

  // The pilot_calibration gate is an Owner gate: it reads ACCEPTED only when the
  // backend says so. A passed step2 report is not the same as an accepted pilot
  // gate, so only an explicit ACCEPTED status from the owner_gates ledger counts;
  // everything else displays PENDING_M4_REVIEW.
  const gateStatus = String(dbGate?.status || 'PENDING_M4_REVIEW').toUpperCase();
  const gateBadge = ownerGateBadge(gateStatus);
  const gateAccepted = gateStatus === 'ACCEPTED';
  const step3Held = !gateAccepted;

  return (
    <div className="space-y-4">
      <div className="card panel-animate">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <span className="eyebrow">Step 2.5</span>
            <h2 className="text-lg font-bold tracking-tight text-[var(--text)]">Pilot Calibration</h2>
            <p className="text-xs text-[var(--muted-foreground)]">
              {subject ? `Subject: ${subject}` : 'No subject selected'}
              {' | '}Two-chapter pilot before bulk Step 3 generation.
            </p>
          </div>
          <span className={gateBadge.className}>pilot_calibration: {gateBadge.text}</span>
        </div>
        <p className="mt-2 text-[11px] text-[var(--muted-foreground)]">
          Step 3 stays {step3Held ? 'HELD_STEP3' : 'open'} until the Owner accepts this gate. The
          gate is a manual Owner decision and is never auto-signed.
        </p>
      </div>

      <div className="card panel-animate">
        <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-sm font-bold text-[var(--text)]">2-Chapter Pilot</h3>
          <span className="badge">{pilotChecklist.length} of {checklist.length} C2 checks</span>
        </div>
        {state.loading && <LoadingRow label="Loading Step 2 state..." />}
        {state.error && <ErrorBanner message={state.error} onRetry={state.reload} />}
        {!state.loading && !state.error && pilotChecklist.length === 0 && (
          <EmptyState
            title="No pilot checklist"
            detail="The backend returned no C2 checklist for this subject, so the pilot pair cannot be derived."
          />
        )}
        <ul className="space-y-2 text-xs">
          {pilotChecklist.map((item, idx) => (
            <li key={item.id || idx} className="card-2">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <span className="font-semibold text-[var(--text)]">
                  Pilot {idx + 1}: {item.id}: {item.question}
                </span>
                <span className={verdictBadgeClass(item.verdict)}>{item.verdict}</span>
              </div>
              <div className="mt-1 text-[11px] text-[var(--muted-foreground)]">
                Required evidence: {item.evidence_required}
              </div>
              <div className="mt-1 text-[11px] text-[var(--muted-foreground)]">{item.evidence}</div>
            </li>
          ))}
        </ul>
      </div>

      <div className="card panel-animate">
        <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-sm font-bold text-[var(--text)]">Calibration Readiness</h3>
          <button
            type="button"
            onClick={runDryRun}
            disabled={dryRun.busy || !subject || !online}
            title={!online ? 'Offline: reconnect to run the dry-run' : undefined}
            className="btn text-xs min-h-[44px] md:min-h-0"
          >
            {dryRun.busy ? 'Running...' : 'Run Offline Dry-Run'}
          </button>
        </div>
        {calibration.loading && <LoadingRow label="Loading pilot calibration..." />}
        {calibration.error && <ErrorBanner message={calibration.error} onRetry={calibration.reload} />}
        {cal && (
          <div className="flex flex-wrap items-center gap-1.5 text-[11px]">
            <span
              className={
                cal.state === 'PASS'
                  ? 'badge badge-ok'
                  : cal.state === 'FAIL'
                    ? 'badge badge-danger'
                    : cal.state === 'READY'
                      ? 'badge badge-warn'
                      : 'badge'
              }
            >
              {cal.state}
            </span>
            <span className="badge">
              benchmark {cal.benchmark?.present ? 'present' : 'missing'}
            </span>
            <span className="badge">
              {cal.benchmark?.metadata?.gold_set_count ?? 0} gold cases
            </span>
            <span className="badge">
              results {cal.results?.present ? cal.results?.summary?.calibration_verdict || 'recorded' : 'not run'}
            </span>
            <span className="badge">{cal.pilot_outputs?.length || 0} pilot outputs</span>
            <span className="text-[var(--muted-foreground)]">
              Owner gate: {cal.owner_gate?.status || 'PENDING_M4_REVIEW'} (never auto-signed)
            </span>
          </div>
        )}
        {dryRun.error && <div className="mt-2"><ErrorBanner message={dryRun.error} /></div>}
        {calChecks.length > 0 && (
          <ul className="mt-2 space-y-1 text-[11px]">
            {calChecks.map((c, idx) => (
              <li key={c.name || idx} className="flex flex-wrap items-baseline gap-1.5">
                <span className={c.ok ? 'badge badge-ok text-[9px]' : 'badge badge-danger text-[9px]'}>
                  {c.ok ? 'OK' : 'BLOCKED'}
                </span>
                <span className="font-medium text-[var(--text)]">{c.name}</span>
                <span className="text-[var(--muted-foreground)]">{c.detail}</span>
              </li>
            ))}
          </ul>
        )}
        {dryRun.result && (
          <p className="mt-2 text-[10px] text-[var(--muted-foreground)]">
            Dry-run: offline {String(dryRun.result.offline)} | paid AI calls {dryRun.result.paid_ai_calls} |
            {' '}candidates {dryRun.result.candidates?.length || 0} | overall {dryRun.result.ok ? 'ready' : 'blocked'}
          </p>
        )}
      </div>

      <div className="card panel-animate">
        <h3 className="mb-2 text-sm font-bold text-[var(--text)]">Pilot Calibration Owner Gate</h3>
        {gates.loading && <LoadingRow label="Loading gate ledger..." />}
        {gates.error && <ErrorBanner message={gates.error} onRetry={gates.reload} />}
        <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
          <span className="text-[var(--muted-foreground)]">pilot_calibration</span>
          <span className={gateBadge.className}>{gateBadge.text}</span>
        </div>
        <dl className="mt-2 grid grid-cols-2 gap-x-3 gap-y-0.5 text-[11px]">
          <dt className="text-[var(--muted-foreground)]">auto_signed</dt>
          <dd className="text-[var(--text)]">false</dd>
          <dt className="text-[var(--muted-foreground)]">accepted_by</dt>
          <dd className="truncate text-[var(--text)]">{dbGate?.accepted_by || 'Owner (pending)'}</dd>
          <dt className="text-[var(--muted-foreground)]">accepted_at</dt>
          <dd className="truncate text-[var(--text)]">{dbGate?.accepted_at || 'not signed'}</dd>
          <dt className="text-[var(--muted-foreground)]">step2 gate</dt>
          <dd className="truncate text-[var(--text)]">
            {step2View ? `${step2View.status}${step2View.locked ? ' (locked)' : ''}` : 'not reported'}
          </dd>
        </dl>
        <p className="mt-1 text-[11px] text-[var(--muted-foreground)]">
          Only the Owner signs this gate. This view never accepts it.
        </p>
      </div>

      <div className="card panel-animate">
        <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
          <h3 className="text-sm font-bold text-[var(--text)]">Judge Calibration Benchmark</h3>
          <span className="badge badge-warn">Awaiting Researcher 2 sign-off</span>
        </div>
        <p className="text-xs text-[var(--muted-foreground)]">
          JUDGE-CALIBRATION-BENCHMARK-01 is a Researcher-2 blind validation artifact. It lives at
          the repository root (referenced from .planning/ROADMAP.md and STATE.md) and is not
          served by the backend, so this card cannot read its contents. No endpoint is invented
          for it.
        </p>
        <dl className="mt-2 grid grid-cols-2 gap-x-3 gap-y-0.5 text-[11px]">
          <dt className="text-[var(--muted-foreground)]">artifact</dt>
          <dd className="truncate text-[var(--text)]">JUDGE-CALIBRATION-BENCHMARK-01.md</dd>
          <dt className="text-[var(--muted-foreground)]">owner</dt>
          <dd className="truncate text-[var(--text)]">Researcher 2 (blind validation)</dd>
          <dt className="text-[var(--muted-foreground)]">status</dt>
          <dd className="truncate text-[var(--text)]">Awaiting Researcher 2 sign-off</dd>
          <dt className="text-[var(--muted-foreground)]">location</dt>
          <dd className="truncate text-[var(--text)]">repo root; planning notes in .planning</dd>
        </dl>
      </div>

      <div className="card panel-animate">
        <h3 className="mb-2 text-sm font-bold text-[var(--text)]">C2 Claim Checklist</h3>
        {state.loading && <LoadingRow label="Loading C2 checklist..." />}
        {state.error && <ErrorBanner message={state.error} onRetry={state.reload} />}
        {!state.loading && !state.error && <C2Checklist items={checklist} />}
      </div>
    </div>
  );
}

/* ============================================================================
 * 5. WorkspaceEditorialVisual (Steps 3-4 Combined)
 * ============================================================================ */
export function WorkspaceEditorialVisual({
  subject = null,
  apiBase = '',
  selectedIndex = 0,
  onSelectIndex = null,
  lastTriageAction = null,
}) {
  const q = subject ? `?subject=${encodeURIComponent(subject)}` : '';
  const state = useLiveJson(apiBase, subject ? `/api/step3/state${q}` : null);
  const [filterText, setFilterText] = useState('');
  const [statusFilter, setStatusFilter] = useState('all');
  const [viewFile, setViewFile] = useState('twin');
  const [xrayOn, setXrayOn] = useState(false);
  // Local-only lock guard. The backend enforces human_locked only on errata
  // patches (HTTP 423) and exposes no endpoint to set or clear the flag, so
  // this never pretends to persist: it only disables actions in this pane.
  const [lockGuard, setLockGuard] = useState(false);
  // Pinned paragraphs state (session only, keyed by chapter name + paragraph index)
  const [pinnedParagraphs, setPinnedParagraphs] = useState({});
  // Popover state for pinning a paragraph
  const [pinPopover, setPinPopover] = useState(null); // { chapterName, targetId, fullText, displayText }
  const [pinNote, setPinNote] = useState('');
  const [pinState, setPinState] = useState({ busy: false, error: null });
  const isMobile = useIsMobile();
  const [mobilePane, setMobilePane] = useState('reader'); // chapters | reader | suggestions
  // On a phone, open on the chapter list first: the reader pane is useless
  // until a chapter is picked, and the list is what the user came for.
  useEffect(() => {
    if (isMobile) setMobilePane((prev) => (prev === 'reader' ? 'chapters' : prev));
  }, [isMobile]);

  const chapters = Array.isArray(state.data?.chapters) ? state.data.chapters : [];
  const filteredChapters = useMemo(
    () =>
      chapters.filter((ch) => {
        const matchesText = String(ch.name || '').toLowerCase().includes(filterText.toLowerCase());
        const matchesStatus =
          statusFilter === 'all' ||
          (statusFilter === 'stale' && ch.freshness_badge !== 'FRESH') ||
          (statusFilter === 'fresh' && ch.freshness_badge === 'FRESH') ||
          (statusFilter === 'companion' && ch.has_exam_companion);
        return matchesText && matchesStatus;
      }),
    [chapters, filterText, statusFilter]
  );

  // The chapter filter changes the list under selectedIndex; reset to the
  // first match so the reader never points at a chapter that was filtered out
  // (or, worse, a different chapter than the one highlighted in the list).
  useEffect(() => {
    if (selectedIndex !== 0 && onSelectIndex) onSelectIndex(0);
  }, [filterText, statusFilter]);

  const activeChapter = filteredChapters[selectedIndex] || filteredChapters[0] || null;
  const activeName =
    viewFile === 'exam_companion' && activeChapter?.exam_companion_name
      ? activeChapter.exam_companion_name
      : activeChapter?.name;
  // Keyed by chapter + view so switching chapters (or the exam companion)
  // refetches; a reload of the same URL keeps the previous HTML on screen
  // instead of flashing the loading state.
  const chapterUrl =
    subject && activeName
      ? `/api/step3/chapter?name=${encodeURIComponent(activeName)}&subject=${encodeURIComponent(subject)}`
      : null;
  const chapterFile = useLiveJson(apiBase, chapterUrl);
  const chapterHtml = chapterFile.data?.html || '';

  const humanLocked = Boolean(activeChapter && activeChapter.human_locked);
  const isLocked = humanLocked || lockGuard;

  // Never render archived legacy chapter HTML or QA scratch files in the v2
  // reader. Checked against both the requested name and the served payload.
  const LEGACY_CHAPTER_RE = /^(legacy-.*\.html|_qa_test_.*\.html)$/i;
  const servedName = String(chapterFile.data?.name || '');
  const legacyChapterBlocked = Boolean(
    activeName &&
      (LEGACY_CHAPTER_RE.test(String(activeName)) || LEGACY_CHAPTER_RE.test(servedName))
  );

  // Grounding metadata the X-Ray lens can show, restricted to fields the
  // chapter object actually carries. Nothing is fetched for this.
  const xrayFacts = activeChapter
    ? [
        { label: 'Chapter', value: activeChapter.name },
        { label: 'Updated', value: activeChapter.updated_at },
        { label: 'Freshness', value: activeChapter.freshness_badge },
        { label: 'Evidence', value: activeChapter.freshness?.latest_evidence_sha256 },
        { label: 'Current', value: activeChapter.freshness?.latest_current_sha256 },
        { label: 'Bytes', value: activeChapter.bytes != null ? formatBytes(activeChapter.bytes) : null },
        { label: 'Exam companion', value: activeChapter.exam_companion_name },
      ].filter((f) => f.value !== null && f.value !== undefined && f.value !== '')
    : [];

  // Parse the chapter HTML into clickable paragraph markers for pinning.
  // The iframe is sandboxed so we cannot postMessage from inside; instead we
  // parse the same HTML string on the parent side with DOMParser and render a
  // list of blocks below the iframe when X-Ray is on.
  const chapterBlocks = useMemo(() => {
    const html = chapterFile.data?.html;
    if (!xrayOn || !html || typeof window === 'undefined' || !window.DOMParser) return [];
    const doc = new window.DOMParser().parseFromString(html, 'text/html');
    const nodes = doc.body ? doc.body.querySelectorAll('p, li, h1, h2, h3, h4, h5, h6') : [];
    const blocks = [];
    nodes.forEach((node) => {
      const text = String(node.textContent || '').replace(/\s+/g, ' ').trim();
      if (!text) return;
      blocks.push({
        index: blocks.length,
        targetId: `p${blocks.length + 1}`,
        tag: node.tagName.toLowerCase(),
        text,
      });
    });
    return blocks;
  }, [chapterFile.data?.html, xrayOn]);

  const pinKey = (chapterName, targetId) => `${chapterName || ''}::${targetId}`;
  const isPinned = (targetId) =>
    Boolean(pinnedParagraphs[pinKey(activeName, targetId)]);

  async function submitPin() {
    if (!pinPopover || !subject) return;
    setPinState({ busy: true, error: null });
    try {
      await postJson(apiBase, '/api/v2/work-inbox', {
        subject,
        task_type: 'FIX_FACT',
        target_type: 'paragraph',
        target_id: pinPopover.targetId,
        selected_text: pinPopover.fullText,
        owner_note: pinNote.trim(),
      });
      setPinnedParagraphs((prev) => ({
        ...prev,
        [pinKey(pinPopover.chapterName, pinPopover.targetId)]: true,
      }));
      setPinPopover(null);
      setPinNote('');
      setPinState({ busy: false, error: null });
    } catch (err) {
      setPinState({ busy: false, error: (err && err.message) || 'Pin failed' });
    }
  }

  const chaptersPane = (
      <aside className="card panel-animate xl:col-span-3">
        <div className="mb-2 flex items-center justify-between">
          <h3 className="text-xs font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
            Chapters ({filteredChapters.length})
          </h3>
          <span className="text-[10px] text-[var(--muted-foreground)]">J / K Nav</span>
        </div>

        <input
          type="text"
          value={filterText}
          onChange={(e) => setFilterText(e.target.value)}
          placeholder="Filter chapters..."
          className="mb-2 field text-xs"
        />

        <div className="mb-3 flex flex-wrap gap-1">
          {['all', 'stale', 'fresh', 'companion'].map((st) => (
            <button
              key={st}
              type="button"
              onClick={() => setStatusFilter(st)}
              className={`badge transition-colors duration-200 ${statusFilter === st ? 'badge-accent' : ''}`}
            >
              {st}
            </button>
          ))}
        </div>

        {state.loading && <LoadingRow label="Loading chapters..." />}
        {state.error && <ErrorBanner message={state.error} onRetry={state.reload} />}
        {!state.loading && !state.error && filteredChapters.length === 0 && (
          <EmptyState title="No chapters" detail="The backend has no rendered chapters for this subject." />
        )}

        <ul className="max-h-[32rem] space-y-1.5 overflow-y-auto">
          {filteredChapters.map((ch, idx) => {
            const isActive = activeChapter && ch.chapter_id === activeChapter.chapter_id;
            return (
              <li key={ch.chapter_id}>
                <button
                  type="button"
                  onClick={() => onSelectIndex && onSelectIndex(idx)}
                  disabled={isLocked}
                  title={isLocked ? 'Chapter actions locked. Unlocking needs the Owner.' : undefined}
                  className={`w-full rounded-lg border px-2.5 py-2 text-left text-xs transition-all duration-200 disabled:opacity-60 ${
                    isActive
                      ? 'border-[var(--primary)] bg-[var(--muted-bg)] font-semibold shadow-sm'
                      : 'border-[var(--border)] bg-[var(--surface)] hover:bg-[var(--muted-bg)]'
                  }`}
                >
                  <div className="flex items-center justify-between gap-1">
                    <span className="truncate text-[var(--text)]">{ch.name}</span>
                    {ch.has_exam_companion && <span className="badge text-[9px]">EXAM</span>}
                  </div>
                  <div className="mt-1 flex items-center justify-between text-[10px] text-[var(--muted-foreground)]">
                    <span>{formatBytes(ch.bytes)}</span>
                    <span className={ch.freshness_badge === 'FRESH' ? 'text-[var(--success)]' : 'text-[var(--warn)]'}>
                      {ch.freshness_badge || 'UNKNOWN'}
                    </span>
                  </div>
                </button>
              </li>
            );
          })}
        </ul>
      </aside>
  );

  const readerPane = (
      <main className="space-y-3 card panel-animate xl:col-span-9">
        <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[var(--border)] pb-3">
          <div className="inline-flex rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] p-0.5 text-xs font-semibold">
            <button
              type="button"
              onClick={() => setViewFile('twin')}
              className={`rounded-md px-2.5 py-1 transition-colors duration-200 ${
                viewFile === 'twin' ? 'bg-[var(--primary)] text-[var(--on-primary)]' : 'text-[var(--muted-foreground)]'
              }`}
            >
              chapter.html
            </button>
            <button
              type="button"
              onClick={() => setViewFile('exam_companion')}
              disabled={!activeChapter?.has_exam_companion || isLocked}
              className={`rounded-md px-2.5 py-1 transition-colors duration-200 disabled:opacity-40 ${
                viewFile === 'exam_companion' ? 'bg-[var(--primary)] text-[var(--on-primary)]' : 'text-[var(--muted-foreground)]'
              }`}
            >
              .exam_companion.html
            </button>
          </div>
          <div className="flex flex-wrap items-center gap-2 text-[11px] text-[var(--muted-foreground)]">
            {lastTriageAction && <span className="">{lastTriageAction}</span>}
            <button
              type="button"
              onClick={() => setXrayOn((v) => !v)}
              aria-pressed={xrayOn}
              className={`btn inline-flex items-center gap-1 text-[11px] ${xrayOn ? 'btn-primary' : ''}`}
            >
              <ScanEye size={12} aria-hidden="true" /> X-Ray
            </button>
            <button
              type="button"
              onClick={() => setLockGuard((v) => !v)}
              aria-pressed={isLocked}
              disabled={humanLocked}
              title={
                humanLocked
                  ? 'Chapter is human_locked. Unlocking needs the Owner (errata patches return HTTP 423).'
                  : 'Local guard only: disables this chapter actions until unlocked. Nothing is saved.'
              }
              className={`btn inline-flex items-center gap-1 text-[11px] ${isLocked ? 'btn-danger' : ''}`}
            >
              <Lock size={12} aria-hidden="true" /> {isLocked ? 'Locked' : 'Unlock'}
            </button>
          </div>
        </div>

        {activeChapter ? (
          <>
            <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
              <span className="font-bold text-[var(--text)]">{activeName}</span>
              <span className="text-[11px] text-[var(--muted-foreground)]">
                updated {activeChapter.updated_at} | {activeChapter.freshness_badge}
              </span>
            </div>
            {isLocked && (
              <p className="flex items-center gap-1.5 rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] px-2.5 py-1.5 text-[11px] text-[var(--muted-foreground)]">
                <Lock size={12} aria-hidden="true" />
                {humanLocked
                  ? 'Chapter is human_locked. Errata and triage actions are blocked (HTTP 423); only the Owner can unlock.'
                  : 'Local lock guard on: chapter actions are disabled in this view until you unlock. This is not saved.'}
              </p>
            )}
            {xrayOn && (
              <div className="rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] px-2.5 py-1.5 text-[11px]">
                <span className="font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
                  Grounding
                </span>
                <dl className="mt-1 grid grid-cols-1 gap-x-4 gap-y-0.5 sm:grid-cols-2">
                  {xrayFacts.map((f) => (
                    <div key={f.label} className="flex min-w-0 gap-1.5">
                      <dt className="flex-shrink-0 text-[var(--muted-foreground)]">{f.label}</dt>
                      <dd className="truncate text-[var(--text)]" title={String(f.value)}>
                        {String(f.value)}
                      </dd>
                    </div>
                  ))}
                </dl>
              </div>
            )}
            {chapterFile.loading && <LoadingRow label="Loading chapter HTML..." />}
            {chapterFile.error && <ErrorBanner message={chapterFile.error} onRetry={chapterFile.reload} />}
            {legacyChapterBlocked && !chapterFile.loading && (
              <EmptyState
                title="Legacy chapter hidden"
                detail="This file is archived legacy or QA scratch HTML, so the v2 reader does not render it. Open a current twin chapter instead."
              />
            )}
            {chapterFile.data?.html && !legacyChapterBlocked && (
              <div
                className={xrayOn ? 'xray-on' : undefined}
                style={xrayOn ? { outline: '2px dashed var(--accent)', outlineOffset: 2, borderRadius: 8 } : undefined}
              >
                <iframe
                  title={activeName}
                  srcDoc={chapterFile.data.html}
                  // allow-scripts only: no allow-same-origin, so the chapter
                  // runs its own scripts but can never reach this origin,
                  // storage or the parent DOM.
                  sandbox="allow-scripts"
                  className="w-full rounded-lg border border-[var(--border)] bg-white"
                  style={{ minHeight: 520 }}
                />
              </div>
            )}
            {xrayOn && chapterFile.data?.html && !legacyChapterBlocked && (
              <div className="card-2 space-y-1.5">
                <div className="flex items-center justify-between">
                  <span className="text-[11px] font-semibold uppercase tracking-wider text-[var(--muted-foreground)]">
                    Pin a block ({chapterBlocks.length})
                  </span>
                  <span className="text-[10px] text-[var(--muted-foreground)]">
                    Click a row to flag it for the work inbox
                  </span>
                </div>
                {chapterBlocks.length === 0 ? (
                  <p className="text-xs text-[var(--muted-foreground)]">No text blocks found in this chapter.</p>
                ) : (
                  <ul className="max-h-72 space-y-1 overflow-y-auto">
                    {chapterBlocks.map((block) => {
                      const pinned = isPinned(block.targetId);
                      return (
                        <li key={block.targetId}>
                          <button
                            type="button"
                            onClick={() =>
                              setPinPopover({
                                chapterName: activeName,
                                targetId: block.targetId,
                                fullText: block.text,
                                displayText:
                                  block.text.length > 400 ? `${block.text.slice(0, 400)}...` : block.text,
                              })
                            }
                            className="flex w-full items-start gap-2 rounded-lg border border-[var(--border)] bg-[var(--surface)] px-2.5 py-1.5 text-left text-xs transition-[transform,opacity] duration-200 hover:bg-[var(--muted-bg)] focus-ring"
                            style={{ transform: 'translateZ(0)' }}
                          >
                            <span className="mt-0.5 flex-shrink-0 rounded bg-[var(--muted-bg)] px-1 text-[9px] font-bold uppercase text-[var(--muted-foreground)]">
                              {block.targetId}
                            </span>
                            <span className="min-w-0 flex-1 text-[var(--text)]">
                              <span className="line-clamp-2">
                                {block.text.length > 160 ? `${block.text.slice(0, 160)}...` : block.text}
                              </span>
                            </span>
                            {pinned && (
                              <span
                                className="flex flex-shrink-0 items-center gap-1 rounded-full px-1.5 py-0.5 text-[9px] font-bold"
                                style={{
                                  color: 'var(--warn)',
                                  backgroundColor: 'color-mix(in srgb, var(--warn) 15%, transparent)',
                                }}
                              >
                                <Pin size={9} aria-hidden="true" /> pinned
                              </span>
                            )}
                          </button>
                        </li>
                      );
                    })}
                  </ul>
                )}
              </div>
            )}
            {pinPopover && (
              <div
                role="dialog"
                aria-label="Pin block"
                className="card-2 space-y-2"
                style={{
                  borderColor: 'var(--warn)',
                  backgroundColor: 'color-mix(in srgb, var(--warn) 5%, var(--surface))',
                }}
              >
                <div className="flex items-center justify-between gap-2">
                  <span className="flex items-center gap-1.5 text-xs font-bold text-[var(--text)]">
                    <Pin size={12} style={{ color: 'var(--warn)' }} aria-hidden="true" />
                    Pin {pinPopover.targetId}
                  </span>
                  <button
                    type="button"
                    onClick={() => {
                      setPinPopover(null);
                      setPinNote('');
                      setPinState({ busy: false, error: null });
                    }}
                    className="text-[11px] text-[var(--muted-foreground)] hover:text-[var(--text)]"
                  >
                    Cancel
                  </button>
                </div>
                <p className="max-h-24 overflow-y-auto rounded bg-[var(--surface)] p-2 text-[11px] leading-relaxed text-[var(--muted-foreground)]">
                  {pinPopover.displayText}
                </p>
                <input
                  type="text"
                  value={pinNote}
                  onChange={(e) => setPinNote(e.target.value)}
                  placeholder="Owner note (optional)"
                  className="field text-xs"
                />
                <button
                  type="button"
                  onClick={submitPin}
                  disabled={pinState.busy}
                  className="btn btn-primary w-full text-xs"
                  style={{ backgroundColor: 'var(--warn)', borderColor: 'var(--warn)', color: 'var(--on-primary)' }}
                >
                  {pinState.busy ? 'Pinning...' : 'Send to Work Inbox'}
                </button>
                {pinState.error && <ErrorBanner message={pinState.error} />}
              </div>
            )}
            <p className="text-[11px] text-[var(--muted-foreground)]">
              Chapter edit, lock and return actions stay in the legacy Step 3 view until the v2
              chapter endpoints are mounted on this server.
            </p>
          </>
        ) : (
          <EmptyState title="No chapter selected" detail="Pick a chapter from the rail." />
        )}
      </main>
  );

  // Mobile: one column at a time behind a segmented switcher; desktop keeps
  // the two-column rail + reader layout untouched.
  if (isMobile) {
    const PANES = [
      { id: 'chapters', label: 'Chapters' },
      { id: 'reader', label: 'Read & Edit' },
      { id: 'suggestions', label: 'Suggestions' },
    ];
    return (
      <div className="space-y-3">
        <div
          role="tablist"
          aria-label="Editorial workspace sections"
          className="grid grid-cols-3 gap-1 rounded-xl border border-[var(--border)] bg-[var(--muted-bg)] p-1"
        >
          {PANES.map((pane) => (
            <button
              key={pane.id}
              type="button"
              role="tab"
              aria-selected={mobilePane === pane.id}
              onClick={() => setMobilePane(pane.id)}
              className={`min-h-[44px] rounded-lg px-1 text-xs font-semibold transition-colors duration-200 ${
                mobilePane === pane.id
                  ? 'bg-[var(--primary)] text-[var(--on-primary)]'
                  : 'text-[var(--muted-foreground)]'
              }`}
            >
              {pane.label}
            </button>
          ))}
        </div>
        {mobilePane === 'chapters' && chaptersPane}
        {mobilePane === 'reader' && readerPane}
        {mobilePane === 'suggestions' && (
          <div className="card panel-animate">
            <SuggestionCards subject={subject} apiBase={apiBase} />
          </div>
        )}
      </div>
    );
  }

  return (
    <div className="grid grid-cols-1 gap-4 xl:grid-cols-12">
      {chaptersPane}
      {readerPane}
    </div>
  );
}

/* ============================================================================
 * 6. WorkspaceRelease (Step 5)
 * ============================================================================ */
export function WorkspaceRelease({ bookSlug = null, apiBase = '' }) {
  const online = useOnline();
  const subject = bookSlug;
  const q = subject ? `?subject=${encodeURIComponent(subject)}` : '';
  const state = useLiveJson(apiBase, subject ? `/api/step5/state${q}` : null);
  const signoff = useLiveJson(apiBase, subject ? `/api/step5/signoff-manifest${q}` : null);
  const book = useLiveJson(apiBase, subject ? `/api/step4/book${q}` : null);
  const media = useLiveJson(
    apiBase,
    subject ? `/api/v2/subjects/${encodeURIComponent(subject)}/media-provenance` : null
  );
  const chapterList = useLiveJson(apiBase, subject ? `/api/step3/state${q}` : null);
  const chapters = Array.isArray(chapterList.data?.chapters) ? chapterList.data.chapters : [];
  const mediaSummary = media.data?.summary || null;
  const mediaFiles = Array.isArray(media.data?.files) ? media.data.files : [];
  const [signerName, setSignerName] = useState('');
  const [checksConfirmed, setChecksConfirmed] = useState(false);
  const [signState, setSignState] = useState({ busy: false, error: null, result: null });
  const [errata, setErrata] = useState({ chapter_id: '', block_id: '', new_content: '', reason: '', busy: false, error: null, result: null });
  const [seedExport, setSeedExport] = useState({ busy: false, error: null, json: null });

  const verdict = state.data?.verdict || null;
  const reasons = Array.isArray(state.data?.reasons) ? state.data.reasons : [];
  const checkers = state.data?.checkers || null;
  const artifacts = Array.isArray(state.data?.manifest?.artifacts) ? state.data.manifest.artifacts : [];
  const badArtifacts = artifacts.filter((a) => !a.ok);
  const chapterSignoffs = Object.values(signoff.data?.manifest?.chapters || {});
  const summary = signoff.data?.manifest?.summary || null;

  async function signRelease() {
    if (!subject || !signerName.trim()) return;
    setSignState({ busy: true, error: null, result: null });
    try {
      const res = await postJson(apiBase, '/api/step5/sign-off', {
        subject,
        signed_by: signerName.trim(),
      });
      setSignState({ busy: false, error: null, result: res });
      state.reload();
    } catch (err) {
      setSignState({ busy: false, error: `Sign-off failed: ${err.message}`, result: null });
    }
  }

  async function signChapter(ch) {
    if (!subject || !signerName.trim() || !ch.chapter_sha256) return;
    setSignState({ busy: true, error: null, result: null });
    try {
      const res = await postJson(apiBase, '/api/step5/sign-off', {
        subject,
        chapter_id: ch.chapter_id,
        chapter_sha256: ch.chapter_sha256,
        status: 'SIGNED',
        signed_by: signerName.trim(),
      });
      setSignState({ busy: false, error: null, result: res });
      signoff.reload();
    } catch (err) {
      setSignState({ busy: false, error: `Chapter sign-off failed: ${err.message}`, result: null });
    }
  }

  async function applyErrata(e) {
    e.preventDefault();
    if (!subject) return;
    setErrata((prev) => ({ ...prev, busy: true, error: null, result: null }));
    try {
      const res = await postJson(apiBase, `/api/v2/books/${encodeURIComponent(subject)}/errata`, {
        chapter_id: errata.chapter_id.trim(),
        block_id: errata.block_id.trim(),
        new_content: errata.new_content,
        reason: errata.reason.trim(),
      });
      setErrata((prev) => ({ ...prev, busy: false, error: null, result: res }));
      book.reload();
      state.reload();
    } catch (err) {
      setErrata((prev) => ({ ...prev, busy: false, error: `Errata patch failed: ${err.message}`, result: null }));
    }
  }

  async function exportStorySeed() {
    if (!subject) return;
    setSeedExport({ busy: true, error: null, json: null });
    try {
      const res = await fetch(`${apiBase}/api/v2/books/${encodeURIComponent(subject)}/export-story-seed`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      const json = JSON.stringify(data, null, 2);
      setSeedExport({ busy: false, error: null, json });
      // Real download: a Blob URL saved as a file, not just text on screen.
      const blob = new Blob([json], { type: 'application/json' });
      const href = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = href;
      link.download = `${subject}-story-seed.json`;
      document.body.appendChild(link);
      link.click();
      link.remove();
      URL.revokeObjectURL(href);
    } catch (err) {
      setSeedExport({ busy: false, error: `Story seed export failed: ${err.message}`, json: null });
    }
  }

  return (
    <div className="space-y-4">
      <section className="card panel-animate">
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h3 className="text-sm font-bold text-[var(--text)]">Step 5 Release Gate</h3>
            <p className="text-xs text-[var(--muted-foreground)]">
              Verdict and reasons come from the backend gate. Manual Owner sign-off is required and
              is never auto-signed.
            </p>
          </div>
          <div className="flex items-center gap-2">
            <span
              className={
                verdict === 'ACCEPTED'
                  ? 'badge badge-ok'
                  : verdict === 'REJECTED'
                  ? 'badge badge-danger'
                  : 'badge badge-warn'
              }
            >
              {verdict || 'loading'}
            </span>
            <button
              type="button"
              onClick={exportStorySeed}
              disabled={seedExport.busy || !online}
              title={!online ? 'Offline: reconnect to export' : undefined}
              className="btn"
              style={{ backgroundColor: 'var(--secondary)', borderColor: 'var(--secondary)' }}
            >
              {seedExport.busy ? 'Exporting...' : 'Export Story Seed JSON'}
            </button>
          </div>
        </div>

        {state.loading && <LoadingRow label="Loading Step 5 state..." />}
        {state.error && <ErrorBanner message={state.error} onRetry={state.reload} />}
        {reasons.length > 0 && (
          <ul className="mb-2 space-y-1 text-xs" style={{ color: 'var(--danger)' }}>
            {reasons.map((r, i) => (
              <li key={i}>{r}</li>
            ))}
          </ul>
        )}
        {checkers && (
          <p className="text-xs text-[var(--muted-foreground)]">
            Checkers: {checkers.ok ? 'all ok' : `failed ${Array.isArray(checkers.failed) ? checkers.failed.join(', ') : 'unknown'}`}{' '}
            ({checkers.count} total)
          </p>
        )}
        {artifacts.length > 0 && (
          <p className="text-xs text-[var(--muted-foreground)]">
            Manifest artifacts: {artifacts.length - badArtifacts.length}/{artifacts.length} verified.
          </p>
        )}

        {seedExport.error && <div className="mt-2"><ErrorBanner message={seedExport.error} /></div>}
        {seedExport.json && (
          <div className="mt-3 rounded-lg p-2" style={{ backgroundColor: 'var(--text)' }}>
            <pre className="max-h-40 overflow-auto  text-[11px] text-[var(--on-primary)]">
              {seedExport.json}
            </pre>
          </div>
        )}
      </section>

      <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
        <div className="space-y-4 lg:col-span-2">
          <div className="card panel-animate">
            <h3 className="mb-2 text-sm font-bold text-[var(--text)]">Rendered Artifacts</h3>
            {book.loading && <LoadingRow label="Loading Step 4 artifacts..." />}
            {book.error && <ErrorBanner message={book.error} onRetry={book.reload} />}
            {book.data && (
              <dl className="grid grid-cols-1 gap-1.5 text-xs sm:grid-cols-2">
                <div>
                  <dt className="text-[var(--muted-foreground)]">Chapters</dt>
                  <dd className="text-[var(--text)]">{book.data.chapter_count}</dd>
                </div>
                <div>
                  <dt className="text-[var(--muted-foreground)]">Book HTML</dt>
                  <dd className="text-[var(--text)]">
                    {book.data.book?.exists ? `${formatBytes(book.data.book.bytes)} | dashes ok: ${String(book.data.book.dashes_ok)}` : 'missing'}
                  </dd>
                </div>
                <div>
                  <dt className="text-[var(--muted-foreground)]">PDF</dt>
                  <dd className="text-[var(--text)]">
                    {book.data.pdf?.exists ? formatBytes(book.data.pdf.bytes) : 'missing'}
                  </dd>
                </div>
                <div>
                  <dt className="text-[var(--muted-foreground)]">PDF engine</dt>
                  <dd className="text-[var(--text)]">
                    {book.data.pdf?.engine_available ? 'available' : 'unavailable'}
                  </dd>
                </div>
                {book.data.pdf?.exists && (
                  <div className="sm:col-span-2">
                    <a
                      className="btn text-xs"
                      href={`${apiBase}/api/step4/pdf${q}`}
                      target="_blank"
                      rel="noreferrer"
                    >
                      Open PDF
                    </a>
                  </div>
                )}
              </dl>
            )}
          </div>

          <div className="card panel-animate">
            <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
              <h3 className="text-sm font-bold text-[var(--text)]">Gate C Media Provenance</h3>
              {media.data?.audit && (
                <span className={media.data.audit.verdict ? 'badge badge-warn' : 'badge'}>
                  audit: {media.data.audit.verdict || 'no verdict'}
                </span>
              )}
            </div>
            {media.loading && <LoadingRow label="Loading media provenance..." />}
            {media.error && <ErrorBanner message={media.error} onRetry={media.reload} />}
            {!media.loading && !media.error && media.data && !media.data.manifest_present && (
              <EmptyState
                title="No media manifest"
                detail={media.data.note || 'MEDIA-PROVENANCE-MANIFEST.json has not been generated yet.'}
              />
            )}
            {mediaSummary && (
              <div className="mb-2 flex flex-wrap gap-1.5 text-[11px]">
                <span className="badge">{mediaSummary.total} files</span>
                <span className="badge badge-ok">{mediaSummary.verified} verified</span>
                <span className={mediaSummary.publishable_blockers > 0 ? 'badge badge-danger' : 'badge'}>
                  {mediaSummary.publishable_blockers} publishable blockers
                </span>
                <span className={mediaSummary.svg_font_violations > 0 ? 'badge badge-warn' : 'badge'}>
                  {mediaSummary.svg_font_violations} SVG font issues
                </span>
                <span className={mediaSummary.svg_xss_not_clean > 0 ? 'badge badge-danger' : 'badge'}>
                  {mediaSummary.svg_xss_not_clean} SVG XSS unclean
                </span>
                <span className="badge">{mediaSummary.pending_owner_attestation} pending attestation</span>
              </div>
            )}
            {mediaFiles.length > 0 && (
              <div className="table-wrapper max-h-64 overflow-y-auto">
                <table className="w-full text-left text-[11px]">
                  <thead>
                    <tr className="border-b border-[var(--border)] text-[10px] uppercase text-[var(--muted-foreground)]">
                      <th className="py-1.5 pr-2">File</th>
                      <th className="py-1.5 pr-2">Role</th>
                      <th className="py-1.5 pr-2">Publishability</th>
                      <th className="py-1.5">License</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-[var(--border)]">
                    {mediaFiles.map((f, idx) => (
                      <tr key={`${f.relative_path || idx}`}>
                        <td className="max-w-[16rem] truncate py-1.5 pr-2 text-[var(--text)]" title={f.relative_path || ''}>
                          {f.relative_path || '(unnamed)'}
                        </td>
                        <td className="py-1.5 pr-2 text-[var(--muted-foreground)]">{f.media_role || '-'}</td>
                        <td className="py-1.5 pr-2">
                          <span
                            className={
                              /block|fail/i.test(String(f.publishability || ''))
                                ? 'badge badge-danger'
                                : 'badge badge-ok'
                            }
                          >
                            {f.publishability || '-'}
                          </span>
                        </td>
                        <td className="py-1.5 text-[var(--muted-foreground)]">{f.license_status || '-'}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>

          <div className="card panel-animate">
            <h3 className="mb-2 text-sm font-bold text-[var(--text)]">Chapter Sign-Off Manifest</h3>
            {signoff.loading && <LoadingRow label="Loading sign-off manifest..." />}
            {signoff.error && <ErrorBanner message={signoff.error} onRetry={signoff.reload} />}
            {summary && (
              <p className="mb-2 text-xs text-[var(--muted-foreground)]">
                {summary.signed} signed | {summary.pending} pending | {summary.pending_re_signoff} pending re-signoff |{' '}
                {summary.rejected} rejected | all signed: {String(summary.all_signed)}
              </p>
            )}
            {!signoff.loading && !signoff.error && chapterSignoffs.length === 0 && (
              <EmptyState title="No chapter sign-offs" detail="The manifest has no chapter entries yet." />
            )}
            <ul className="space-y-1.5 text-xs">
              {chapterSignoffs.map((ch) => (
                <li key={ch.chapter_id} className="flex flex-wrap items-center justify-between gap-2 rounded border border-[var(--border)] px-2.5 py-1.5">
                  <div className="min-w-0">
                    <div className="truncate  text-[11px] text-[var(--text)]">{ch.chapter_id}</div>
                    <div className="text-[10px] text-[var(--muted-foreground)]">
                      {ch.status} | {ch.signed_by || 'unsigned'} | {String(ch.chapter_sha256 || '').slice(0, 16)}
                    </div>
                  </div>
                  {ch.status !== 'SIGNED' && ch.chapter_sha256 && (
                    <button
                      type="button"
                      disabled={!signerName.trim() || signState.busy || !online}
                      onClick={() => signChapter(ch)}
                      className="btn btn-success text-[11px] min-h-[44px] md:min-h-0"
                    >
                      Sign
                    </button>
                  )}
                </li>
              ))}
            </ul>
          </div>
        </div>

        <div className="space-y-4">
          <div className="card panel-animate" style={{ borderColor: 'var(--primary)', backgroundColor: 'color-mix(in srgb, var(--primary) 5%, var(--surface))' }}>
            <h3 className="text-sm font-bold text-[var(--text)]">Manual Owner Sign-Off (Step 5D)</h3>
            <div className="mt-2.5 space-y-2 text-xs">
              <input
                type="text"
                value={signerName}
                onChange={(e) => setSignerName(e.target.value)}
                placeholder="Owner name / initials"
                className="field text-xs"
              />
              <label className="flex items-start gap-2 text-[11px] text-[var(--muted-foreground)]">
                <input
                  type="checkbox"
                  checked={checksConfirmed}
                  onChange={(e) => setChecksConfirmed(e.target.checked)}
                  className="mt-0.5"
                />
                <span>I verify the preflight, SHA-256 digests, and provenance disclosures.</span>
              </label>
              <button
                type="button"
                disabled={!checksConfirmed || !signerName.trim() || signState.busy || !online}
                title={!online ? 'Offline: reconnect to sign off' : undefined}
                onClick={signRelease}
                className="btn btn-success w-full text-xs min-h-[44px] md:min-h-0"
              >
                {signState.busy ? 'Signing...' : 'Sign & Lock Release'}
              </button>
              {signState.error && <ErrorBanner message={signState.error} />}
              {signState.result && (
                <p className="text-[11px] text-[var(--muted-foreground)]">
                  Backend verdict after sign-off: {signState.result.verdict || signState.result.status || 'recorded'}
                </p>
              )}
            </div>
          </div>

          <form onSubmit={applyErrata} className="card panel-animate">
            <h3 className="mb-2 text-sm font-bold text-[var(--text)]">P15 Errata Patcher</h3>
            <div className="space-y-2">
              {chapters.length > 0 ? (
                <select
                  required
                  value={errata.chapter_id}
                  onChange={(e) => setErrata((prev) => ({ ...prev, chapter_id: e.target.value }))}
                  aria-label="Chapter to patch"
                  className="field text-xs"
                >
                  <option value="">Select a chapter...</option>
                  {chapters.map((ch) => (
                    <option key={ch.chapter_id} value={ch.chapter_id}>
                      {ch.chapter_id}
                      {ch.name ? ` - ${ch.name}` : ''}
                      {ch.human_locked ? ' (locked)' : ''}
                    </option>
                  ))}
                </select>
              ) : (
                <input
                  type="text"
                  required
                  value={errata.chapter_id}
                  onChange={(e) => setErrata((prev) => ({ ...prev, chapter_id: e.target.value }))}
                  placeholder="chapter_id"
                  className="field  text-xs"
                />
              )}
              <input
                type="text"
                required
                value={errata.block_id}
                onChange={(e) => setErrata((prev) => ({ ...prev, block_id: e.target.value }))}
                placeholder="block_id"
                className="field  text-xs"
              />
              <textarea
                rows={2}
                required
                value={errata.new_content}
                onChange={(e) => setErrata((prev) => ({ ...prev, new_content: e.target.value }))}
                placeholder="New block content"
                className="field text-xs"
              />
              <input
                type="text"
                required
                value={errata.reason}
                onChange={(e) => setErrata((prev) => ({ ...prev, reason: e.target.value }))}
                placeholder="Reason for the patch"
                className="field text-xs"
              />
              <button type="submit" disabled={errata.busy || !online} title={!online ? 'Offline: reconnect to apply the patch' : undefined} className="btn w-full text-xs min-h-[44px] md:min-h-0">
                {errata.busy ? 'Applying...' : 'Apply Errata Patch'}
              </button>
              {errata.error && <ErrorBanner message={errata.error} />}
              {errata.result && (
                <pre className="max-h-32 overflow-auto rounded bg-[var(--text)] p-2  text-[10px] text-[var(--on-primary)]">
                  {JSON.stringify(errata.result, null, 2)}
                </pre>
              )}
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}
