'use client';

import { useState } from 'react';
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
  Search,
  Filter,
  Layers,
  GitBranch
} from 'lucide-react';
import { cn } from '@/lib/utils';
import { POLITY_CHAPTERS } from '@/lib/polityData';

interface BlueprintsListProps {
  params: Promise<{ subject: string }>;
}

const ALL_POLITY_BLUEPRINTS = Object.values(POLITY_CHAPTERS).map((ch) => {
  const subCount = ch.topics.reduce((sum, t) => sum + (t.subtopics ? t.subtopics.length : 0), 0);
  const partNumMatch = ch.part_id.match(/\d+/);
  const partNumber = partNumMatch ? parseInt(partNumMatch[0], 10) : 1;
  return {
    id: ch.id.toLowerCase(),
    chapterNumber: ch.id,
    title: ch.title,
    part: ch.part_name,
    partNumber: partNumber,
    status: 'completed',
    phase: 'P11',
    progress: 100,
    topicsCount: ch.topics.length,
    subtopicsCount: subCount,
    svgTotal: subCount,
    svgDone: subCount,
    imgTotal: subCount,
    imgDone: subCount,
    lastUpdated: '2026-11-14',
    thesis: ch.thesis,
    exam_scope: ch.exam_scope,
  };
});

const BLUEPRINTS_DATA: Record<string, any[]> = {
  polity: ALL_POLITY_BLUEPRINTS,
};

export default function BlueprintsList() {
  const params = useParams();
  const subject = typeof params?.subject === "string" ? params.subject : (Array.isArray(params?.subject) ? params.subject[0] : "polity");
  const blueprints = (BLUEPRINTS_DATA as any)[subject] || BLUEPRINTS_DATA["polity"] || [];
  const [searchQuery, setSearchQuery] = useState('');
  const [statusFilter, setStatusFilter] = useState<'all' | 'completed' | 'in-progress' | 'queued'>('all');
  const [viewMode, setViewMode] = useState<'table' | 'cards'>('table');

  const filteredBlueprints = blueprints.filter((bp: any) => {
    const matchesSearch = bp.title.toLowerCase().includes(searchQuery.toLowerCase()) || 
                          bp.chapterNumber.toLowerCase().includes(searchQuery.toLowerCase());
    const matchesStatus = statusFilter === 'all' || bp.status === statusFilter;
    return matchesSearch && matchesStatus;
  });

  const stats = {
    total: blueprints.length,
    completed: blueprints.filter((b: any) => b.status === 'completed').length,
    inProgress: blueprints.filter((b: any) => b.status === 'in-progress').length,
    queued: blueprints.filter((b: any) => b.status === 'queued').length,
    totalSVGs: blueprints.reduce((sum: number, b: any) => sum + b.svgDone, 0),
    totalImages: blueprints.reduce((sum: number, b: any) => sum + b.imgDone, 0),
    totalSubtopics: blueprints.reduce((sum: number, b: any) => sum + b.subtopicsCount, 0),
  };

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
          <Link href="/subject/polity/blueprints" className="sidebar-link sidebar-link-active">
            <span>📋</span>
            <span>Blueprints</span>
          </Link>
          <Link href="/subject/polity/chapters" className="sidebar-link">
            <span>📖</span>
            <span>Chapters</span>
          </Link>
          <Link href="/subject/polity/hierarchy" className="sidebar-link">
            <Layers className="w-5 h-5" />
            <span>Hierarchy</span>
          </Link>
          <Link href="/subject/polity/pipeline" className="sidebar-link">
            <GitBranch className="w-5 h-5" />
            <span>Pipeline</span>
          </Link>
          <Link href="/subject/polity/comms" className="sidebar-link">
            <MessageSquare className="w-5 h-5" />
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
                <span className="text-xs font-mono text-ink-500">Blueprints</span>
              </div>
            </div>
            
            <div className="flex items-center gap-3">
              <Link href="/subject/polity/blueprints/new" className="btn-primary">
                <Plus className="w-4 h-4 mr-1" />
                New Blueprint
              </Link>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="p-6">
          {/* Header */}
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
            <div>
              <h1 className="text-2xl font-bold text-ink-900">Blueprints</h1>
              <p className="text-ink-600 mt-1">{blueprints.length} chapters • {stats.completed} completed • {stats.inProgress} in progress</p>
            </div>
            <div className="flex items-center gap-2">
              <select 
                value={viewMode} 
                onChange={(e) => setViewMode(e.target.value as 'table' | 'cards')}
                className="input py-1.5 text-sm w-auto"
              >
                <option value="table">Table</option>
                <option value="cards">Cards</option>
              </select>
            </div>
          </div>

          {/* Stats Cards */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-6">
            <StatCard title="Total Chapters" value={stats.total} icon="📋" color="blue" />
            <StatCard title="Completed" value={stats.completed} icon="✅" color="sage" />
            <StatCard title="In Progress" value={stats.inProgress} icon="🔨" color="blue" />
            <StatCard title="SVGs Done" value={stats.totalSVGs} icon="🎨" color="crimson" />
          </div>

          {/* Filters */}
          <div className="card p-4 mb-6">
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
              <div className="flex items-center gap-4">
                <div className="relative">
                  <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-ink-400" />
                  <input
                    type="text"
                    placeholder="Search blueprints..."
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    className="input pl-10 pr-4 py-2 w-full sm:w-64"
                  />
                </div>
                <select
                  value={statusFilter}
                  onChange={(e) => setStatusFilter(e.target.value as any)}
                  className="input py-2 w-auto"
                >
                  <option value="all">All Status</option>
                  <option value="completed">Completed</option>
                  <option value="in-progress">In Progress</option>
                  <option value="queued">Queued</option>
                </select>
              </div>
            </div>
          </div>

          {viewMode === 'table' ? (
            <BlueprintTable blueprints={filteredBlueprints} />
          ) : (
            <BlueprintCards blueprints={filteredBlueprints} />
          )}
        </div>
      </main>
    </div>
  );
}

