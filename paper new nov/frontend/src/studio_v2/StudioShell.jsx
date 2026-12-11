import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  ArrowLeft, Check, Download, Eye, FileJson, Lock, PenLine, Search, Wrench, X,
} from 'lucide-react';
import { api } from '../lib/api.js';
import { DESK, btnStyle, cardStyle, deskStyle, tiny } from './theme.js';
import Workspaces, { WORKSPACES } from './Workspaces.jsx';
import LiveAgentDock from './LiveAgentDock.jsx';

const DEFAULT_SUBJECT = 'economy';

function readQueryParam(name) {
  try {
    const raw = String(window.location.hash || '').split('?')[1] || window.location.search.replace(/^\?/, '');
    return new URLSearchParams(raw).get(name) || '';
  } catch {
    return '';
  }
}

function isTypingTarget(target) {
  if (!target) return false;
  const tag = String(target.tagName || '').toLowerCase();
  return tag === 'input' || tag === 'textarea' || tag === 'select' || target.isContentEditable;
}

/** Stable canonical JSON for hashing. Keys are sorted at every level. */
function canonical(value) {
  if (Array.isArray(value)) return `[${value.map(canonical).join(',')}]`;
  if (value && typeof value === 'object') {
    const keys = Object.keys(value).sort();
    return `{${keys.map((key) => `${JSON.stringify(key)}:${canonical(value[key])}`).join(',')}}`;
  }
  return JSON.stringify(value);
}

async function sha256Hex(text) {
  try {
    if (typeof crypto === 'undefined' || !crypto.subtle) return '';
    const bytes = new TextEncoder().encode(text);
    const digest = await crypto.subtle.digest('SHA-256', bytes);
    return Array.from(new Uint8Array(digest)).map((b) => b.toString(16).padStart(2, '0')).join('');
  } catch {
    return '';
  }
}

/**
 * Six workspace editorial shell for /studio-v2.
 *
 * The shell owns navigation, keyboard shortcuts, the X-Ray lens and the story
 * seed export. Legacy Step0View and Step1View stay unchanged under the old
 * routes, so this file can be removed or disabled without touching them.
 */
