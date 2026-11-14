'use client';

import { useParams } from 'next/navigation';
import Link from 'next/link';
import { 
  ChevronLeft, 
  FileText, 
  Eye, 
  Edit, 
  Download,
  Copy,
  CheckCircle2,
  Clock,
  AlertTriangle,
  FileCode,
  Image,
  MessageSquare,
  Zap
} from 'lucide-react';
import { cn } from '@/lib/utils';

interface ChapterDetailProps {
  params: Promise<{ subject: string; chapterId: string }>;
}

const CHAPTERS: Record<string, any> = {
  '01a': { 
    id: '01a', 
    title: 'Trading Company (1600-1765)', 
    part: 'Constitutional History', 
    partNumber: 1, 
    chapterNumber: '01A', 
    status: 'completed', 
    phase: 'P14', 
    progress: 100,
    stations: [
      { num: 1, title: 'Human Catalyst', words: 520, status: 'done' },
      { num: 2, title: 'Statutory Fact Engine', words: 1100, status: 'done' },
      { num: 3, title: 'Visual Scaffolding', words: 350, status: 'done' },
      { num: 4, title: 'Exam Traps & Sketch', words: 420, status: 'done' },
      { num: 5, title: 'Contemporary Evolution', words: 480, status: 'done' },
      { num: 6, title: 'Model Answers', words: 650, status: 'done' },
    ],
    assets: {
      svgs: ['01a-dual-authority.svg', '01a-timeline.svg', '01a-sketch.svg'],
      images: ['01a-charter-1600.jpg', '01a-surat-factory.jpg'],
      diagrams: ['01a-dual-gov.svg']
    },
    validation: {
      factCheck: 'PASS',
      coverage: '98%',
      bdd: '14/14 PASS',
      svg: 'All valid',
      modelAnswers: 'Within limits'
    }
  },
  '01b': { 
    id: '01b', 
    title: 'Parliamentary Control (1765-1853)', 
    part: 'Constitutional History', 
    partNumber: 1, 
    chapterNumber: '01B', 
    status: 'in-progress', 
    phase: 'P5', 
    progress: 68,
    stations: [
      { num: 1, title: 'Human Catalyst', words: 0, status: 'draft' },
      { num: 2, title: 'Statutory Fact Engine', words: 0, status: 'draft' },
      { num: 3, title: 'Visual Scaffolding', words: 0, status: 'planned' },
      { num: 4, title: 'Exam Traps & Sketch', words: 0, status: 'planned' },
      { num: 5, title: 'Contemporary Evolution', words: 0, status: 'planned' },
      { num: 6, title: 'Model Answers', words: 0, status: 'planned' },
    ],
    assets: {
      svgs: [],
      images: [],
      diagrams: []
    },
    validation: {
      factCheck: 'PENDING',
      coverage: '68%',
      bdd: 'PENDING',
      svg: 'PENDING',
      modelAnswers: 'PENDING'
    }
  },
  '01c': { 
    id: '01c', 
    title: 'Crown Rule (1858-1947)', 
    part: 'Constitutional History', 
    partNumber: 1, 
    chapterNumber: '01C', 
    status: 'queued', 
    phase: 'P5', 
    progress: 0,
    stations: [],
    assets: { svgs: [], images: [], diagrams: [] },
    validation: { factCheck: 'PENDING', coverage: '0%', bdd: 'PENDING', svg: 'PENDING', modelAnswers: 'PENDING' }
  },
};

