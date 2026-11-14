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
  LayoutDashboard
} from 'lucide-react';
import { useState } from 'react';
import { cn } from '@/lib/utils';

interface SubtopicDetailProps {
  params: Promise<{ subject: string; blueprintId: string; subtopicId: string }>;
}

const SUBTOPICS: Record<string, any> = {
  '01b.1.1': {
    id: '01b.1.1',
    topicNumber: '01B.1',
    title: 'Background: Bengal Famine & Dual Government Failure',
    type: 'event',
    status: 'done',
    progress: 100,
    stations: 6,
    coverage: {
      laxmikanth: { pages: '7-8', facts: 12, depth: 'deep' },
      ddBasu: { pages: '20-22', facts: 15, depth: 'deep' },
      spectrum: { pages: '48-50', facts: 10, depth: 'good' },
      ncert: { pages: '92-94', facts: 8, depth: 'basic' }
    },
    svgPlan: [
      { id: 'svg-01b-1-1', type: 'timeline', title: 'Dual Government Failure Timeline (1765-1772)', viewBox: '0 0 1200 400', status: 'done', description: 'Horizontal timeline showing 1765 Diwani → 1769 famine starts → 1770 peak deaths → 1772 parliamentary inquiry', color: 'blue' },
      { id: 'svg-01b-1-2', type: 'swimlane', title: 'Power Dynamics: Company vs Nawab vs Parliament', viewBox: '0 0 1200 600', status: 'done', description: '3 lanes showing Company revenue collection, Nawab administration collapse, Parliament intervention', color: 'sage' },
      { id: 'svg-01b-1-3', type: 'comparison', title: 'Before/After Dual Government: Revenue Flow', viewBox: '0 0 1000 500', status: 'planned', description: 'Side-by-side: Pre-1765 Mughal revenue vs Post-1765 Company revenue diversion', color: 'gold' }
    ],
    imagePlan: [
      { id: 'img-01b-1-1', type: 'scene-plate', title: 'Bengal Famine 1770 - Starving peasants, Company warehouses full', prompt: 'Steel engraving style, 1770 Bengal countryside, emaciated peasants, Company warehouse with grain, British officials indifferent, 16:9, zero text', status: 'done', color: 'crimson' },
      { id: 'img-01b-1-2', type: 'comic-panel', title: 'Parliament Hearing 1772 - Witnesses testify on Company misrule', prompt: '1772 Westminster committee room, British MPs questioning witnesses, documents on table, 16:9', status: 'planned', color: 'blue' },
      { id: 'img-01b-1-3', type: 'scene-plate', title: 'Dual Government Structure - Company collects revenue, Nawab administers', prompt: '1765-1772 Bengal, Company official collecting revenue, Nawab in palace, arrows showing revenue flow, 16:9', status: 'planned', color: 'sage' }
    ],
    subAtomic: [
      { id: '01b.1.1.1', title: 'Diwani Grant 1765 - Revenue rights to Company', status: 'done', coverage: 'Lax: p.7, Basu: p.20, Spec: p.48' },
      { id: '01b.1.1.2', title: 'Dual Government Structure - Company revenue / Nawab admin', status: 'done', coverage: 'Lax: p.7, Basu: p.21' },
      { id: '01b.1.1.3', title: 'Bengal Famine 1770 - 10M deaths, causes', status: 'done', coverage: 'Lax: p.7, Spec: p.52' },
      { id: '01b.1.1.4', title: 'Company Revenue Collection During Famine - 1771 higher than 1768', status: 'done', coverage: 'Basu: p.22, Spec: p.53' },
      { id: '01b.1.1.5', title: 'Parliamentary Inquiry 1772 - Select Committee findings', status: 'done', coverage: 'Lax: p.8, Basu: p.22' },
      { id: '01b.1.1.6', title: 'Clive\'s Wealth & Parliamentary Outrage - £234,000 personal fortune', status: 'done', coverage: 'Basu: p.23, Spec: p.54' }
    ],
    svgPlanSummary: { total: 4, done: 2, planned: 2 },
    imagePlanSummary: { total: 3, done: 1, planned: 2 }
  },
  '01b.1.2': {
    id: '01b.1.2',
    topicNumber: '01B.1',
    title: 'Provisions: Governor-General, Supreme Court, Council',
    type: 'concept',
    status: 'done',
    progress: 100,
    stations: 6,
    coverage: {
      laxmikanth: { pages: '7-8', facts: 15, depth: 'deep' },
      ddBasu: { pages: '20-23', facts: 18, depth: 'deep' },
      spectrum: { pages: '48-50', facts: 12, depth: 'good' }
    },
    svgPlan: [
      { id: 'svg-01b-1-3', type: 'architecture', title: 'Regulating Act 1773 - Constitutional Architecture', viewBox: '0 0 1200 800', status: 'done', description: 'Hierarchical diagram: Parliament → Board of Control → GG Bengal → Council → Supreme Court → Presidencies', color: 'blue' },
      { id: 'svg-01b-1-4', type: 'comparison', title: 'Pre vs Post 1773: Governance Structure Comparison', viewBox: '0 0 1000 600', status: 'done', description: 'Side-by-side matrix: Pre-1773 (Company autonomous) vs Post-1773 (Parliament control)', color: 'sage' },
      { id: 'svg-01b-1-5', type: 'flowchart', title: 'Section 7 - Supreme Court Jurisdiction Flow', viewBox: '0 0 1000 700', status: 'planned', description: 'Flowchart: Case filed → SC jurisdiction check → Council/GG overlap → Conflict resolution', color: 'gold' }
    ],
    imagePlan: [
      { id: 'img-01b-1-3', type: 'portrait', title: 'Warren Hastings - First Governor-General', prompt: '1773 Warren Hastings portrait, 18th century British official attire, Calcutta background, steel engraving style', status: 'done', color: 'crimson' },
      { id: 'img-01b-1-4', type: 'portrait', title: 'Sir Elijah Impey - First Chief Justice', prompt: '1774 Sir Elijah Impey in judicial robes, Supreme Court Calcutta setting, steel engraving', status: 'planned', color: 'blue' },
      { id: 'img-01b-1-6', type: 'scene-plate', title: 'Supreme Court Calcutta 1774 - Inauguration Ceremony', prompt: '1774 Calcutta Supreme Court building, Impey taking oath, British officials, Indian onlookers, 16:9', status: 'planned', color: 'sage' }
    ],
    subAtomic: [
      { id: '01b.1.2.1', title: 'Governor-General of Bengal Created - Warren Hastings first', status: 'done', coverage: 'Lax: p.7, Basu: p.20' },
      { id: '01b.1.2.2', title: 'Supreme Court at Calcutta Established 1774', status: 'done', coverage: 'Lax: p.8, Basu: p.21' },
      { id: '01b.1.2.3', title: '4-Member Council - Philip Francis, Clavering, Monson, Barwell', status: 'done', coverage: 'Basu: p.21' },
      { id: '01b.1.2.4', title: 'Subordination of Bombay & Madras to Bengal', status: 'done', coverage: 'Lax: p.8, Basu: p.22' },
      { id: '01b.1.2.5', title: 'Private Trade & Gift Prohibition for Company Servants', status: 'done', coverage: 'Lax: p.8, Basu: p.22' },
      { id: '01b.1.2.6', title: 'Section 7 - Supreme Court Jurisdiction Details', status: 'done', coverage: 'Basu: p.22 (detailed)' }
    ],
    svgPlanSummary: { total: 3, done: 2, planned: 1 },
    imagePlanSummary: { total: 3, done: 1, planned: 2 }
  }
};

