import React, { useState, useEffect, useContext, useMemo } from 'react';
import {
  BookOpen, FileText, PenTool, Image as ImageIcon, ShieldCheck, RefreshCw,
  Search, ChevronRight, ArrowRight, Layers, BookCheck, AlertCircle, Check,
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import { subjectFromPath, subjectLabel } from '../lib/subjects.js';

const STAGE_COLORS = {
  a: '#1d4ed8',
  b: '#059669',
  c: '#7c3aed',
  d: '#b91c1c',
  e: '#92400e',
};

const STAGE_LABELS = {
  a: 'A. Source-faithful placement',
  b: 'B. Arranged / researched data',
  c: 'C. Teacher writing',
  d: 'D. Visual / implementation output',
  e: 'E. Validation / repair / retest',
};

const STAGE_SHORT = { a: 'S0-S1', b: 'S2', c: 'S3', d: 'S4', e: 'S5' };

function fmtBytes(n) {
  if (!n || n <= 0) return '0 B';
  if (n < 1024) return n + ' B';
  if (n < 1048576) return (n / 1024).toFixed(1) + ' KB';
  return (n / 1048576).toFixed(1) + ' MB';
}

export default function LineageView() {
  const ctx = useContext(ApiContext);
  const refresh = ctx?.refresh;
  const [books, setBooks] = useState([]);
  const [selectedBookId, setSelectedBookId] = useState(null);
  const [bookDetail, setBookDetail] = useState(null);
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null);
  const [search, setSearch] = useState('');
  const [subjectFilter, setSubjectFilter] = useState('all');

  useEffect(() => {
    let mounted = true;
    (async () => {
      setLoading(true);
      try {
        const state = await api.get('/api/state');
        const catalog = await api.get('/api/catalog');
        const catalogBooks = Array.isArray(catalog?.books) ? catalog.books : [];
        const stateBooks = Array.isArray(state?.books) ? state.books : [];
        // Merge catalog metadata with state runtime info, keyed by book id.
        const byId = {};
        for (const b of catalogBooks) {
          if (b && b.id) byId[b.id] = { ...b };
        }
        for (const b of stateBooks) {
          if (b && b.id) {
            if (!byId[b.id]) byId[b.id] = { ...b };
            else byId[b.id] = { ...byId[b.id], ...b };
          }
        }
        const merged = Object.values(byId);
        if (mounted) setBooks(merged);
        if (mounted && merged.length > 0 && !selectedBookId) {
          setSelectedBookId(merged[0].id);
        }
      } catch (e) {
        if (mounted) setBanner({ type: 'error', text: 'Could not load source catalog: ' + (e && e.message ? e.message : String(e)) });
      } finally {
        if (mounted) setLoading(false);
      }
    })();
    return () => { mounted = false; };
  }, [refresh]);

  useEffect(() => {
    if (!selectedBookId) { setBookDetail(null); return; }
    const book = books.find((b) => b.id === selectedBookId) || null;
    setBookDetail(book);
  }, [selectedBookId, books]);

  const subjects = useMemo(() => {
    const s = new Set();
    for (const b of books) {
      const subj = b.subject || subjectFromPath(b.relative_path || b.path || b.id);
      if (subj) s.add(subj);
    }
    return Array.from(s).sort();
  }, [books]);

  const filtered = useMemo(() => {
    const q = String(search || '').toLowerCase();
    return books.filter((b) => {
      const subj = b.subject || subjectFromPath(b.relative_path || b.path || b.id) || '';
      if (subjectFilter !== 'all' && subj !== subjectFilter) return false;
      const haystack = [
        b.id, b.title, b.relative_path, b.path, subj,
      ].filter(Boolean).join(' | ').toLowerCase();
      return !q || haystack.includes(q);
    });
  }, [books, search, subjectFilter]);

  const lineage = useMemo(() => {
    if (!bookDetail) return null;
    const bid = bookDetail.id || '';
    const subject = bookDetail.subject || subjectFromPath(bookDetail.relative_path || bookDetail.path || bid);
    const md = bookDetail.md || bookDetail.linked_md || null;
    const latest = bookDetail.latest || {};
    const status = String(latest.status || '').toUpperCase();
    return {
      bookId: bid,
      title: bookDetail.title || bid,
      subject: subjectLabel(subject) || subject,
      relativePath: bookDetail.relative_path || bookDetail.path || '',
      sourceSize: fmtBytes(bookDetail.size || bookDetail.bytes || 0),
      mdUrl: md || null,
      status,
      stages: {
        a: {
          label: STAGE_LABELS.a,
          short: STAGE_SHORT.a,
          color: STAGE_COLORS.a,
          available: Boolean(md) || status === 'COMPLETED' || status === 'INSPECTED',
          artifact: md || 'Not extracted yet',
          detail: md ? 'Extracted Markdown available at step 0.' : 'Awaiting Step 0 extraction.',
          icon: FileText,
        },
        b: {
          label: STAGE_LABELS.b,
          short: STAGE_SHORT.b,
          color: STAGE_COLORS.b,
          available: Boolean(bookDetail.toc || bookDetail.skeleton || latest.toc_json || latest.skeleton_json),
          artifact: bookDetail.toc || bookDetail.skeleton || latest.toc_json || latest.skeleton_json || 'Not arranged yet',
          detail: (bookDetail.toc || bookDetail.skeleton || latest.toc_json || latest.skeleton_json) ? 'TOC / skeleton present at step 1-2.' : 'Awaiting Step 1-2 arrangement.',
          icon: Layers,
        },
        c: {
          label: STAGE_LABELS.c,
          short: STAGE_SHORT.c,
          color: STAGE_COLORS.c,
          available: Boolean(bookDetail.chapter || bookDetail.chapters || latest.written),
          artifact: bookDetail.chapter || bookDetail.chapters || (latest.written ? String(latest.written) : 'Not written yet'),
          detail: (bookDetail.chapter || bookDetail.chapters || latest.written) ? 'Teacher prose present at step 3.' : 'Awaiting Step 3 writing.',
          icon: PenTool,
        },
        d: {
          label: STAGE_LABELS.d,
          short: STAGE_SHORT.d,
          color: STAGE_COLORS.d,
          available: Boolean(bookDetail.svg || bookDetail.assembly || bookDetail.book_html || latest.assembled),
          artifact: bookDetail.svg || bookDetail.assembly || bookDetail.book_html || (latest.assembled ? String(latest.assembled) : 'Not implemented yet'),
          detail: (bookDetail.svg || bookDetail.assembly || bookDetail.book_html || latest.assembled) ? 'Visual / assembled output at step 4.' : 'Awaiting Step 4 implementation.',
          icon: ImageIcon,
        },
        e: {
          label: STAGE_LABELS.e,
          short: STAGE_SHORT.e,
          color: STAGE_COLORS.e,
          available: Boolean(bookDetail.validation || bookDetail.testing || latest.validated || latest.tested),
          artifact: bookDetail.validation || bookDetail.testing || latest.validated || latest.tested || 'Not validated yet',
          detail: (bookDetail.validation || bookDetail.testing || latest.validated || latest.tested) ? 'Validation / testing reports present at step 5.' : 'Awaiting Step 5 release gate.',
          icon: ShieldCheck,
        },
      },
    };
  }, [bookDetail]);

  const handleRefresh = async () => {
    setLoading(true);
    try {
      if (typeof refresh === 'function') await refresh();
      setBanner(null);
    } catch (e) {
      setBanner({ type: 'error', text: 'Refresh failed: ' + (e && e.message ? e.message : String(e)) });
    } finally {
      setLoading(false);
    }
  };

  const passTone = (status) => {
    if (status === 'COMPLETED' || status === 'PASSED' || status === 'ACCEPTED') return 'ok';
    if (status === 'FAILED' || status === 'ERROR' || status === 'REJECTED') return 'error';
    if (status === 'IN_PROGRESS' || status === 'RUNNING' || status === 'QUEUED') return 'warn';
    return 'muted';
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 border-b border-parchment-200 pb-3">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Source-to-Book Lineage</h2>
          <p className="text-sm text-ink-600 mt-1">
            Select one source block and trace it across the five pipeline stages:
            source-faithful placement, arranged data, teacher writing, visual output,
            and validation-repair-retest.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={handleRefresh}
            disabled={loading}
            className="flex items-center gap-2 px-3 py-1.5 rounded-lg border border-parchment-300 bg-white text-ink-700 text-xs font-medium hover:bg-parchment-50 disabled:opacity-50"
          >
            <RefreshCw className={`w-3 h-3 ${loading ? 'animate-spin' : ''}`} />
            <span>Refresh</span>
          </button>
        </div>
      </div>

      {banner && (
        <div className={`p-3 rounded-lg text-xs font-medium ${banner.type === 'error' ? 'bg-rose-50 text-rose-800 border border-rose-200' : 'bg-amber-50 text-amber-800 border border-amber-200'}`}>
          {banner.text}
        </div>
      )}

      <div className="flex flex-col lg:flex-row gap-4">
        {/* LEFT: source block selector */}
        <div className="flex-1 min-w-[260px]">
          <div className="card p-3 space-y-3">
            <div className="flex items-center justify-between gap-2">
              <label className="text-xs font-semibold text-ink-700 uppercase tracking-wider">Source block</label>
              <select
                value={subjectFilter}
                onChange={(e) => setSubjectFilter(e.target.value)}
                aria-label="Filter by subject"
                className="text-xs rounded border border-parchment-300 bg-white px-2 py-1 text-ink-700"
              >
                <option value="all">All subjects</option>
                {subjects.map((subj) => (
                  <option key={subj} value={subj}>{subjectLabel(subj) || subj}</option>
                ))}
              </select>
            </div>
            <div className="relative">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-3.5 h-3.5 text-ink-400" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Filter books by id, title or path..."
                className="w-full pl-9 pr-3 py-2 text-sm rounded-lg border border-parchment-300 bg-parchment-50/50 focus:outline-none focus:ring-2 focus:ring-blue/50 text-ink-900"
              />
            </div>
            <div className="max-h-96 overflow-y-auto border border-parchment-200 rounded-lg bg-white">
              {loading && books.length === 0 && (
                <div className="p-4 text-xs text-ink-500 text-center">Loading source blocks...</div>
              )}
              {filtered.length === 0 && books.length > 0 && (
                <div className="p-3 text-xs text-ink-500 text-center">No source blocks match.</div>
              )}
              {filtered.map((b) => {
                const latest = b.latest || {};
                const isSelected = b.id === selectedBookId;
                const st = String(latest.status || '').toUpperCase();
                const baseCls = "w-full flex items-center gap-2.5 px-3 py-2.5 text-sm rounded-lg border transition-colors";
                const selCls = isSelected
                  ? "bg-blue/10 border-blue text-blue-900"
                  : "border-parchment-200 text-ink-700 hover:bg-parchment-50 hover:border-parchment-300";
                return (
                  <button
                    key={b.id}
                    type="button"
                    onClick={() => setSelectedBookId(b.id)}
                    className={baseCls + " " + selCls}
                  >
                    <div className="min-w-0">
                      <div className="flex items-center gap-1.5">
                        <span className="font-semibold truncate">{b.title || b.id}</span>
                        {st && (
                          <span className={`text-[10px] px-1.5 py-0.5 rounded ${passTone(st) === 'ok' ? 'bg-emerald/10 text-emerald-700' : passTone(st) === 'error' ? 'bg-rose/10 text-rose-700' : passTone(st) === 'warn' ? 'bg-amber/10 text-amber-700' : 'bg-parchment-200 text-ink-500'}`}>
                            {st}
                          </span>
                        )}
                      </div>
                      <div className="text-[10px] text-ink-400 truncate" title={b.relative_path || b.path || b.id}>
                        {b.relative_path || b.path || b.id}
                      </div>
                    </div>
                    <ChevronRight className="w-3 h-3 text-ink-400" />
                  </button>
                );
              })}
            </div>
          </div>
        </div>

        {/* RIGHT: 5-stage lineage columns */}
        <div className="flex-1 lg:flex-1">
          {!lineage ? (
            <div className="card p-8 text-center text-ink-500">
              Select a source block from the list to view its lineage.
            </div>
          ) : (
            <div className="space-y-3">
              <div className="flex flex-col sm:flex-row sm:items-end gap-3">
                <div>
                  <h3 className="text-base font-bold text-ink-900">{lineage.title}</h3>
                  <p className="text-xs text-ink-500">{lineage.subject} &middot; {lineage.sourceSize}</p>
                </div>
                <div className="text-[10px] font-mono text-ink-400 bg-parchment-100 px-2 py-1 rounded">
                  {lineage.relativePath || lineage.bookId}
                </div>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-5 gap-2">
                {['a', 'b', 'c', 'd', 'e'].map((key) => {
                  const st = lineage.stages[key];
                  const Icon = st.icon;
                  return (
                    <div key={key} className="card p-3 border-l-2 border-parchment-200 flex flex-col gap-2 hover:border-parchment-300 transition-colors">
                      <div className="flex items-start gap-2">
                        <div className={`w-7 h-7 rounded flex items-center justify-center shrink-0 text-xs font-bold`} style={{ background: st.color + '10', color: st.color }}>
                          {key.toUpperCase()}
                        </div>
                        <Icon className="w-3.5 h-3.5 text-ink-400 shrink-0" />
                      </div>
                      <div className="flex items-baseline gap-1">
                        <span className={`text-xs font-bold ${st.available ? 'text-ink-900' : 'text-ink-400'}`}>
                          {st.label}
                        </span>
                        <span className="text-[10px] text-ink-400">{st.short}</span>
                      </div>
                      <div className={`text-[10px] ${st.available ? 'text-ink-600' : 'text-ink-400'}`}>
                        {st.detail}
                      </div>
                      <div className="mt-auto pt-2 border-t border-parchment-100">
                        <button
                          type="button"
                          disabled={!st.available}
                          onClick={() => {
                            const art = typeof st.artifact === 'string' ? st.artifact : JSON.stringify(st.artifact || '');
                            if (art.startsWith('http')) {
                              window.open(art, '_blank');
                            } else if (st.available && art && art !== 'Not extracted yet' && art !== 'Not arranged yet' && art !== 'Not written yet' && art !== 'Not implemented yet' && art !== 'Not validated yet') {
                              setBanner({ type: 'info', text: st.label + ': ' + art });
                            }
                          }}
                          className={`w-full text-xs px-2 py-1.5 rounded border transition-colors disabled:opacity-40 disabled:cursor-not-allowed ${st.available
                            ? 'bg-blue/5 text-blue-700 border-blue/30 hover:bg-blue/10'
                            : 'bg-parchment-50 text-ink-400 border-parchment-200'}`}
                        >
                          {st.available ? 'Open artifact' : 'Not available'}
                        </button>
                      </div>
                    </div>
                  );
                })}
              </div>

              <div className="card p-3 border border-parchment-200 bg-parchment/30">
                <h4 className="text-xs font-semibold text-ink-700 mb-2">Status summary</h4>
                <div className="flex flex-col sm:flex-row gap-3 text-xs">
                  {['a', 'b', 'c', 'd', 'e'].map((key) => {
                    const st = lineage.stages[key];
                    return (
                      <span key={key} className="flex items-center gap-1.5">
                        <span className={`w-1.5 h-1.5 rounded-full ${st.available ? 'bg-emerald-500' : 'bg-parchment-300'}`} />
                        <span className={st.available ? 'text-ink-700' : 'text-ink-400'}>{st.short}</span>
                      </span>
                    );
                  })}
                </div>
                <p className="mt-2 text-[10px] text-ink-500">
                  Filled stages show an artifact the backend has recorded for this source block. Empty stages mean that
                  pipeline stage has not yet produced output for this block. Owner gates (Step 1 accept_toc, Step 5 sign-off)
                  are never auto-accepted.
                </p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
