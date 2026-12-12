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
  Image as ImageIcon,
  MessageSquare,
  Zap,
  Plus,
  Search,
  Filter,
  Layers,
  GitBranch,
  Eye,
  CheckCircle,
  HelpCircle,
  Sparkles
} from 'lucide-react';
import { cn } from '@/lib/utils';
import { POLITY_CHAPTERS } from '@/lib/polityData';
import { getSubjectData, getSubjectChapters } from '@/lib/subjectData';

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
    lastUpdated: '2026-11-19',
    thesis: ch.thesis,
    exam_scope: ch.exam_scope,
  };
});

function getSubjectBlueprints(subjectSlug: string) {
  const slug = subjectSlug.toLowerCase();
  if (slug === 'polity') {
    return ALL_POLITY_BLUEPRINTS;
  }
  const chapters = getSubjectChapters(slug);
  if (!chapters || chapters.length === 0) {
    return [];
  }
  return chapters.map((ch) => {
    const taskCount = (ch.tasks && ch.tasks.length > 0) ? ch.tasks.length : 3;
    const subCount = taskCount * 3;
    const progressVal = ch.progress || 0;
    const svgDoneCount = Math.round((progressVal / 100) * subCount);
    return {
      id: ch.id.toLowerCase(),
      chapterNumber: ch.chapterNumber,
      title: ch.title,
      part: ch.part,
      partNumber: ch.partNumber,
      status: ch.status,
      phase: ch.phase || 'P5',
      progress: progressVal,
      topicsCount: taskCount,
      subtopicsCount: subCount,
      svgTotal: subCount,
      svgDone: svgDoneCount,
      imgTotal: subCount,
      imgDone: svgDoneCount,
      lastUpdated: '2026-11-19',
      thesis: `Comprehensive curriculum blueprint for ${ch.title} covering MPPSC syllabus requirements.`,
      exam_scope: `Prelims factual recall and Mains analytical questions for ${ch.title}`,
    };
  });
}