export default function SubtopicDetail() {
  const params = useParams();
  const subtopicId = typeof params?.subtopicId === 'string' ? params.subtopicId : (Array.isArray(params?.subtopicId) ? params.subtopicId[0] : '01b.1.1');
  const blueprintId = typeof params?.blueprintId === 'string' ? params.blueprintId : (Array.isArray(params?.blueprintId) ? params.blueprintId[0] : '01b');
  const subtopic = (SUBTOPICS as any)[subtopicId] || SUBTOPICS['01b.1.1'];
  const blueprint = { id: blueprintId, chapterNumber: '01B', title: 'Parliamentary Control (1765-1853)' };
  
  if (!subtopic) return null;

  const [activeTab, setActiveTab] = useState<'overview' | 'svg' | 'images' | 'subatomic' | 'coverage' | 'stations'>('overview');

  return (
    <div className="min-h-screen bg-parchment-50 flex">
      {/* Sidebar */}
      <aside className="fixed inset-y-0 left-0 z-40 w-64 bg-white border-r border-parchment-200 flex flex-col lg:translate-x-0">
        <div className="p-4 border-b border-parchment-200 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2">
            <span className="font-semibold text-ink-900">THE FORGE</span>
          </Link>
        </div>
        
        <nav className="flex-1 p-3 space-y-1 overflow-y-auto">
          <Link href="/" className="sidebar-link">
            <span>📊</span>
            <span>Dashboard</span>
          </Link>
          <Link href="/subject/polity" className="sidebar-link">
            <span>📚</span>
            <span>Polity</span>
          </Link>
          <Link href={`/subject/polity/blueprints/${blueprintId}`} className="sidebar-link">
            <span>📋</span>
            <span>Blueprint</span>
          </Link>
          <Link href={`/subject/polity/blueprints/${blueprintId}/${subtopicId}`} className="sidebar-link sidebar-link-active">
            <span>📝</span>
            <span>Subtopic Detail</span>
          </Link>
          <Link href={`/subject/polity/chapters/${blueprintId}/content`} className="sidebar-link">
            <span>📖</span>
            <span>Content</span>
          </Link>
          <Link href={`/subject/polity/chapters/${blueprintId}/validation`} className="sidebar-link">
            <span>✅</span>
            <span>Validation</span>
          </Link>
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 lg:ml-64 min-h-screen">
        {/* Top Bar */}
        <header className="sticky top-0 z-20 bg-white/95 backdrop-blur-sm border-b border-parchment-200">
          <div className="flex items-center justify-between px-6 py-4">
            <div className="flex items-center gap-4">
              <Link href={`/subject/polity/blueprints/${blueprintId}`} className="flex items-center gap-2 text-ink-500 hover:text-ink-700 transition-colors">
                <span>←</span>
                <span className="text-sm font-medium">Blueprint</span>
              </Link>
              
              <div className="flex items-center gap-2">
                <span className="text-xs font-mono text-ink-500">Topic 01B.1</span>
                <span className="text-xs text-ink-400">/</span>
                <span className="font-semibold text-ink-900">{subtopic.id}</span>
              </div>
            </div>
            
            <div className="flex items-center gap-3">
              <Link href={`/subject/polity/blueprints/${blueprintId}/${subtopicId}`} className="btn-secondary">
                <span>← Subtopic List</span>
              </Link>
              <Link href={`/subject/polity/blueprints/${blueprintId}/${subtopicId}/edit`} className="btn-primary">
                <span>✏️ Edit</span>
              </Link>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="p-6 max-w-7xl mx-auto">
          {/* Header */}
          <div className="mb-8">
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
              <div>
                <div className="flex items-center gap-3 mb-2">
                  <span className="text-xs font-mono text-ink-500">Topic 01B.1</span>
                  <span className="text-xs text-ink-400">/</span>
                  <span className="font-semibold text-ink-900">{subtopic.id}</span>
                </div>
                <h1 className="text-3xl font-bold text-ink-900">{subtopic.title}</h1>
                <p className="text-ink-600 mt-1">Type: {subtopic.type} • Status: {subtopic.status} • Progress: {subtopic.progress}% • Stations: {subtopic.stations}/6</p>
              </div>
              <div className="flex items-center gap-3">
                <Link href={`/subject/polity/blueprints/${blueprintId}`} className="btn-secondary">
                  <span>← Blueprint</span>
                </Link>
              </div>
            </div>

            {/* Tab Navigation */}
            <div className="flex flex-wrap gap-2 mb-6 border-b border-parchment-200 pb-4">
              {[
                { id: 'overview', label: '📊 Overview', desc: 'Progress & summary' },
                { id: 'svg', label: '🎨 SVG Plan', desc: 'Visual scaffolding plan' },
                { id: 'images', label: '🖼 Images', desc: 'Scene plates & comics' },
                { id: 'subatomic', label: '🔬 Sub-Atomic', desc: 'Atomic topic breakdown' },
                { id: 'coverage', label: '📚 Coverage', desc: 'Source book mapping' },
                { id: 'stations', label: '📋 Stations', desc: '6-station blueprint' }
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id as any)}
                  className={cn(
                    'px-4 py-2 rounded-lg text-sm font-medium transition-colors',
                    activeTab === tab.id 
                      ? 'bg-blue text-white' 
                      : 'bg-parchment-100 text-ink-600 hover:bg-parchment-200'
                  )}
                  title={tab.desc}
                >
                  {tab.label}
                </button>
              ))}
            </div>

            {activeTab === 'overview' && <OverviewTab subtopic={subtopic} />}
            {activeTab === 'svg' && <SVGTab subtopic={subtopic} />}
            {activeTab === 'images' && <ImagesTab subtopic={subtopic} />}
            {activeTab === 'subatomic' && <SubatomicTab subtopic={subtopic} />}
            {activeTab === 'coverage' && <CoverageTab subtopic={subtopic} />}
            {activeTab === 'stations' && <StationsTab subtopic={subtopic} />}
          </div>
        </div>
      </main>
    </div>
  );
}

function OverviewTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6 animate-fade-in">
      {/* Progress Card */}
      <div className="card p-6">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <h2 className="text-xl font-bold text-ink-900">Subtopic Progress</h2>
            <p className="text-ink-600 mt-1">{subtopic.id}: {subtopic.title}</p>
          </div>
          <div className="flex items-center gap-4">
            <div className="w-48">
              <div className="progress-bar">
                <div className={cn('progress-fill', subtopic.progress === 100 ? 'progress-complete' : subtopic.status === 'active' ? 'progress-active' : 'progress-pending')} style={{ width: `${subtopic.progress}%` }} />
              </div>
              <span className="text-sm font-medium text-ink-700">{subtopic.progress}%</span>
            </div>
          </div>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-6">
        <StatCard title="Status" value={subtopic.status} icon={subtopic.status === 'done' ? '✓' : subtopic.status === 'active' ? '🔨' : '⏱'} color={subtopic.status === 'done' ? 'sage' : subtopic.status === 'active' ? 'blue' : 'gold'} />
        <StatCard title="SVGs" value={`${subtopic.svgPlanSummary?.done || 0}/${subtopic.svgPlanSummary?.total || 0}`} icon="🎨" color="blue" />
        <StatCard title="Images" value={`${subtopic.imagePlanSummary?.done || 0}/${subtopic.imagePlanSummary?.total || 0}`} icon="🖼" color="sage" />
        <StatCard title="Sub-Atomic" value={subtopic.subAtomic?.length || 0} icon="🔬" color="gold" />
      </div>

      {/* Quick Actions */}
      <div className="card p-6">
        <h3 className="font-semibold text-ink-900 mb-4">Quick Actions</h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <ActionBtn icon="🎨" title="View SVG Plan" onClick={() => {}} />
          <ActionBtn icon="🖼" title="View Image Plan" onClick={() => {}} />
          <ActionBtn icon="🔬" title="View Sub-Atomic" onClick={() => {}} />
          <ActionBtn icon="📋" title="Copy Research Prompt" onClick={() => navigator.clipboard.writeText(getResearchPrompt(subtopic))} />
        </div>
      </div>
    </div>
  );
}

function SVGTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">SVG Visual Scaffolding Plan</h2>
          <p className="text-ink-600">Total: {subtopic.svgPlan?.length || 0} SVGs • Done: {subtopic.svgPlanSummary?.done || 0} • Planned: {subtopic.svgPlanSummary?.planned || 0}</p>
        </div>
        <button className="btn-primary">+ Add SVG</button>
      </div>

      {subtopic.svgPlan?.map((svg: any, i: number) => (
        <SVGDetailCard key={i} svg={svg} index={i + 1} />
      ))}
    </div>
  );
}

function SVGDetailCard({ svg, index }: { svg: any; index: number }) {
  const statusConfig = {
    done: { color: 'bg-sage text-sage', bg: 'bg-sage/10 border-sage/20', text: 'Done' },
    'in-progress': { color: 'bg-blue text-blue', bg: 'bg-blue/10 border-blue/20', text: 'In Progress' },
    planned: { color: 'bg-parchment-300 text-ink-500', bg: 'bg-parchment-100 border-parchment-200', text: 'Planned' }
  };
  
  const config = (statusConfig as any)[svg.status] || statusConfig.planned;

  return (
    <div className="card p-4">
      <div className="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4 mb-3">
        <div className="flex items-center gap-3">
          <span className="text-2xl">🎨</span>
          <div>
            <div className="flex items-center gap-2">
              <span className="text-xs font-mono text-ink-500">SVG {index}</span>
              <h3 className="font-semibold text-ink-900">{svg.title}</h3>
            </div>
            <div className="flex items-center gap-2 mt-1">
              <span className={cn('badge', svg.type === 'timeline' ? 'badge-blue' : svg.type === 'swimlane' ? 'badge-sage' : svg.type === 'courtroom' ? 'badge-crimson' : svg.type === 'architecture' ? 'badge-blue' : 'badge-info')}>
                {svg.type}
              </span>
              <span className={cn('badge', config.color)}>{config.text}</span>
              <span className="text-xs font-mono text-ink-500">{svg.viewBox}</span>
            </div>
          </div>
        </div>
        
        <p className="text-sm text-ink-600 mb-3">{svg.description}</p>
        
        <div className="flex flex-wrap gap-2">
          <button className="btn-ghost text-sm">✏️ Edit Specs</button>
          <button className="btn-ghost text-sm">👁 Preview</button>
          <button className="btn-secondary text-sm">🎨 Generate SVG</button>
          {svg.status !== 'done' && <button className="btn-primary text-sm">✅ Mark Done</button>}
        </div>
      </div>
    </div>
  );
}

function ImagesTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Image & Scene Plate Plan</h2>
          <p className="text-ink-600">Total: {subtopic.imagePlan?.length || 0} images • Done: {subtopic.imagePlanSummary?.done || 0} • Planned: {subtopic.imagePlanSummary?.planned || 0}</p>
        </div>
        <button className="btn-primary">+ Add Image</button>
      </div>

      {subtopic.imagePlan?.map((img: any, i: number) => (
        <ImageDetailCard key={i} img={img} index={i + 1} />
      ))}
    </div>
  );
}

function ImageDetailCard({ img, index }: { img: any; index: number }) {
  const statusConfig = {
    done: { color: 'bg-sage text-sage', bg: 'bg-sage/10 border-sage/20', text: 'Done' },
    'in-progress': { color: 'bg-blue text-blue', bg: 'bg-blue/10 border-blue/20', text: 'In Progress' },
    planned: { color: 'bg-parchment-300 text-ink-500', bg: 'bg-parchment-100 border-parchment-200', text: 'Planned' }
  };
  
  const config = (statusConfig as any)[img.status] || { color: 'bg-parchment-300 text-ink-500', bg: 'bg-parchment-100 border-parchment-200', text: 'Planned' };

  return (
    <div className="card p-4">
      <div className="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4 mb-3">
        <div className="flex items-center gap-3">
          <span className="text-2xl">🖼</span>
          <div>
            <div className="flex items-center gap-2">
              <span className="text-xs font-mono text-ink-500">IMG {index}</span>
              <h3 className="font-semibold text-ink-900">{img.title}</h3>
            </div>
            <div className="flex items-center gap-2 mt-1">
              <span className={cn('badge', img.type === 'scene-plate' ? 'badge-crimson' : img.type === 'comic-panel' ? 'badge-gold' : img.type === 'portrait' ? 'badge-blue' : img.type === 'map' ? 'badge-sage' : 'badge-info')}>
                {img.type}
              </span>
              <span className={cn('badge', img.status === 'done' ? 'badge-success' : img.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                {img.status === 'in-progress' ? 'In Progress' : img.status}
              </span>
            </div>
          </div>
        </div>
        
        <p className="text-sm text-ink-600 mb-3">Prompt: {img.prompt?.slice(0, 150)}...</p>
        
        <div className="flex flex-wrap gap-2">
          <button className="btn-ghost text-sm">✏️ Edit Prompt</button>
          <button className="btn-ghost text-sm">👁 Preview Prompt</button>
          <button className="btn-primary text-sm">🎨 Generate Image</button>
          {img.status !== 'done' && <button className="btn-primary text-sm">✅ Mark Done</button>}
        </div>
      </div>
    </div>
  );
}

function SubatomicTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Sub-Atomic Topics</h2>
          <p className="text-ink-600">Atomic breakdown: {subtopic.subAtomic?.length || 0} topics</p>
        </div>
        <button className="btn-primary">+ Add Sub-Atomic</button>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {subtopic.subAtomic?.map((sa: any, i: number) => (
          <SubatomicCard key={i} sa={sa} index={i + 1} />
        ))}
      </div>
    </div>
  );
}

