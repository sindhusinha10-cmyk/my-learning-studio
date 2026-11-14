'use client';

import { useState } from 'react';
import Link from 'next/link';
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
  Layers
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
    progress: 45,
    totalChapters: 28,
    completedChapters: 12,
    status: 'active',
    color: 'gold',
    parts: [
      { number: 1, name: 'Ancient India', chapters: 8 },
      { number: 2, name: 'Medieval India', chapters: 8 },
      { number: 3, name: 'Modern India', chapters: 12 },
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

const PHASES = [
  { id: 0, name: 'Setup & Scaffold', short: 'P0', desc: 'Environment, .forge configs, templates', agent: 'Antigravity Chief' },
  { id: 1, name: 'Source Ingestion', short: 'P1', desc: 'PDFs to Markdown & JSON knowledge', agent: 'Antigravity' },
  { id: 1.5, name: 'Fact Dossier Extraction', short: 'P1.5', desc: 'Atomic historical & legal data points', agent: 'Kilo Code' },
  { id: 2, name: 'Syllabus Taxonomy', short: 'P2', desc: 'Master tree: 39 Chapters, 369 Stations', agent: 'Arena AI Architect' },
  { id: 2.5, name: 'Subaltern & MP Linkage', short: 'P2.5', desc: 'CP&Berar archives & MP judicial footprint', agent: 'Researcher' },
  { id: 3, name: 'Coverage & Gap Matrix', short: 'P3', desc: 'Cross-reference across 4 canonical authorities', agent: 'iCline + Auditor 1' },
  { id: 4, name: 'Visual Planning', short: 'P4', desc: 'SVGs, 16:9 scene plates, 45s exam sketches', agent: 'Cline' },
  { id: 5, name: 'Deep Blueprint Creation', short: 'P5', desc: '4-Pillar Scaffolding (Why, How, Result, Trap)', agent: 'Implementor 1' },
  { id: 6, name: 'Content Authoring', short: 'P6', desc: 'Authoritative prose adhering to Zero-Dash rule', agent: 'Implementor 1' },
  { id: 7, name: 'Visual Production', short: 'P7', desc: 'Static zero-JS SVGs & accessible text twins', agent: 'Cline + Antigravity' },
  { id: 7.5, name: 'Consolidation & Anchors', short: 'P7.5', desc: 'Anchor deep-linking and cross-chapter ties', agent: 'Antigravity Hub' },
  { id: 8, name: 'Depth Enhancement', short: 'P8', desc: 'Editorial depth & statutory mechanisms', agent: 'Implementor 1' },
  { id: 9, name: 'Artistic Refinement', short: 'P9', desc: 'Pacing, calm matte styling, visual hierarchy', agent: 'Auditor 1' },
  { id: 10, name: 'Multi-Stage Validation', short: 'P10', desc: 'Stage I Blueprint + Stage II Factual & CA Audit', agent: 'Auditors 1, 2, 3' },
  { id: 11, name: 'Cross-Volume Consistency', short: 'P11', desc: 'Polity-History-Economy timeline coherence', agent: 'Auditor 2' },
  { id: 12, name: 'Production Build', short: 'P12', desc: 'Compile standalone production HTML books', agent: 'Antigravity' },
  { id: 13, name: 'Live Deployment', short: 'P13', desc: 'Deploy subject portal and API services', agent: 'Chief' },
  { id: 14, name: 'Sovereign Consensus', short: 'P14', desc: 'Definitive 100/100 publication scorecard', agent: 'Chief Auditor' },
  { id: 15, name: 'Continuous CA Engine', short: 'P15', desc: '2020-2026 Supreme Court updates', agent: 'Automated Scanner' },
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
  const [viewMode, setViewMode] = useState<'dashboard' | 'pipeline' | 'hierarchy' | 'agents' | 'comms'>('dashboard');
  const [activeSubject, setActiveSubject] = useState<string>('polity');

  const subject = SUBJECTS.find(s => s.slug === activeSubject) || SUBJECTS[0];
  const activeChapter = CHAPTERS.find(c => c.status === 'in-progress');
  const currentPhase = activeChapter ? PHASES.find(p => p.short === activeChapter.phase) : PHASES[7];
  const completedChapters = CHAPTERS.filter(c => c.status === 'completed').length;
  const inProgressChapters = CHAPTERS.filter(c => c.status === 'in-progress').length;

  return (
    <div className="min-h-screen bg-parchment-50 flex flex-col font-sans">
      {/* TOP NAVIGATION BAR */}
      <header className="bg-white border-b border-parchment-200 sticky top-0 z-50 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-lg bg-navy text-white flex items-center justify-center font-bold text-sm tracking-wide">
              FG
            </div>
            <div>
              <span className="font-bold text-ink-900 text-lg tracking-tight">THE FORGE v4.0</span>
              <span className="text-xs text-ink-500 block">Sovereign Multi-Tier Curriculum Engine</span>
            </div>
          </div>

          {/* VIEW SELECTOR */}
          <nav className="flex items-center gap-1 bg-parchment-100 p-1 rounded-lg border border-parchment-200 text-sm">
            <button
              onClick={() => setViewMode('dashboard')}
              className={cn('px-3 py-1.5 rounded-md font-medium transition-colors', viewMode === 'dashboard' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              Dashboard
            </button>
            <button
              onClick={() => setViewMode('pipeline')}
              className={cn('px-3 py-1.5 rounded-md font-medium transition-colors', viewMode === 'pipeline' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              16-Phase Pipeline
            </button>
            <button
              onClick={() => setViewMode('hierarchy')}
              className={cn('px-3 py-1.5 rounded-md font-medium transition-colors', viewMode === 'hierarchy' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              Hierarchical Blueprint
            </button>
            <button
              onClick={() => setViewMode('agents')}
              className={cn('px-3 py-1.5 rounded-md font-medium transition-colors', viewMode === 'agents' ? 'bg-white text-ink-900 shadow-sm' : 'text-ink-600 hover:text-ink-900')}
            >
              Multi-AI Teams
            </button>
          </nav>

          {/* RIGHT UTILITIES */}
          <div className="flex items-center gap-3">
            <span className="badge badge-success text-xs font-mono">20 Free Models Active</span>
            <a 
              href="http://127.0.0.1:8095/blueprint" 
              target="_blank" 
              rel="noopener noreferrer" 
              className="btn-primary text-xs px-3 py-1.5 flex items-center gap-1.5"
            >
              <span>Live Subject Studio (8095)</span>
              <span>&rarr;</span>
            </a>
          </div>
        </div>
      </header>

      {/* MAIN WORKSPACE CONTENT */}
      <main className="flex-1 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 w-full">
        {/* METRICS ROW */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <StatCard title="Active Curriculum" value="Polity (Paper 2A)" icon="📚" color="blue" />
          <StatCard title="Mapped Stations" value="369 Sub-Atomic Topics" icon="🔬" color="sage" />
          <StatCard title="Completed Chapters" value={`${completedChapters} / ${CHAPTERS.length} Chapters`} icon="✓" color="gold" />
          <StatCard title="Quality Standard" value="100/100 (Zero-Dash Rule)" icon="🛡️" color="sage" />
        </div>

        {/* TAB VIEWS */}
        {viewMode === 'dashboard' && (
          <div className="space-y-8 animate-fade-in">
            {/* SUBJECTS CARDS */}
            <div>
              <div className="flex justify-between items-center mb-4">
                <h2 className="text-xl font-bold text-ink-900">Curriculum Subjects</h2>
                <span className="text-sm text-ink-500">6 Core Disciplines</span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                {SUBJECTS.map((s) => (
                  <div key={s.slug} className={cn('card-hover p-5 border-l-4', s.slug === activeSubject ? 'border-blue bg-blue/5' : 'border-parchment-300')}>
                    <div className="flex justify-between items-start mb-2">
                      <h3 className="font-bold text-ink-900 text-lg">{s.name}</h3>
                      <span className={cn('badge', s.status === 'active' ? 'badge-info' : 'badge-warning')}>{s.status}</span>
                    </div>
                    <p className="text-xs text-ink-500 mb-4">{s.completedChapters} of {s.totalChapters} chapters published</p>
                    <div className="progress-bar mb-4">
                      <div className="progress-fill progress-complete" style={{ width: `${s.progress}%` }} />
                    </div>
                    <div className="flex justify-between items-center pt-3 border-t border-parchment-200 text-xs">
                      <span className="font-semibold text-ink-700">{s.progress}% Done</span>
                      <Link href={`/subject/${s.slug}/blueprints/01b`} className="text-blue font-semibold hover:underline">
                        Open Blueprint Studio &rarr;
                      </Link>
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
                href="http://127.0.0.1:8095/pipeline" 
                target="_blank" 
                rel="noopener noreferrer" 
                className="btn-primary text-xs px-3 py-1.5"
              >
                Inspect Live Control Room &rarr;
              </a>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
              {PHASES.map((p) => (
                <div key={p.id} className="card p-5 border-l-4 border-blue">
                  <div className="flex justify-between items-start mb-2">
                    <span className="badge badge-info text-xs font-mono">{p.short}</span>
                    <span className="text-xs text-ink-500">Agent: <strong>{p.agent}</strong></span>
                  </div>
                  <h3 className="font-bold text-ink-900 text-base mb-1">{p.name}</h3>
                  <p className="text-xs text-ink-600 line-clamp-2">{p.desc}</p>
                </div>
              ))}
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
                  href="http://127.0.0.1:8095/blueprint?chapter=01&level=chapter" 
                  target="_blank" 
                  rel="noopener noreferrer" 
                  className="btn-secondary text-xs px-3 py-1.5"
                >
                  Chapter Visual Plan
                </a>
                <a 
                  href="http://127.0.0.1:8095/blueprint?chapter=01&level=atom" 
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

function StatCard({ title, value, icon, color }: { title: string; value: string; icon: string; color: string }) {
  return (
    <div className="card p-4 flex items-center justify-between">
      <div>
        <p className="text-xs text-ink-500 uppercase tracking-wider font-semibold">{title}</p>
        <p className="text-xl font-bold text-ink-900 mt-1">{value}</p>
      </div>
      <div className={`w-10 h-10 rounded-lg flex items-center justify-center bg-${color}/10 text-${color}`}>
        <span className="text-xl">{icon}</span>
      </div>
    </div>
  );
}
