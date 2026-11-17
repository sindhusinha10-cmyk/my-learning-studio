'use client';

import { useParams } from 'next/navigation';
import Link from 'next/link';
import { 
  ChevronLeft, 
  ChevronRight,
  FileText, 
  Download,
  Copy,
  Eye,
  Search,
  Minimize2,
  Maximize2
} from 'lucide-react';
import { useState, useEffect } from 'react';
import { cn } from '@/lib/utils';
import { getSubjectData, Subject } from '@/lib/subjectData';
import { getSubjectPoc, getPocTopic } from '@/lib/subjectPocData';

interface PocDetailProps {
  params: Promise<{ subject: string; topicId: string }>;
}

export default function PocDetail() {
  const params = useParams();
  const subjectSlug = typeof params?.subject === 'string' ? params.subject : 'polity';
  const rawTopicId = typeof params?.topicId === 'string' ? params.topicId : (Array.isArray(params?.topicId) ? params.topicId[0] : '');
  
  const subject = getSubjectData(subjectSlug);
  const pocTopic = getPocTopic(subjectSlug, rawTopicId);

  if (!subject || !pocTopic) return null;

  const [viewMode, setViewMode] = useState<'rendered' | 'raw'>('rendered');
  const [searchQuery, setSearchQuery] = useState('');
  const [matches, setMatches] = useState<number[]>([]);
  const [currentMatch, setCurrentMatch] = useState(0);

  useEffect(() => {
    if (searchQuery.trim()) {
      const content = pocTopic.fullText.toLowerCase();
      const query = searchQuery.toLowerCase();
      const indices: number[] = [];
      let index = content.indexOf(query);
      while (index !== -1) {
        indices.push(index);
        index = content.indexOf(query, index + 1);
      }
      setMatches(indices);
      setCurrentMatch(0);
    } else {
      setMatches([]);
      setCurrentMatch(0);
    }
  }, [searchQuery, pocTopic.fullText]);

  const scrollToMatch = (matchIndex: number) => {
    if (matches.length === 0) return;
    const idx = Math.max(0, Math.min(matchIndex, matches.length - 1));
    setCurrentMatch(idx);
    const element = document.getElementById(`match-${idx}`);
    if (element) {
      element.scrollIntoView({ behavior: 'smooth', block: 'center' });
      element.classList.add('bg-yellow-200');
      setTimeout(() => element.classList.remove('bg-yellow-200'), 2000);
    }
  };

  return (
    <div className="min-h-screen bg-parchment-50 flex">
      {/* Sidebar */}
      <aside className="fixed inset-y-0 left-0 z-40 w-64 bg-white border-r border-parchment-200 flex flex-col lg:translate-x-0">
        <div className="p-4 border-b border-parchment-200 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2">
            <span className="font-semibold text-ink-900 tracking-tight">THE FORGE</span>
          </Link>
        </div>
        
        <nav className="flex-1 p-3 space-y-1 overflow-y-auto">
          <Link href="/" className="sidebar-link">
            <span>📊</span>
            <span>Dashboard</span>
          </Link>
          <Link href={`/subject/${subjectSlug}`} className="sidebar-link">
            <span>📚</span>
            <span>{subject.name}</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/blueprints`} className="sidebar-link">
            <span>📋</span>
            <span>Blueprints</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/poc/${rawTopicId}`} className="sidebar-link sidebar-link-active">
            <span>📄</span>
            <span>POC Dossier</span>
          </Link>
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 lg:ml-64 min-h-screen">
        {/* Top Bar */}
        <header className="sticky top-0 z-20 bg-white/95 backdrop-blur-sm border-b border-parchment-200">
          <div className="flex items-center justify-between px-6 py-4">
            <div className="flex items-center gap-4">
              <Link href={`/subject/${subjectSlug}`} className="flex items-center gap-2 text-ink-500 hover:text-ink-700 transition-colors">
                <ChevronLeft className="w-4 h-4" />
                <span className="text-sm font-medium">{subject.name}</span>
              </Link>
              
              <div className="flex items-center gap-2">
                <span className="text-xs font-mono text-ink-500">{rawTopicId}</span>
              </div>
            </div>
            
            <div className="flex items-center gap-3">
              <div className="flex items-center gap-2">
                <span className={cn(
                  'px-2 py-1 rounded text-xs font-medium',
                  viewMode === 'rendered' ? 'bg-blue-100 text-blue-800' : 'bg-parchment-100 text-ink-600'
                )} onClick={() => setViewMode('rendered')}>
                  Rendered
                </span>
                <span className={cn(
                  'px-2 py-1 rounded text-xs font-medium',
                  viewMode === 'raw' ? 'bg-amber-100 text-amber-800' : 'bg-parchment-100 text-ink-600'
                )} onClick={() => setViewMode('raw')}>
                  Raw Markdown
                </span>
              </div>
              <div className="relative">
                <Search className="absolute left-2 top-1/2 -translate-y-1/2 w-4 h-4 text-ink-400" />
                <input
                  type="text"
                  placeholder="Search in document..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="input pl-10 pr-10 w-64"
                />
                {matches.length > 0 && (
                  <div className="absolute right-2 top-1/2 -translate-y-1/2 flex items-center gap-1">
                    <span className="text-xs text-ink-500">{currentMatch + 1} / {matches.length}</span>
                    <button onClick={() => scrollToMatch(currentMatch - 1)} className="p-1 text-ink-500 hover:text-ink-800" disabled={currentMatch === 0}>
                      <ChevronLeft className="w-4 h-4" />
                    </button>
                    <button onClick={() => scrollToMatch(currentMatch + 1)} className="p-1 text-ink-500 hover:text-ink-800" disabled={currentMatch === matches.length - 1}>
                      <ChevronRight className="w-4 h-4" />
                    </button>
                  </div>
                )}
              </div>
              <div className="flex items-center gap-1">
                <button onClick={() => navigator.clipboard.writeText(pocTopic.fullText)} className="btn-ghost p-2" title="Copy markdown">
                  <Copy className="w-4 h-4" />
                </button>
                <button onClick={() => window.print()} className="btn-ghost p-2" title="Print">
                  <FileText className="w-4 h-4" />
                </button>
              </div>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="p-6 max-w-5xl mx-auto">
          {/* Header */}
          <div className="mb-8">
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
              <div>
                <div className="flex items-center gap-3 mb-2">
                  <span className="badge badge-blue">{subject.slug}</span>
                  <span className="badge badge-sage">POC Dossier</span>
                </div>
                <h1 className="text-3xl font-bold text-ink-900 tracking-tight">{pocTopic.title}</h1>
                <p className="text-ink-600 mt-1">Full markdown dossier for {subject.name} • {pocTopic.fullText.length} characters • {pocTopic.fullText.split('\n').length} lines</p>
              </div>
            </div>
          </div>

          {/* Content */}
          <div className="card p-8 bg-white border border-parchment-200 shadow-sm">
            {viewMode === 'rendered' ? (
              <div 
                className="prose prose-lg max-w-none text-ink-800 leading-relaxed"
                dangerouslySetInnerHTML={{ __html: markdownToHtml(pocTopic.fullText) }}
              />
            ) : (
              <div className="font-mono text-sm bg-parchment-50 p-6 rounded-lg border border-parchment-200 overflow-x-auto whitespace-pre-wrap">
                {pocTopic.fullText}
              </div>
            )}
          </div>

          {/* Metadata Footer */}
          <div className="mt-6 p-4 bg-parchment-50 rounded-lg border border-parchment-200">
            <h3 className="font-semibold text-ink-900 mb-2">Document Metadata</h3>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 text-sm">
              <div>
                <span className="text-ink-500">Subject:</span>
                <span className="ml-2 font-mono text-ink-800">{subject.name}</span>
              </div>
              <div>
                <span className="text-ink-500">Topic ID:</span>
                <span className="ml-2 font-mono text-ink-800">{rawTopicId}</span>
              </div>
              <div>
                <span className="text-ink-500">Lines:</span>
                <span className="ml-2 font-mono text-ink-800">{pocTopic.fullText.split('\n').length}</span>
              </div>
              <div>
                <span className="text-ink-500">Characters:</span>
                <span className="ml-2 font-mono text-ink-800">{pocTopic.fullText.length.toLocaleString()}</span>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

function markdownToHtml(markdown: string): string {
  // Simple markdown to HTML conversion for basic elements
  return markdown
    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.+?)\*/g, '<em>$1</em>')
    .replace(/`(.+?)`/g, '<code class="bg-parchment-200 px-1 rounded">$1</code>')
    .replace(/^- (.*$)/gim, '<li>$1</li>')
    .replace(/^\d+\. (.*$)/gim, '<li>$1</li>')
    .replace(/\n\n/g, '</p><p>')
    .replace(/\n/g, '<br>');
}