function SubatomicCard({ sa, index }: { sa: any; index: number }) {
  const statusConfig = {
    done: { color: 'bg-sage text-sage', bg: 'bg-sage/10 border-sage/20', text: 'Done' },
    active: { color: 'bg-blue text-blue', bg: 'bg-blue/10 border-blue/20', text: 'Active' },
    planned: { color: 'bg-gold text-gold', bg: 'bg-gold/10 border-gold/20', text: 'Planned' }
  };
  
  const config = (statusConfig as any)[sa.status] || { color: 'bg-parchment-300 text-ink-500', bg: 'bg-parchment-100 border-parchment-200', text: 'Planned' };

  return (
    <div className="card p-4 group">
      <div className="flex items-start justify-between mb-3">
        <div className="flex items-center gap-2">
          <span className="text-2xl">🔬</span>
          <div>
            <h3 className="font-semibold text-ink-900">{sa.title}</h3>
            <span className="text-xs font-mono text-ink-500">SA {index}</span>
          </div>
        </div>
        <span className={cn('badge', config.color.replace('bg-', 'bg-').replace('text-', 'text-'))}>
          {config.text}
        </span>
      </div>
      
      {sa.coverage && (
        <p className="text-xs font-mono text-ink-400 mb-3">{sa.coverage}</p>
      )}
      
      <div className="flex gap-2">
        <button className="btn-ghost text-xs flex-1">✏️ Edit</button>
        <button className="btn-primary text-xs flex-1">✅ Mark Done</button>
      </div>
    </div>
  );
}

function CoverageTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Source Coverage Map</h2>
          <p className="text-ink-600">Which books cover which facts at what depth</p>
        </div>
      </div>

      <div className="card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="data-table">
            <thead>
              <tr>
                <th className="w-36">Source</th>
                <th className="w-24">Pages</th>
                <th className="w-20">Facts</th>
                <th className="w-24">Depth</th>
                <th>Notes</th>
              </tr>
            </thead>
            <tbody>
              {Object.entries(subtopic.coverage || {}).map(([source, data]: [string, any]) => (
                <tr key={source}>
                  <td className="font-medium text-ink-800">{source}</td>
                  <td className="font-mono text-sm text-ink-500">{data.pages}</td>
                  <td className="text-sm text-ink-600">{data.facts} facts</td>
                  <td>
                    <span className={cn('badge', 
                      data.depth === 'deep' ? 'badge-success' :
                      data.depth === 'good' ? 'badge-info' :
                      data.depth === 'basic' ? 'badge-warning' :
                      'badge-info')}>
                      {data.depth}
                    </span>
                  </td>
                  <td className="text-sm text-ink-500">
                    {data.notes || ' - '}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Primary/Secondary Sources */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mt-6">
        <SourceCard title="Primary Source" source="D.D. Basu" facts={subtopic.coverage?.ddBasu?.facts} depth="Deep" reason="Best legal analysis of each Act, detailed section analysis" color="sage" />
        <SourceCard title="Secondary Source" source="Spectrum" facts={subtopic.coverage?.spectrum?.facts} depth="Good" reason="Detailed timeline with exact dates, narrative style" color="blue" />
        <SourceCard title="Tertiary Source" source="Laxmikanth" facts={subtopic.coverage?.laxmikanth?.facts} depth="Basic" reason="Good timeline, quick reference, exam-focused" color="gold" />
      </div>
    </div>
  );
}

function SourceCard({ title, source, facts, depth, reason, color }: any) {
  return (
    <div className="card p-4">
      <div className="flex items-center justify-between mb-2">
        <h3 className="font-semibold text-ink-900">{title}</h3>
        <span className={cn('badge', depth === 'Deep' ? 'badge-success' : depth === 'Good' ? 'badge-info' : 'badge-warning')}>
          {depth}
        </span>
      </div>
      <p className="text-2xl font-bold text-ink-900 mb-1">{source}</p>
      <p className="text-sm text-ink-500 mb-2">{facts} facts extracted</p>
      <p className="text-xs text-ink-500 text-justify">{reason}</p>
    </div>
  );
}

function StationsTab({ subtopic }: { subtopic: any }) {
  const stations = [
    { num: 1, title: 'Human Catalyst', desc: 'Real incident opening with cognitive ladder & household analogy', words: '400-600', status: 'done' },
    { num: 2, title: 'Statutory Fact Engine', desc: 'All dates, names, sections, provisions, data points', words: '800-1200', status: 'done' },
    { num: 3, title: 'Visual Scaffolding', desc: 'SVG blueprints + comic panels + scene plates', words: '350', status: 'in-progress' },
    { num: 4, title: 'Exam Traps & Sketch', desc: '3 traps minimum + 45-second ballpoint sketch', words: '400', status: 'planned' },
    { num: 5, title: 'Contemporary Evolution', desc: 'Current affairs with full context paragraphs', words: '400-600', status: 'planned' },
    { num: 6, title: 'Model Answers', desc: '3/5/11 markers in full prose at exact word counts', words: '650', status: 'planned' },
  ];

  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">6-Station Blueprint Contract</h2>
          <p className="text-ink-600">Each subtopic follows this exact station structure</p>
        </div>
      </div>

      <div className="space-y-3">
        {stations.map((station) => (
          <Link href={`/subject/polity/blueprints/01b/01b.1.1/station-${station.num}`} className="card-hover p-4 group">
            <div className="flex items-start justify-between gap-4">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-lg bg-blue/10 text-blue flex items-center justify-center flex-shrink-0">
                  <span className="font-bold text-lg">{station.num}</span>
                </div>
                <div>
                  <h3 className="font-semibold text-ink-800 group-hover:text-blue transition-colors">Station {station.num}: {station.title}</h3>
                  <p className="text-sm text-ink-600">{station.desc}</p>
                </div>
              </div>
              <div className="flex items-center gap-3">
                <span className="text-sm font-medium text-ink-700">{station.words} words</span>
                <span className={cn('badge', 
                  station.status === 'done' ? 'badge-success' :
                  station.status === 'in-progress' ? 'badge-info' :
                  'badge-warning')}>
                  {station.status}
                </span>
                <span className="text-blue font-medium group-hover:underline">View →</span>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}

function StatCard({ title, value, icon, color }: { title: string; value: string; icon: string; color: string }) {
  return (
    <div className="card p-4">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-ink-500">{title}</p>
          <p className="text-xl font-bold text-ink-900 mt-1">{value}</p>
        </div>
        <div className={`w-10 h-10 rounded-lg flex items-center justify-center bg-${color}/10 text-${color}`}>
          <span className="text-xl">{icon}</span>
        </div>
      </div>
    </div>
  );
}

function ActionBtn({ icon, title, onClick, href, external }: { icon: string; title: string; onClick?: () => void; href?: string; external?: boolean }) {
  return (
    <a 
      href={href} 
      onClick={onClick}
      target={external ? '_blank' : undefined}
      rel={external ? 'noopener noreferrer' : undefined}
      className="card-hover p-3 text-center"
      onKeyDown={(e) => e.key === 'Enter' && onClick?.()}
      tabIndex={0}
      role="button"
    >
      <div className="text-2xl mb-1">{icon}</div>
      <h4 className="font-medium text-ink-800 group-hover:text-blue transition-colors">{title}</h4>
    </a>
  );
}

function getResearchPrompt(subtopic: any) {
  return `## Research Task: ${subtopic.title}
- Subtopic: ${subtopic.id}
- Blueprint: 01B Parliamentary Control
- Branch: arena/research-fee670f7
- Repo: f:/Code by Akshat/mppsc

DEEP RESEARCH NEEDED:
${subtopic.researchGaps?.map((g: string) => `- ${g}`).join('\n') || 'Identify gaps in source coverage'}

OUTPUT: polity-New/03-research/by-chapter/ch-01b/${subtopic.id}-research.md

FORMAT:
# Research: ${subtopic.title}
## Source 1: {book/website}
### Key Facts Found:
- Fact 1 (page X / URL)
### Verbatim Extracts:
> "Exact quote..."  -  Source, Page N
### Analysis:
What this means for the chapter blueprint...

REPLY IN PARTS IF TOO LARGE.`;
}