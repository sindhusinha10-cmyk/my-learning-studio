'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { 
  fetchBackendStats, 
  fetchPipelinePhases, 
  fetchFreeModels, 
  searchPolityKnowledge, 
  BackendStats, 
  PipelinePhase 
} from '@/lib/polityApi';
import { 
  BookOpen, 
  FolderOpen, 
  CheckCircle2, 
  Clock, 
  AlertTriangle,
  Bot,
  GitBranch,
  Zap,
  Settings,
  Plus,
  Search,
  ChevronDown,
  ChevronRight,
  FileText,
  BarChart2,
  Copy,
  MessageSquare,
  Eye,
  Download,
  RefreshCw,
  ChevronLeft,
  LayoutDashboard,
  FileCode,
  Image,
  Copy as CopyIcon,
  Layers,
  Sparkles
} from 'lucide-react';
import { cn } from '@/lib/utils';

interface Subject {
  name: string;
  slug: string;
  progress: number;
  totalChapters: number;
  completedChapters: number;
  status: 'active' | 'planned' | 'completed';
  color: string;
  parts: { number: number; name: string; chapters: number }[];
}

interface Chapter {
  id: string;
  title: string;
  part: string;
  partNumber: number;
  chapterNumber: string;
  status: 'completed' | 'in-progress' | 'queued' | 'blocked';
  phase: string;
  progress: number;
  stations: number;
  tasks: { id: string; title: string; agent: string; status: 'pending' | 'active' | 'review' | 'done'; branch: string }[];
}

const SUBJECTS: Subject[] = [
  {
    name: 'Polity',
    slug: 'polity',
    progress: 74,
    totalChapters: 39,
    completedChapters: 21,
    status: 'active',
    color: 'blue',
    parts: [
      { number: 1, name: 'Constitutional Foundations', chapters: 3 },
      { number: 2, name: 'Constituent Assembly & Features', chapters: 4 },
      { number: 3, name: 'Rights & Principles', chapters: 5 },
      { number: 4, name: 'Union Executive & Legislature', chapters: 4 },
      { number: 5, name: 'State Government', chapters: 3 },
      { number: 6, name: 'Judiciary', chapters: 3 },
      { number: 7, name: 'Federalism & Emergency', chapters: 3 },
      { number: 8, name: 'Local & Tribal Governance', chapters: 2 },
      { number: 9, name: 'Constitutional Bodies', chapters: 4 },
      { number: 10, name: 'Elections & Reforms', chapters: 8 },
    ],
  },
  {
    name: 'History',
    slug: 'history',
    progress: 0,
    totalChapters: 20,
    completedChapters: 0,
    status: 'active',
    color: 'gold',
    parts: [
      { number: 1, name: 'Modern India Rebuild (MH-01 to MH-20, Step 1 Open)', chapters: 20 },
    ],
  },
  {
    name: 'Economy',
    slug: 'economy',
    progress: 28,
    totalChapters: 26,
    completedChapters: 7,
    status: 'active',
    color: 'sage',
    parts: [
      { number: 1, name: 'Macroeconomics & Fiscal Policy', chapters: 10 },
      { number: 2, name: 'Indian Economic Development', chapters: 16 },
    ],
  },
  {
    name: 'Geography',
    slug: 'geography',
    progress: 15,
    totalChapters: 22,
    completedChapters: 3,
    status: 'planned',
    color: 'blue',
    parts: [
      { number: 1, name: 'Physical Geography', chapters: 8 },
      { number: 2, name: 'Geography of India & MP', chapters: 14 },
    ],
  },
  {
    name: 'Science & Tech',
    slug: 'science',
    progress: 5,
    totalChapters: 20,
    completedChapters: 1,
    status: 'planned',
    color: 'crimson',
    parts: [
      { number: 1, name: 'General Science', chapters: 10 },
      { number: 2, name: 'Emerging Technologies', chapters: 10 },
    ],
  },
];