export default function StudioShell({ initialSubject = DEFAULT_SUBJECT }) {
  const [subject, setSubject] = useState(() => readQueryParam('subject') || initialSubject);
  const [workspaceId, setWorkspaceId] = useState('studio');
  const [seed, setSeed] = useState({ subject: '', is_accepted_toc: false, chapters: [], assets: [] });
  const [chapters, setChapters] = useState([]);
  const [activeChapterId, setActiveChapterId] = useState('');
  const [suggestions, setSuggestions] = useState([]);
  const [xray, setXray] = useState(false);
  const [paletteOpen, setPaletteOpen] = useState(false);
  const [paletteQuery, setPaletteQuery] = useState('');
  const [editOpen, setEditOpen] = useState(false);
  const [editText, setEditText] = useState('');
  const [notice, setNotice] = useState('');
  const [loading, setLoading] = useState(false);
  const paletteInput = useRef(null);

  const jobId = useMemo(() => readQueryParam('job'), []);

  const loadSeed = useCallback(async () => {
    setLoading(true);
    setNotice('');
    try {
      const payload = await api.get(`/api/v2/story-seed?subject=${encodeURIComponent(subject)}`);
      applySeed(payload);
    } catch (err) {
      // A missing v2 endpoint is expected while the backend lands. Keep the
      // shell usable and say so, instead of showing stale or invented data.
      setNotice(err?.status === 404 ? 'Story seed API is not available yet.' : (err?.message || 'Could not load the story seed.'));
      applySeed({ subject, is_accepted_toc: false, chapters: [], assets: [] });
    } finally {
      setLoading(false);
    }
  }, [subject]);

  const applySeed = useCallback((payload) => {
    const rows = Array.isArray(payload?.chapters) ? payload.chapters : [];
    const nextChapters = rows.map((chapter, index) => ({
      ...chapter,
      id: chapter.id || `chapter-${index + 1}`,
      flagged: Boolean(chapter.flagged),
      state: chapter.state || 'PENDING',
      paragraphs: Array.isArray(chapter.paragraphs) ? chapter.paragraphs : [],
    }));
    setSeed({
      subject: payload?.subject || subject,
      is_accepted_toc: Boolean(payload?.is_accepted_toc),
      chapters: nextChapters,
      assets: Array.isArray(payload?.assets) ? payload.assets : [],
    });
    setChapters(nextChapters);
    setActiveChapterId((current) => (
      nextChapters.some((chapter) => chapter.id === current) ? current : (nextChapters[0]?.id || '')
    ));
    setSuggestions(Array.isArray(payload?.suggestions) ? payload.suggestions : []);
  }, [subject]);

  useEffect(() => { loadSeed(); }, [loadSeed]);

  const activeChapter = chapters.find((chapter) => chapter.id === activeChapterId) || null;
  const activeIndex = chapters.findIndex((chapter) => chapter.id === activeChapterId);

  const updateChapter = useCallback((id, patch) => {
    setChapters((rows) => rows.map((chapter) => (chapter.id === id ? { ...chapter, ...patch } : chapter)));
    setSeed((value) => ({
      ...value,
      chapters: (value.chapters || []).map((chapter) => (chapter.id === id ? { ...chapter, ...patch } : chapter)),
    }));
  }, []);

  const approveActive = useCallback(async () => {
    if (!activeChapter) { setNotice('Open a chapter first.'); return; }
    updateChapter(activeChapter.id, { state: 'APPROVED' });
    setNotice(`Approved ${activeChapter.title}.`);
    try {
      await api.post('/api/v2/text/approve', {
        subject, chapter_id: activeChapter.id, approval_state: 'APPROVED',
      });
    } catch (err) {
      setNotice(err?.status === 423
        ? 'This block is human locked. Unlock it before the AI can change it.'
        : `Saved locally. Server said: ${err?.message || 'unavailable'}`);
    }
  }, [activeChapter, subject, updateChapter]);

  const saveEdit = useCallback(async () => {
    if (!activeChapter) return;
    updateChapter(activeChapter.id, { text: editText, human_locked: true, state: 'HUMAN_EDITED' });
    setEditOpen(false);
    setNotice('Edit saved with human_locked: true. Future AI repair cannot overwrite it.');
    try {
      await api.post('/api/v2/text/inline-edit', {
        subject, chapter_id: activeChapter.id, text: editText, human_locked: true,
      });
    } catch (err) {
      setNotice(`Edit held locally with human_locked: true. Server said: ${err?.message || 'unavailable'}`);
    }
  }, [activeChapter, editText, subject, updateChapter]);

  const sendToRepair = useCallback(async () => {
    if (!activeChapter) { setNotice('Open a chapter first.'); return; }
    if (activeChapter.human_locked) {
      setNotice('This block is human locked. Ask the Owner before sending it to 4D repair.');
      return;
    }
    updateChapter(activeChapter.id, { state: 'REPAIR_REQUESTED' });
    setNotice(`Sent ${activeChapter.title} to 4D repair.`);
    try {
      await api.post('/api/v2/repair/request', { subject, chapter_id: activeChapter.id });
    } catch (err) {
      setNotice(`Repair is queued locally. Server said: ${err?.message || 'unavailable'}`);
    }
  }, [activeChapter, subject, updateChapter]);

  const moveChapter = useCallback((delta) => {
    if (chapters.length === 0) return;
    const flagged = chapters.filter((chapter) => chapter.flagged);
    const pool = flagged.length > 0 ? flagged : chapters;
    const current = pool.findIndex((chapter) => chapter.id === activeChapterId);
    const next = pool[(current + delta + pool.length) % pool.length];
    if (next) setActiveChapterId(next.id);
  }, [chapters, activeChapterId]);

  useEffect(() => {
    const onKeyDown = (event) => {
      if (isTypingTarget(event.target)) return;
      const key = String(event.key || '').toLowerCase();
      if ((event.ctrlKey || event.metaKey) && key === 'k') {
        event.preventDefault();
        setPaletteOpen((value) => !value);
        return;
      }
      if (paletteOpen) return;
      if (key === 'j') { event.preventDefault(); moveChapter(1); }
      else if (key === 'k') { event.preventDefault(); moveChapter(-1); }
      else if (key === 'a') { event.preventDefault(); approveActive(); }
      else if (key === 'e') {
        event.preventDefault();
        if (activeChapter) { setEditText(activeChapter.text || ''); setEditOpen(true); }
      } else if (key === 'r') { event.preventDefault(); sendToRepair(); }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [paletteOpen, moveChapter, approveActive, sendToRepair, activeChapter]);

  useEffect(() => {
    if (paletteOpen) setTimeout(() => paletteInput.current?.focus(), 0);
  }, [paletteOpen]);

  const exportSeed = useCallback(async () => {
    const assets = [];
    for (const asset of seed.assets || []) {
      const record = {
        asset_id: asset.asset_id || asset.name || 'asset',
        name: asset.name || '',
        kind: asset.kind || 'raster',
        source_url: asset.source_url || '',
        license: asset.license || '',
        license_verified: asset.license_verified === true,
      };
      const digest = asset.sha256 || await sha256Hex(canonical(record));
      assets.push({ ...record, sha256: digest || 'unavailable' });
    }
    const payload = {
      schema: 'story_seed.v1',
      exported_at: new Date().toISOString(),
      subject,
      is_accepted_toc: Boolean(seed.is_accepted_toc),
      theme: { background: DESK.bg, text: DESK.text },
      chapters: chapters.map((chapter) => ({
        id: chapter.id,
        title: chapter.title,
        state: chapter.state,
        human_locked: Boolean(chapter.human_locked),
        paragraphs: chapter.paragraphs,
      })),
      assets,
      provenance: {
        asset_count: assets.length,
        all_licenses_verified: assets.length > 0 && assets.every((asset) => asset.license_verified && asset.sha256 !== 'unavailable'),
      },
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `story_seed_${subject}.json`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    setNotice(`Exported story_seed.v1 for ${subject}. Licenses verified: ${payload.provenance.all_licenses_verified}.`);
  }, [chapters, seed, subject]);

  const paletteItems = useMemo(() => {
    const query = paletteQuery.trim().toLowerCase();
    const items = [
      ...WORKSPACES.map((workspace) => ({
        kind: 'workspace', id: workspace.id, label: workspace.label,
      })),
      ...chapters.map((chapter) => ({
        kind: 'chapter', id: chapter.id, label: chapter.title || chapter.id,
      })),
    ];
    if (!query) return items;
    return items.filter((item) => item.label.toLowerCase().includes(query));
  }, [paletteQuery, chapters]);

  const openPaletteItem = useCallback((item) => {
    if (item.kind === 'workspace') setWorkspaceId(item.id);
    else setActiveChapterId(item.id);
    setPaletteOpen(false);
    setPaletteQuery('');
  }, []);

  const reports = seed.reports || {};
  const substeps = seed.substeps || [];

  return (
    <div style={deskStyle} className="studio-v2">
      <header
        style={{
          display: 'flex', alignItems: 'center', justifyContent: 'space-between',
          gap: 12, flexWrap: 'wrap', padding: '12px 20px',
          borderBottom: `1px solid ${DESK.border}`, background: DESK.surface,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
          <a href="#/" style={{ ...btnStyle(), textDecoration: 'none' }} aria-label="Back to legacy studio">
            <ArrowLeft size={14} /> Legacy studio
          </a>
          <h1 style={{ margin: 0, fontSize: 17, letterSpacing: '-0.01em' }}>Studio v2</h1>
          <span style={{ ...tiny }}>Six workspaces | Editorial Desk</span>
        </div>
        <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
          <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6, ...tiny }}>
            Subject
            <select
              value={subject}
              onChange={(event) => setSubject(event.target.value)}
              className="field"
              aria-label="Studio v2 subject"
              style={{ padding: '5px 8px', fontSize: 12 }}
            >
              {['economy', 'polity', 'modern-history', 'geography', 'science', 'current-affairs'].map((slug) => (
                <option key={slug} value={slug}>{slug}</option>
              ))}
            </select>
          </label>
          <button type="button" style={btnStyle(xray ? 'primary' : 'default')} onClick={() => setXray((value) => !value)} aria-pressed={xray}>
            <Eye size={14} /> X-Ray lens
          </button>
          <button type="button" style={btnStyle()} onClick={() => setPaletteOpen(true)} aria-label="Open quick jump palette">
            <Search size={14} /> Jump
          </button>
          <button type="button" style={btnStyle('primary')} onClick={exportSeed}>
            <Download size={14} /> Export Story Seed JSON
          </button>
        </div>
      </header>

      <p style={{ ...tiny, margin: 0, padding: '6px 20px', borderBottom: `1px solid ${DESK.border}` }}>
        Shortcuts: Ctrl+K jump | J next | K previous | A approve | E edit and lock | R send to 4D repair
      </p>

      {notice && (
        <p role="status" style={{ margin: 0, padding: '8px 20px', background: DESK.surface2, fontSize: 12 }}>
          {notice}
        </p>
      )}

      <div style={{ display: 'grid', gridTemplateColumns: '230px minmax(0, 1fr) 300px', gap: 14, padding: 16, alignItems: 'start' }}>
        <nav aria-label="Workspaces" style={{ ...cardStyle, padding: 10 }}>
          <ul style={{ listStyle: 'none', margin: 0, padding: 0 }}>
            {WORKSPACES.map((workspace) => {
              const Icon = workspace.icon;
              const active = workspace.id === workspaceId;
              return (
                <li key={workspace.id} style={{ marginBottom: 4 }}>
                  <button
                    type="button"
                    onClick={() => setWorkspaceId(workspace.id)}
                    aria-current={active ? 'page' : undefined}
                    style={{
                      width: '100%', display: 'flex', alignItems: 'center', gap: 8,
                      padding: '7px 9px', borderRadius: 8,
                      border: `1px solid ${active ? DESK.accent : 'transparent'}`,
                      background: active ? '#F1E4D2' : 'transparent',
                      color: DESK.text, fontSize: 12, fontWeight: active ? 700 : 500,
                      cursor: 'pointer', textAlign: 'left',
                    }}
                  >
                    <Icon size={14} /> {workspace.label}
                  </button>
                </li>
              );
            })}
          </ul>

          <h3 style={{ margin: '12px 0 6px', fontSize: 12, color: DESK.muted }}>Chapters</h3>
          <ul style={{ listStyle: 'none', margin: 0, padding: 0, maxHeight: 240, overflowY: 'auto' }}>
            {chapters.length === 0 && <li style={{ ...tiny }}>No chapters loaded.</li>}
            {chapters.map((chapter) => (
              <li key={chapter.id}>
                <button
                  type="button"
                  onClick={() => setActiveChapterId(chapter.id)}
                  aria-current={chapter.id === activeChapterId ? 'true' : undefined}
                  style={{
                    width: '100%', textAlign: 'left', padding: '5px 8px', borderRadius: 6,
                    border: 'none', cursor: 'pointer', fontSize: 12,
                    background: chapter.id === activeChapterId ? DESK.surface2 : 'transparent',
                    color: DESK.text,
                  }}
                >
                  {chapter.flagged ? '* ' : ''}{chapter.title || chapter.id}
                  {chapter.human_locked ? <Lock size={10} style={{ marginLeft: 4 }} aria-label="human locked" /> : null}
                </button>
              </li>
            ))}
          </ul>
        </nav>

        <main style={{ display: 'grid', gap: 12 }}>
          {loading && <p style={{ ...tiny }}>Loading story seed...</p>}
          <Workspaces
            workspaceId={workspaceId}
            seed={{ ...seed, chapters, activeChapter }}
            suggestions={suggestions}
            substeps={substeps}
            reports={reports}
            onApproveSuggestion={(item) => setSuggestions((rows) => rows.filter((row) => row !== item))}
            onRejectSuggestion={(item) => setSuggestions((rows) => rows.filter((row) => row !== item))}
            onOpenReport={(key) => setNotice(`Report: ${key} ${reports?.[key]?.state || 'MISSING'}`)}
          />

          {activeChapter && (
            <section style={cardStyle} aria-label="Chapter actions">
              <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                <button type="button" style={btnStyle('primary')} onClick={approveActive}>
                  <Check size={14} /> Approve
                </button>
                <button
                  type="button"
                  style={btnStyle()}
                  onClick={() => { setEditText(activeChapter.text || ''); setEditOpen(true); }}
                >
                  <PenLine size={14} /> Inline edit and lock
                </button>
                <button type="button" style={btnStyle()} onClick={sendToRepair}>
                  <Wrench size={14} /> Return to 4D
                </button>
              </div>
              <p style={{ ...tiny, margin: '8px 0 0' }}>
                Chapter {Math.max(1, activeIndex + 1)} of {chapters.length} | state {activeChapter.state}
                {activeChapter.human_locked ? ' | human_locked: true' : ''}
              </p>
            </section>
          )}
        </main>

        <aside style={{ display: 'grid', gap: 12 }}>
          <LiveAgentDock jobId={jobId} subject={subject} />
          <section style={cardStyle} aria-label="Export summary">
            <h3 style={{ margin: 0, fontSize: 14, display: 'flex', alignItems: 'center', gap: 6 }}>
              <FileJson size={15} color={DESK.accent} /> Story seed
            </h3>
            <p style={{ ...tiny, margin: '6px 0 0' }}>
              {chapters.length} chapters | {(seed.assets || []).length} assets |
              {' '}all licenses verified: {String((seed.assets || []).length > 0 && (seed.assets || []).every((asset) => asset.license_verified === true))}
            </p>
            <p style={{ ...tiny, margin: '4px 0 0' }}>is_accepted_toc: false is preserved in every export.</p>
          </section>
        </aside>
      </div>

      {paletteOpen && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Quick jump"
          style={{ position: 'fixed', inset: 0, background: 'rgba(30,41,59,0.35)', display: 'flex', alignItems: 'flex-start', justifyContent: 'center', paddingTop: '10vh', zIndex: 60 }}
          onClick={() => setPaletteOpen(false)}
        >
          <div style={{ ...cardStyle, width: 520, maxWidth: '92vw' }} onClick={(event) => event.stopPropagation()}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <Search size={15} />
              <input
                ref={paletteInput}
                value={paletteQuery}
                onChange={(event) => setPaletteQuery(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === 'Enter' && paletteItems[0]) openPaletteItem(paletteItems[0]);
                  if (event.key === 'Escape') setPaletteOpen(false);
                }}
                placeholder="Jump to a workspace or chapter"
                aria-label="Quick jump search"
                className="field"
                style={{ flex: 1 }}
              />
              <button type="button" style={btnStyle()} onClick={() => setPaletteOpen(false)} aria-label="Close quick jump">
                <X size={13} />
              </button>
            </div>
            <ul style={{ listStyle: 'none', margin: '10px 0 0', padding: 0, maxHeight: 320, overflowY: 'auto' }}>
              {paletteItems.length === 0 && <li style={{ ...tiny }}>No match.</li>}
              {paletteItems.map((item) => (
                <li key={`${item.kind}-${item.id}`}>
                  <button
                    type="button"
                    onClick={() => openPaletteItem(item)}
                    style={{ width: '100%', textAlign: 'left', padding: '6px 8px', border: 'none', background: 'transparent', cursor: 'pointer', fontSize: 13, color: DESK.text }}
                  >
                    <span style={{ ...tiny, textTransform: 'uppercase', marginRight: 8 }}>{item.kind}</span>
                    {item.label}
                  </button>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}

      {editOpen && activeChapter && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Inline edit"
          style={{ position: 'fixed', inset: 0, background: 'rgba(30,41,59,0.4)', display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 60 }}
        >
          <div style={{ ...cardStyle, width: 640, maxWidth: '92vw' }}>
            <h3 style={{ margin: 0, fontSize: 15 }}>Inline edit: {activeChapter.title}</h3>
            <p style={{ ...tiny, margin: '4px 0 8px' }}>Saving stamps human_locked: true. AI repair cannot overwrite this text.</p>
            <textarea
              value={editText}
              onChange={(event) => setEditText(event.target.value)}
              rows={8}
              className="field"
              aria-label="Chapter text"
              style={{ width: '100%', fontFamily: 'inherit' }}
            />
            <div style={{ display: 'flex', gap: 6, marginTop: 10, justifyContent: 'flex-end' }}>
              <button type="button" style={btnStyle()} onClick={() => setEditOpen(false)}>Cancel</button>
              <button type="button" style={btnStyle('primary')} onClick={saveEdit}>Save and lock</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
