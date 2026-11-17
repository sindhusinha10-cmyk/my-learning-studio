'use client';

import { useParams } from 'next/navigation';
import Link from 'next/link';
import { 
  ChevronLeft, 
  FileText, 
  Edit, 
  Download,
  Copy,
  CheckCircle2,
  Clock,
  AlertTriangle,
  FileCode,
  Image,
  MessageSquare,
  Zap,
  Plus,
  Minus,
  ArrowUp,
  ArrowDown,
  GripVertical,
  ChevronRight,
  ChevronDown,
  Eye,
  Search,
  Filter,
  Layers,
  GitBranch,
  Zap as ZapIcon,
  BookOpen,
  LayoutDashboard,
  FolderOpen,
  BarChart2,
  Settings,
  Copy as CopyIcon
} from 'lucide-react';
import { useState, useEffect } from 'react';
import { cn } from '@/lib/utils';
import { 
  fetchBackendStats, 
  fetchPipelinePhases, 
  BackendStats, 
  PipelinePhase 
} from '@/lib/polityApi';

interface SubjectDetailProps {
  subjectSlug: string;
}

const SUBJECTS: Record<string, any> = {
  polity: { 
    name: 'Polity', 
    progress: 67, 
    totalChapters: 32, 
    completedChapters: 21, 
    status: 'active', 
    color: 'blue',
    parts: [
      { number: 1, name: 'Constitutional History', chapters: 3 },
      { number: 2, name: 'Constituent Assembly', chapters: 4 },
      { number: 3, name: 'Citizenship & Territory', chapters: 3 },
      { number: 4, name: 'Rights & Principles', chapters: 5 },
      { number: 5, name: 'System & Executive', chapters: 4 },
      { number: 6, name: 'Judiciary', chapters: 3 },
      { number: 7, name: 'Federalism & Emergency', chapters: 3 },
      { number: 8, name: 'Local & Tribal Governance', chapters: 2 },
      { number: 9, name: 'Constitutional Bodies', chapters: 2 },
      { number: 10, name: 'Elections & Labs', chapters: 3 },
    ]
  },
  history: { name: 'History', progress: 45, totalChapters: 28, completedChapters: 12, status: 'active', color: 'gold', parts: [] },
  economy: { name: 'Economy', progress: 23, totalChapters: 26, completedChapters: 6, status: 'active', color: 'sage', parts: [] },
  geography: { name: 'Geography', progress: 15, totalChapters: 22, completedChapters: 3, status: 'planned', color: 'blue', parts: [] },
  english: { name: 'English', progress: 5, totalChapters: 18, completedChapters: 1, status: 'planned', color: 'crimson', parts: [] },
  science: { name: 'Science', progress: 0, totalChapters: 20, completedChapters: 0, status: 'planned', color: 'sage', parts: [] },
};