const PHASES_FALLBACK = [
  { id: '0', num: 'P0', name: 'Setup & Scaffold', group: 'Foundation', desc: 'Environment, .forge configs, templates', agent: 'Antigravity Chief', status: 'completed', deliverables: ['configs', 'schemas'] },
  { id: '1', num: 'P1', name: 'Source Ingestion', group: 'Foundation', desc: 'PDFs to Markdown & JSON knowledge', agent: 'Antigravity', status: 'completed', deliverables: ['markdown dossiers', 'sqlite index'] },
  { id: '1.5', num: 'P1.5', name: 'Fact Dossier Extraction', group: 'Foundation', desc: 'Atomic historical & legal data points', agent: 'Kilo Code', status: 'completed', deliverables: ['atomic facts', 'statutory tables'] },
  { id: '2', num: 'P2', name: 'Syllabus Taxonomy', group: 'Foundation', desc: 'Master tree: 39 Chapters, 369 Stations', agent: 'Arena AI Architect', status: 'completed', deliverables: ['syllabus tree', 'station IDs'] },
  { id: '2.5', num: 'P2.5', name: 'Subaltern & MP Linkage', group: 'Foundation', desc: 'CP&Berar archives & MP judicial footprint', agent: 'Researcher', status: 'completed', deliverables: ['MP linkages', 'state judicial footprints'] },
  { id: '3', num: 'P3', name: 'Coverage & Gap Matrix', group: 'Foundation', desc: 'Cross-reference across 4 canonical authorities', agent: 'iCline + Auditor 1', status: 'completed', deliverables: ['coverage matrix', 'gap analysis'] },
  { id: '4', num: 'P4', name: 'Visual Planning', group: 'Micro Synthesis', desc: 'SVGs, 16:9 scene plates, 45s exam sketches', agent: 'Cline', status: 'in-progress', deliverables: ['SVG blueprints', 'scene prompts'] },
  { id: '5', num: 'P5', name: 'Deep Blueprint Creation', group: 'Micro Synthesis', desc: '4-Pillar Scaffolding (Why, How, Result, Trap)', agent: 'Implementor 1', status: 'in-progress', deliverables: ['pedagogy scaffolds', 'exam traps'] },
  { id: '6', num: 'P6', name: 'Content Authoring', group: 'Micro Synthesis', desc: 'Authoritative prose adhering to Zero-Dash rule', agent: 'Implementor 1', status: 'in-progress', deliverables: ['HTML chapters', 'verified copy'] },
  { id: '7', num: 'P7', name: 'Visual Production', group: 'Micro Synthesis', desc: 'Static zero-JS SVGs & accessible text twins', agent: 'Cline + Antigravity', status: 'in-progress', deliverables: ['production SVGs', 'textual twins'] },
  { id: '7.5', num: 'P7.5', name: 'Consolidation & Anchors', group: 'Micro Synthesis', desc: 'Anchor deep-linking and cross-chapter ties', agent: 'Antigravity Hub', status: 'ready', deliverables: ['cross references', 'subtopic anchors'] },
  { id: '8', num: 'P8', name: 'Depth Enhancement', group: 'Micro Synthesis', desc: 'Editorial depth & statutory mechanisms', agent: 'Implementor 1', status: 'ready', deliverables: ['case law citations', 'statutory mechanisms'] },
  { id: '9', num: 'P9', name: 'Artistic Refinement', group: 'Micro Synthesis', desc: 'Pacing, calm matte styling, visual hierarchy', agent: 'Auditor 1', status: 'ready', deliverables: ['matte styling', 'typography audits'] },
  { id: '10', num: 'P10', name: 'Multi-Stage Validation', group: 'Verification', desc: 'Stage I Blueprint + Stage II Factual & CA Audit', agent: 'Auditors 1, 2, 3', status: 'ready', deliverables: ['scorecards', 'patch directives'] },
  { id: '11', num: 'P11', name: 'Cross-Volume Consistency', group: 'Verification', desc: 'Polity-History-Economy timeline coherence', agent: 'Auditor 2', status: 'ready', deliverables: ['timeline sync', 'cross volume alignment'] },
  { id: '12', num: 'P12', name: 'Production Build', group: 'Publication', desc: 'Compile standalone production HTML books', agent: 'Antigravity', status: 'completed', deliverables: ['compiled books', 'reading surfaces'] },
  { id: '13', num: 'P13', name: 'Live Deployment', group: 'Publication', desc: 'Deploy subject portal and API services', agent: 'Chief', status: 'completed', deliverables: ['FastAPI services', 'Next.js portals'] },
  { id: '14', num: 'P14', name: 'Sovereign Consensus', group: 'Publication', desc: 'Definitive 100/100 publication scorecard', agent: 'Chief Auditor', status: 'in-progress', deliverables: ['consensus certificate', 'gate audits'] },
  { id: '15', num: 'P15', name: 'Continuous CA Engine', group: 'Publication', desc: '2020-2026 Supreme Court updates', agent: 'Automated Scanner', status: 'completed', deliverables: ['Assam Accord 2024', 'Electoral Bonds 2024'] },
];

