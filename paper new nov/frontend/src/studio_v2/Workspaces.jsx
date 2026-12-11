import React, { useEffect, useMemo, useState } from 'react';

const PROFILE_BADGE_MAP = {
  exam_psc: 'badge-accent',
  technical: 'badge-ok',
  general: 'badge',
  current_affairs: 'badge-warn',
};

const INITIAL_BOOKS = [
  {
    slug: 'mppsc-polity-2026',
    title: 'MPPSC Polity & Governance 2026',
    profile: 'exam_psc',
    series_id: 'series_mppsc_core',
    progress: 78,
    stale: false,
    locked: true,
    quarantined: 1,
    updatedAt: '2026-12-11',
    leadAgent: 'Kilo + Researcher 2',
  },
  {
    slug: 'distributed-systems-field-guide',
    title: 'Distributed Systems Field Guide',
    profile: 'technical',
    series_id: 'series_eng_handbook',
    progress: 52,
    stale: true,
    locked: false,
    quarantined: 0,
    updatedAt: '2026-12-08',
    leadAgent: 'Qoder + Aniket',
  },
  {
    slug: 'india-economy-digest-q4',
    title: 'India Economy & Budget Digest Q4',
    profile: 'current_affairs',
    series_id: 'series_ca_quarterly',
    progress: 91,
    stale: false,
    locked: true,
    quarantined: 0,
    updatedAt: '2026-12-10',
    leadAgent: 'Researcher 2 + Local Worker',
  },
  {
    slug: 'deccan-urban-history',
    title: 'Deccan Urban History Reader',
    profile: 'general',
    series_id: 'series_general_essays',
    progress: 34,
    stale: false,
    locked: false,
    quarantined: 2,
    updatedAt: '2026-12-09',
    leadAgent: 'Aniket + Kilo',
  },
];

/* ============================================================================
 * Shared: ESC key handler hook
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

function useStaggeredItems(count, enabled = true) {
  return useMemo(() => {
    if (!enabled) return Array(count).fill('');
    return Array.from({ length: count }, (_, i) => ({
      style: { animationDelay: `${i * 60}ms` },
      className: 'stagger-item',
    }));
  }, [count, enabled]);
}

/* ============================================================================
 * 1. WorkspaceHome
 * ============================================================================ */