const CHAPTERS: Record<string, any[]> = {
  polity: [
    { id: '01a', title: 'Trading Company (1600-1765)', part: 'Constitutional History', partNumber: 1, chapterNumber: '01A', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
    { id: '01b', title: 'Parliamentary Control (1765-1853)', part: 'Constitutional History', partNumber: 1, chapterNumber: '01B', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
    { id: '01c', title: 'Crown Rule (1858-1947)', part: 'Constitutional History', partNumber: 1, chapterNumber: '01C', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
    { id: '02', title: 'Making of Constitution', part: 'Constituent Assembly', partNumber: 2, chapterNumber: '02', status: 'in-progress', phase: 'P5', progress: 40, tasks: [] },
  ],
  history: [
    { id: '1857-revolt-mp-key-leaders', title: '1857 Revolt in MP: Key Leaders', part: 'Madhya Pradesh Freedom Struggle', partNumber: 1, chapterNumber: 'H26', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
    { id: '1858-proclamation-impact', title: '1858 Queen Victoria Proclamation Impact', part: 'Crown Rule & Modern History', partNumber: 1, chapterNumber: 'H17', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
  ],
  economy: [
    { id: 'wpi-vs-cpi-inflation-types', title: 'WPI vs CPI: Types of Inflation', part: 'Macroeconomics & Pricing', partNumber: 1, chapterNumber: 'E03', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
    { id: 'rbi-repo-crr-slr-tools', title: 'RBI Monetary Tools (Repo, CRR, SLR)', part: 'Banking & Financial Sector', partNumber: 1, chapterNumber: 'E04', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
  ],
  geography: [
    { id: 'malwa-bundelkhand-physiography', title: 'Physiography: Malwa & Bundelkhand', part: 'Physical Geography of MP', partNumber: 1, chapterNumber: 'G01', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
    { id: 'narmada-son-satpura-physiography', title: 'Narmada-Son Valley & Satpura Range', part: 'Physical Geography of MP', partNumber: 1, chapterNumber: 'G02', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
  ],
  english: [
    { id: 'active-passive-voice', title: 'Active and Passive Voice in Governance', part: 'Official Correspondence', partNumber: 1, chapterNumber: 'L01', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
    { id: 'precise-rules', title: 'Official Voice & Precis Writing Rules', part: 'Administrative English', partNumber: 1, chapterNumber: 'L02', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
  ],
};

const PHASES = [
  { id: 0, name: 'Setup', short: 'P0' },
  { id: 1, name: 'Source Ingestion', short: 'P1' },
  { id: 1.5, name: 'Source Validation', short: 'P1.5' },
  { id: 2, name: 'Syllabus Construction', short: 'P2' },
  { id: 2.5, name: 'Syllabus Reconciliation', short: 'P2.5' },
  { id: 3, name: 'Coverage Analysis', short: 'P3' },
  { id: 4, name: 'Visual Planning', short: 'P4' },
  { id: 5, name: 'Blueprint Creation', short: 'P5' },
  { id: 6, name: 'Content Authoring', short: 'P6' },
  { id: 7, name: 'Visual Production', short: 'P7' },
  { id: 7.5, name: 'Content Consolidation', short: 'P7.5' },
  { id: 8, name: 'Depth Enhancement', short: 'P8' },
  { id: 9, name: 'Artistic Refinement', short: 'P9' },
  { id: 10, name: 'Validation', short: 'P10' },
  { id: 10.5, name: 'Regression Testing', short: 'P10.5' },
  { id: 11, name: 'Cross-Chapter Consistency', short: 'P11' },
  { id: 12, name: 'Accessibility + Print', short: 'P12' },
  { id: 13, name: 'Final Assembly', short: 'P13' },
  { id: 14, name: 'Deployment', short: 'P14' },
  { id: 15, name: 'User Feedback Loop', short: 'P15' },
  { id: 16, name: 'Quality Benchmarking', short: 'P16' },
];

export default function SubjectDetail({ subjectSlug }: SubjectDetailProps) {
  const params = useParams();
  const subject = SUBJECTS[subjectSlug];
  const chapters = CHAPTERS[subjectSlug] || [];
  
  if (!subject) return null;
  
  const [viewMode, setViewMode] = useState<'overview' | 'pipeline' | 'blueprints' | 'chapters' | 'assets' | 'comms' | 'hierarchy'>('overview');
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [backendStats, setBackendStats] = useState<BackendStats | null>(null);
  const [backendConnected, setBackendConnected] = useState<boolean>(false);
  const [pipelinePhases, setPipelinePhases] = useState<PipelinePhase[]>([]);

  useEffect(() => {
    if (subjectSlug === 'polity') {
      let isMounted = true;
      const loadPolityBackend = async () => {
        try {
          const stats = await fetchBackendStats();
          if (stats && isMounted) {
            setBackendStats(stats);
            setBackendConnected(true);
          }
          const pipe = await fetchPipelinePhases();
          if (pipe && pipe.phases && isMounted) {
            setPipelinePhases(pipe.phases);
          }
        } catch {
          if (isMounted) setBackendConnected(false);
        }
      };
      loadPolityBackend();
      const interval = setInterval(loadPolityBackend, 15000);
      return () => {
        isMounted = false;
        clearInterval(interval);
      };
    }
  }, [subjectSlug]);
  
  const chaptersByPart = groupChaptersByPart(chapters);
  const completedChapters = chapters.filter(c => c.status === 'completed').length;
  const inProgressChapters = chapters.filter(c => c.status === 'in-progress').length;
  const queuedChapters = chapters.filter(c => c.status === 'queued').length;

  const getStatusConfig = (status: string) => {
    switch (status) {
      case 'completed': return { icon: '✓', color: 'bg-sage', text: 'Completed', phaseColor: 'phase-complete' };
      case 'in-progress': return { icon: '⏳', color: 'bg-blue', text: 'In Progress', phaseColor: 'phase-active' };
      case 'queued': return { icon: '⏱', color: 'bg-parchment-300', text: 'Queued', phaseColor: 'phase-pending' };
      case 'blocked': return { icon: '⚠', color: 'bg-crimson', text: 'Blocked', phaseColor: 'phase-pending' };
      default: return { icon: '⏱', color: 'bg-parchment-300', text: status, phaseColor: 'phase-pending' };
    }
  };

  const getTaskStatusConfig = (status: string) => {
    switch (status) {
      case 'done': return { color: 'bg-sage text-sage', text: 'Done' };
      case 'active': return { color: 'bg-blue text-blue', text: 'Active' };
      case 'pending': return { color: 'bg-parchment-300 text-ink-500', text: 'Pending' };
      case 'review': return { color: 'bg-gold text-gold', text: 'Review' };
      default: return { color: 'bg-parchment-300 text-ink-500', text: status };
    }
  };

  return (
    <div className="min-h-screen bg-parchment-50 flex">
      {/* Sidebar */}
      <aside className={`fixed inset-y-0 left-0 z-40 w-64 bg-white border-r border-parchment-200 transition-all duration-300 flex flex-col ${sidebarOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'}`}>
        <div className="p-4 border-b border-parchment-200 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2">
            <LayoutDashboard className="w-5 h-5 text-ink-500" />
            <span className="font-semibold text-ink-900">THE FORGE</span>
          </Link>
          <button 
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="lg:hidden p-2 rounded hover:bg-parchment-100"
            aria-label="Toggle sidebar"
          >
            <ChevronLeft className="w-5 h-5" />
          </button>
        </div>
        
        <nav className="flex-1 p-3 space-y-1 overflow-y-auto">
          <div className="px-2 py-1 text-xs font-semibold text-ink-500 uppercase tracking-wider">Subjects</div>
          {Object.entries(SUBJECTS).map(([slug, subj]) => (
            <Link
              key={slug}
              href={`/subject/${slug}`}
              className={cn(
                'sidebar-link',
                subjectSlug === slug && 'sidebar-link-active'
              )}
            >
              <div className={`w-2 h-2 rounded-full bg-${subj.color}`} />
              <span className="truncate">{subj.name}</span>
              <span className={`ml-auto text-xs font-medium text-${subj.color}`}>
                {subj.progress}%
              </span>
            </Link>
          ))}
          
          <div className="pt-4 px-2 py-1 text-xs font-semibold text-ink-500 uppercase tracking-wider">{subject.name} Sections</div>
          <Link href={`/subject/${subjectSlug}`} className={cn('sidebar-link', viewMode === 'overview' && 'sidebar-link-active')} onClick={() => setViewMode('overview')}>
            <LayoutDashboard className="w-5 h-5" />
            <span>Overview</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/pipeline`} className={cn('sidebar-link', viewMode === 'pipeline' && 'sidebar-link-active')} onClick={() => setViewMode('pipeline')}>
            <GitBranch className="w-5 h-5" />
            <span>Pipeline</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/blueprints`} className={cn('sidebar-link', viewMode === 'blueprints' && 'sidebar-link-active')} onClick={() => setViewMode('blueprints')}>
            <FileText className="w-5 h-5" />
            <span>Blueprints</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/chapters`} className={cn('sidebar-link', viewMode === 'chapters' && 'sidebar-link-active')} onClick={() => setViewMode('chapters')}>
            <FolderOpen className="w-5 h-5" />
            <span>Chapters</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/hierarchy`} className={cn('sidebar-link', viewMode === 'hierarchy' && 'sidebar-link-active')} onClick={() => setViewMode('hierarchy')}>
            <Layers className="w-5 h-5" />
            <span>Hierarchy</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/assets`} className={cn('sidebar-link', viewMode === 'assets' && 'sidebar-link-active')} onClick={() => setViewMode('assets')}>
            <BarChart2 className="w-5 h-5" />
            <span>Assets</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/comms`} className={cn('sidebar-link', viewMode === 'comms' && 'sidebar-link-active')} onClick={() => setViewMode('comms')}>
            <MessageSquare className="w-5 h-5" />
            <span>Comms</span>
          </Link>
        </nav>
        
        <div className="p-3 border-t border-parchment-200">
          <div className="flex items-center gap-2 text-xs text-ink-500">
            <span className="w-2 h-2 rounded-full bg-sage" />
            <span>Zero-Dash Compliant</span>
          </div>
        </div>
      </aside>

      {/* Mobile sidebar overlay */}
      {!sidebarOpen && (
        <div 
          className="fixed inset-0 z-30 bg-black/20 lg:hidden"
          onClick={() => setSidebarOpen(true)}
          aria-hidden="true"
        />
      )}

      {/* Main Content */}
      <main className={`flex-1 lg:ml-64 min-h-screen ${sidebarOpen ? 'lg:ml-64' : 'lg:ml-0'}`}>
        {/* Top Bar */}
        <header className="sticky top-0 z-20 bg-white/95 backdrop-blur-sm border-b border-parchment-200">
          <div className="flex items-center justify-between px-6 py-4">
            <div className="flex items-center gap-4">
              <button 
                onClick={() => setSidebarOpen(!sidebarOpen)}
                className="lg:hidden p-2 rounded hover:bg-parchment-100"
                aria-label="Toggle sidebar"
              >
                <ChevronRight className="w-6 h-6" />
              </button>
              
              <Link href="/" className="flex items-center gap-2 text-ink-500 hover:text-ink-700 transition-colors">
                <LayoutDashboard className="w-5 h-5" />
                <span className="text-sm font-medium">THE FORGE</span>
              </Link>
              
              <div className="flex items-center gap-2">
                <span className={`w-3 h-3 rounded-full bg-${subject.color}`} />
                <span className="font-semibold text-ink-900">{subject.name}</span>
              </div>
            </div>
            
            <div className="flex items-center gap-3">
              {subjectSlug === 'polity' && (
                <div className="flex items-center gap-2 px-2.5 py-1 rounded-full bg-slate-100 border border-slate-200 text-xs shadow-inner">
                  <span className={cn("w-2 h-2 rounded-full", backendConnected ? "bg-emerald-500 animate-pulse" : "bg-amber-500")} />
                  <span className="font-mono font-medium text-ink-700">
                    {backendConnected ? "FastAPI 8095: Live" : "FastAPI 8095: Connecting"}
                  </span>
                </div>
              )}
              <div className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-lg bg-parchment-50 text-sm text-ink-600">
                <GitBranch className="w-4 h-4" />
                <span>arena/fee670f7-mp</span>
              </div>
              <Link href={`/subject/${subjectSlug}/comms`} className="p-2 rounded-lg hover:bg-parchment-100 transition-colors" aria-label="Communications">
                <MessageSquare className="w-5 h-5 text-ink-500" />
              </Link>
              <Link href={`/subject/${subjectSlug}/settings`} className="p-2 rounded-lg hover:bg-parchment-100 transition-colors" aria-label="Settings">
                <Settings className="w-5 h-5 text-ink-500" />
              </Link>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="p-6">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
            <div>
              <h1 className="text-2xl font-bold text-ink-900">{subject.name}  -  {viewMode.charAt(0).toUpperCase() + viewMode.slice(1)}</h1>
              <p className="text-ink-600 mt-1">
                {backendStats ? `${backendStats.chapters} chapters cataloged • ${backendStats.subtopics} subtopics mapped` : `${subject.totalChapters} chapters • ${subject.completedChapters} completed • ${subject.progress}% progress`}
              </p>
            </div>
            <div className="flex items-center gap-2">
              <select 
                value={viewMode} 
                onChange={(e) => setViewMode(e.target.value as any)}
                className="input py-1.5 text-sm w-auto"
              >
                <option value="overview">Overview</option>
                <option value="pipeline">Pipeline</option>
                <option value="blueprints">Blueprints</option>
                <option value="chapters">Chapters</option>
                <option value="hierarchy">Hierarchy</option>
                <option value="assets">Assets</option>
                <option value="comms">Communications</option>
              </select>
            </div>
          </div>

          {viewMode === 'overview' && <OverviewTab subject={subject} chapters={CHAPTERS[subjectSlug] || []} backendStats={backendStats} backendConnected={backendConnected} />}
          {viewMode === 'pipeline' && <PipelineTab subject={subject} chapters={CHAPTERS[subjectSlug] || []} livePhases={pipelinePhases} />}
          {viewMode === 'blueprints' && <BlueprintsTab subject={subject} chapters={CHAPTERS[subjectSlug] || []} />}
          {viewMode === 'chapters' && <ChaptersTab subject={subject} chapters={CHAPTERS[subjectSlug] || []} />}
          {viewMode === 'hierarchy' && <HierarchyTab subject={subject} chapters={CHAPTERS[subjectSlug] || []} />}
          {viewMode === 'assets' && <AssetsTab subject={subject} />}
          {viewMode === 'comms' && <CommsTab subject={subject} />}
        </div>
      </main>
    </div>
  );
}

function OverviewTab({ subject, chapters, backendStats, backendConnected }: { subject: any; chapters: any[]; backendStats?: BackendStats | null; backendConnected?: boolean }) {
  const completedChapters = chapters.filter(c => c.status === 'completed').length;
  const inProgressChapters = chapters.filter(c => c.status === 'in-progress').length;
  const queuedChapters = chapters.filter(c => c.status === 'queued').length;
  const activeChapter = chapters.find(c => c.status === 'in-progress');

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Live Backend Connection Ribbon for Polity */}
      {backendConnected && backendStats && (
        <div className="p-4 rounded-xl bg-blue/10 border border-blue/30 flex flex-col md:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <span className="w-3 h-3 rounded-full bg-emerald-500 animate-pulse" />
            <div>
              <p className="text-sm font-bold text-ink-900">
                Connected to FastAPI Polity Engine on Port 8095
              </p>
              <p className="text-xs text-ink-600">
                {backendStats.chapters} Chapters Cataloged • {backendStats.subtopics} Subtopics Mapped • {backendStats.pdfs_count} Evidence PDFs • {backendStats.canonical_books_count} Canonical Authorities
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <a 
              href="/fastapi/blueprint" 
              target="_blank" 
              rel="noopener noreferrer" 
              className="btn-primary text-xs px-3 py-1.5"
            >
              Launch Blueprint Studio &rarr;
            </a>
            <a 
              href="/polity-book/read.html" 
              target="_blank" 
              rel="noopener noreferrer" 
              className="btn-secondary text-xs px-3 py-1.5"
            >
              Open Book Reader &rarr;
            </a>
          </div>
        </div>
      )}

      {/* Progress Header */}
      <div className="card p-6">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <h2 className="text-2xl font-bold text-ink-900">{subject.name} Progress</h2>
            <p className="text-ink-600 mt-1">
              {backendStats ? `${backendStats.chapters} chapters cataloged • ${backendStats.subtopics} mapped stations` : `${subject.completedChapters}/${subject.totalChapters} chapters completed • ${subject.progress}% overall`}
            </p>
          </div>
          <div className="flex items-center gap-4">
            <div className="w-48">
              <div className="progress-bar">
                <div className={cn('progress-fill', subject.progress === 100 ? 'progress-complete' : 'progress-active')} style={{ width: `${subject.progress}%` }} />
              </div>
              <span className="text-sm font-medium text-ink-700">{subject.progress}%</span>
            </div>
          </div>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <StatCard title="Chapters" value={backendStats ? backendStats.chapters : completedChapters} icon="📚" color="blue" />
        <StatCard title="Mapped Stations" value={backendStats ? backendStats.subtopics : inProgressChapters} icon="🔬" color="sage" />
        <StatCard title="Evidence Vault" value={backendStats ? `${backendStats.pdfs_count} PDFs` : queuedChapters} icon="✓" color="gold" />
        <StatCard title="Total Parts" value={subject.parts?.length || 0} icon="🏛️" color="crimson" />
      </div>

      {/* Current Chapter Focus */}
      {activeChapter && (
        <div className="card p-6 border-l-4 border-blue">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div className="flex items-center gap-4">
              <span className="phase-indicator phase-active">
                <span>{activeChapter.phase}</span>
              </span>
              <div>
                <h3 className="font-semibold text-ink-900">{activeChapter.chapterNumber}: {activeChapter.title}</h3>
                <p className="text-sm text-ink-600">Part {activeChapter.partNumber}: {activeChapter.part}</p>
              </div>
            </div>
            <div className="flex items-center gap-4">
              <div className="w-32">
                <div className="progress-bar">
                  <div className="progress-fill progress-active" style={{ width: `${activeChapter.progress}%` }} />
                </div>
              </div>
              <span className="text-sm font-medium text-ink-700 w-12">{activeChapter.progress}%</span>
            </div>
          </div>
          
          {activeChapter.tasks.length > 0 && (
            <div className="mt-4 pt-4 border-t border-parchment-200">
              <h4 className="font-medium text-ink-800 mb-3">Active Tasks</h4>
              <div className="space-y-2">
                {activeChapter.tasks.slice(0, 3).map((task: any) => {
                  const config = getTaskStatusConfig(task.status);
                  return (
                    <div key={task.id} className="flex items-center gap-3 p-3 bg-parchment-50 rounded-lg">
                      <span className={cn('badge', config.color)}>{config.text}</span>
                      <div className="flex-1 min-w-0">
                        <p className="text-sm font-medium text-ink-800 truncate">{task.title}</p>
                        <p className="text-xs text-ink-500">{task.agent} • {task.branch}</p>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          )}
        </div>
      )}

      {/* Parts Overview */}
      <div className="card">
        <div className="p-4 border-b border-parchment-200">
          <h3 className="font-semibold text-ink-900">Book Structure</h3>
        </div>
        <div className="p-4">
          <div className="space-y-4">
            {subject.parts?.map((part: any) => (
              <div key={part.number} className="animate-slide-up">
                <h4 className="font-medium text-ink-700 mb-2 flex items-center gap-2">
                  <span className="text-xs font-mono text-ink-500">Part {part.number}</span>
                  <span>{part.name}</span>
                  <span className="ml-auto text-xs text-ink-500">{part.chapters} chapters</span>
                </h4>
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-3">
                  {chapters
                    .filter(c => c.partNumber === part.number)
                    .map((chapter) => (
                      <ChapterCard key={chapter.id} chapter={chapter} />
                    ))}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="card p-6">
        <h3 className="font-semibold text-ink-900 mb-4">Quick Actions</h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <ActionButton 
            icon="📄" 
            title="View Chapter 01B Blueprint" 
            href={`/subject/${subject.slug}/blueprints/01b`}
            description="Review the current blueprint draft"
          />
          <ActionButton 
            icon="👁" 
            title="Preview Chapter 01A HTML" 
            href="/polity/01a-trading-company.html"
            description="View the completed production chapter"
            external
          />
          <ActionButton 
            icon="📋" 
            title="Copy Task Prompt for Kilo" 
            onClick={() => navigator.clipboard.writeText(getKiloPrompt())}
            description="Build SVG for Nand Kumar trial"
          />
          <ActionButton 
            icon="🔄" 
            title="Run Validation on Chapter 01B" 
            onClick={() => alert('Validation triggered - check Pipeline tab')}
            description="Run BDD validation suite"
          />
        </div>
      </div>
    </div>
  );
}

function HierarchyTab({ subject, chapters }: { subject: any; chapters: any[] }) {
  const [expandedTopics, setExpandedTopics] = useState<string[]>(['01b']);
  const [searchQuery, setSearchQuery] = useState('');
  
  // Build hierarchy from chapters
  const hierarchy = buildHierarchy(chapters);

  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Hierarchical Coverage Tree</h2>
          <p className="text-ink-600 text-sm">Expand/collapse to explore coverage at each level</p>
        </div>
        <div className="flex items-center gap-2">
          <input
            type="text"
            placeholder="Search topics, subtopics..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="input flex-1 max-w-md"
          />
          <button className="btn-secondary text-sm" onClick={() => setExpandedTopics(Object.keys(hierarchy))}>
            Expand All
          </button>
          <button className="btn-ghost text-sm" onClick={() => setExpandedTopics([])}>
            Collapse All
          </button>
        </div>
      </div>

      <div className="space-y-2">
        {(Object.entries(hierarchy) as [string, any][])
          .filter(([topicId, topic]) => 
            !searchQuery || 
            (topic.title && topic.title.toLowerCase().includes(searchQuery.toLowerCase())) ||
            (topic.subtopics && topic.subtopics.some((st: any) => st.title.toLowerCase().includes(searchQuery.toLowerCase())))
          )
          .map(([topicId, topic]) => (
            <HierarchyTopicNode 
              key={topicId} 
              topic={{ ...(topic as any), id: topicId }} 
              isExpanded={expandedTopics.includes(topicId)}
              onToggle={() => setExpandedTopics(expandedTopics.includes(topicId) 
                ? expandedTopics.filter(t => t !== topicId) 
                : [...expandedTopics, topicId])}
              level={0}
            />
          ))}
      </div>
    </div>
  );
}

function buildHierarchy(chapters: any[]) {
  const hierarchy: any = {};
  
  chapters.forEach(chapter => {
    if (!hierarchy[chapter.id]) {
      hierarchy[chapter.id] = {
        id: chapter.id,
        title: chapter.title,
        chapterNumber: chapter.chapterNumber,
        status: chapter.status,
        progress: chapter.progress,
        phase: chapter.phase,
        subtopics: []
      };
    }
    
    // Add subtopics based on chapter
    if (chapter.id === '01b') {
      hierarchy[chapter.id].subtopics = [
        { id: '01b.1', title: 'Regulating Act 1773', status: 'done', progress: 95, svgPlanSummary: { done: 4, total: 6 }, imagePlanSummary: { done: 2, total: 4 }, subtopics: [
          { id: '01b.1.1', title: 'Background: Bengal Famine & Dual Govt', status: 'done', progress: 100, svgPlanSummary: { done: 2, total: 4 }, imagePlanSummary: { done: 1, total: 3 }, subAtomicCount: 6 },
          { id: '01b.1.2', title: 'Provisions: GG, SC, Council', status: 'done', progress: 100, svgPlanSummary: { done: 2, total: 3 }, imagePlanSummary: { done: 1, total: 3 }, subAtomicCount: 6 },
          { id: '01b.1.3', title: 'Defects: Jurisdiction Conflicts', status: 'done', progress: 90, svgPlanSummary: { done: 1, total: 3 }, imagePlanSummary: { done: 0, total: 2 }, subAtomicCount: 7 },
          { id: '01b.1.4', title: 'Impact & MP: Sagar Territories', status: 'in-progress', progress: 40, svgPlanSummary: { done: 0, total: 2 }, imagePlanSummary: { done: 0, total: 1 }, subAtomicCount: 3 }
        ]},
        { id: '01b.2', title: "Pitt's India Act 1784", status: 'done', progress: 100, svgPlanSummary: { done: 2, total: 3 }, imagePlanSummary: { done: 1, total: 2 }, subtopics: [
          { id: '01b.2.1', title: 'Background: Regulating Act Failures', status: 'done', progress: 100, subAtomicCount: 3 },
          { id: '01b.2.2', title: 'Provisions: Board of Control, Court of Directors', status: 'done', progress: 100, subAtomicCount: 4 },
          { id: '01b.2.3', title: 'Significance: Parliamentary Sovereignty', status: 'done', progress: 100, subAtomicCount: 3 }
        ]},
        { id: '01b.3', title: 'Charter Acts 1793-1853', status: 'active', progress: 45, svgPlanSummary: { done: 1, total: 4 }, imagePlanSummary: { done: 0, total: 3 }, subtopics: [
          { id: '01b.3.1', title: 'Charter Act 1793 - Monopoly & Home Charges', status: 'active', progress: 60, subAtomicCount: 3 },
          { id: '01b.3.2', title: 'Charter Act 1813 - Free Trade & Education', status: 'active', progress: 50, subAtomicCount: 4 },
          { id: '01b.3.3', title: 'Charter Act 1833 - GG of India & Law Member', status: 'active', progress: 40, subAtomicCount: 4 },
          { id: '01b.3.4', title: 'Charter Act 1853 - Mini-Parliament', status: 'planned', progress: 20, subAtomicCount: 3 }
        ]}
      ];
    }
  });
  
  return hierarchy;
}

function HierarchyTopicNode({ topic, isExpanded, onToggle, level }: any) {
  const indent = level * 24;
  const getProgressColor = (progress: number) => {
    if (progress === 100) return 'bg-sage';
    if (progress >= 70) return 'bg-blue';
    if (progress >= 40) return 'bg-gold';
    return 'bg-crimson';
  };

  return (
    <div style={{ marginLeft: indent }} className="animate-slide-up">
      <div className="flex items-center gap-2 p-2 hover:bg-parchment-50 rounded-lg">
        <button 
          onClick={onToggle}
          className="p-1 rounded hover:bg-parchment-200 transition-colors"
          aria-label={isExpanded ? 'Collapse' : 'Expand'}
        >
          {isExpanded ? <ChevronDown className="w-5 h-5" /> : <ChevronRight className="w-5 h-5" />}
        </button>
        
        <div className="flex-1 min-w-0 flex items-center gap-2">
          <span className="font-mono text-xs text-ink-500">{topic.chapterNumber || topic.id}</span>
          <span className="font-medium text-ink-800 truncate flex-1">{topic.title}</span>
          
          <span className={cn('badge', 
            topic.status === 'done' ? 'badge-success' :
            topic.status === 'active' ? 'badge-info' :
            topic.status === 'in-progress' ? 'badge-warning' :
            topic.status === 'queued' ? 'badge-warning' :
            'badge-info')}>
            {topic.status}
          </span>
          
          <span className={`text-xs font-medium ${getProgressColor(topic.progress)} px-2 py-0.5 rounded`}>
            {topic.progress}%
          </span>
          
          <span className="text-xs text-ink-500">
            SVG: {topic.svgPlanSummary?.done || 0}/{topic.svgPlanSummary?.total || 0}
          </span>
          <span className="text-xs text-ink-500">
            IMG: {topic.imagePlanSummary?.done || 0}/{topic.imagePlanSummary?.total || 0}
          </span>
          <span className="text-xs text-ink-500">
            SA: {topic.subtopics?.reduce((sum: number, st: any) => sum + (st.subAtomicCount || 0), 0) || 0}
          </span>
        </div>
      </div>

      {isExpanded && (
        <div className="space-y-1 mt-1 border-l border-parchment-200 pl-4">
          {topic.subtopics?.map((subtopic: any) => (
            <SubtopicTreeNode 
              key={subtopic.id} 
              subtopic={subtopic} 
              level={level + 1}
            />
          ))}
        </div>
      )}
    </div>
  );
}

function SubtopicTreeNode({ subtopic, level }: any) {
  const indent = level * 16;
  
  return (
    <div style={{ marginLeft: indent }} className="animate-slide-up">
      <div className="flex items-center gap-2 p-2 hover:bg-parchment-50 rounded-lg">
        <div className="flex-1 min-w-0 flex items-center gap-2">
          <span className="font-mono text-xs text-ink-500">{subtopic.id.split('.').pop()}</span>
          <span className="font-medium text-ink-800 truncate flex-1">{subtopic.title}</span>
          
          <span className={cn('badge', 
            subtopic.status === 'done' ? 'badge-success' :
            subtopic.status === 'active' ? 'badge-info' :
            subtopic.status === 'in-progress' ? 'badge-warning' :
            'badge-info')}>
            {subtopic.status}
          </span>
          
          <span className="text-xs text-ink-500">
            St: {subtopic.stations || 6}/6
          </span>
          <span className="text-xs text-ink-500">
            {subtopic.svgPlanSummary?.done || 0}/{subtopic.svgPlanSummary?.total || 0} SVG
          </span>
          <span className="text-xs text-ink-500">
            {subtopic.imagePlanSummary?.done || 0}/{subtopic.imagePlanSummary?.total || 0} IMG
          </span>
          <span className="text-xs text-ink-500">
            SA: {subtopic.subAtomicCount || 0}
          </span>
        </div>
      </div>
    </div>
  );
}

function PipelineTab({ subject, chapters, livePhases }: { subject: any; chapters: any[]; livePhases?: PipelinePhase[] }) {
  const PHASES = (livePhases && livePhases.length > 0)
    ? livePhases.map((p, idx) => ({ id: idx, name: p.name, short: p.num || p.id, status: p.status, deliverables: p.deliverables, agent: p.responsible }))
    : [
    { id: 0, name: 'Setup', short: 'P0', status: 'completed', deliverables: ['configs', 'schemas'], agent: 'Antigravity Chief' },
    { id: 1, name: 'Source Ingestion', short: 'P1', status: 'completed', deliverables: ['markdown dossiers', 'sqlite index'], agent: 'Antigravity' },
    { id: 1.5, name: 'Source Validation', short: 'P1.5', status: 'completed', deliverables: ['atomic facts', 'statutory tables'], agent: 'Kilo Code' },
    { id: 2, name: 'Syllabus Construction', short: 'P2', status: 'completed', deliverables: ['syllabus tree', 'station IDs'], agent: 'Arena AI Architect' },
    { id: 2.5, name: 'Syllabus Reconciliation', short: 'P2.5', status: 'completed', deliverables: ['MP linkages', 'state judicial footprints'], agent: 'Researcher' },
    { id: 3, name: 'Coverage Analysis', short: 'P3', status: 'completed', deliverables: ['coverage matrix', 'gap analysis'], agent: 'iCline + Auditor 1' },
    { id: 4, name: 'Visual Planning', short: 'P4', status: 'active', deliverables: ['SVG blueprints', 'scene prompts'], agent: 'Cline' },
    { id: 5, name: 'Blueprint Creation', short: 'P5', status: 'active', deliverables: ['pedagogy scaffolds', 'exam traps'], agent: 'Implementor 1' },
    { id: 6, name: 'Content Authoring', short: 'P6', status: 'active', deliverables: ['HTML chapters', 'verified copy'], agent: 'Implementor 1' },
    { id: 7, name: 'Visual Production', short: 'P7', status: 'active', deliverables: ['production SVGs', 'textual twins'], agent: 'Cline + Antigravity' },
    { id: 7.5, name: 'Content Consolidation', short: 'P7.5', status: 'pending', deliverables: ['cross references', 'subtopic anchors'], agent: 'Antigravity Hub' },
    { id: 8, name: 'Depth Enhancement', short: 'P8', status: 'pending', deliverables: ['case law citations', 'statutory mechanisms'], agent: 'Implementor 1' },
    { id: 9, name: 'Artistic Refinement', short: 'P9', status: 'pending', deliverables: ['matte styling', 'typography audits'], agent: 'Auditor 1' },
    { id: 10, name: 'Validation', short: 'P10', status: 'pending', deliverables: ['scorecards', 'patch directives'], agent: 'Auditors 1, 2, 3' },
    { id: 10.5, name: 'Regression Testing', short: 'P10.5', status: 'pending', deliverables: ['regression tests', 'parity audits'], agent: 'Auditor 2' },
    { id: 11, name: 'Cross-Chapter Consistency', short: 'P11', status: 'pending', deliverables: ['timeline sync', 'cross volume alignment'], agent: 'Auditor 2' },
    { id: 12, name: 'Accessibility + Print', short: 'P12', status: 'completed', deliverables: ['accessible SVGs', 'print CSS'], agent: 'Antigravity' },
    { id: 13, name: 'Final Assembly', short: 'P13', status: 'completed', deliverables: ['compiled books', 'reading surfaces'], agent: 'Antigravity' },
    { id: 14, name: 'Deployment', short: 'P14', status: 'completed', deliverables: ['FastAPI services', 'Next.js portals'], agent: 'Chief' },
    { id: 15, name: 'User Feedback Loop', short: 'P15', status: 'active', deliverables: ['feedback engine', 'issue triage'], agent: 'Chief Auditor' },
    { id: 16, name: 'Quality Benchmarking', short: 'P16', status: 'completed', deliverables: ['consensus certificate', 'gate audits'], agent: 'Chief Auditor' },
  ];

  const activeChapter = chapters.find(c => c.status === 'in-progress');
  const currentPhase = activeChapter ? PHASES.find(p => p.short === activeChapter.phase) : PHASES[0];
  
  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-ink-900">Pipeline Overview</h2>
          <p className="text-ink-600 mt-1">{subject.name} • {PHASES.length} phases • {chapters.length} chapters</p>
        </div>
        <div className="flex items-center gap-4">
          <PhaseProgressBar phases={PHASES} currentPhase={currentPhase} />
        </div>
      </div>

      <div className="card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="data-table">
            <thead>
              <tr>
                <th className="w-12">Phase</th>
                <th>Name</th>
                <th className="w-48">Status</th>
                <th className="w-64">Details</th>
                <th className="w-48">Actions</th>
              </tr>
            </thead>
            <tbody>
              {PHASES.map((phase) => {
                const isCurrent = currentPhase?.id === phase.id;
                const isPast = PHASES.indexOf(phase) < (currentPhase ? PHASES.indexOf(currentPhase) : 0);
                const isFuture = PHASES.indexOf(phase) > (currentPhase ? PHASES.indexOf(currentPhase) : 0);
                
                let statusConfig: any;
                if (isPast) statusConfig = { text: 'Completed', color: 'phase-complete', icon: '✓' };
                else if (isCurrent) statusConfig = { text: 'Active', color: 'phase-active', icon: '⏳' };
                else statusConfig = { text: 'Pending', color: 'phase-pending', icon: '⏱' };
                
                return (
                  <tr key={phase.id} className={cn(isCurrent && 'bg-blue/5')}>
                    <td className="font-mono text-sm text-ink-500">{phase.short}</td>
                    <td className="font-medium text-ink-800">{phase.name}</td>
                    <td>
                      <span className={cn('phase-indicator', statusConfig.color)}>
                        <span>{statusConfig.icon}</span>
                        {statusConfig.text}
                      </span>
                    </td>
                    <td className="text-sm text-ink-600">
                      {isPast ? '✓ Done' : isCurrent ? '🔨 In progress' : '⏳ Waiting'}
                    </td>
                    <td>
                      <div className="flex items-center gap-2">
                        {isCurrent && (
                          <button className="btn-primary text-sm px-3 py-1">Continue</button>
                        )}
                        {isPast && (
                          <button className="btn-secondary text-sm px-3 py-1">Review</button>
                        )}
                        {isFuture && (
                          <button className="btn-ghost text-sm px-3 py-1" disabled>Wait</button>
                        )}
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>

      {currentPhase && (
        <div className="card mt-6 p-6 border-l-4 border-blue">
          <h3 className="font-semibold text-ink-900 mb-4">Current Phase Detail: {currentPhase.name}</h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            <DetailCard title="Subtopics in Phase" value={`${chapters.filter(c => c.phase === currentPhase.short).length}`} icon="📄" color="blue" />
            <DetailCard title="Completed" value={`${chapters.filter(c => c.phase === currentPhase.short && c.status === 'completed').length}`} icon="✓" color="sage" />
            <DetailCard title="In Progress" value={`${chapters.filter(c => c.phase === currentPhase.short && c.status === 'in-progress').length}`} icon="⏳" color="blue" />
            <DetailCard title="Queued" value={`${chapters.filter(c => c.phase === currentPhase.short && c.status === 'queued').length}`} icon="⏱" color="gold" />
          </div>
          
          <div className="mt-6 pt-6 border-t border-parchment-200">
            <h4 className="font-medium text-ink-800 mb-3">Chapters in this Phase</h4>
            <div className="space-y-2">
              {chapters.filter(c => c.phase === currentPhase.short).map((chapter) => (
                <div key={chapter.id} className="flex items-center justify-between p-3 bg-parchment-50 rounded-lg">
                  <div className="flex items-center gap-3">
                    <span className={cn('badge', chapter.status === 'completed' ? 'badge-success' : chapter.status === 'in-progress' ? 'badge-info' : 'badge-warning')}>
                      {chapter.status}
                    </span>
                    <span className="font-mono text-sm text-ink-500">{chapter.chapterNumber}</span>
                    <span className="text-sm font-medium text-ink-800">{chapter.title}</span>
                  </div>
                  <div className="flex items-center gap-3">
                    <div className="w-24">
                      <div className="progress-bar">
                        <div className={cn('progress-fill', chapter.progress === 100 ? 'progress-complete' : chapter.status === 'in-progress' ? 'progress-active' : 'progress-pending')} style={{ width: `${chapter.progress}%` }} />
                      </div>
                    </div>
                    <span className="text-sm font-medium text-ink-700 w-10">{chapter.progress}%</span>
                    <button className="btn-ghost text-sm">View</button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function BlueprintsTab({ subject, chapters }: { subject: any; chapters: any[] }) {
  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-ink-900">Blueprints</h2>
          <p className="text-ink-600 mt-1">Manage and review chapter blueprints</p>
        </div>
        <button className="btn-primary">+ Create Blueprint</button>
      </div>

      <div className="card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="data-table">
            <thead>
              <tr>
                <th className="w-10">#</th>
                <th>Blueprint</th>
                <th className="w-36">Chapter</th>
                <th className="w-36">Status</th>
                <th className="w-48">Last Updated</th>
                <th className="w-48">Actions</th>
              </tr>
            </thead>
            <tbody>
              {chapters.map((chapter, index) => (
                <tr key={chapter.id}>
                  <td className="font-mono text-sm text-ink-500">{index + 1}</td>
                  <td className="font-medium text-ink-800 max-w-xs truncate">{chapter.title}</td>
                  <td className="text-sm text-ink-600">
                    <span className="font-mono">{chapter.chapterNumber}</span>
                  </td>
                  <td>
                    <span className={cn('badge', 
                      chapter.status === 'completed' ? 'badge-success' :
                      chapter.status === 'in-progress' ? 'badge-info' :
                      'badge-warning')}>
                      {chapter.status}
                    </span>
                  </td>
                  <td className="text-sm text-ink-500">2 days ago</td>
                  <td>
                    <div className="flex items-center gap-1">
                      <Link href={`/subject/${subject.slug}/blueprints/${chapter.id}`} className="btn-ghost p-1.5" title="View">
                        <span>👁</span>
                      </Link>
                      <Link href={`/subject/${subject.slug}/blueprints/${chapter.id}/edit`} className="btn-ghost p-1.5" title="Edit">
                        <span>✏️</span>
                      </Link>
                      <button className="btn-ghost p-1.5" title="Download">
                        <span>⬇️</span>
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

function ChaptersTab({ subject, chapters }: { subject: any; chapters: any[] }) {
  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-ink-900">Chapters</h2>
          <p className="text-ink-600 mt-1">Browse and manage all chapters</p>
        </div>
        <button className="btn-primary">+ Add Chapter</button>
      </div>

      <div className="card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="data-table">
            <thead>
              <tr>
                <th className="w-10">#</th>
                <th>Chapter</th>
                <th className="w-36">Part</th>
                <th className="w-36">Status</th>
                <th className="w-36">Phase</th>
                <th className="w-36">Progress</th>
                <th className="w-48">Actions</th>
              </tr>
            </thead>
            <tbody>
              {chapters.map((chapter, index) => {
                const config = getStatusConfig(chapter.status);
                return (
                  <tr key={chapter.id}>
                    <td className="font-mono text-sm text-ink-500">{index + 1}</td>
                    <td>
                      <div>
                        <p className="font-medium text-ink-800">{chapter.title}</p>
                        <p className="text-sm text-ink-500 font-mono">{chapter.chapterNumber}</p>
                      </div>
                    </td>
                    <td className="text-sm text-ink-600">{chapter.part}</td>
                    <td>
                      <span className={cn('phase-indicator', config.phaseColor)}>
                        {config.icon} {config.text}
                      </span>
                    </td>
                    <td className="font-mono text-sm text-ink-500">{chapter.phase}</td>
                    <td>
                      <div className="flex items-center gap-2">
                        <div className="w-24">
                          <div className="progress-bar">
                            <div className={cn('progress-fill', chapter.progress === 100 ? 'progress-complete' : chapter.status === 'in-progress' ? 'progress-active' : 'progress-pending')} style={{ width: `${chapter.progress}%` }} />
                          </div>
                        </div>
                        <span className="text-sm font-medium text-ink-700 w-10">{chapter.progress}%</span>
                      </div>
                    </td>
                    <td>
                      <div className="flex items-center gap-1">
                        <Link href={`/subject/${subject.slug}/chapters/${chapter.id}`} className="btn-ghost p-1.5" title="View">
                          <span>👁</span>
                        </Link>
                        <Link href={`/subject/${subject.slug}/chapters/${chapter.id}/edit`} className="btn-ghost p-1.5" title="Edit">
                          <span>✏️</span>
                        </Link>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

function AssetsTab({ subject }: { subject: any }) {
  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-ink-900">Assets</h2>
          <p className="text-ink-600 mt-1">Manage SVGs, images, and diagrams</p>
        </div>
        <button className="btn-primary">+ Upload Asset</button>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        <AssetCard title="SVGs" count={45} icon="🎨" color="blue" />
        <AssetCard title="Images" count={12} icon="🖼" color="sage" />
        <AssetCard title="Diagrams" count={8} icon="📊" color="gold" />
        <AssetCard title="Comic Panels" count={23} icon="💬" color="crimson" />
        <AssetCard title="Scene Plates" count={15} icon="🎭" color="blue" />
        <AssetCard title="Sketches" count={12} icon="✏️" color="sage" />
      </div>
    </div>
  );
}

function CommsTab({ subject }: { subject: any }) {
  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-ink-900">Communications</h2>
          <p className="text-ink-600 mt-1">Inter-agent communication threads</p>
        </div>
      </div>

      <div className="card">
        <div className="p-4 border-b border-parchment-200">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
            <input type="text" placeholder="Search communications..." className="input flex-1 max-w-md" />
            <select className="input py-1.5 w-auto">
              <option value="all">All Threads</option>
              <option value="review">Review Requests</option>
              <option value="feedback">Feedback</option>
              <option value="directive">Directives</option>
            </select>
          </div>
        </div>
        
        <div className="divide-y divide-parchment-200">
          {[
            { id: '001', from: 'Implementor1', to: 'Auditor2', subject: 'Ch-01B Blueprint Review', time: '2 hours ago', type: 'review-request', status: 'pending' },
            { id: '002', from: 'Auditor2', to: 'Implementor1', subject: 'Re: Ch-01B Blueprint Review', time: '1 hour ago', type: 'review-feedback', status: 'needs-revision' },
            { id: '003', from: 'Chief', to: 'Kilo', subject: 'Directive: Ch-01B SVG Timeline', time: '30 min ago', type: 'directive', status: 'active' },
            { id: '004', from: 'Researcher', to: 'Implementor1', subject: 'Regulating Act Sections Deep Research', time: '4 hours ago', type: 'research-delivery', status: 'delivered' },
            { id: '005', from: 'Kilo', to: 'Auditor1', subject: 'Ch-01A Production Complete', time: '1 day ago', type: 'completion', status: 'done' },
          ].map((comm) => (
            <div key={comm.id} className="p-4 hover:bg-parchment-50 border-b border-parchment-100 last:border-0">
              <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
                <div className="flex items-center gap-3 flex-1 min-w-0">
                  <span className={cn('badge', 
                    comm.type === 'review-request' ? 'badge-info' :
                    comm.type === 'review-feedback' ? 'badge-warning' :
                    comm.type === 'directive' ? 'badge-error' :
                    comm.type === 'research-delivery' ? 'badge-success' :
                    'badge-info')}>
                    {comm.type.replace('-', ' ')}
                  </span>
                  <div className="flex-1 min-w-0">
                    <p className="font-medium text-ink-800 truncate">{comm.subject}</p>
                    <p className="text-sm text-ink-500 truncate">
                      <span className="font-mono">{comm.from}</span> → <span className="font-mono">{comm.to}</span>
                    </p>
                  </div>
                </div>
                <div className="flex items-center gap-3 sm:ml-4">
                  <span className="text-xs text-ink-500 whitespace-nowrap">{comm.time}</span>
                  <span className={cn('badge',
                    comm.status === 'pending' ? 'badge-warning' :
                    comm.status === 'needs-revision' ? 'badge-warning' :
                    comm.status === 'active' ? 'badge-info' :
                    comm.status === 'delivered' ? 'badge-success' :
                    comm.status === 'done' ? 'badge-success' :
                    'badge-info')}>
                    {comm.status}
                  </span>
                  <button className="copy-btn" title="Copy thread">
                    <CopyIcon className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
            ))}
        </div>
      </div>
    </div>
  );
}

function DetailCard({ title, value, icon, color }: { title: string; value: string; icon: string; color: string }) {
  return (
    <div className="card p-4 text-center">
      <div className={`w-10 h-10 rounded-lg flex items-center justify-center mx-auto mb-2 bg-${color}/10 text-${color}`}>
        <span className="text-xl">{icon}</span>
      </div>
      <p className="text-2xl font-bold text-ink-900">{value}</p>
      <p className="text-xs text-ink-500 mt-1">{title}</p>
    </div>
  );
}

function AssetCard({ title, count, icon, color, asset }: { title?: string; count?: number | string; icon?: string; color?: string; asset?: any }) {
  if (asset) {
    return (
      <div className="card-hover p-4 group">
        <div className="flex items-start justify-between gap-3">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-lg bg-blue/10 text-blue flex items-center justify-center flex-shrink-0">
              <span className="text-xl">{asset.type === 'svg' ? '🎨' : asset.type === 'image' ? '🖼' : '📊'}</span>
            </div>
            <div>
              <h4 className="font-medium text-ink-800 group-hover:text-blue transition-colors">{asset.title}</h4>
              <p className="text-xs text-ink-500 mt-1">{asset.chapter} &bull; {asset.type?.toUpperCase()}</p>
            </div>
          </div>
          <span className={cn('badge', asset.status === 'completed' ? 'badge-success' : 'badge-warning')}>
            {asset.status}
          </span>
        </div>
      </div>
    );
  }
  return (
    <div className="card p-4 flex items-center justify-between">
      <div className="flex items-center gap-3">
        <div className={`w-10 h-10 rounded-lg flex items-center justify-center bg-${color || 'blue'}/10 text-${color || 'blue'}`}>
          <span className="text-xl">{icon}</span>
        </div>
        <div>
          <h4 className="font-medium text-ink-800">{title}</h4>
          <p className="text-xs text-ink-500">{count} items</p>
        </div>
      </div>
      <span className="text-sm font-bold text-ink-900">{count}</span>
    </div>
  );
}

function getStatusConfig(status: string) {
  switch (status) {
    case 'completed': return { icon: '✓', color: 'bg-sage', text: 'Completed', phaseColor: 'phase-complete' };
    case 'in-progress': return { icon: '⏳', color: 'bg-blue', text: 'In Progress', phaseColor: 'phase-active' };
    case 'queued': return { icon: '⏱', color: 'bg-parchment-300', text: 'Queued', phaseColor: 'phase-pending' };
    case 'blocked': return { icon: '⚠', color: 'bg-crimson', text: 'Blocked', phaseColor: 'phase-pending' };
    default: return { icon: '⏱', color: 'bg-parchment-300', text: status, phaseColor: 'phase-pending' };
  }
}

function getTaskStatusConfig(status: string) {
  switch (status) {
    case 'done': return { color: 'bg-sage text-sage', text: 'Done' };
    case 'active': return { color: 'bg-blue text-blue', text: 'Active' };
    case 'pending': return { color: 'bg-parchment-300 text-ink-500', text: 'Pending' };
    case 'review': return { color: 'bg-gold text-gold', text: 'Review' };
    default: return { color: 'bg-parchment-300 text-ink-500', text: status };
  }
}

function getProgressColor(progress: number) {
  if (progress === 100) return 'bg-sage';
  if (progress >= 70) return 'bg-blue';
  if (progress >= 40) return 'bg-gold';
  return 'bg-crimson';
}

function groupChaptersByPart(chapters: any[]) {
  const parts: any = {};
  chapters.forEach(chapter => {
    if (!parts[chapter.partNumber]) {
      parts[chapter.partNumber] = { partNumber: chapter.partNumber, name: chapter.part, chapters: [] };
    }
    parts[chapter.partNumber].chapters.push(chapter);
  });
  return Object.values(parts).sort((a: any, b: any) => a.partNumber - b.partNumber);
}

function getKiloPrompt() {
  return `## Task: Build Courtroom SVG for Nand Kumar Case
- Assigned to: Kilo
- Branch: arena/fee670f7-mp
- Repo: f:/Code by Akshat/mppsc
- Input: polity-New/04-review/ch-01b-review.md (Auditor feedback #2)
- Output: polity-New/07-assets/svgs/ch-01b-nand-kumar-courtroom.svg
- Specs: 5-panel horizontal, viewBox="0 0 1200 400", steel engraving style, accessible text twin required
- Reference: economy/book/display-14.svg for style`;
}


function StatCard({ title, value, icon, color }: { title: string; value: string | number; icon: string; color: string }) {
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

function ChapterCard({ chapter }: { chapter: any }) {
  const config = getStatusConfig(chapter.status);
  return (
    <Link href={`/subject/polity/chapters/${chapter.id}`} className="card-hover p-3 block group">
      <div className="flex items-center justify-between gap-2 mb-2">
        <span className="text-xs font-mono text-ink-500 font-semibold">{chapter.chapterNumber}</span>
        <span className={cn('badge', config.color)}>{config.text}</span>
      </div>
      <h5 className="font-semibold text-sm text-ink-900 group-hover:text-blue transition-colors line-clamp-1">{chapter.title}</h5>
      <div className="mt-3 flex items-center justify-between text-xs text-ink-500">
        <span>Phase {chapter.phase}</span>
        <span>{chapter.progress}%</span>
      </div>
    </Link>
  );
}

function ActionButton({ icon, title, description, href, onClick, external }: { icon: string; title: string; description: string; href?: string; onClick?: () => void; external?: boolean }) {
  const content = (
    <div className="card-hover p-4 cursor-pointer text-left h-full flex flex-col justify-between" onClick={onClick}>
      <div className="flex items-center gap-3 mb-2">
        <span className="text-xl">{icon}</span>
        <h4 className="font-semibold text-sm text-ink-900">{title}</h4>
      </div>
      <p className="text-xs text-ink-600">{description}</p>
    </div>
  );

  if (href) {
    if (external) {
      return (
        <a href={href} target="_blank" rel="noopener noreferrer" className="block">
          {content}
        </a>
      );
    }
    return (
      <Link href={href} className="block">
        {content}
      </Link>
    );
  }
  return <div onClick={onClick}>{content}</div>;
}

function PhaseProgressBar({ phases, currentPhase }: { phases: any[]; currentPhase: any }) {
  return (
    <div className="flex items-center gap-1 w-full overflow-x-auto py-2">
      {phases.map((p, idx) => {
        const isCurrent = currentPhase?.id === p.id;
        const isPast = phases.indexOf(p) < (currentPhase ? phases.indexOf(currentPhase) : 0);
        return (
          <div key={p.id || idx} className="flex-1 min-w-[36px] flex flex-col items-center">
            <div className={cn(
              'h-2 w-full rounded-full transition-colors',
              isPast ? 'bg-sage' : isCurrent ? 'bg-blue ring-2 ring-blue/20' : 'bg-parchment-200'
            )} />
            <span className="text-[10px] font-mono mt-1 text-ink-500 truncate">{p.short}</span>
          </div>
        );
      })}
    </div>
  );
}