const CHAPTERS: Chapter[] = [
  { id: '01a', title: 'Trading Company (1600 to 1765)', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '01A', status: 'completed', phase: 'P14', progress: 100, stations: 12, tasks: [] },
  { id: '01b', title: 'Parliamentary Control (1765 to 1853)', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '01B', status: 'in-progress', phase: 'P5', progress: 78, stations: 18, tasks: [
    { id: 't1', title: 'Blueprint: Regulating Act 1773', agent: 'implementor1', status: 'done', branch: 'arena/fee670f7-mp' },
    { id: 't2', title: 'Blueprint: Pitt\'s India Act 1784', agent: 'implementor1', status: 'done', branch: 'arena/fee670f7-mp' },
    { id: 't3', title: 'Charter Acts 1793 to 1853', agent: 'kilo', status: 'active', branch: 'arena/fee670f7-mp' },
    { id: 't4', title: 'SVG: 12-Member Mini-Parliament', agent: 'kilo', status: 'active', branch: 'arena/fee670f7-mp' },
    { id: 't5', title: 'Research: Calcutta Supreme Court Clash', agent: 'researcher', status: 'done', branch: 'arena/457a4487-mp' },
  ]},
  { id: '01c', title: 'Crown Rule (1858 to 1947)', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '01C', status: 'in-progress', phase: 'P5', progress: 65, stations: 13, tasks: [] },
  { id: '02', title: 'Making of the Constitution (1946 to 1950)', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '02', status: 'completed', phase: 'P14', progress: 95, stations: 18, tasks: [] },
  { id: '03', title: 'Salient Features of the Constitution', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '03', status: 'in-progress', phase: 'P6', progress: 60, stations: 12, tasks: [] },
  { id: '05', title: 'Union and its Territory (Articles 1 to 4)', part: 'Constituent Assembly & Features', partNumber: 2, chapterNumber: '05', status: 'in-progress', phase: 'P6', progress: 55, stations: 10, tasks: [] },
  { id: '06', title: 'Citizenship (Articles 5 to 11)', part: 'Constituent Assembly & Features', partNumber: 2, chapterNumber: '06', status: 'in-progress', phase: 'P6', progress: 55, stations: 8, tasks: [] },
  { id: '07', title: 'Fundamental Rights (Articles 12 to 35)', part: 'Rights & Principles', partNumber: 3, chapterNumber: '07', status: 'in-progress', phase: 'P6', progress: 62, stations: 24, tasks: [] },
];