export default function BlueprintsList() {
  const params = useParams();
  const rawSubject = typeof params?.subject === 'string' ? params.subject : (Array.isArray(params?.subject) ? params.subject[0] : 'polity');
  const subject = rawSubject.toLowerCase();
  const subjectData = getSubjectData(subject);
  const blueprints = getSubjectBlueprints(subject);

  const [searchQuery, setSearchQuery] = useState('');
  const [statusFilter, setStatusFilter] = useState<'all' | 'completed' | 'in-progress' | 'queued'>('all');
  const [viewMode, setViewMode] = useState<'table' | 'cards'>('table');

  const filteredBlueprints = blueprints.filter((bp: any) => {
    const matchesSearch = bp.title.toLowerCase().includes(searchQuery.toLowerCase()) || 
                          bp.chapterNumber.toLowerCase().includes(searchQuery.toLowerCase()) ||
                          bp.part.toLowerCase().includes(searchQuery.toLowerCase());
    const matchesStatus = statusFilter === 'all' || bp.status === statusFilter;
    return matchesSearch && matchesStatus;
  });

  const totalBlueprints = blueprints.length;
  const completedBlueprints = blueprints.filter((bp: any) => bp.status === 'completed').length;
  const inProgressBlueprints = blueprints.filter((bp: any) => bp.status === 'in-progress').length;
  const queuedBlueprints = blueprints.filter((bp: any) => bp.status === 'queued').length;
  const totalSubtopics = blueprints.reduce((sum: number, bp: any) => sum + (bp.subtopicsCount || 0), 0);
  const totalSvgs = blueprints.reduce((sum: number, bp: any) => sum + (bp.svgDone || 0), 0);

  return (
    <div className="min-h-screen bg-parchment-50">
      {/* Top Header */}
      <header className="bg-white border-b border-parchment-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div className="flex items-center gap-3">
              <Link 
                href={`/subject/${subject}`}
                className="btn-ghost p-2 text-ink-600 hover:text-ink-900"
                title="Back to Subject Hub"
              >
                <ChevronLeft className="w-5 h-5" />
              </Link>
              <div>
                <div className="flex items-center gap-2">
                  <span className="badge badge-info uppercase text-xs font-mono">{subject}</span>
                  <h1 className="text-2xl font-bold text-ink-900">
                    {subjectData?.name || 'Subject'} Blueprints
                  </h1>
                </div>
                <p className="text-sm text-ink-500 mt-0.5">
                  Master architecture, pedagogical hierarchy, and station specs
                </p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <div className="join">
                <button
                  onClick={() => setViewMode('table')}
                  className={cn('btn-ghost px-3 py-1.5 text-xs', viewMode === 'table' && 'bg-parchment-200 text-ink-900 font-semibold')}
                >
                  Table
                </button>
                <button
                  onClick={() => setViewMode('cards')}
                  className={cn('btn-ghost px-3 py-1.5 text-xs', viewMode === 'cards' && 'bg-parchment-200 text-ink-900 font-semibold')}
                >
                  Cards
                </button>
              </div>
              <Link 
                href={`/subject/${subject}`}
                className="btn-secondary text-xs flex items-center gap-1.5"
              >
                <Layers className="w-3.5 h-3.5" />
                Subject Hub
              </Link>
            </div>
          </div>
        </div>
      </header>

      {/* Main Container */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 space-y-6">
        {/* Metric Cards */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div className="card p-4">
            <p className="text-xs text-ink-500 font-medium uppercase">Total Blueprints</p>
            <p className="text-2xl font-bold text-ink-900 mt-1 font-mono">{totalBlueprints}</p>
            <p className="text-xs text-ink-500 mt-1">{totalSubtopics} mapped stations</p>
          </div>
          <div className="card p-4">
            <p className="text-xs text-ink-500 font-medium uppercase">Completed</p>
            <p className="text-2xl font-bold text-emerald-600 mt-1 font-mono">{completedBlueprints}</p>
            <p className="text-xs text-ink-500 mt-1">Production ready</p>
          </div>
          <div className="card p-4">
            <p className="text-xs text-ink-500 font-medium uppercase">In Progress</p>
            <p className="text-2xl font-bold text-blue-600 mt-1 font-mono">{inProgressBlueprints}</p>
            <p className="text-xs text-ink-500 mt-1">Active sprint tasks</p>
          </div>
          <div className="card p-4">
            <p className="text-xs text-ink-500 font-medium uppercase">SVGs Generated</p>
            <p className="text-2xl font-bold text-amber-600 mt-1 font-mono">{totalSvgs}</p>
            <p className="text-xs text-ink-500 mt-1">Vector visual assets</p>
          </div>
        </div>

        {/* Filter and Search Bar */}
        <div className="card p-4">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="relative flex-1 max-w-md">
              <Search className="w-4 h-4 text-ink-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                placeholder="Search by chapter, title, or part..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="input pl-9 pr-4 py-1.5 w-full text-sm"
              />
            </div>
            <div className="flex items-center gap-2">
              <select
                value={statusFilter}
                onChange={(e) => setStatusFilter(e.target.value as any)}
                className="input py-1.5 px-3 text-sm"
              >
                <option value="all">All Statuses</option>
                <option value="completed">Completed</option>
                <option value="in-progress">In Progress</option>
                <option value="queued">Queued</option>
              </select>
            </div>
          </div>
        </div>

        {/* Results List */}
        {filteredBlueprints.length === 0 ? (
          <div className="card p-12 text-center">
            <FileText className="w-12 h-12 text-ink-300 mx-auto mb-3" />
            <h3 className="text-lg font-semibold text-ink-800">No Blueprints Found</h3>
            <p className="text-sm text-ink-500 mt-1">
              No blueprints match your search criteria. Clear filters to see all blueprints.
            </p>
          </div>
        ) : viewMode === 'table' ? (
          <BlueprintTable blueprints={filteredBlueprints} subject={subject} />
        ) : (
          <BlueprintCards blueprints={filteredBlueprints} subject={subject} />
        )}
      </main>
    </div>
  );
}

function BlueprintTable({ blueprints, subject }: { blueprints: any[]; subject: string }) {
  return (
    <div className="card overflow-hidden">
      <div className="overflow-x-auto">
        <table className="data-table">
          <thead>
            <tr>
              <th className="w-10">#</th>
              <th>Blueprint Title</th>
              <th className="w-24">Chapter</th>
              <th className="w-48">Part</th>
              <th className="w-28">Status</th>
              <th className="w-20">Phase</th>
              <th className="w-36">Progress</th>
              <th className="w-28">SVGs</th>
              <th className="w-28">Subtopics</th>
              <th className="w-28 text-right">Actions</th>
            </tr>
          </thead>
          <tbody>
            {blueprints.map((bp, index) => (
              <tr key={bp.id} className="hover:bg-parchment-100/60 transition-colors">
                <td className="font-mono text-xs text-ink-400">{index + 1}</td>
                <td>
                  <Link 
                    href={`/subject/${subject}/blueprints/${bp.id}`}
                    className="font-semibold text-ink-900 hover:text-blue transition-colors flex items-center gap-2 group"
                  >
                    <span>{bp.title}</span>
                    <Eye className="w-3.5 h-3.5 text-ink-400 opacity-0 group-hover:opacity-100 transition-opacity" />
                  </Link>
                </td>
                <td className="font-mono text-sm font-semibold text-ink-700">
                  {bp.chapterNumber}
                </td>
                <td className="text-xs text-ink-600 truncate max-w-xs">{bp.part}</td>
                <td>
                  <span className={cn('badge text-xs', 
                    bp.status === 'completed' ? 'badge-success' :
                    bp.status === 'in-progress' ? 'badge-info' :
                    'badge-warning')}>
                    {bp.status}
                  </span>
                </td>
                <td className="font-mono text-xs text-ink-500">{bp.phase}</td>
                <td>
                  <div className="flex items-center gap-2">
                    <div className="w-20 bg-parchment-200 rounded-full h-1.5 overflow-hidden">
                      <div 
                        className={cn('h-full rounded-full', 
                          bp.progress === 100 ? 'bg-emerald-500' : 
                          bp.status === 'in-progress' ? 'bg-blue-500' : 'bg-amber-500'
                        )} 
                        style={{ width: `${bp.progress}%` }} 
                      />
                    </div>
                    <span className="text-xs font-mono font-medium text-ink-700">{bp.progress}%</span>
                  </div>
                </td>
                <td className="text-xs font-mono text-ink-600">
                  {bp.svgDone}/{bp.svgTotal}
                </td>
                <td className="text-xs font-mono text-ink-600">
                  {bp.subtopicsCount}
                </td>
                <td className="text-right">
                  <Link 
                    href={`/subject/${subject}/blueprints/${bp.id}`}
                    className="btn-secondary text-xs px-2.5 py-1 inline-flex items-center gap-1 font-medium"
                  >
                    <Eye className="w-3 h-3" />
                    View
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

function BlueprintCards({ blueprints, subject }: { blueprints: any[]; subject: string }) {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
      {blueprints.map((bp) => (
        <Link 
          key={bp.id} 
          href={`/subject/${subject}/blueprints/${bp.id}`} 
          className="card p-5 hover:border-blue/50 hover:shadow-md transition-all group block"
        >
          <div className="flex items-start justify-between gap-3 mb-3">
            <div className="w-9 h-9 rounded-lg bg-blue/10 text-blue flex items-center justify-center flex-shrink-0 group-hover:bg-blue group-hover:text-white transition-colors">
              <FileText className="w-4 h-4" />
            </div>
            <span className={cn('badge text-xs', 
              bp.status === 'completed' ? 'badge-success' :
              bp.status === 'in-progress' ? 'badge-info' :
              'badge-warning')}>
              {bp.status}
            </span>
          </div>

          <h3 className="font-bold text-ink-900 group-hover:text-blue transition-colors line-clamp-1 mb-1">
            {bp.title}
          </h3>
          <p className="text-xs text-ink-500 mb-3">
            <span className="font-mono font-semibold">Chapter {bp.chapterNumber}</span> | {bp.part}
          </p>
          
          <div className="grid grid-cols-3 gap-2 py-2 px-3 bg-parchment-100 rounded-lg text-center mb-3">
            <div>
              <p className="text-[10px] text-ink-500 uppercase">Stations</p>
              <p className="text-xs font-bold font-mono text-ink-800">{bp.subtopicsCount}</p>
            </div>
            <div>
              <p className="text-[10px] text-ink-500 uppercase">SVGs</p>
              <p className="text-xs font-bold font-mono text-ink-800">{bp.svgDone}/{bp.svgTotal}</p>
            </div>
            <div>
              <p className="text-[10px] text-ink-500 uppercase">Phase</p>
              <p className="text-xs font-bold font-mono text-ink-800">{bp.phase}</p>
            </div>
          </div>
          
          <div className="flex items-center justify-between text-xs">
            <div className="flex items-center gap-2 flex-1 mr-3">
              <div className="flex-1 bg-parchment-200 rounded-full h-1.5 overflow-hidden">
                <div 
                  className={cn('h-full rounded-full', 
                    bp.progress === 100 ? 'bg-emerald-500' : 
                    bp.status === 'in-progress' ? 'bg-blue-500' : 'bg-amber-500'
                  )} 
                  style={{ width: `${bp.progress}%` }} 
                />
              </div>
              <span className="font-mono font-semibold text-ink-700">{bp.progress}%</span>
            </div>
            <span className="text-blue font-semibold group-hover:underline">Explore &rarr;</span>
          </div>
        </Link>
      ))}
    </div>
  );
}