function BlueprintTable({ blueprints }: { blueprints: any[] }) {
  return (
    <div className="card overflow-hidden">
      <div className="overflow-x-auto">
        <table className="data-table">
          <thead>
            <tr>
              <th className="w-10">#</th>
              <th>Blueprint</th>
              <th className="w-36">Chapter</th>
              <th className="w-36">Part</th>
              <th className="w-36">Status</th>
              <th className="w-36">Phase</th>
              <th className="w-36">Progress</th>
              <th className="w-48">SVGs / Images</th>
              <th className="w-48">Subtopics</th>
              <th className="w-48">Updated</th>
              <th className="w-60">Actions</th>
            </tr>
          </thead>
          <tbody>
            {blueprints.map((bp, index) => (
              <tr key={bp.id}>
                <td className="font-mono text-sm text-ink-500">{index + 1}</td>
                <td className="font-medium text-ink-800 max-w-xs truncate">{bp.title}</td>
                <td className="text-sm text-ink-600">
                  <span className="font-mono">{bp.chapterNumber}</span>
                </td>
                <td className="text-sm text-ink-600">{bp.part}</td>
                <td>
                  <span className={cn('badge', 
                    bp.status === 'completed' ? 'badge-success' :
                    bp.status === 'in-progress' ? 'badge-info' :
                    'badge-warning')}>
                    {bp.status}
                  </span>
                </td>
                <td className="font-mono text-sm text-ink-500">{bp.phase}</td>
                <td>
                  <div className="flex items-center gap-2">
                    <div className="w-24">
                      <div className="progress-bar">
                        <div className={cn('progress-fill', bp.progress === 100 ? 'progress-complete' : bp.status === 'in-progress' ? 'progress-active' : 'progress-pending')} style={{ width: `${bp.progress}%` }} />
                      </div>
                    </div>
                    <span className="text-sm font-medium text-ink-700 w-10">{bp.progress}%</span>
                  </div>
                </td>
                <td className="text-sm text-ink-600">
                  <span className="font-mono">{bp.svgDone}/{bp.svgTotal}</span> / <span className="font-mono">{bp.imgDone}/{bp.imgTotal}</span>
                </td>
                <td className="text-sm text-ink-600">{bp.subtopicsCount}</td>
                <td className="text-sm text-ink-500">{bp.lastUpdated}</td>
                <td>
                  <div className="flex items-center gap-1">
                    <Link href={`/subject/polity/blueprints/${bp.id}`} className="btn-ghost p-1.5" title="View">
                      <span>👁</span>
                    </Link>
                    <Link href={`/subject/polity/blueprints/${bp.id}/edit`} className="btn-ghost p-1.5" title="Edit">
                      <span>✏️</span>
                    </Link>
                    <button className="btn-ghost p-1.5" title="Duplicate">
                      <span>📋</span>
                    </button>
                    <button className="btn-ghost p-1.5 text-crimson" title="Delete">
                      <span>🗑</span>
                    </button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

function BlueprintCards({ blueprints }: { blueprints: any[] }) {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
      {blueprints.map((bp) => (
        <Link key={bp.id} href={`/subject/polity/blueprints/${bp.id}`} className="card-hover p-5">
          <div className="flex items-start justify-between gap-3 mb-3">
            <div className="w-10 h-10 rounded-lg bg-blue/10 text-blue flex items-center justify-center flex-shrink-0">
              <FileText className="w-5 h-5" />
            </div>
            <span className={cn('badge', 
              bp.status === 'completed' ? 'badge-success' :
              bp.status === 'in-progress' ? 'badge-info' :
              'badge-warning')}>
              {bp.status}
            </span>
          </div>
          <h3 className="font-semibold text-ink-900 mb-1 group-hover:text-blue transition-colors">{bp.title}</h3>
          <p className="text-sm text-ink-500 mb-2"><span className="font-mono">{bp.chapterNumber}</span> • {bp.part}</p>
          
          <div className="flex items-center gap-3 mb-3 text-xs text-ink-500">
            <span className="flex items-center gap-1">
              <span>🎨</span>
              <span className="font-mono">{bp.svgDone}/{bp.svgTotal}</span>
            </span>
            <span className="flex items-center gap-1">
              <span>🖼</span>
              <span className="font-mono">{bp.imgDone}/{bp.imgTotal}</span>
            </span>
            <span className="flex items-center gap-1">
              <span>📝</span>
              <span className="font-mono">{bp.subtopicsCount}</span>
            </span>
          </div>
          
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <div className="w-24">
                <div className="progress-bar">
                  <div className={cn('progress-fill', bp.progress === 100 ? 'progress-complete' : bp.status === 'in-progress' ? 'progress-active' : 'progress-pending')} style={{ width: `${bp.progress}%` }} />
                </div>
              </div>
              <span className="text-sm font-medium text-ink-700">{bp.progress}%</span>
            </div>
            <span className="text-xs text-ink-500">{bp.phase}</span>
          </div>
        </Link>
      ))}
    </div>
  );
}

function StatCard({ title, value, icon, color }: { title: string; value: number; icon: string; color: string }) {
  return (
    <div className="card p-4">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-ink-500">{title}</p>
          <p className="text-2xl font-bold text-ink-900 mt-1">{value}</p>
        </div>
        <div className={`w-10 h-10 rounded-lg flex items-center justify-center bg-${color}/10 text-${color}`}>
          <span className="text-xl">{icon}</span>
        </div>
      </div>
    </div>
  );
}