export default function Home() {
  const [viewMode, setViewMode] = useState<'dashboard' | 'pipeline' | 'hierarchy' | 'agents' | 'search'>('dashboard');
  const [activeSubject, setActiveSubject] = useState<string>('polity');
  const [backendStats, setBackendStats] = useState<BackendStats | null>(null);
  const [backendConnected, setBackendConnected] = useState<boolean>(false);
  const [pipelinePhases, setPipelinePhases] = useState<PipelinePhase[]>([]);
  const [freeModelsCount, setFreeModelsCount] = useState<number>(20);
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [searchResults, setSearchResults] = useState<any[]>([]);
  const [isSearching, setIsSearching] = useState<boolean>(false);
  const [searchHasExecuted, setSearchHasExecuted] = useState<boolean>(false);
  const [isRefreshing, setIsRefreshing] = useState<boolean>(false);

  const loadBackendData = async () => {
    setIsRefreshing(true);
    try {
      const stats = await fetchBackendStats();
      if (stats) {
        setBackendStats(stats);
        setBackendConnected(true);
      } else {
        setBackendConnected(false);
      }
      const pipe = await fetchPipelinePhases();
      if (pipe && pipe.phases) {
        setPipelinePhases(pipe.phases);
      }
      const models = await fetchFreeModels();
      if (models && models.total_free_models) {
        setFreeModelsCount(models.total_free_models);
      }
    } catch (err) {
      setBackendConnected(false);
    } finally {
      setIsRefreshing(false);
    }
  };

  useEffect(() => {
    loadBackendData();
    const interval = setInterval(loadBackendData, 15000);
    return () => clearInterval(interval);
  }, []);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!searchQuery.trim()) return;
    setIsSearching(true);
    setSearchHasExecuted(true);
    const data = await searchPolityKnowledge(searchQuery);
    setSearchResults(data.results || []);
    setIsSearching(false);
  };

  const subject = SUBJECTS.find(s => s.slug === activeSubject) || SUBJECTS[0];
  const activeChapter = CHAPTERS.find(c => c.status === 'in-progress');
  const completedChapters = CHAPTERS.filter(c => c.status === 'completed').length;

  const displayPhases = pipelinePhases.length > 0 ? pipelinePhases : PHASES_FALLBACK;

  return (
    <div className="min-h-screen bg-parchment-50 flex flex-col font-sans">
      {/* SECONDARY VIEW CONTROL STRIP */}
      <div className="bg-white border-b border-parchment-200 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3 flex flex-wrap items-center justify-between gap-3">
          {/* VIEW SELECTOR */}
          <nav className="flex items-center gap-1 bg-parchment-100 p-1 rounded-lg border border-parchment-200 text-xs">
            <button
              onClick={() => setViewMode('dashboard')}
              className={cn('px-3 py-1.5 rounded-md font-semibold transition-colors', viewMode === 'dashboard' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              Dashboard
            </button>
            <button
              onClick={() => setViewMode('pipeline')}
              className={cn('px-3 py-1.5 rounded-md font-semibold transition-colors', viewMode === 'pipeline' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              16-Phase Pipeline
            </button>
            <button
              onClick={() => setViewMode('search')}
              className={cn('px-3 py-1.5 rounded-md font-semibold transition-colors flex items-center gap-1.5', viewMode === 'search' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              <Search className="w-3.5 h-3.5" />
              <span>RAG Search</span>
            </button>
            <button
              onClick={() => setViewMode('hierarchy')}
              className={cn('px-3 py-1.5 rounded-md font-semibold transition-colors', viewMode === 'hierarchy' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              Hierarchical Blueprint
            </button>
            <button
              onClick={() => setViewMode('agents')}
              className={cn('px-3 py-1.5 rounded-md font-semibold transition-colors', viewMode === 'agents' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              Multi-AI Teams
            </button>
          </nav>

          {/* RIGHT UTILITIES */}
          <div className="flex items-center gap-3">
            <button 
              onClick={loadBackendData}
              title="Refresh connection to FastAPI port 8095"
              className="flex items-center gap-2 px-2.5 py-1 rounded-full bg-slate-100 hover:bg-slate-200 border border-slate-200 text-xs shadow-inner transition-colors"
            >
              <span className={cn("w-2 h-2 rounded-full", backendConnected ? "bg-emerald-500 animate-pulse" : "bg-amber-500")} />
              <span className="font-mono font-medium text-ink-700">
                {backendConnected ? "FastAPI 8095: Connected" : "FastAPI 8095: Reconnecting"}
              </span>
              <RefreshCw className={cn("w-3 h-3 text-ink-500", isRefreshing && "animate-spin")} />
            </button>
            <span className="badge badge-success text-xs font-mono">{freeModelsCount} Free Models</span>
          </div>
        </div>
      </div>

      {/* MAIN WORKSPACE CONTENT */}
      <main className="flex-1 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 w-full">
        {/* LIVE MODERN HISTORY EVIDENCE BANNER */}
        <div className="mb-6 p-4 rounded-xl bg-amber-50 border border-amber-200 flex flex-wrap items-center justify-between gap-3">
          <div className="text-xs text-amber-950">
            <p className="font-bold mb-1">You are on the generic multi-subject dashboard, not the Modern History workbench.</p>
            <p>
              <span className="font-bold">Modern History Rebuild (STEP_1_OPEN, 0/20 independently accepted):</span> open the dedicated route for live 25-PDF source coverage, the `MH-01..20` Step 1-3 matrix, the candidate skeleton and 5-lane status. The percentage bars below are legacy registry figures, not current acceptance records.
            </p>
          </div>
          <div className="flex items-center gap-2">
            <Link
              href="/subject/history/modern"
              className="px-3 py-1.5 rounded-lg bg-ink-900 text-white text-xs font-semibold hover:bg-ink-800"
            >
              Open Live Modern History Evidence
            </Link>
            <Link
              href="/owner"
              className="px-3 py-1.5 rounded-lg bg-white border border-amber-300 text-amber-950 text-xs font-semibold hover:bg-amber-100"
            >
              Owner Fleet Console
            </Link>
          </div>
        </div>

        {/* METRICS ROW */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <StatCard 
            title="Active Curriculum" 
            value={backendStats ? `${backendStats.chapters} Chapters Cataloged` : "Polity (Paper 2A)"} 
            subtitle="Canonical bare act coverage"
            icon="📚" 
            color="blue" 
          />
          <StatCard 
            title="Mapped Stations" 
            value={backendStats ? `${backendStats.subtopics} Subtopics Live` : "369 Sub-Atomic Topics"} 
            subtitle="Full pedagogical blueprint"
            icon="🔬" 
            color="sage" 
          />
          <StatCard 
            title="Evidence Vault" 
            value={backendStats ? `${backendStats.pdfs_count} PDFs / ${backendStats.research_docs_count} Vaults` : `${completedChapters} / ${CHAPTERS.length} Chapters`} 
            subtitle="Canonical reference library"
            icon="✓" 
            color="gold" 
          />
          <StatCard 
            title="Backend Pipeline" 
            value={backendConnected ? "Live Connected (8095)" : "Zero-Dash Compliant"} 
            subtitle="Reverse proxy active on /api/polity"
            icon="🛡️" 
            color="sage" 
          />
        </div>

        {/* SEARCH BAR WIDGET (Always visible or in Search view) */}
        <div className="card p-5 mb-8 border-l-4 border-blue bg-white shadow-sm">
          <form onSubmit={handleSearch} className="flex flex-col sm:flex-row gap-3">
            <div className="relative flex-1">
              <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-ink-400" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search Polity Knowledge RAG (e.g., Preamble, Assam Accord, Article 21, Basic Structure)..."
                className="w-full pl-10 pr-4 py-2.5 rounded-lg border border-parchment-300 text-sm focus:outline-none focus:ring-2 focus:ring-blue/50 text-ink-900 bg-parchment-50/50"
              />
            </div>
            <button
              type="submit"
              disabled={isSearching}
              className="btn-primary text-xs px-5 py-2.5 flex items-center justify-center gap-2 whitespace-nowrap"
            >
              {isSearching ? (
                <>
                  <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                  <span>Searching FastAPI RAG...</span>
                </>
              ) : (
                <>
                  <Sparkles className="w-3.5 h-3.5" />
                  <span>Search Knowledge Base</span>
                </>
              )}
            </button>
          </form>

          {/* REAL TIME SEARCH RESULTS */}
          {searchHasExecuted && (
            <div className="mt-5 pt-5 border-t border-parchment-200">
              <div className="flex justify-between items-center mb-3">
                <span className="text-xs font-semibold text-ink-700">
                  Search Results for &ldquo;{searchQuery}&rdquo;: {searchResults.length} matching passages found
                </span>
                <span className="text-xs text-ink-500">FastAPI Vector RAG Engine</span>
              </div>

              {searchResults.length === 0 ? (
                <div className="p-4 rounded-lg bg-parchment-100 text-center text-xs text-ink-600">
                  No direct vector matches found for this query in the current indexed chapters. Try terms like &ldquo;Preamble&rdquo;, &ldquo;Citizenship&rdquo;, &ldquo;Assam Accord&rdquo;, or &ldquo;Article 14&rdquo;.
                </div>
              ) : (
                <div className="space-y-3 max-h-96 overflow-y-auto pr-1">
                  {searchResults.map((item, idx) => (
                    <div key={idx} className="p-3.5 rounded-lg bg-parchment-100/70 border border-parchment-200 text-xs">
                      <div className="flex justify-between items-center mb-1.5">
                        <span className="font-semibold text-ink-900">{item.title || item.chapter || `Result ${idx + 1}`}</span>
                        {item.score && (
                          <span className="badge badge-success text-[10px]">Match: {(item.score * 100).toFixed(0)}%</span>
                        )}
                      </div>
                      <p className="text-ink-700 line-clamp-3 leading-relaxed mb-2 font-serif">
                        {item.chunk || item.content || item.text || JSON.stringify(item)}
                      </p>
                      <div className="flex justify-end gap-2">
                        {item.url ? (
                          <a 
                            href={item.url} 
                            target="_blank" 
                            rel="noopener noreferrer" 
                            className="text-blue font-semibold hover:underline flex items-center gap-1"
                          >
                            <span>Read Section in Book</span>
                            <span>&rarr;</span>
                          </a>
                        ) : (
                          <a 
                            href="/polity-book/read.html" 
                            target="_blank" 
                            rel="noopener noreferrer" 
                            className="text-blue font-semibold hover:underline flex items-center gap-1"
                          >
                            <span>Open Book Reader</span>
                            <span>&rarr;</span>
                          </a>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>

        {/* TAB VIEWS */}
        {viewMode === 'dashboard' && (
          <div className="space-y-8 animate-fade-in">
            {/* SUBJECTS CARDS */}
            <div>
              <div className="flex justify-between items-center mb-4">
                <h2 className="text-xl font-bold text-ink-900">Curriculum Subjects</h2>
                <span className="text-xs text-ink-500">Legacy registry figures, not acceptance records</span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                {SUBJECTS.map((s) => (
                  <div key={s.slug} className={cn('card-hover p-5 border-l-4', s.slug === activeSubject ? 'border-blue bg-blue/5' : 'border-parchment-300')}>
                    <div className="flex justify-between items-start mb-2">
                      <h3 className="font-bold text-ink-900 text-lg">{s.name}</h3>
                      <span className={cn('badge', s.status === 'active' ? 'badge-info' : 'badge-warning')}>{s.status}</span>
                    </div>
                    <p className="text-xs text-ink-500 mb-4">Legacy registry: {s.completedChapters} of {s.totalChapters} marked</p>
                    <div className="progress-bar mb-4">
                      <div className="progress-fill progress-complete" style={{ width: `${s.progress}%` }} />
                    </div>
                    <div className="flex justify-between items-center pt-3 border-t border-parchment-200 text-xs">
                      <span className="font-semibold text-ink-700">{s.progress}% Done</span>
                      <div className="flex items-center gap-3">
                        <Link href={`/subject/${s.slug}`} className="text-blue font-semibold hover:underline">
                          View Details &rarr;
                        </Link>
                        <a 
                          href="/fastapi/blueprint" 
                          target="_blank" 
                          rel="noopener noreferrer" 
                          className="text-ink-600 hover:text-ink-900 text-xs"
                        >
                          Studio &rarr;
                        </a>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* ACTIVE REPO TASKS & GSD QUEUE */}
            <div className="card p-6">
              <div className="flex justify-between items-center mb-4">
                <div>
                  <h3 className="text-lg font-bold text-ink-900">Active GSD Chapter Tasks: Chapter 01B</h3>
                  <p className="text-sm text-ink-500">Continuous execution by Arena &amp; Local IDE Agents</p>
                </div>
                <span className="badge badge-info">Branch: arena/fee670f7-mp</span>
              </div>
              <div className="divide-y divide-parchment-200">
                {CHAPTERS[1].tasks.map((t) => (
                  <div key={t.id} className="py-3 flex items-center justify-between gap-4">
                    <div className="flex items-center gap-3">
                      <span className={cn('badge', t.status === 'done' ? 'badge-success' : t.status === 'active' ? 'badge-info' : 'badge-warning')}>
                        {t.status}
                      </span>
                      <span className="font-medium text-ink-800">{t.title}</span>
                    </div>
                    <div className="flex items-center gap-4 text-xs text-ink-500">
                      <span>Owner: <strong className="text-ink-700">{t.agent}</strong></span>
                      <code className="bg-parchment-100 px-2 py-0.5 rounded">{t.branch}</code>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {viewMode === 'pipeline' && (
          <div className="space-y-6 animate-fade-in">
            <div className="flex justify-between items-center">
              <div>
                <h2 className="text-2xl font-bold text-ink-900">THE FORGE v4.0 16-Phase Assembly Line</h2>
                <p className="text-sm text-ink-600 mt-1">Dual-tier cyclic pipeline: Foundation (P0-P3), Micro Synthesis (P4-P10 per sub-atomic topic), Continuous CA (P15)</p>
              </div>
              <a 
                href="/fastapi/pipeline" 
                target="_blank" 
                rel="noopener noreferrer" 
                className="btn-primary text-xs px-3 py-1.5"
              >
                Inspect Live Control Room &rarr;
              </a>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
              {displayPhases.map((p: any) => (
                <div key={p.id} className="card p-5 border-l-4 border-blue flex flex-col justify-between">
                  <div>
                    <div className="flex justify-between items-start mb-2">
                      <span className="badge badge-info text-xs font-mono">{p.num || p.short}</span>
                      <span className={cn(
                        "badge text-[10px]",
                        p.status === 'completed' || p.status === 'done' ? 'badge-success' :
                        p.status === 'in-progress' || p.status === 'active' ? 'badge-info' :
                        'badge-warning'
                      )}>
                        {p.status || 'active'}
                      </span>
                    </div>
                    <h3 className="font-bold text-ink-900 text-base mb-1">{p.name}</h3>
                    <p className="text-xs text-ink-600 mb-3 line-clamp-2">{p.desc}</p>
                    
                    {p.deliverables && p.deliverables.length > 0 && (
                      <div className="flex flex-wrap gap-1 mb-3">
                        {p.deliverables.map((d: string, dIdx: number) => (
                          <span key={dIdx} className="bg-parchment-200/80 text-ink-700 text-[10px] px-1.5 py-0.5 rounded">
                            {d}
                          </span>
                        ))}
                      </div>
                    )}
                  </div>

                  <div className="pt-2 border-t border-parchment-200 flex justify-between items-center text-xs text-ink-500">
                    <span>Agent: <strong className="text-ink-700">{p.responsible || p.agent}</strong></span>
                    <span className="text-[11px] font-mono text-ink-400">{p.group || 'Synthesis'}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {viewMode === 'search' && (
          <div className="space-y-6 animate-fade-in">
            <div>
              <h2 className="text-2xl font-bold text-ink-900">Knowledge RAG &amp; Bare Act Search</h2>
              <p className="text-sm text-ink-600 mt-1">
                Real-time query engine connected to the FastAPI SQLite vector index and indexed bare acts.
              </p>
            </div>
            
            <div className="card p-6 bg-parchment-100/50">
              <h3 className="text-sm font-bold text-ink-900 mb-2">Suggested Constitutional Research Queries:</h3>
              <div className="flex flex-wrap gap-2 text-xs">
                {['Assam Accord Section 6A', 'Preamble Single Citizenship', 'Article 21 Procedure Established by Law', 'Kesavananda Bharati Basic Structure', 'Governor Discretionary Powers', 'Electoral Bonds Strike Down'].map((q) => (
                  <button
                    key={q}
                    onClick={() => {
                      setSearchQuery(q);
                    }}
                    className="px-2.5 py-1 rounded bg-white hover:bg-parchment-200 border border-parchment-300 text-ink-700 font-medium transition-colors"
                  >
                    {q}
                  </button>
                ))}
              </div>
            </div>
          </div>
        )}

        {viewMode === 'hierarchy' && (
          <div className="space-y-6 animate-fade-in">
            <div className="flex justify-between items-center">
              <div>
                <h2 className="text-2xl font-bold text-ink-900">Hierarchical Coverage &amp; Multi-Level Visual Planning</h2>
                <p className="text-sm text-ink-600 mt-1">Syllabus breakdown from Chapter down to Sub-Atomic Topics with dedicated SVG and image plans at each level</p>
              </div>
              <div className="flex gap-2">
                <a 
                  href="/fastapi/blueprint?chapter=01&level=chapter" 
                  target="_blank" 
                  rel="noopener noreferrer" 
                  className="btn-secondary text-xs px-3 py-1.5"
                >
                  Chapter Visual Plan
                </a>
                <a 
                  href="/fastapi/blueprint?chapter=01&level=atom" 
                  target="_blank" 
                  rel="noopener noreferrer" 
                  className="btn-primary text-xs px-3 py-1.5"
                >
                  Sub-Atomic Live Page
                </a>
              </div>
            </div>

            {/* HIERARCHICAL LEVEL CARDS */}
            <div className="grid grid-cols-1 lg:grid-cols-4 gap-4">
              <div className="card p-5 border-t-4 border-navy">
                <span className="badge badge-info text-xs mb-2">Level 1</span>
                <h3 className="font-bold text-ink-900 text-base mb-2">Chapter Level</h3>
                <p className="text-xs text-ink-600 mb-3">Chapter Scope &amp; One-Sentence Thesis.</p>
                <div className="bg-parchment-100 p-2.5 rounded text-xs space-y-1 mb-3">
                  <div><strong>SVG Plan:</strong> Master Timeline &amp; Mindmap (1200x600)</div>
                  <div><strong>Image Plan:</strong> 16:9 Era Hero Scene Plate</div>
                </div>
                <span className="text-xs text-ink-500">39 Constitutional Chapters</span>
              </div>

              <div className="card p-5 border-t-4 border-blue">
                <span className="badge badge-info text-xs mb-2">Level 2</span>
                <h3 className="font-bold text-ink-900 text-base mb-2">Topic Level</h3>
                <p className="text-xs text-ink-600 mb-3">Pedagogical progression and statutory milestones.</p>
                <div className="bg-parchment-100 p-2.5 rounded text-xs space-y-1 mb-3">
                  <div><strong>SVG Plan:</strong> Comparative Matrix / Dual Stepper</div>
                  <div><strong>Image Plan:</strong> Historical Setting Scene Plate</div>
                </div>
                <span className="text-xs text-ink-500">120 Major Thematic Modules</span>
              </div>

              <div className="card p-5 border-t-4 border-gold">
                <span className="badge badge-warning text-xs mb-2">Level 3</span>
                <h3 className="font-bold text-ink-900 text-base mb-2">Subtopic Level</h3>
                <p className="text-xs text-ink-600 mb-3">4-Pillar Pedagogical Scaffolding &amp; rules.</p>
                <div className="bg-parchment-100 p-2.5 rounded text-xs space-y-1 mb-3">
                  <div><strong>SVG Plan:</strong> Statutory Mechanism Tree</div>
                  <div><strong>Image Plan:</strong> Infographic Asset Card</div>
                </div>
                <span className="text-xs text-ink-500">240 Granular Subtopics</span>
              </div>

              <div className="card p-5 border-t-4 border-sage">
                <span className="badge badge-success text-xs mb-2">Level 4</span>
                <h3 className="font-bold text-ink-900 text-base mb-2">Sub-Atomic Live Page</h3>
                <p className="text-xs text-ink-600 mb-3">Book Section Headings (H1-H4) &amp; full prose.</p>
                <div className="bg-parchment-100 p-2.5 rounded text-xs space-y-1 mb-3">
                  <div><strong>SVG Render:</strong> Static Vector + Screen-Reader Twin</div>
                  <div><strong>Exams:</strong> 3/5/11-Marker Model Answers</div>
                </div>
                <span className="text-xs text-ink-500">369 Sub-Atomic Stations</span>
              </div>
            </div>
          </div>
        )}

        {viewMode === 'agents' && (
          <div className="space-y-6 animate-fade-in">
            <h2 className="text-2xl font-bold text-ink-900">Multi-AI Collaboration Architecture</h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
              <div className="card p-5">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="font-bold text-ink-900">Antigravity Chief</h3>
                  <span className="badge badge-success">Local Orchestrator</span>
                </div>
                <p className="text-xs text-ink-600">Central Git synchronization hub, server runner, and layout assembler.</p>
              </div>
              <div className="card p-5">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="font-bold text-ink-900">Kilo / Kilocode</h3>
                  <span className="badge badge-info">Local IDE Agent</span>
                </div>
                <p className="text-xs text-ink-600">Fact extraction, bare act verification, and vector diagram production.</p>
              </div>
              <div className="card p-5">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="font-bold text-ink-900">Cline / iCline</h3>
                  <span className="badge badge-info">Local IDE Agent</span>
                </div>
                <p className="text-xs text-ink-600">Visual scaffolding, SVG geometric twins, and scene prompt formulation.</p>
              </div>
              <div className="card p-5">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="font-bold text-ink-900">Arena Implementor 1</h3>
                  <span className="badge badge-info">Remote Branch Agent</span>
                </div>
                <p className="text-xs text-ink-600">Production textbook authoring and chapter consolidation.</p>
              </div>
              <div className="card p-5">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="font-bold text-ink-900">Arena Chief Auditor</h3>
                  <span className="badge badge-warning">Forensic Auditor</span>
                </div>
                <p className="text-xs text-ink-600">Forensic 100/100 scorecards, CAD citation audits, zero-dash compliance.</p>
              </div>
              <div className="card p-5">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="font-bold text-ink-900">Free AI Router</h3>
                  <span className="badge badge-success">Zero-Cost Fallback</span>
                </div>
                <p className="text-xs text-ink-600">Automatic task-based routing to Gemini 2.0 Flash, Gemini 1.5, and Cohere North.</p>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

function StatCard({ title, value, subtitle, icon, color }: { title: string; value: string; subtitle?: string; icon: string; color: string }) {
  return (
    <div className="card p-4 flex flex-col justify-between">
      <div className="flex items-center justify-between mb-2">
        <p className="text-xs text-ink-500 uppercase tracking-wider font-semibold">{title}</p>
        <div className={`w-8 h-8 rounded-lg flex items-center justify-center bg-${color}/10 text-${color}`}>
          <span className="text-lg">{icon}</span>
        </div>
      </div>
      <div>
        <p className="text-xl font-bold text-ink-900">{value}</p>
        {subtitle && <p className="text-[11px] text-ink-500 mt-0.5">{subtitle}</p>}
      </div>
    </div>
  );
}