export default function ChapterDetail() {
  const params = useParams();
  const chId = typeof params?.chapterId === 'string' ? params.chapterId : (Array.isArray(params?.chapterId) ? params.chapterId[0] : '01b');
  const chapter = (CHAPTERS as any)[chId] || CHAPTERS['01b'];
  
  if (!chapter) return null;
  
  const getStatusConfig = (status: string) => {
    switch (status) {
      case 'completed': return { icon: '✓', color: 'bg-sage', text: 'Completed', phaseColor: 'phase-complete' };
      case 'in-progress': return { icon: '⏳', color: 'bg-blue', text: 'In Progress', phaseColor: 'phase-active' };
      case 'queued': return { icon: '⏱', color: 'bg-parchment-300', text: 'Queued', phaseColor: 'phase-pending' };
      case 'blocked': return { icon: '⚠', color: 'bg-crimson', text: 'Blocked', phaseColor: 'phase-pending' };
      default: return { icon: '⏱', color: 'bg-parchment-300', text: status, phaseColor: 'phase-pending' };
    }
  };

  const config = getStatusConfig(chapter.status);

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
          <div className="pt-4 px-2 py-1 text-xs font-semibold text-ink-500 uppercase tracking-wider">Chapter {chapter.chapterNumber}</div>
          <Link href={`/subject/polity/chapters/${chapter.id}`} className="sidebar-link sidebar-link-active">
            <span>📖</span>
            <span>Overview</span>
          </Link>
          <Link href={`/subject/polity/chapters/${chapter.id}/blueprint`} className="sidebar-link">
            <span>📋</span>
            <span>Blueprint</span>
          </Link>
          <Link href={`/subject/polity/chapters/${chapter.id}/content`} className="sidebar-link">
            <span>📝</span>
            <span>Content</span>
          </Link>
          <Link href={`/subject/polity/chapters/${chapter.id}/assets`} className="sidebar-link">
            <span>🎨</span>
            <span>Assets</span>
          </Link>
          <Link href={`/subject/polity/chapters/${chapter.id}/validation`} className="sidebar-link">
            <span>✅</span>
            <span>Validation</span>
          </Link>
          <Link href={`/subject/polity/chapters/${chapter.id}/comms`} className="sidebar-link">
            <span>💬</span>
            <span>Comms</span>
          </Link>
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 lg:ml-64 min-h-screen">
        {/* Top Bar */}
        <header className="sticky top-0 z-20 bg-white/95 backdrop-blur-sm border-b border-parchment-200">
          <div className="flex items-center justify-between px-6 py-4">
            <div className="flex items-center gap-4">
              <Link href="/subject/polity" className="flex items-center gap-2 text-ink-500 hover:text-ink-700 transition-colors">
                <span>←</span>
                <span className="text-sm font-medium">Polity</span>
              </Link>
              
              <div className="flex items-center gap-2">
                <span className="text-xs font-mono text-ink-500">Part {chapter.partNumber}</span>
                <span className="text-xs text-ink-400">/</span>
                <span className="font-semibold text-ink-900">{chapter.chapterNumber}</span>
              </div>
            </div>
            
            <div className="flex items-center gap-3">
              <span className={cn('phase-indicator', config.phaseColor)}>
                <span>{config.icon} {config.text}</span>
              </span>
              <Link href={`/polity/${chapter.id.toLowerCase()}-${chapter.title.toLowerCase().replace(/\s+/g, '-').replace(/[()]/g, '')}.html`} className="btn-secondary text-sm" target="_blank">
                <Eye className="w-4 h-4 mr-1" />
                View HTML
              </Link>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="p-6">
          {/* Chapter Header */}
          <div className="mb-6">
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
              <div>
                <h1 className="text-2xl font-bold text-ink-900">{chapter.title}</h1>
                <p className="text-ink-600 mt-1">Part {chapter.partNumber}: {chapter.part} • {chapter.status} • Phase {chapter.phase} • {chapter.progress}%</p>
              </div>
              <div className="flex items-center gap-2">
                <Link href={`/subject/polity/chapters/${chapter.id}/blueprint`} className="btn-secondary">
                  <FileText className="w-4 h-4 mr-1" />
                  Blueprint
                </Link>
                <Link href={`/subject/polity/chapters/${chapter.id}/content`} className="btn-primary">
                  <FileCode className="w-4 h-4 mr-1" />
                  Edit Content
                </Link>
                <button className="btn-secondary">
                  <Download className="w-4 h-4 mr-1" />
                  Export
                </button>
              </div>
            </div>

            {/* Progress Bar */}
            <div className="card p-4 mb-6">
              <div className="flex items-center justify-between mb-2">
                <h3 className="font-semibold text-ink-900">Chapter Progress</h3>
                <span className="text-sm font-medium text-ink-700">{chapter.progress}%</span>
              </div>
              <div className="progress-bar">
                <div className={cn('progress-fill', chapter.progress === 100 ? 'progress-complete' : chapter.status === 'in-progress' ? 'progress-active' : 'progress-pending')} style={{ width: `${chapter.progress}%` }} />
              </div>
              <div className="flex items-center justify-between mt-2 text-sm text-ink-500">
                <span>Phase: {chapter.phase}</span>
                <span>Status: {config.text}</span>
              </div>
            </div>

            {/* Stations */}
            {chapter.stations.length > 0 && (
              <div className="space-y-4">
                <h2 className="text-xl font-bold text-ink-900 mb-4">Stations</h2>
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                  {chapter.stations.map((station: any) => (
                    <StationCard key={station.num} station={station} chapterId={chapter.id} />
                  ))}
                </div>
              </div>
            )}

            {/* Assets */}
            <div className="mt-8">
              <h2 className="text-xl font-bold text-ink-900 mb-4">Assets</h2>
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                <AssetTypeCard title="SVGs" items={chapter.assets.svgs} icon="🎨" color="blue" />
                <AssetTypeCard title="Images" items={chapter.assets.images} icon="🖼" color="sage" />
                <AssetTypeCard title="Diagrams" items={chapter.assets.diagrams} icon="📊" color="gold" />
              </div>
            </div>

            {/* Validation */}
            <div className="mt-8">
              <h2 className="text-xl font-bold text-ink-900 mb-4">Validation Status</h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-4">
                <ValidationCard title="Fact Check" value={chapter.validation.factCheck} color={chapter.validation.factCheck === 'PASS' ? 'sage' : 'gold'} />
                <ValidationCard title="Coverage" value={chapter.validation.coverage} color="blue" />
                <ValidationCard title="BDD Tests" value={chapter.validation.bdd} color={chapter.validation.bdd === '14/14 PASS' ? 'sage' : 'gold'} />
                <ValidationCard title="SVG Validity" value={chapter.validation.svg} color="crimson" />
                <ValidationCard title="Model Answers" value={chapter.validation.modelAnswers} color="crimson" />
              </div>
            </div>

            {/* Quick Actions */}
            <div className="mt-8 card p-6">
              <h3 className="font-semibold text-ink-900 mb-4">Quick Actions</h3>
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
                <ActionBtn icon="👁" title="View Production HTML" href={`/polity/${chapter.id.toLowerCase()}-${chapter.title.toLowerCase().replace(/\s+/g, '-').replace(/[()]/g, '')}.html`} external />
                <ActionBtn icon="📋" title="Copy Blueprint Prompt" onClick={() => copyBlueprintPrompt(chapter.id)} />
                <ActionBtn icon="🔄" title="Run Validation" onClick={() => alert('Validation queued')} />
                <ActionBtn icon="💬" title="Open Comms" href={`/subject/polity/chapters/${chapter.id}/comms`} />
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

function StationCard({ station, chapterId }: { station: any; chapterId: string }) {
  const statusConfig = {
    done: { color: 'bg-sage text-sage', text: 'Done', icon: '✓' },
    draft: { color: 'bg-blue text-blue', text: 'Draft', icon: '✏️' },
    planned: { color: 'bg-parchment-300 text-ink-500', text: 'Planned', icon: '📋' },
    pending: { color: 'bg-gold text-gold', text: 'Pending', icon: '⏳' },
  };
  
  const config = (statusConfig as any)[station.status] || statusConfig.planned;
  
  return (
    <Link href={`/subject/polity/chapters/${chapterId}/content/station-${station.num}`} className="card p-4 hover:shadow-md transition-shadow">
      <div className="flex items-start justify-between mb-3">
        <span className="text-xs font-mono text-ink-500">Station {station.num}</span>
        <span className={cn('badge', config.color)}>{config.icon} {config.text}</span>
      </div>
      <h3 className="font-semibold text-ink-800 mb-2">{station.title}</h3>
      <p className="text-sm text-ink-600">{station.words > 0 ? `${station.words} words` : 'Not started'}</p>
      <div className="mt-3 pt-3 border-t border-parchment-200 flex items-center justify-between">
        <span className="text-xs text-ink-500">Station {station.num}/6</span>
        <span className="text-xs font-medium text-blue">Edit →</span>
      </div>
    </Link>
  );
}

function AssetTypeCard({ title, items, icon, color }: { title: string; items: string[]; icon: string; color: string }) {
  return (
    <Link href={`/subject/polity/chapters/01b/assets/${title.toLowerCase()}`} className="card p-4 group">
      <div className="flex items-center justify-between mb-2">
        <span className="text-2xl">{icon}</span>
        <span className="text-sm font-medium text-ink-500">{items.length} items</span>
      </div>
      <h3 className="font-semibold text-ink-900 group-hover:text-blue transition-colors">{title}</h3>
      <p className="text-sm text-ink-500 mt-1">{items.length > 0 ? items.slice(0, 3).join(', ') + (items.length > 3 ? '...' : '') : 'No assets yet'}</p>
      <div className="mt-3 pt-3 border-t border-parchment-200 flex items-center justify-between">
        <span className="text-xs text-ink-500">{items.length} assets</span>
        <span className="text-xs font-medium text-blue">View all →</span>
      </div>
    </Link>
  );
}

function ValidationCard({ title, value, color }: { title: string; value: string; color: string }) {
  return (
    <div className="card p-4 text-center">
      <div className={`w-10 h-10 rounded-lg flex items-center justify-center mx-auto mb-2 bg-${color}/10 text-${color}`}>
        <span className="text-xl">{color === 'sage' ? '✓' : color === 'blue' ? '📊' : '⚠'}</span>
      </div>
      <p className="text-sm font-bold text-ink-900 truncate">{value}</p>
      <p className="text-xs text-ink-500 mt-1">{title}</p>
    </div>
  );
}

function ActionBtn({ icon, title, href, onClick, external }: { icon: string; title: string; href?: string; onClick?: () => void; external?: boolean }) {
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

function copyBlueprintPrompt(chapterId: string) {
  const prompt = `## Task: Build Chapter ${chapterId} Content
- Assigned to: Implementor1
- Branch: arena/fee670f7-mp
- Repo: f:/Code by Akshat/mppsc
- Read: polity-New/01-blueprints/parts/part-01-constitutional-history/ch-${chapterId}/chapter-blueprint.md
- Write: polity-New/06-production-src/chapters/${chapterId}.html
- Follow the 6-station contract exactly
- Run nodash.py before committing`;
  
  navigator.clipboard.writeText(prompt);
  alert('Blueprint prompt copied to clipboard!');
}