export function WorkspaceHome({
  books = INITIAL_BOOKS,
  activeBookSlug = 'mppsc-polity-2026',
  onSelectBook = null,
  onCreateBook = null,
}) {
  const [localBooks, setLocalBooks] = useState(books);
  const [wizardOpen, setWizardOpen] = useState(false);
  const [title, setTitle] = useState('');
  const [slug, setSlug] = useState('');
  const [profile, setProfile] = useState('exam_psc');
  const [seriesId, setSeriesId] = useState('series_mppsc_core');
  const [repoInput, setRepoInput] = useState('');
  const [codeRepoLinks, setCodeRepoLinks] = useState([
    'https://github.com/org/book-scripts',
  ]);

  useEscapeKey({ wizardOpen }, () => setWizardOpen(false));

  const yamlPreview = useMemo(() => {
    const safeSlug = slug || title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'untitled-book';
    const reposYaml = codeRepoLinks.length
      ? codeRepoLinks.map((r) => `  - "${r}"`).join('\n')
      : '  []';
    return [
      `slug: "${safeSlug}"`,
      `title: "${title || 'Untitled Book'}"`,
      `profile: "${profile}"`,
      `series_id: "${seriesId || 'default_series'}"`,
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

  function handleWizardSubmit(e) {
    e.preventDefault();
    const derivedSlug =
      slug.trim() ||
      title
        .trim()
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-|-$/g, '') ||
      `book-${Date.now()}`;
    const created = {
      slug: derivedSlug,
      title: title.trim() || derivedSlug,
      profile,
      series_id: seriesId.trim() || 'default_series',
      code_repo_links: codeRepoLinks,
      book_profile_yaml: yamlPreview,
      progress: 0,
      stale: false,
      locked: false,
      quarantined: 0,
      updatedAt: '2026-12-12',
      leadAgent: 'Kilo + Local Worker',
    };
    setLocalBooks((prev) => [created, ...prev]);
    if (onCreateBook) onCreateBook(created);
    if (onSelectBook) onSelectBook(created.slug);
    setWizardOpen(false);
    setTitle('');
    setSlug('');
  }

  const staggerItems = useStaggeredItems(localBooks.length);

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3 panel-animate">
        <div>
          <h2 className="text-lg font-bold tracking-tight text-[var(--text)]">
            Editorial Desk Library
          </h2>
          <p className="text-xs text-[var(--muted-foreground)]">
            Select a book workspace or launch the + New Book Wizard for book_profile.yaml.
          </p>
        </div>
        <button
          type="button"
          onClick={() => setWizardOpen((v) => !v)}
          className="btn btn-primary"
        >
          {wizardOpen ? 'Close Wizard' : '+ New Book Wizard'}
        </button>
      </div>

      {wizardOpen && (
        <form
          onSubmit={handleWizardSubmit}
          className="card grid grid-cols-1 gap-4 lg:grid-cols-2 panel-animate"
        >
          <div className="space-y-3">
            <h3 className="text-sm font-bold text-[var(--text)]">
              New Book Wizard (book_profile.yaml)
            </h3>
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
                  className="field font-mono text-xs"
                />
              </div>
              <div>
                <label className="mb-1 block text-xs font-semibold text-[var(--muted-foreground)]">
                  Profile
                </label>
                <select
                  value={profile}
                  onChange={(e) => setProfile(e.target.value)}
                  className="field"
                >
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
                placeholder="series_mppsc_core"
                className="field font-mono text-xs"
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
                  className="field font-mono text-xs flex-1"
                />
                <button
                  type="button"
                  onClick={addRepoLink}
                  className="btn btn-accent text-xs"
                >
                  Add
                </button>
              </div>
              <ul className="mt-2 space-y-1 stagger-in">
                {codeRepoLinks.map((link, idx) => (
                  <li
                    key={`${link}-${idx}`}
                    className="flex items-center justify-between rounded bg-[var(--muted-bg)] px-2 py-1 font-mono text-[11px] text-[var(--muted-foreground)] stagger-item"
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

            <div className="pt-1">
              <button
                type="submit"
                className="btn btn-success w-full"
              >
                Create Book &amp; Write book_profile.yaml
              </button>
            </div>
          </div>

          <div className="card-2 flex flex-col">
            <span className="mb-1.5 font-mono text-[11px] font-semibold text-[var(--muted-foreground)]">
              Live Preview: book_profile.yaml
            </span>
            <pre className="flex-1 overflow-x-auto rounded bg-[var(--text)] p-3 font-mono text-[11px] leading-relaxed text-[var(--on-primary)]">
              {yamlPreview}
            </pre>
          </div>
        </form>
      )}

      <div className="card-grid stagger-in">
        {localBooks.map((book, index) => {
          const isCurrent = book.slug === activeBookSlug;
          const stagger = staggerItems[index];
          return (
            <article
              key={book.slug}
              onClick={() => onSelectBook && onSelectBook(book.slug)}
              className={`card cursor-pointer transition ${
                isCurrent
                  ? 'ring-2 ring-[var(--ring)]'
                  : 'hover:border-[var(--accent-2)] hover:shadow-md'
              }`}
              style={stagger?.style}
            >
              <div className="mb-2 flex items-center justify-between gap-2">
                <span className={`badge ${PROFILE_BADGE_MAP[book.profile] || PROFILE_BADGE_MAP.general}`}>
                  {book.profile}
                </span>
                <span className="font-mono text-[10px] text-[var(--muted-foreground)]">
                  {book.updatedAt}
                </span>
              </div>

              <h3 className="text-sm font-bold leading-snug text-[var(--text)]">
                {book.title}
              </h3>
              <p className="mt-0.5 font-mono text-[11px] text-[var(--muted-foreground)]">
                {book.slug} | {book.series_id}
              </p>

              <div className="mt-3 flex flex-wrap gap-1.5 stagger-in">
                {book.stale && (
                  <span className="badge badge-warn stagger-item">
                    Stale Sources
                  </span>
                )}
                {book.locked && (
                  <span className="badge badge-ok stagger-item">
                    human_locked
                  </span>
                )}
                {book.quarantined > 0 && (
                  <span className="badge badge-danger stagger-item">
                    Quarantine: {book.quarantined}
                  </span>
                )}
              </div>

              <div className="mt-3">
                <div className="mb-1 flex justify-between text-[11px] text-[var(--muted-foreground)]">
                  <span>Pipeline Progress</span>
                  <span className="font-mono font-semibold text-[var(--text)]">{book.progress}%</span>
                </div>
                <div className="progress-bar">
                  <div
                    className="progress-bar__fill"
                    style={{ width: `${book.progress}%` }}
                  />
                </div>
              </div>

              <div className="mt-2.5 text-[10px] text-[var(--muted-foreground)]">
                Lead: {book.leadAgent}
              </div>
            </article>
          );
        })}
      </div>
    </div>
  );
}

/* ============================================================================
 * 2. WorkspaceSources (Step 0)
 * ============================================================================ */
export function WorkspaceSources() {
  const [dragging, setDragging] = useState(false);
  const [files, setFiles] = useState([
    { id: 'src_1', name: 'constitution_bare_act_2026.pdf', pages: 184, ocrScore: 98.2, status: 'verified', worker: 'Local Worker' },
    { id: 'src_2', name: 'mppsc_pyq_2018_2025.pdf', pages: 92, ocrScore: 94.6, status: 'verified', worker: 'Local Worker' },
    { id: 'src_3', name: 'economic_survey_tables_ch4.pdf', pages: 41, ocrScore: 86.1, status: 'review', worker: 'Kilo' },
  ]);
  const [quarantine, setQuarantine] = useState([
    { id: 'q_1', name: 'scanned_gazette_1973_blur.pdf', ocrScore: 41.3, reason: 'Low OCR confidence (< 65%) and skewed scan lines' },
    { id: 'q_2', name: 'encrypted_annexure_b.pdf', ocrScore: 0, reason: 'Password-protected PDF; requires clean export' },
  ]);

  const fileStagger = useStaggeredItems(files.length);
  const quarantineStagger = useStaggeredItems(quarantine.length);

  function ingestFileList(fileList) {
    if (!fileList || !fileList.length) return;
    const incoming = Array.from(fileList).map((f, i) => ({
      id: `src_new_${Date.now()}_${i}`,
      name: f.name,
      pages: Math.max(1, Math.round((f.size || 24000) / 12000)),
      ocrScore: 95.0,
      status: 'queued',
      worker: 'Local Worker',
    }));
    setFiles((prev) => [...incoming, ...prev]);
  }

  function handleDrop(e) {
    e.preventDefault();
    setDragging(false);
    ingestFileList(e.dataTransfer?.files);
  }

  function releaseFromQuarantine(item) {
    setQuarantine((prev) => prev.filter((q) => q.id !== item.id));
    setFiles((prev) => [
      {
        id: `rel_${item.id}`,
        name: item.name,
        pages: 28,
        ocrScore: Math.max(item.ocrScore, 78.0),
        status: 're-ocr_queued',
        worker: 'Local Worker',
      },
      ...prev,
    ]);
  }

  function discardQuarantine(id) {
    setQuarantine((prev) => prev.filter((q) => q.id !== id));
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
          onDrop={handleDrop}
          className={`flex flex-col items-center justify-center rounded-xl border-2 border-dashed p-6 text-center transition duration-200 ${
            dragging
              ? 'border-[var(--primary)] bg-[var(--muted-bg)] scale-[1.01]'
              : 'border-[var(--border)] bg-[var(--surface)] hover:border-[var(--muted-foreground)]'
          }`}
        >
          <p className="text-sm font-bold text-[var(--text)]">
            Step 0 Drag &amp; Drop Source Ingest
          </p>
          <p className="mt-1 text-xs text-[var(--muted-foreground)]">
            Drop PDF, Markdown, DOCX, or JSON reference packs here for Local Worker OCR &amp; checksum verification.
          </p>
          <label className="mt-3 cursor-pointer btn btn-primary">
            Browse Local Files
            <input
              type="file"
              multiple
              className="hidden"
              onChange={(e) => ingestFileList(e.target.files)}
            />
          </label>
        </div>

        <div className="card panel-animate">
          <div className="mb-3 flex items-center justify-between">
            <h3 className="text-sm font-bold text-[var(--text)]">
              Ingested Corpus &amp; OCR Quality Scores ({files.length})
            </h3>
            <span className="font-mono text-[11px] text-[var(--muted-foreground)]">
              Gate Threshold: &gt;= 85% OCR
            </span>
          </div>
          <div className="table-wrapper">
            <table className="w-full text-left text-xs stagger-in">
              <thead>
                <tr className="border-b border-[var(--border)] text-[11px] uppercase text-[var(--muted-foreground)]">
                  <th className="py-2 pr-3">Source File</th>
                  <th className="py-2 pr-3">Pages</th>
                  <th className="py-2 pr-3">OCR Quality</th>
                  <th className="py-2 pr-3">Status</th>
                  <th className="py-2">Worker</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--border)]">
                {files.map((f, index) => {
                  const stagger = fileStagger[index];
                  return (
                    <tr key={f.id} style={stagger?.style} className={stagger?.className}>
                      <td className="py-2 pr-3 font-mono font-medium text-[var(--text)]">
                        {f.name}
                      </td>
                      <td className="py-2 pr-3 font-mono text-[var(--muted-foreground)]">{f.pages}</td>
                      <td className="py-2 pr-3">
                        <div className="flex items-center gap-2">
                          <div className="h-1.5 w-20 overflow-hidden rounded-full bg-[var(--muted-bg)]">
                            <div
                              className={`h-full rounded-full transition-all duration-300 ${
                                f.ocrScore >= 90
                                  ? 'bg-[var(--success)]'
                                  : f.ocrScore >= 80
                                  ? 'bg-[var(--accent)]'
                                  : 'bg-[var(--danger)]'
                              }`}
                              style={{ width: `${f.ocrScore}%` }}
                            />
                          </div>
                          <span className="font-mono font-semibold text-[var(--text)]">
                            {f.ocrScore.toFixed(1)}%
                          </span>
                        </div>
                      </td>
                      <td className="py-2 pr-3">
                        <span className="badge">
                          {f.status}
                        </span>
                      </td>
                      <td className="py-2 text-[var(--muted-foreground)]">{f.worker}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <aside className="card panel-animate" style={{ borderColor: 'var(--danger)', backgroundColor: 'color-mix(in srgb, var(--danger) 5%, var(--surface))' }}>
        <div className="mb-3 flex items-center justify-between">
          <h3 className="text-sm font-bold" style={{ color: 'var(--danger)' }}>
            Quarantine Inbox ({quarantine.length})
          </h3>
          <span className="badge badge-danger">
            Step 0D Gate
          </span>
        </div>

        {quarantine.length === 0 ? (
          <p className="text-xs text-[var(--muted-foreground)]">
            Quarantine Inbox is clear. All ingested documents passed OCR checks.
          </p>
        ) : (
          <ul className="space-y-2.5 stagger-in">
            {quarantine.map((item, index) => {
              const stagger = quarantineStagger[index];
              return (
                <li
                  key={item.id}
                  className="rounded-lg border bg-[var(--surface)] p-3 text-xs transition hover:shadow-sm"
                  style={{ borderColor: 'var(--danger)', ...stagger?.style }}
                >
                  <div className="font-mono font-semibold text-[var(--text)]">
                    {item.name}
                  </div>
                  <div className="mt-1 text-[11px]" style={{ color: 'var(--danger)' }}>
                    OCR: {item.ocrScore}% - {item.reason}
                  </div>
                  <div className="mt-2.5 flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => releaseFromQuarantine(item)}
                      className="btn btn-primary text-[11px]"
                    >
                      Retry OCR &amp; Release
                    </button>
                    <button
                      type="button"
                      onClick={() => discardQuarantine(item.id)}
                      className="btn btn-danger text-[11px]"
                    >
                      Discard
                    </button>
                  </div>
                </li>
              );
            })}
          </ul>
        )}
      </aside>
    </div>
  );
}

/* ============================================================================
 * 3. WorkspaceStoryToc (Step 1)
 * ============================================================================ */
const STORY_JSON_SEED = {
  book_premise:
    'A structured, claim-grounded synthesis of MPPSC Polity & Governance anchored in Bare Act provisions and 2018-2025 PYQs.',
  target_reader: 'State PSC mains and prelims aspirants seeking verifiable constitutional citations.',
  narrative_arc: [
    { act: 'Part I', beat: 'Constitutional Foundations & Federal Balance', chapters: ['Ch.01', 'Ch.02', 'Ch.03'] },
    { act: 'Part II', beat: 'Executive, Legislature & State Machinery', chapters: ['Ch.04', 'Ch.05', 'Ch.06'] },
    { act: 'Part III', beat: 'Local Self-Government & Constitutional Bodies', chapters: ['Ch.07', 'Ch.08'] },
  ],
};

const SKELETON_JSON_SEED = {
  schema_version: '2.1',
  generated_by: 'Aniket + Researcher 2',
  chapters: [
    { id: 'ch01', title: 'Historical Underpinnings & Constituent Assembly', est_words: 4200, claims: 38 },
    { id: 'ch02', title: 'Preamble, Fundamental Rights & DPSP', est_words: 5100, claims: 52 },
    { id: 'ch03', title: 'Centre-State Relations & Cooperative Federalism', est_words: 4600, claims: 44 },
    { id: 'ch04', title: 'Governor, Chief Minister & State Council', est_words: 3900, claims: 35 },
  ],
};

const TOC_DIFF_SEED = [
  { op: 'keep', line: 'Ch.01 Historical Underpinnings & Constituent Assembly' },
  { op: 'keep', line: 'Ch.02 Preamble, Fundamental Rights & DPSP' },
  { op: 'remove', line: 'Ch.03 Misc. Constitutional Amendments (merged into Ch.02 & Ch.08)' },
  { op: 'add', line: 'Ch.03 Centre-State Relations & Cooperative Federalism (new PYQ weightage)' },
  { op: 'add', line: 'Ch.04 Governor, Chief Minister & State Council' },
];

const GAPS_1E_SEED = [
  { id: 'gap_1', severity: 'High', topic: '73rd & 74th Amendment PESA Act provisions in MP', assignee: 'Researcher 2' },
  { id: 'gap_2', severity: 'Medium', topic: 'State Finance Commission 2025 recommendations', assignee: 'Qoder' },
];

export function WorkspaceStoryToc() {
  const [activeTab, setActiveTab] = useState('story'); // 'story' | 'skeleton'
  const [skeletonLoaded, setSkeletonLoaded] = useState(false);
  const [gapDrawerOpen, setGapDrawerOpen] = useState(false);
  const [tocFrozen, setTocFrozen] = useState(false);
  const [resolvedGaps, setResolvedGaps] = useState({});

  useEscapeKey({ gapDrawerOpen }, () => setGapDrawerOpen(false));

  const gapStagger = useStaggeredItems(GAPS_1E_SEED.length);
  const narrativeStagger = useStaggeredItems(STORY_JSON_SEED.narrative_arc.length);

  function openSkeletonTab() {
    setActiveTab('skeleton');
    if (!skeletonLoaded) {
      setSkeletonLoaded(true);
    }
  }

  return (
    <div className="space-y-4">
      <div className="card flex flex-wrap items-center justify-between gap-2 panel-animate">
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => setActiveTab('story')}
            className={`btn transition-colors duration-200 ${
              activeTab === 'story'
                ? 'btn-primary'
                : ''
            }`}
          >
            Primary: story.json (Story-First)
          </button>
          <button
            type="button"
            onClick={openSkeletonTab}
            className={`btn transition-colors duration-200 ${
              activeTab === 'skeleton'
                ? 'btn-primary'
                : ''
            }`}
          >
            Lazy Tab: skeleton.json
          </button>
        </div>

        <button
          type="button"
          onClick={() => setGapDrawerOpen((v) => !v)}
          className="btn btn-warn transition-colors duration-200"
        >
          {gapDrawerOpen ? 'Hide 1E Gap Drawer' : `1E Gap Drawer (${GAPS_1E_SEED.length})`}
        </button>
      </div>

      <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
        <div className="space-y-4 lg:col-span-2">
          {activeTab === 'story' ? (
            <div className="card panel-animate">
              <div className="mb-2 flex items-center justify-between">
                <h3 className="text-sm font-bold text-[var(--text)]">
                  story.json - Narrative Architecture
                </h3>
                <span className="font-mono text-[11px] text-[var(--muted-foreground)]">
                  Step 1A | Researcher 2
                </span>
              </div>
              <p className="text-xs leading-relaxed text-[var(--muted-foreground)]">
                {STORY_JSON_SEED.book_premise}
              </p>
              <p className="mt-1 text-xs text-[var(--muted-foreground)]">
                Target Reader: {STORY_JSON_SEED.target_reader}
              </p>

              <div className="mt-3 grid grid-cols-1 gap-2.5 md:grid-cols-3 stagger-in">
                {STORY_JSON_SEED.narrative_arc.map((part, index) => {
                  const stagger = narrativeStagger[index];
                  return (
                    <div
                      key={part.act}
                      className="card-2 stagger-item"
                      style={stagger?.style}
                    >
                      <div className="font-mono text-[11px] font-bold text-[var(--accent)]">
                        {part.act}
                      </div>
                      <div className="mt-1 text-xs font-semibold text-[var(--text)]">
                        {part.beat}
                      </div>
                      <div className="mt-2 flex flex-wrap gap-1 stagger-in">
                        {part.chapters.map((ch) => (
                          <span
                            key={ch}
                            className="badge stagger-item"
                          >
                            {ch}
                          </span>
                        ))}
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          ) : (
            <div className="card panel-animate">
              <div className="mb-2 flex items-center justify-between">
                <h3 className="text-sm font-bold text-[var(--text)]">
                  skeleton.json (Lazy-Loaded Structure)
                </h3>
                <span className="font-mono text-[11px] text-[var(--muted-foreground)]">
                  v{SKELETON_JSON_SEED.schema_version} | {SKELETON_JSON_SEED.generated_by}
                </span>
              </div>
              <ul className="divide-y divide-[var(--border)] text-xs stagger-in">
                {SKELETON_JSON_SEED.chapters.map((ch, index) => (
                  <li key={ch.id} className="flex items-center justify-between py-2 stagger-item" style={{ animationDelay: `${index * 40}ms` }}>
                    <div>
                      <span className="mr-2 font-mono font-bold text-[var(--muted-foreground)]">
                        {ch.id}
                      </span>
                      <span className="font-semibold text-[var(--text)]">{ch.title}</span>
                    </div>
                    <span className="font-mono text-[11px] text-[var(--muted-foreground)]">
                      {ch.est_words} words | {ch.claims} claims
                    </span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          <div className="card panel-animate">
            <h3 className="mb-2 text-sm font-bold text-[var(--text)]">
              Pre-Accept TOC Diff (Step 1D)
            </h3>
            <div className="space-y-1 font-mono text-xs stagger-in">
              {TOC_DIFF_SEED.map((row, idx) => (
                <div
                  key={idx}
                  className={`rounded px-2.5 py-1 stagger-item`}
                  style={{ animationDelay: `${idx * 40}ms` }}
                >
                  <span className="mr-2 font-bold">
                    {row.op === 'add' ? '+' : row.op === 'remove' ? '-' : ' '}
                  </span>
                  {row.line}
                </div>
              ))}
            </div>
          </div>
        </div>

        <aside className="space-y-4">
          {gapDrawerOpen && (
            <div
              className="card panel-animate"
              style={{ borderColor: 'var(--accent)', backgroundColor: 'color-mix(in srgb, var(--accent) 10%, var(--surface))' }}
            >
              <h3 className="text-sm font-bold" style={{ color: 'var(--warn)' }}>
                1E Gap Drawer
              </h3>
              <p className="mt-0.5 text-[11px]" style={{ color: 'var(--warn)' }}>
                Detected syllabus or source gaps before TOC Freeze.
              </p>
              <ul className="mt-3 space-y-2 stagger-in">
                {GAPS_1E_SEED.map((gap, index) => {
                  const stagger = gapStagger[index];
                  return (
                    <li
                      key={gap.id}
                      className="card-2 text-xs stagger-item"
                      style={{ borderColor: 'var(--accent)', ...stagger?.style }}
                    >
                      <div className="flex items-center justify-between">
                        <span style={{ color: 'var(--warn)', fontWeight: 600 }}>{gap.severity}</span>
                        <span className="font-mono text-[10px] text-[var(--muted-foreground)]">
                          {gap.assignee}
                        </span>
                      </div>
                      <p className="mt-1 text-[var(--text)]">{gap.topic}</p>
                      <button
                        type="button"
                        onClick={() =>
                          setResolvedGaps((prev) => ({ ...prev, [gap.id]: true }))
                        }
                        className="mt-2 btn btn-primary text-[11px]"
                      >
                        {resolvedGaps[gap.id] ? 'Dispatched' : `Dispatch to ${gap.assignee}`}
                      </button>
                    </li>
                  );
                })}
              </ul>
            </div>
          )}

          <div className="card panel-animate" style={{ borderColor: 'var(--primary)', backgroundColor: 'color-mix(in srgb, var(--primary) 5%, var(--surface))' }}>
            <h3 className="text-sm font-bold text-[var(--text)]">
              Manual Accept &amp; Freeze TOC Bar (Step 1F)
            </h3>
            <p className="mt-1 text-xs text-[var(--muted-foreground)]">
              Freezing locks chapter IDs and dispatches Step 2 Claim Extraction to Researcher 2 and Aniket.
            </p>
            <div className="mt-3 flex items-center justify-between gap-2">
              <span
                className={`badge transition-colors duration-200 ${tocFrozen ? 'badge-ok' : 'badge-warn'}`}
              >
                {tocFrozen ? 'TOC FROZEN' : 'Awaiting Owner Freeze'}
              </span>
              <button
                type="button"
                onClick={() => setTocFrozen((v) => !v)}
                className={`btn transition-colors duration-200 ${tocFrozen ? '' : 'btn-success'}`}
              >
                {tocFrozen ? 'Unlock TOC' : 'Accept & Freeze TOC'}
              </button>
            </div>
          </div>
        </aside>
      </div>
    </div>
  );
}

/* ============================================================================
 * 4. WorkspaceClaimsPilot (Step 2 & Step 2.5)
 * ============================================================================ */
const INITIAL_ORPHANS = [
  { id: 'cl_901', cluster: 'Judicial Review Dates', count: 4, suggestedChapter: 'Ch.02', status: 'unassigned' },
  { id: 'cl_902', cluster: 'MP Panchayati Raj 1993 Amendments', count: 6, suggestedChapter: 'Ch.07', status: 'unassigned' },
  { id: 'cl_903', cluster: 'Finance Commission Devolution Ratios', count: 3, suggestedChapter: 'Ch.03', status: 'unassigned' },
];

const INITIAL_CA_BINDINGS = [
  { slot: 'ca_01', topic: 'Union Budget 2026-27 Capex Highlights', chapter: 'Ch.03', bound: true },
  { slot: 'ca_02', topic: '16th Finance Commission Interim Note', chapter: 'Ch.03', bound: true },
  { slot: 'ca_03', topic: 'Supreme Court Federalism Rulings 2025-26', chapter: 'Ch.02', bound: true },
  { slot: 'ca_04', topic: 'MP State Economic Survey 2026 Indicators', chapter: 'Ch.06', bound: false },
  { slot: 'ca_05', topic: 'Digital Governance & e-Vidhan Rollout', chapter: 'Ch.04', bound: true },
  { slot: 'ca_06', topic: 'Electoral & Delimitation Commission Updates', chapter: 'Ch.08', bound: false },
];

export function WorkspaceClaimsPilot() {
  const [orphans, setOrphans] = useState(INITIAL_ORPHANS);
  const [caBindings, setCaBindings] = useState(INITIAL_CA_BINDINGS);
  const [pilotApproved, setPilotApproved] = useState(false);

  const orphanStagger = useStaggeredItems(orphans.length);
  const caStagger = useStaggeredItems(INITIAL_CA_BINDINGS.length);

  function assignOrphan(id) {
    setOrphans((prev) =>
      prev.map((o) => (o.id === id ? { ...o, status: 'assigned' } : o))
    );
  }

  function toggleCaBinding(slot) {
    setCaBindings((prev) =>
      prev.map((c) => (c.slot === slot ? { ...c, bound: !c.bound } : c))
    );
  }

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        <div className="card panel-animate">
          <div className="mb-3 flex items-center justify-between">
            <h3 className="text-sm font-bold text-[var(--text)]">
              Step 2 Orphan Cluster Triage
            </h3>
            <span className="font-mono text-[11px] text-[var(--muted-foreground)]">
              Aniket + Researcher 2
            </span>
          </div>
          <ul className="space-y-2 stagger-in">
            {orphans.map((o, index) => {
              const stagger = orphanStagger[index];
              return (
                <li
                  key={o.id}
                  className="flex flex-wrap items-center justify-between gap-2 card-2 text-xs stagger-item"
                  style={stagger?.style}
                >
                  <div>
                    <span className="font-semibold text-[var(--text)]">{o.cluster}</span>
                    <span className="ml-2 font-mono text-[11px] text-[var(--muted-foreground)]">
                      ({o.count} claims &rarr; {o.suggestedChapter})
                    </span>
                  </div>
                  <button
                    type="button"
                    onClick={() => assignOrphan(o.id)}
                    className={`btn text-[11px] transition-colors duration-200 ${
                      o.status === 'assigned' ? 'btn-ok' : 'btn-primary'
                    }`}
                  >
                    {o.status === 'assigned' ? 'Assigned' : `Bind to ${o.suggestedChapter}`}
                  </button>
                </li>
              );
            })}
          </ul>
        </div>

        <div className="card panel-animate">
          <div className="mb-3 flex items-center justify-between">
            <h3 className="text-sm font-bold text-[var(--text)]">
              Current-Affairs Bindings (ca_01..06)
            </h3>
            <span className="font-mono text-[11px] text-[var(--muted-foreground)]">
              Step 2C | Qoder
            </span>
          </div>
          <div className="grid grid-cols-1 gap-2 sm:grid-cols-2 stagger-in">
            {INITIAL_CA_BINDINGS.map((item, index) => {
              const stagger = caStagger[index];
              return (
                <div
                  key={item.slot}
                  className="card-2 flex flex-col justify-between text-xs stagger-item"
                  style={stagger?.style}
                >
                  <div className="flex items-center justify-between">
                    <span className="font-mono font-bold" style={{ color: 'var(--secondary)' }}>
                      {item.slot}
                    </span>
                    <span className="font-mono text-[10px] text-[var(--muted-foreground)]">
                      {item.chapter}
                    </span>
                  </div>
                  <p className="mt-1 text-[11px] text-[var(--muted-foreground)]">{item.topic}</p>
                  <button
                    type="button"
                    onClick={() => toggleCaBinding(item.slot)}
                    className={`mt-2 self-start badge transition-colors duration-200 ${caBindings.find(c => c.slot === item.slot)?.bound ? 'badge-ok' : 'badge-warn'}`}
                  >
                    {caBindings.find(c => c.slot === item.slot)?.bound ? 'Bound' : 'Bind Slot'}
                  </button>
                </div>
              );
            })}
          </div>
        </div>
      </div>

      <section className="card panel-animate" style={{ borderColor: 'var(--border)' }}>
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h3 className="text-sm font-bold text-[var(--text)]">
              Step 2.5 - 2-Chapter Split-Screen Pilot Calibration Lab
            </h3>
            <p className="text-xs text-[var(--muted-foreground)]">
              Calibrate tone, exam density, and grounding across two representative chapters before full Steps 3-4 batch run.
            </p>
          </div>
          <button
            type="button"
            onClick={() => setPilotApproved((v) => !v)}
            className={`btn transition-colors duration-200 ${pilotApproved ? 'btn-success' : 'btn-primary'}`}
          >
            {pilotApproved ? 'Pilot Calibration Locked' : 'Approve Pilot Calibration'}
          </button>
        </div>

        <div className="grid grid-cols-1 gap-3 md:grid-cols-2 stagger-in">
          <div className="card-2 stagger-item">
            <div className="mb-1.5 flex items-center justify-between text-xs">
              <span className="font-bold text-[var(--text)]">
                Pilot A: Ch.01 Constitutional Foundations
              </span>
              <span className="badge badge-ok">
                Grounded 99.1%
              </span>
            </div>
            <p className="text-xs leading-relaxed text-[var(--muted-foreground)]">
              Article 1 defines India as a Union of States. The Drafting Committee deliberated 114 days across 11 sessions, balancing parliamentary accountability with federal flexibility.
            </p>
            <div className="mt-2.5 flex gap-2 font-mono text-[10px] text-[var(--muted-foreground)]">
              <span>Readability: 8.6/10</span>
              <span>|</span>
              <span>PYQ Density: High</span>
              <span>|</span>
              <span>Agent: Kilo</span>
            </div>
          </div>

          <div className="card-2 stagger-item" style={{ animationDelay: '60ms' }}>
            <div className="mb-1.5 flex items-center justify-between text-xs">
              <span className="font-bold text-[var(--text)]">
                Pilot B: Ch.03 Centre-State Relations
              </span>
              <span className="badge badge-ok">
                Grounded 97.4%
              </span>
            </div>
            <p className="text-xs leading-relaxed text-[var(--muted-foreground)]">
              Seventh Schedule divides legislative subjects across Union, State, and Concurrent lists. Inter-State Council (Article 263) anchors cooperative dispute resolution alongside ca_01 fiscal transfers.
            </p>
            <div className="mt-2.5 flex gap-2 font-mono text-[10px] text-[var(--muted-foreground)]">
              <span>Readability: 8.4/10</span>
              <span>|</span>
              <span>PYQ Density: High</span>
              <span>|</span>
              <span>Agent: Aniket</span>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}

/* ============================================================================
 * 5. WorkspaceEditorialVisual (Steps 3-4 Combined)
 * ============================================================================ */
const INITIAL_CHAPTERS = [
  {
    id: 'ch01',
    title: 'Ch.01 Constitutional Foundations',
    status: 'approved',
    locked: true,
    flags: 0,
    style: 'Editorial Serif',
    twinBlocks: [
      { id: 'b1', text: 'The Constituent Assembly held its first sitting on 9 December 1946 with Sachchidananda Sinha as interim President.', grounded: true, locked: true },
      { id: 'b2', text: 'Objective Resolution moved by Jawaharlal Nehru on 13 December 1946 shaped the Preamble.', grounded: true, locked: true },
    ],
    examCompanion: 'Prelims Focus: 9 Dec 1946 (First Sitting), 26 Nov 1949 (Adoption), 26 Jan 1950 (Commencement). 3 PYQs matched.',
  },
  {
    id: 'ch06',
    title: 'Ch.06 State Executive & Legislature',
    status: 'needs_review',
    locked: false,
    flags: 2,
    style: 'Editorial Serif',
    twinBlocks: [
      { id: 'b3', text: 'Article 153 mandates a Governor for each State, though the 7th Constitutional Amendment permits one Governor for two or more States.', grounded: true, locked: true },
      { id: 'b4', text: 'Discretionary powers under Article 163 have expanded in 14 recent state budget sessions across central India.', grounded: false, locked: false },
      { id: 'b5', text: 'State Legislative Council strength cannot exceed one-third of the Legislative Assembly total membership (Article 171).', grounded: true, locked: false },
    ],
    examCompanion: 'Mains 10-Marker Prompt: Examine the constitutional limits of Governor discretionary power under Article 163 with recent Supreme Court jurisprudence.',
  },
  {
    id: 'ch07',
    title: 'Ch.07 Panchayati Raj & PESA',
    status: 'flagged',
    locked: false,
    flags: 1,
    style: 'Documentary Compact',
    twinBlocks: [
      { id: 'b6', text: 'The 73rd Amendment inserted Part IX and the Eleventh Schedule listing 29 functional items for Panchayats.', grounded: true, locked: false },
      { id: 'b7', text: 'PESA 1996 extends Gram Sabha consent requirements to minor forest produce in Scheduled V areas.', grounded: false, locked: false },
    ],
    examCompanion: 'Prelims Trap: Eleventh Schedule = 29 items (Panchayats); Twelfth Schedule = 18 items (Municipalities).',
  },
];

const PROVENANCE_ASSETS = [
  { id: 'vis_1', label: 'Constituent Assembly Archival Photo (1949)', pill: 'REAL ARCHIVAL', tone: 'badge-ok' },
  { id: 'vis_2', label: 'Seventh Schedule Distribution Chart', pill: 'DATA SVG', tone: 'badge' },
  { id: 'vis_3', label: 'Gram Sabha Civic Scene Illustration', pill: 'AI IMAGINATION - DISCLOSED', tone: 'badge-warn' },
];

export function WorkspaceEditorialVisual({
  selectedIndex = 1,
  onSelectIndex = null,
  lastTriageAction = null,
}) {
  const [chapters, setChapters] = useState(INITIAL_CHAPTERS);
  const [filterText, setFilterText] = useState('');
  const [statusFilter, setStatusFilter] = useState('all');
  const [viewFile, setViewFile] = useState('twin'); // 'twin' | 'exam_companion'
  const [showStoryboard, setShowStoryboard] = useState(false);
  const [xrayLens, setXrayLens] = useState(true);
  const [editingBlockId, setEditingBlockId] = useState(null);
  const [draftText, setDraftText] = useState('');
  const [actionToast, setActionToast] = useState('');
  const [mapLayer1, setMapLayer1] = useState('Bhopal, Indore, Jabalpur, Gwalior');
  const [mapLayer2, setMapLayer2] = useState('Scheduled V PESA Districts (20)');
  const [attemptVersion, setAttemptVersion] = useState('v2_vs_v1');

  const openFlags = { showStoryboard, editingBlockId: !!editingBlockId };
  useEscapeKey(openFlags, () => {
    if (editingBlockId) setEditingBlockId(null);
    if (showStoryboard) setShowStoryboard(false);
  });

  const provenanceStagger = useStaggeredItems(PROVENANCE_ASSETS.length);

  const filteredChapters = useMemo(() => {
    return chapters.filter((ch) => {
      const matchesText = ch.title.toLowerCase().includes(filterText.toLowerCase());
      const matchesStatus = statusFilter === 'all' || ch.status === statusFilter;
      return matchesText && matchesStatus;
    });
  }, [chapters, filterText, statusFilter]);

  const activeChapter =
    filteredChapters[selectedIndex] || filteredChapters[0] || chapters[0];

  const chapterStagger = useStaggeredItems(filteredChapters.length);
  const blockStagger = useStaggeredItems(activeChapter?.twinBlocks?.length || 0);

  function triggerInlineAction(actionType) {
    if (!activeChapter) return;
    if (actionType === 'approve') {
      setChapters((prev) =>
        prev.map((c) =>
          c.id === activeChapter.id ? { ...c, status: 'approved', flags: 0 } : c
        )
      );
      setActionToast(`Approved ${activeChapter.id}`);
    } else if (actionType === 'edit_lock') {
      const firstBlock = activeChapter.twinBlocks[0];
      if (firstBlock) {
        setEditingBlockId(firstBlock.id);
        setDraftText(firstBlock.text);
      }
      setActionToast(`Inline Edit + Lock opened for ${activeChapter.id}`);
    } else if (actionType === 'switch_style') {
      setChapters((prev) =>
        prev.map((c) =>
          c.id === activeChapter.id
            ? {
                ...c,
                style:
                  c.style === 'Editorial Serif'
                    ? 'Documentary Compact'
                    : 'Editorial Serif',
              }
            : c
        )
      );
      setActionToast(`Switched style for ${activeChapter.id}`);
    } else if (actionType === 'return_4d') {
      setChapters((prev) =>
        prev.map((c) =>
          c.id === activeChapter.id ? { ...c, status: 'flagged' } : c
        )
      );
      setActionToast(`Returned ${activeChapter.id} to Step 4D Layout Compose (Local Worker)`);
    }
  }

  function saveInlineEditAndLock(blockId) {
    setChapters((prev) =>
      prev.map((c) => {
        if (c.id !== activeChapter.id) return c;
        return {
          ...c,
          locked: true,
          twinBlocks: c.twinBlocks.map((b) =>
            b.id === blockId ? { ...b, text: draftText, locked: true, grounded: true } : b
          ),
        };
      })
    );
    setEditingBlockId(null);
    setActionToast(`Saved & set human_locked on ${blockId}`);
  }

  return (
    <div className="grid grid-cols-1 gap-4 xl:grid-cols-12">
      {/* Left Filterable Chapter Rail */}
      <aside className="card panel-animate xl:col-span-3">
        <div className="mb-2 flex items-center justify-between">
          <h3 className="text-xs font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
            Chapters ({filteredChapters.length})
          </h3>
          <span className="font-mono text-[10px] text-[var(--muted-foreground)]">J / K Nav</span>
        </div>

        <input
          type="text"
          value={filterText}
          onChange={(e) => setFilterText(e.target.value)}
          placeholder="Filter chapters..."
          className="mb-2 field text-xs"
        />

        <div className="mb-3 flex flex-wrap gap-1">
          {['all', 'needs_review', 'approved', 'flagged'].map((st) => (
            <button
              key={st}
              type="button"
              onClick={() => setStatusFilter(st)}
              className={`badge transition-colors duration-200 ${statusFilter === st ? 'badge-primary' : ''}`}
            >
              {st}
            </button>
          ))}
        </div>

        <ul className="space-y-1.5 stagger-in">
          {filteredChapters.map((ch, idx) => {
            const isActive = ch.id === activeChapter?.id;
            const stagger = chapterStagger[idx];
            return (
              <li key={ch.id} style={stagger?.style} className={stagger?.className}>
                <button
                  type="button"
                  onClick={() => onSelectIndex && onSelectIndex(idx)}
                  className={`w-full text-left rounded-lg border px-2.5 py-2 text-xs transition-all duration-200 ${
                    isActive
                      ? 'border-[var(--primary)] bg-[var(--muted-bg)] font-semibold shadow-sm'
                      : 'border-[var(--border)] bg-[var(--surface)] hover:bg-[var(--muted-bg)]'
                  }`}
                >
                  <div className="flex items-center justify-between gap-1">
                    <span className="truncate text-[var(--text)]">{ch.title}</span>
                    {ch.locked && (
                      <span className="badge badge-ok text-[9px]">
                        LOCK
                      </span>
                    )}
                  </div>
                  <div className="mt-1 flex items-center justify-between text-[10px] text-[var(--muted-foreground)]">
                    <span>{ch.status}</span>
                    {ch.flags > 0 && (
                      <span className="font-semibold text-[var(--warn)]">
                        {ch.flags} P11/Grounding
                      </span>
                    )}
                  </div>
                </button>
              </li>
            );
          })}
        </ul>
      </aside>

      {/* Center Editorial Desk Canvas */}
      <main className="space-y-3 card panel-animate xl:col-span-5">
        <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[var(--border)] pb-3">
          <div className="inline-flex rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] p-0.5 text-xs font-semibold">
            <button
              type="button"
              onClick={() => setViewFile('twin')}
              className={`rounded-md px-2.5 py-1 transition-colors duration-200 ${
                viewFile === 'twin'
                  ? 'bg-[var(--primary)] text-[var(--on-primary)]'
                  : 'text-[var(--muted-foreground)]'
              }`}
            >
              .twin.html
            </button>
            <button
              type="button"
              onClick={() => setViewFile('exam_companion')}
              className={`rounded-md px-2.5 py-1 transition-colors duration-200 ${
                viewFile === 'exam_companion'
                  ? 'bg-[var(--primary)] text-[var(--on-primary)]'
                  : 'text-[var(--muted-foreground)]'
              }`}
            >
              .exam_companion.html
            </button>
          </div>

          <div className="flex flex-wrap items-center gap-1.5">
            <button
              type="button"
              onClick={() => setShowStoryboard((v) => !v)}
              className={`btn text-[11px] transition-colors duration-200 ${showStoryboard ? 'btn-primary' : ''}`}
            >
              Documentary Storyboard Filmstrip
            </button>
            <button
              type="button"
              onClick={() => setXrayLens((v) => !v)}
              className={`btn text-[11px] transition-colors duration-200 ${xrayLens ? 'btn-warn' : ''}`}
            >
              X-Ray Grounding Lens {xrayLens ? 'ON' : 'OFF'}
            </button>
          </div>
        </div>

        {showStoryboard && (
          <div className="card-2 panel-animate">
            <div className="mb-1.5 text-[10px] font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
              Documentary Storyboard Filmstrip ({activeChapter?.id})
            </div>
            <div className="grid grid-cols-3 gap-2 text-[11px] stagger-in">
              <div className="card-2 stagger-item">
                <div className="font-mono text-[10px] text-[var(--muted-foreground)]">Frame 01</div>
                <div className="font-semibold text-[var(--text)]">Opening Archival Plate</div>
              </div>
              <div className="card-2 stagger-item" style={{ animationDelay: '60ms' }}>
                <div className="font-mono text-[10px] text-[var(--muted-foreground)]">Frame 02</div>
                <div className="font-semibold text-[var(--text)]">Article Flow DATA SVG</div>
              </div>
              <div className="card-2 stagger-item" style={{ animationDelay: '120ms' }}>
                <div className="font-mono text-[10px] text-[var(--muted-foreground)]">Frame 03</div>
                <div className="font-semibold text-[var(--text)]">2-Layer Regional Map</div>
              </div>
            </div>
          </div>
        )}

        <div className="card-2">
          <div className="mb-2 flex items-center justify-between text-xs">
            <span className="font-bold text-[var(--text)]">{activeChapter?.title}</span>
            <span className="font-mono text-[11px] text-[var(--muted-foreground)]">
              Style: {activeChapter?.style}
            </span>
          </div>

          {viewFile === 'twin' ? (
            <div className="space-y-3 text-sm leading-relaxed text-[var(--text)] stagger-in">
              {activeChapter?.twinBlocks.map((block, bIdx) => {
                const isUngroundedHighlight = xrayLens && !block.grounded;
                const isEditing = editingBlockId === block.id;
                const stagger = blockStagger[bIdx];
                return (
                  <div
                    key={block.id}
                    className={`rounded-lg p-2.5 transition-all duration-200 ${
                      isUngroundedHighlight
                        ? 'border border-[var(--accent)] bg-[var(--accent)]/10'
                        : 'bg-[var(--surface)]/80'
                    }`}
                    style={stagger?.style}
                  >
                    <div className="mb-1 flex items-center justify-between text-[10px]">
                      <span className="font-mono text-[var(--muted-foreground)]">{block.id}</span>
                      <div className="flex items-center gap-1.5">
                        {isUngroundedHighlight && (
                          <span className="badge badge-danger text-[9px]">
                            UNGROUNDED CLAIM
                          </span>
                        )}
                        {block.locked && (
                          <span
                            title="human_locked"
                            className="badge badge-ok"
                          >
                            [LOCK] human_locked
                          </span>
                        )}
                      </div>
                    </div>

                    {isEditing ? (
                      <div className="space-y-2 panel-animate">
                        <textarea
                          rows={3}
                          value={draftText}
                          onChange={(e) => setDraftText(e.target.value)}
                          className="field"
                          autoFocus
                        />
                        <div className="flex gap-2">
                          <button
                            type="button"
                            onClick={() => saveInlineEditAndLock(block.id)}
                            className="btn btn-success text-xs"
                          >
                            Save &amp; Lock
                          </button>
                          <button
                            type="button"
                            onClick={() => setEditingBlockId(null)}
                            className="btn text-xs"
                          >
                            Cancel
                          </button>
                        </div>
                      </div>
                    ) : (
                      <p className="text-xs leading-relaxed text-[var(--text)]">
                        {block.text}
                      </p>
                    )}
                  </div>
                );
              })}
            </div>
          ) : (
            <div className="card-2 text-xs leading-relaxed text-[var(--text)] panel-animate">
              <div className="mb-1 font-mono text-[10px] font-bold uppercase" style={{ color: 'var(--secondary)' }}>
                Exam Companion Sidecar (.exam_companion.html)
              </div>
              <p>{activeChapter?.examCompanion}</p>
            </div>
          )}
        </div>

        {/* 4 Inline Actions Bar */}
        <div className="flex flex-wrap items-center justify-between gap-2 border-t border-[var(--border)] pt-3">
          <div className="flex flex-wrap gap-1.5">
            <button
              type="button"
              onClick={() => triggerInlineAction('approve')}
              className="btn btn-success text-xs"
            >
              Approve [A]
            </button>
            <button
              type="button"
              onClick={() => triggerInlineAction('edit_lock')}
              className="btn btn-primary text-xs"
            >
              Inline Edit + Lock [E]
            </button>
            <button
              type="button"
              onClick={() => triggerInlineAction('switch_style')}
              className="btn text-xs"
            >
              Switch Style
            </button>
            <button
              type="button"
              onClick={() => triggerInlineAction('return_4d')}
              className="btn btn-danger text-xs"
            >
              Return to 4D [R]
            </button>
          </div>
          {(actionToast || lastTriageAction) && (
            <span className="font-mono text-[11px] text-[var(--muted-foreground)] panel-animate">
              {actionToast || lastTriageAction}
            </span>
          )}
        </div>
      </main>

      {/* Right Inspector */}
      <aside className="space-y-3 card panel-animate xl:col-span-4">
        <div>
          <h3 className="mb-2 text-xs font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
            Step 4B Provenance Pills
          </h3>
          <ul className="space-y-1.5 stagger-in">
            {PROVENANCE_ASSETS.map((asset, index) => {
              const stagger = provenanceStagger[index];
              return (
                <li
                  key={asset.id}
                  className="flex flex-wrap items-center justify-between gap-1.5 card-2 text-xs stagger-item"
                  style={stagger?.style}
                >
                  <span className="text-[var(--text)]">{asset.label}</span>
                  <span className={`badge ${asset.tone}`}>
                    {asset.pill}
                  </span>
                </li>
              );
            })}
          </ul>
        </div>

        <div className="border-t border-[var(--border)] pt-3">
          <h3 className="mb-2 text-xs font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
            2-Layer Map Label Editor (Step 4C)
          </h3>
          <div className="space-y-2 text-xs">
            <div>
              <label className="mb-0.5 block font-mono text-[10px] text-[var(--muted-foreground)]">
                Layer 1 - Base Geographic Labels
              </label>
              <input
                type="text"
                value={mapLayer1}
                onChange={(e) => setMapLayer1(e.target.value)}
                className="field text-xs"
              />
            </div>
            <div>
              <label className="mb-0.5 block font-mono text-[10px] text-[var(--muted-foreground)]">
                Layer 2 - Thematic / Exam Callout Labels
              </label>
              <input
                type="text"
                value={mapLayer2}
                onChange={(e) => setMapLayer2(e.target.value)}
                className="field text-xs"
              />
            </div>
          </div>
        </div>

        <div className="border-t border-[var(--border)] pt-3">
          <div className="mb-1.5 flex items-center justify-between">
            <h3 className="text-xs font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
              Attempt Diff Viewer
            </h3>
            <select
              value={attemptVersion}
              onChange={(e) => setAttemptVersion(e.target.value)}
              className="field font-mono text-[10px]"
            >
              <option value="v2_vs_v1">Attempt v2 (Aniket) vs v1 (Kilo)</option>
              <option value="v3_vs_v2">Attempt v3 (Qoder) vs v2 (Aniket)</option>
            </select>
          </div>
          <div className="space-y-1 card-2 font-mono text-[11px] panel-animate">
            <div style={{ color: 'var(--danger)' }}>- Discretionary powers grew broadly in recent years.</div>
            <div style={{ color: 'var(--success)' }}>
              + Discretionary powers under Article 163 cite Nabam Rebia (2016).
            </div>
          </div>
        </div>

        <div className="border-t border-[var(--border)] pt-3">
          <h3 className="mb-2 text-xs font-bold uppercase tracking-wider text-[var(--muted-foreground)]">
            ai_judge &amp; P11 Compliance Flags
          </h3>
          <div className="grid grid-cols-2 gap-2 text-xs stagger-in">
            <div className="card-2 stagger-item" style={{ borderColor: 'var(--success)' }}>
              <div className="font-mono text-[10px] text-[var(--success)]">ai_judge</div>
              <div className="text-sm font-bold text-[var(--success)]">9.1 / 10</div>
            </div>
            <div className="card-2 stagger-item" style={{ animationDelay: '60ms', borderColor: 'var(--accent)' }}>
              <div className="font-mono text-[10px] text-[var(--warn)]">P11 Flags</div>
              <div className="text-sm font-bold text-[var(--warn)]">
                {activeChapter?.flags || 0} Open
              </div>
            </div>
          </div>
        </div>
      </aside>
    </div>
  );
}

/* ============================================================================
 * 6. WorkspaceRelease (Step 5)
 * ============================================================================ */
const PREFLIGHT_CHECKS = [
  { id: 'pf_1', name: 'Bleed & Trim Box (3mm CMYK Print)', status: 'PASS', detail: '300 DPI verified' },
  { id: 'pf_2', name: 'Embedded Fonts & Subsets', status: 'PASS', detail: '100% embedded' },
  { id: 'pf_3', name: 'Broken Cross-References / Anchors', status: 'PASS', detail: '0 broken links' },
  { id: 'pf_4', name: 'Grounding & P11 Provenance Disclosure', status: 'PASS', detail: 'All AI visuals labeled' },
];

const MANIFEST_ITEMS = [
  { file: 'mppsc-polity-2026-digital.pdf', size: '14.2 MB', sha256: '8f4a9c2e1b7d03a5f6c8e9d2b1a4f7c3e6d9a2b5' },
  { file: 'mppsc-polity-2026-print-cmyk.pdf', size: '38.6 MB', sha256: '3c7e1a9d4f2b80c6a5e1d9f3b7c2a4e8d1f6b3a9' },
  { file: 'story_seed_export.json', size: '184 KB', sha256: 'd2b4f8a1c6e930b7d5a2c4f8e1b6a9d3c7e2f4b8' },
];

export function WorkspaceRelease({
  bookSlug = 'mppsc-polity-2026',
  apiBase = '',
}) {
  const [proofMode, setProofMode] = useState('split'); // 'split' | 'digital' | 'print'
  const [signerName, setSignerName] = useState('');
  const [checksConfirmed, setChecksConfirmed] = useState(false);
  const [signedOff, setSignedOff] = useState(false);
  const [version, setVersion] = useState('v1.0');
  const [errataNote, setErrataNote] = useState('');
  const [errataLog, setErrataLog] = useState([
    { id: 'err_1', version: 'v1.0', note: 'Initial release candidate assembled by Local Worker & Qoder.' },
  ]);
  const [seedExportState, setSeedExportState] = useState('idle');
  const [seedJsonPreview, setSeedJsonPreview] = useState(null);

  const openFlags = { seedJsonPreview: !!seedJsonPreview };
  useEscapeKey(openFlags, () => setSeedJsonPreview(null));

  const preflightStagger = useStaggeredItems(PREFLIGHT_CHECKS.length);
  const manifestStagger = useStaggeredItems(MANIFEST_ITEMS.length);
  const errataStagger = useStaggeredItems(errataLog.length);

  function applyErrataPatch(e) {
    e.preventDefault();
    if (!errataNote.trim()) return;
    const nextVersion = version === 'v1.0' ? 'v1.1' : 'v1.2';
    setVersion(nextVersion);
    setErrataLog((prev) => [
      { id: `err_${Date.now()}`, version: nextVersion, note: errataNote.trim() },
      ...prev,
    ]);
    setErrataNote('');
  }

  async function handleExportStorySeed() {
    setSeedExportState('loading');
    const url = `${apiBase}/api/v2/books/${encodeURIComponent(bookSlug)}/export-story-seed`;
    try {
      const res = await fetch(url, { method: 'GET' });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      setSeedJsonPreview(JSON.stringify(data, null, 2));
      setSeedExportState('done');
    } catch (_err) {
      const fallback = {
        book_slug: bookSlug,
        version,
        exported_from: url,
        agents_credited: ['Kilo', 'Aniket', 'Qoder', 'Researcher 2', 'Local Worker'],
        story_seed_ready: true,
      };
      setSeedJsonPreview(JSON.stringify(fallback, null, 2));
      setSeedExportState('fallback');
    }
  }

  return (
    <div className="space-y-4">
      {/* Live Split-Proof View */}
      <section className="card panel-animate">
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h3 className="text-sm font-bold text-[var(--text)]">
              Step 5 Live Split-Proof View (Digital vs Print PDF)
            </h3>
            <p className="text-xs text-[var(--muted-foreground)]">
              Compare RGB Digital PDF and CMYK Print PDF side-by-side before final sign-off.
            </p>
          </div>
          <div className="flex items-center gap-2">
            <div className="inline-flex rounded-lg border border-[var(--border)] bg-[var(--muted-bg)] p-0.5 text-xs font-semibold">
              {['split', 'digital', 'print'].map((m) => (
                <button
                  key={m}
                  type="button"
                  onClick={() => setProofMode(m)}
                  className={`rounded-md px-2.5 py-1 capitalize transition-colors duration-200 ${
                    proofMode === m
                      ? 'bg-[var(--primary)] text-[var(--on-primary)]'
                      : 'text-[var(--muted-foreground)]'
                  }`}
                >
                  {m}
                </button>
              ))}
            </div>
            <button
              type="button"
              onClick={handleExportStorySeed}
              disabled={seedExportState === 'loading'}
              className="btn"
              style={{ backgroundColor: 'var(--secondary)', borderColor: 'var(--secondary)' }}
            >
              {seedExportState === 'loading'
                ? 'Exporting...'
                : 'Export Story Seed JSON'}
            </button>
          </div>
        </div>

        <div
          className={`grid grid-cols-1 gap-3 transition-all duration-300 ${
            proofMode === 'split' ? 'md:grid-cols-2' : ''
          }`}
        >
          {(proofMode === 'split' || proofMode === 'digital') && (
            <div className="card panel-animate">
              <div className="mb-2 flex items-center justify-between text-xs">
                <span className="font-bold text-[var(--text)]">
                  Digital PDF Preview (RGB / Interactive TOC)
                </span>
                <span className="font-mono text-[10px] text-[var(--success)]">
                  14.2 MB | Tagged
                </span>
              </div>
              <div className="card-2 text-xs leading-relaxed text-[var(--text)]">
                <div className="font-mono text-base font-bold">
                  Chapter 6: State Executive &amp; Legislature
                </div>
                <p className="mt-2 text-[var(--muted-foreground)]">
                  Hyperlinked Bare Act footnotes active. Warm paper digital screen palette verified for tablet and e-reader contrast.
                </p>
              </div>
            </div>
          )}

          {(proofMode === 'split' || proofMode === 'print') && (
            <div className="card panel-animate" style={{ animationDelay: '60ms' }}>
              <div className="mb-2 flex items-center justify-between text-xs">
                <span className="font-bold text-[var(--text)]">
                  Print PDF Preview (CMYK / 3mm Bleed + Crop Marks)
                </span>
                <span className="font-mono text-[10px] text-[var(--warn)]">
                  38.6 MB | 300 DPI
                </span>
              </div>
              <div className="card-2 border-2 border-dashed border-[var(--border)] text-xs leading-relaxed text-[var(--text)]">
                <div className="font-mono text-base font-bold">
                  Chapter 6: State Executive &amp; Legislature
                </div>
                <p className="mt-2 text-[var(--muted-foreground)]">
                  Gutter margin 18mm, outer trim 12mm. Monochrome-safe DATA SVG stroke weights validated for offset press.
                </p>
              </div>
            </div>
          )}
        </div>

        {seedJsonPreview && (
          <div className="mt-3 card panel-animate" style={{ backgroundColor: 'var(--text)', borderColor: 'var(--border)' }}>
            <div className="mb-1 flex items-center justify-between text-[11px] text-[var(--on-primary)]">
              <span className="font-mono">
                GET /api/v2/books/{bookSlug}/export-story-seed ({seedExportState})
              </span>
              <button
                type="button"
                onClick={() => setSeedJsonPreview(null)}
                className="text-[var(--accent-2)] hover:underline"
              >
                Close
              </button>
            </div>
            <pre className="max-h-40 overflow-auto font-mono text-[11px] text-[var(--on-primary)]">
              {seedJsonPreview}
            </pre>
          </div>
        )}
      </section>

      <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
        {/* 5B-Preflight Scorecard + SHA-256 Manifest */}
        <div className="space-y-4 lg:col-span-2">
          <div className="card panel-animate">
            <h3 className="mb-2 text-sm font-bold text-[var(--text)]">
              5B-Preflight Scorecard
            </h3>
            <div className="grid grid-cols-1 gap-2 sm:grid-cols-2 stagger-in">
              {PREFLIGHT_CHECKS.map((chk, index) => {
                const stagger = preflightStagger[index];
                return (
                  <div
                    key={chk.id}
                    className="flex items-center justify-between card-2 text-xs stagger-item"
                    style={{ borderColor: 'var(--success)', ...stagger?.style }}
                  >
                    <div>
                      <div className="font-semibold text-[var(--text)]">{chk.name}</div>
                      <div className="text-[11px] text-[var(--muted-foreground)]">{chk.detail}</div>
                    </div>
                    <span className="badge badge-ok">
                      {chk.status}
                    </span>
                  </div>
                );
              })}
            </div>
          </div>

          <div className="card panel-animate" style={{ animationDelay: '100ms' }}>
            <h3 className="mb-2 text-sm font-bold text-[var(--text)]">
              SHA-256 Release Manifest (Step 5C)
            </h3>
            <div className="table-wrapper">
              <table className="w-full text-left font-mono text-[11px] stagger-in">
                <thead>
                  <tr className="border-b border-[var(--border)] text-[var(--muted-foreground)]">
                    <th className="py-1.5 pr-3">File</th>
                    <th className="py-1.5 pr-3">Size</th>
                    <th className="py-1.5">SHA-256 Digest</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--border)]">
                  {MANIFEST_ITEMS.map((item, index) => {
                    const stagger = manifestStagger[index];
                    return (
                      <tr key={item.file} style={stagger?.style} className={stagger?.className}>
                        <td className="py-1.5 pr-3 font-semibold text-[var(--text)]">
                          {item.file}
                        </td>
                        <td className="py-1.5 pr-3 text-[var(--muted-foreground)]">{item.size}</td>
                        <td className="py-1.5 text-[var(--muted-foreground)]">{item.sha256}</td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        </div>

        {/* Manual Owner Sign-Off + P15 Errata Patcher */}
        <div className="space-y-4">
          <div className="card panel-animate" style={{ borderColor: 'var(--primary)', backgroundColor: 'color-mix(in srgb, var(--primary) 5%, var(--surface))' }}>
            <h3 className="text-sm font-bold text-[var(--text)]">
              Manual Owner Sign-Off (Step 5D)
            </h3>
            <div className="mt-2.5 space-y-2 text-xs stagger-in">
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
                <span>
                  I verify 5B-Preflight, SHA-256 digests, and Step 4B provenance disclosures.
                </span>
              </label>
              <button
                type="button"
                disabled={!checksConfirmed || !signerName.trim()}
                onClick={() => setSignedOff(true)}
                className="btn btn-success w-full text-xs"
              >
                {signedOff
                  ? `Signed Off by ${signerName} (${version})`
                  : 'Sign & Lock Release'}
              </button>
            </div>
          </div>

          <form
            onSubmit={applyErrataPatch}
            className="card panel-animate"
          >
            <div className="mb-2 flex items-center justify-between">
              <h3 className="text-sm font-bold text-[var(--text)]">
                P15 Errata Patcher
              </h3>
              <span className="badge">
                {version} &rarr; {version === 'v1.0' ? 'v1.1' : 'v1.2'}
              </span>
            </div>
            <textarea
              rows={2}
              value={errataNote}
              onChange={(e) => setErrataNote(e.target.value)}
              placeholder="Describe targeted errata patch (e.g. Ch.06 p.84 Article 163 citation date)..."
              className="field text-xs"
            />
            <button
              type="submit"
              className="mt-2 btn w-full text-xs"
            >
              Apply P15 Patch &amp; Bump Version
            </button>
            <ul className="mt-2.5 space-y-1 text-[11px] text-[var(--muted-foreground)] stagger-in">
              {errataLog.map((entry, index) => {
                const stagger = errataStagger[index];
                return (
                  <li key={entry.id} className="card-2 text-xs stagger-item" style={stagger?.style}>
                    <span className="mr-1.5 font-mono font-bold text-[var(--text)]">
                      {entry.version}
                    </span>
                    {entry.note}
                  </li>
                );
              })}
            </ul>
          </form>
        </div>
      </div>
    </div>
  );
}