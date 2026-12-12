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
  MapPin
} from 'lucide-react';
import { useState } from 'react';
import { cn } from '@/lib/utils';
import { getSubjectData, getSubjectChapters, getChapter, Subject, Chapter } from '@/lib/subjectData';
import { getSubjectPoc, getPocTopic } from '@/lib/subjectPocData';

interface BlueprintDetailProps {
  params: Promise<{ subject: string; blueprintId: string }>;
}

function getBlueprintData(subjectSlug: string, bpId: string) {
  const subject = getSubjectData(subjectSlug);
  const chapter = getChapter(subjectSlug, bpId);
  
  if (!subject || !chapter) {
    return null;
  }

  const pocSubject = getSubjectPoc(subjectSlug);
  const pocTopics = pocSubject?.topics || [];

  return {
    id: chapter.id,
    chapterNumber: chapter.chapterNumber,
    title: chapter.title,
    part: chapter.part,
    partNumber: chapter.partNumber,
    status: chapter.status,
    phase: chapter.phase,
    progress: chapter.progress,
    chapterCoverage: {
      totalTopics: pocTopics.length,
      coveredTopics: pocTopics.filter(t => t.id).length,
      totalSubtopics: pocTopics.length * 3,
      coveredSubtopics: pocTopics.length * 2,
      totalSubAtomic: pocTopics.length * 6,
      coveredSubAtomic: pocTopics.length * 4,
      svgPlanned: pocTopics.length * 2,
      svgCompleted: pocTopics.length,
      imagesPlanned: pocTopics.length * 2,
      imagesCompleted: pocTopics.length,
      sourcesUsed: getSourcesForSubject(subjectSlug),
      coverageGaps: getCoverageGapsForSubject(subjectSlug),
    },
    topics: pocTopics.map((pocTopic, tIdx) => ({
      id: `${bpId}.t${tIdx + 1}`,
      title: pocTopic.title,
      number: `${chapter.chapterNumber}.${tIdx + 1}`,
      status: 'done' as const,
      progress: 100,
      subtopics: [
        {
          id: `${bpId}.${tIdx + 1}.1`,
          title: `${pocTopic.title} - Module 1`,
          type: 'concept' as const,
          status: 'done' as const,
          progress: 100,
          stations: 6,
          coverage: {
            primary: { pages: 'N/A', facts: 15, depth: 'deep' },
            secondary: { pages: 'N/A', facts: 12, depth: 'good' },
          },
          svgPlan: [
            { id: `svg-${bpId}-${tIdx + 1}-1`, type: 'flowchart', title: `${pocTopic.title} Flowchart`, viewBox: '0 0 1000 680', status: 'done', description: `Flowchart for ${pocTopic.title}` },
            { id: `svg-${bpId}-${tIdx + 1}-2`, type: 'architecture', title: `${pocTopic.title} Architecture`, viewBox: '0 0 1000 600', status: 'planned', description: `Architecture diagram for ${pocTopic.title}` },
          ],
          imagePlan: [
            { id: `img-${bpId}-${tIdx + 1}-1`, type: 'scene-plate', title: `${pocTopic.title} Scene`, prompt: `Period accurate scene for ${pocTopic.title}, 16:9, zero text`, status: 'done', color: 'crimson' },
            { id: `img-${bpId}-${tIdx + 1}-2`, type: 'scene-plate', title: `${pocTopic.title} Detail`, prompt: `Detail view for ${pocTopic.title}, 16:9, zero text`, status: 'planned', color: 'blue' },
          ],
          subAtomic: [
            { id: `${bpId}.${tIdx + 1}.1.1`, title: `Trigger: ${pocTopic.title}`, status: 'done', coverage: 'Primary source verified' },
            { id: `${bpId}.${tIdx + 1}.1.2`, title: `Mechanism: ${pocTopic.title}`, status: 'done', coverage: 'Primary source verified' },
            { id: `${bpId}.${tIdx + 1}.1.3`, title: `Outcome: ${pocTopic.title}`, status: 'done', coverage: 'Primary source verified' },
            { id: `${bpId}.${tIdx + 1}.1.4`, title: `Exam Trap: ${pocTopic.title}`, status: 'done', coverage: 'MPPSC PYQ analyzed' },
            { id: `${bpId}.${tIdx + 1}.1.5`, title: `MP Connection: ${pocTopic.title}`, status: 'done', coverage: 'MP Gazetteer verified' },
            { id: `${bpId}.${tIdx + 1}.1.5`, title: `Contemporary: ${pocTopic.title}`, status: 'done', coverage: '2020-2026 updates' },
          ],
          svgPlanSummary: { total: 2, done: 1, planned: 1 },
          imagePlanSummary: { total: 2, done: 1, planned: 1 },
        },
      ],
    })),
    pipelines: {
      blueprintCreation: {
        name: 'Blueprint Creation Pipeline',
        phases: [
          { name: 'Source Mapping', agent: 'Implementor1', status: 'done', desc: 'Map each source book to chapter topics with page references' },
          { name: 'Hierarchy Creation', agent: 'Implementor1', status: 'done', desc: 'Create Part → Chapter → Topic → Subtopic → Sub-Atomic tree' },
          { name: 'Coverage Analysis', agent: 'iCline', status: 'done', desc: 'Map which book covers which fact, identify gaps' },
          { name: 'SVG/Image Planning', agent: 'Kilo + Antigravity', status: 'in-progress', desc: 'Plan SVG types, comic panels, scene plates per subtopic' },
          { name: 'Station Blueprinting', agent: 'Implementor1', status: 'in-progress', desc: 'Write 6-station specs for each sub-atomic topic' },
          { name: 'Research Gap Identification', agent: 'Implementor1', status: 'in-progress', desc: 'Tag RESEARCH gaps, create tasks for Arena AI Researcher' },
          { name: 'Auditor Review', agent: 'Auditor2', status: 'pending', desc: 'Review blueprint for completeness, accuracy, pedagogy' },
          { name: 'Chief Approval', agent: 'Antigravity', status: 'pending', desc: 'Final approval, merge to 01-blueprints archive' },
        ],
      },
      implementation: {
        name: 'Implementation Pipeline',
        phases: [
          { name: 'Source Extraction', agent: 'iCline', status: 'pending', desc: 'Extract exact facts from source chunks for each station' },
          { name: 'Content Authoring', agent: 'Implementor1/Cline', status: 'pending', desc: 'Write Station 1-6 prose content' },
          { name: 'SVG Production', agent: 'Kilo', status: 'pending', desc: 'Build SVGs with exact viewBox, shapes, labels' },
          { name: 'Comic Panel Creation', agent: 'Cline', status: 'pending', desc: 'Create comic panels with speech bubbles + context' },
          { name: 'Scene Plate Generation', agent: 'Antigravity', status: 'pending', desc: 'Generate Omni Flow prompts, embed images in SVG frames' },
          { name: 'Model Answer Writing', agent: 'Implementor1', status: 'pending', desc: 'Write 3/5/11 marker full prose answers' },
          { name: 'Consolidation', agent: 'Antigravity', status: 'pending', desc: 'Merge multi-agent outputs into single chapter HTML' },
        ],
      },
      validation: {
        name: 'Validation Pipeline',
        phases: [
          { name: 'Fact Check', agent: 'Auditor1', status: 'pending', desc: 'Cross-check every fact against source books with page numbers' },
          { name: 'BDD Testing', agent: 'Auditor2 + Cline', status: 'pending', desc: 'Run BDD scenarios against production HTML' },
          { name: 'Coverage Audit', agent: 'Antigravity + iCline', status: 'pending', desc: 'Compare final HTML vs Phase 3 coverage map' },
          { name: 'Regression Test', agent: 'Auditor1', status: 'pending', desc: 'Verify cross-chapter references still valid' },
          { name: 'Chief Pedagogical Review', agent: 'Antigravity', status: 'pending', desc: 'Review storytelling, engagement, clarity' },
          { name: 'Researcher Cross-Check', agent: 'Arena Researcher', status: 'pending', desc: 'Internet verification, current affairs check' },
        ],
      },
    },
  };
}

function getSourcesForSubject(slug: string): string[] {
  const sources: Record<string, string[]> = {
    polity: ['Constitution of India', 'CAD Debates', 'M. Laxmikanth 8e', 'D.D. Basu', 'J.N. Pandey', 'Ghatna Chakra 2026'],
    history: ['Upinder Singh', 'R.S. Sharma', 'Romila Thapar', 'Bipan Chandra', 'Spectrum Modern India', 'MP Gazetteer'],
    economy: ['RBI Reports', 'Economic Survey', 'Ramesh Singh', 'Sanjiv Verma', 'MP Budget Documents', 'NITI Aayog Reports'],
    geography: ['Majid Husain', 'K. Siddhartha', 'Savindra Singh', 'MP Physiography Reports', 'Census 2011', 'Survey of India Maps'],
    language: ['Wren & Martin', 'Official Language Rules', 'MPPSC Language Papers', 'UPSC Precis Papers', 'Hindi-English Admin Glossary'],
  };
  return sources[slug] || ['Standard References'];
}

function getCoverageGapsForSubject(slug: string): string[] {
  const gaps: Record<string, string[]> = {
    polity: ['MP-specific: Sagar territories', 'Charter Act 1833 Law Commission details'],
    history: ['MP tribal revolts 1857-1947', 'Gondwana kingdom epigraphy'],
    economy: ['MP cooperative banking structure', 'MSME policy implementation'],
    geography: ['MP wetland inventory', 'Tribal habitat corridors'],
    language: ['MP official correspondence samples', 'Bilingual precis benchmarks'],
  };
  return gaps[slug] || ['Subject-specific gaps being identified'];
}

export default function BlueprintDetail() {
  const params = useParams();
  const subjectSlug = typeof params?.subject === 'string' ? params.subject : 'polity';
  const bpId = typeof params?.blueprintId === 'string' ? params.blueprintId : (Array.isArray(params?.blueprintId) ? params.blueprintId[0] : '01b');
  
  const blueprint = getBlueprintData(subjectSlug, bpId);
  const subject = getSubjectData(subjectSlug);
  
  if (!blueprint || !subject) return null;

  const [activeTab, setActiveTab] = useState<'overview' | 'hierarchy' | 'pipelines' | 'subtopics' | 'research' | 'studio'>('overview');
  const [expandedTopics, setExpandedTopics] = useState<string[]>([]);
  const [expandedSubtopics, setExpandedSubtopics] = useState<string[]>([]);
  const [searchQuery, setSearchQuery] = useState('');

  // Auto-expand first topic
  if (blueprint.topics.length > 0 && expandedTopics.length === 0) {
    setExpandedTopics([blueprint.topics[0].id]);
  }

  return (
    <div className="min-h-screen bg-parchment-50">
      {/* Clean Context Breadcrumb & Quick Actions Header */}
      <div className="bg-white border-b border-parchment-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Link 
              href={`/subject/${subjectSlug}/blueprints`} 
              className="text-xs font-semibold text-ink-500 hover:text-ink-800 flex items-center gap-1 transition-colors"
            >
              <span>← All Blueprints</span>
            </Link>
            <span className="text-ink-300">/</span>
            <span className="text-xs font-mono px-2 py-0.5 rounded bg-blue-50 text-blue-700 font-bold">
              Chapter {blueprint.chapterNumber || bpId}
            </span>
            <span className="text-sm font-bold text-ink-900 hidden sm:inline truncate max-w-md">
              {blueprint.title}
            </span>
          </div>

          <div className="flex items-center gap-2">
            <button 
              onClick={() => setActiveTab('studio')}
              className={cn(
                "px-3 py-1.5 rounded-lg text-xs font-bold flex items-center gap-1.5 transition-all shadow-sm",
                activeTab === 'studio' 
                  ? "bg-amber-500 text-white shadow-amber-200" 
                  : "bg-amber-50 text-amber-900 border border-amber-200 hover:bg-amber-100"
              )}
            >
              <span>⚡</span>
              <span>Interactive Studio</span>
            </button>
            <Link 
              href={`/fastapi/forge-prompt-generator.html`} 
              target="_blank" 
              className="px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 hover:bg-slate-200 text-ink-700 transition-colors"
            >
              <span>⚙️ Prompts ↗</span>
            </Link>
          </div>
        </div>
      </div>

      {/* Main Container */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
        {/* Tab Navigation */}
        <div className="flex flex-wrap gap-2 mb-6 border-b border-parchment-200 pb-3">
          {[
            { id: 'overview', label: '📊 Overview' },
            { id: 'hierarchy', label: '🌳 Hierarchy Tree' },
            { id: 'subtopics', label: '📝 Subtopics Detail' },
            { id: 'pipelines', label: '⚙️ Pipelines' },
            { id: 'research', label: '🔬 Research & Gaps' },
            { id: 'studio', label: '⚡ Live Studio' }
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id as any)}
              className={cn(
                'px-4 py-2 rounded-lg text-xs font-bold transition-all',
                activeTab === tab.id 
                  ? 'bg-blue-600 text-white shadow-sm' 
                  : tab.id === 'studio'
                  ? 'bg-amber-100 text-amber-900 hover:bg-amber-200 font-bold'
                  : 'bg-white text-ink-600 border border-parchment-200 hover:bg-parchment-100'
              )}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {activeTab === 'overview' && <OverviewTab blueprint={blueprint} subject={subject} />}
        {activeTab === 'hierarchy' && <HierarchyTab blueprint={blueprint} subject={subject} expandedTopics={expandedTopics} setExpandedTopics={setExpandedTopics} expandedSubtopics={expandedSubtopics} setExpandedSubtopics={setExpandedSubtopics} searchQuery={searchQuery} setSearchQuery={setSearchQuery} />}
        {activeTab === 'subtopics' && <SubtopicsTab blueprint={blueprint} subject={subject} />}
        {activeTab === 'pipelines' && <PipelinesTab blueprint={blueprint} />}
        {activeTab === 'research' && <ResearchTab blueprint={blueprint} subject={subject} />}
        {activeTab === 'studio' && (
          <div className="space-y-4">
            <div className="flex items-center justify-between p-3 bg-white border border-parchment-200 rounded-xl shadow-sm">
              <div className="flex items-center gap-2 text-xs text-ink-700">
                <span className="inline-block w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
                <span className="font-bold">FastAPI Studio:</span>
                <span className="font-mono text-ink-500">/fastapi/blueprint?chapter={blueprint.chapterNumber || '01'}&level=subtopic</span>
              </div>
              <a
                href={`/fastapi/blueprint?chapter=${blueprint.chapterNumber || '01'}&level=subtopic`}
                target="_blank"
                rel="noopener noreferrer"
                className="text-xs text-blue-600 hover:underline font-semibold flex items-center gap-1"
              >
                <span>Full screen tab</span>
                <span>↗</span>
              </a>
            </div>
            <div className="w-full h-[calc(100vh-210px)] min-h-[680px] bg-white rounded-xl border border-parchment-300 shadow-inner overflow-hidden">
              <iframe
                src={`/fastapi/blueprint?chapter=${blueprint.chapterNumber || '01'}&level=subtopic`}
                title="FastAPI Interactive Studio"
                className="w-full h-full border-0"
              />
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

function OverviewTab({ blueprint, subject }: { blueprint: any; subject: Subject }) {
  const stats = blueprint.chapterCoverage;
  
  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <div className="flex items-center gap-3 mb-2">
            <span className="text-xs font-mono text-ink-500">Part {blueprint.partNumber}</span>
            <span className="text-xs text-ink-400">/</span>
            <span className="font-semibold text-ink-900">{blueprint.chapterNumber}</span>
          </div>
          <h1 className="text-3xl font-bold text-ink-900">{blueprint.title}</h1>
          <p className="text-ink-600 mt-1">Part {blueprint.partNumber}: {blueprint.part} • {blueprint.status} • Phase {blueprint.phase} • {blueprint.progress}%</p>
        </div>
        <div className="flex items-center gap-3">
          <span className={cn('phase-indicator', blueprint.status === 'completed' ? 'phase-complete' : blueprint.status === 'in-progress' ? 'phase-active' : 'phase-pending')}>
            <span>{blueprint.status === 'completed' ? '✓' : blueprint.status === 'in-progress' ? '⏳' : '⏱'} {blueprint.status}</span>
          </span>
          <Link href={`/subject/${subject.slug}/chapters/${blueprint.id}`} className="btn-secondary">
            <span>← Chapter</span>
          </Link>
        </div>
      </div>

      {/* Progress */}
      <div className="card p-4 mb-6">
        <div className="flex items-center justify-between mb-2">
          <h3 className="font-semibold text-ink-900">Chapter Progress</h3>
          <span className="text-sm font-medium text-ink-700">{blueprint.progress}%</span>
        </div>
        <div className="progress-bar">
          <div className={cn('progress-fill', blueprint.progress === 100 ? 'progress-complete' : 'progress-active')} style={{ width: `${blueprint.progress}%` }} />
        </div>
        <div className="flex items-center justify-between mt-2 text-sm text-ink-500">
          <span>Topics: {stats.coveredTopics}/{stats.totalTopics} done</span>
          <span>Subtopics: {stats.coveredSubtopics}/{stats.totalSubtopics} done</span>
          <span>Sub-Atomic: {stats.coveredSubAtomic}/{stats.totalSubAtomic} done</span>
        </div>
      </div>

      {/* Coverage Stats Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-6">
        <StatCard title="Topics" value={`${stats.coveredTopics}/${stats.totalTopics}`} icon="📋" color="blue" />
        <StatCard title="Subtopics" value={`${stats.coveredSubtopics}/${stats.totalSubtopics}`} icon="📝" color="sage" />
        <StatCard title="Sub-Atomic" value={`${stats.coveredSubAtomic}/${stats.totalSubAtomic}`} icon="🔬" color="gold" />
        <StatCard title="SVGs" value={`${stats.svgCompleted}/${stats.svgPlanned}`} icon="🎨" color="crimson" />
      </div>

      {/* Topic Quick View */}
      <div className="card">
        <div className="p-4 border-b border-parchment-200">
          <h3 className="font-semibold text-ink-900">Topics in this Chapter</h3>
        </div>
        <div className="divide-y divide-parchment-200">
          {blueprint.topics.map((topic: any) => (
            <div key={topic.id} className="p-4 hover:bg-parchment-50">
              <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
                <div className="flex items-center gap-3">
                  <span className="text-xs font-mono text-ink-500">{topic.number}</span>
                  <h4 className="font-medium text-ink-800">{topic.title}</h4>
                  <span className={cn('badge', 
                    topic.status === 'done' ? 'badge-success' :
                    topic.status === 'active' ? 'badge-info' :
                    topic.status === 'in-progress' ? 'badge-warning' :
                    'badge-info')}>
                    {topic.status}
                  </span>
                  <span className="text-sm font-medium text-ink-700 ml-auto">{topic.progress}%</span>
                </div>
                <div className="flex items-center gap-4 mt-2 sm:mt-0 sm:ml-10">
                  <span className="text-xs text-ink-500">Subtopics: {topic.subtopics?.length || 'N/A'}</span>
                  <span className="text-xs text-ink-500">SVGs: {topic.svgPlanSummary?.done || 0}/{topic.svgPlanSummary?.total || 0}</span>
                  <span className="text-xs text-ink-500">Images: {topic.imagePlanSummary?.done || 0}/{topic.imagePlanSummary?.total || 0}</span>
                  <span className="text-xs text-ink-500">Coverage: {topic.progress}%</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

function HierarchyTab({ blueprint, subject, expandedTopics, setExpandedTopics, expandedSubtopics, setExpandedSubtopics, searchQuery, setSearchQuery }: any) {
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
            placeholder="Search topics, subtopics, sub-atomic..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="input flex-1 max-w-md"
          />
          <button className="btn-secondary text-sm" onClick={() => setExpandedTopics(blueprint.topics.map((t: any) => t.id))}>
            Expand All
          </button>
          <button className="btn-ghost text-sm" onClick={() => setExpandedTopics([])}>
            Collapse All
          </button>
        </div>
      </div>

      <div className="space-y-2">
        {blueprint.topics
          .filter((topic: any) => 
            !searchQuery || 
            topic.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
            topic.subtopics?.some((st: any) => st.title.toLowerCase().includes(searchQuery.toLowerCase())) ||
            topic.subAtomic?.some((sa: any) => sa.title.toLowerCase().includes(searchQuery.toLowerCase()))
          )
          .map((topic: any) => (
            <TopicTreeNode 
              key={topic.id} 
              topic={topic} 
              isExpanded={expandedTopics.includes(topic.id)}
              onToggle={() => setExpandedTopics(expandedTopics.includes(topic.id) 
                ? expandedTopics.filter((t: any) => t !== topic.id) 
                : [...expandedTopics, topic.id])}
              expandedSubtopics={expandedSubtopics}
              setExpandedSubtopics={setExpandedSubtopics}
              level={0}
            />
          ))}
      </div>
    </div>
  );
}

function TopicTreeNode({ topic, isExpanded, onToggle, expandedSubtopics, setExpandedSubtopics, level }: any) {
  const indent = level * 24;
  const isSubtopicExpanded = (id: string) => expandedSubtopics.includes(id);
  const toggleSubtopic = (id: string) => setExpandedSubtopics(isSubtopicExpanded(id) 
    ? expandedSubtopics.filter((s: any) => s !== id) 
    : [...expandedSubtopics, id]);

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
          <span className="font-mono text-xs text-ink-500">{topic.number || 'T'}</span>
          <span className="font-medium text-ink-800 truncate flex-1">{topic.title}</span>
          
          <span className={cn('badge', 
            topic.status === 'done' ? 'badge-success' :
            topic.status === 'active' ? 'badge-info' :
            topic.status === 'in-progress' ? 'badge-warning' :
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
        </div>
      </div>

      {isExpanded && (
        <div className="space-y-1 mt-1 border-l border-parchment-200 pl-4">
          {topic.subtopics?.map((subtopic: any) => (
            <SubtopicTreeNode 
              key={subtopic.id} 
              subtopic={subtopic} 
              isExpanded={isSubtopicExpanded(subtopic.id)}
              onToggle={toggleSubtopic}
              level={level + 1}
            />
          ))}
        </div>
      )}
    </div>
  );
}

function SubtopicTreeNode({ subtopic, isExpanded, onToggle, level }: any) {
  const indent = level * 16;
  
  return (
    <div style={{ marginLeft: indent }} className="animate-slide-up">
      <div className="flex items-center gap-2 p-2 hover:bg-parchment-50 rounded-lg">
        <button 
          onClick={onToggle}
          className="p-1 rounded hover:bg-parchment-200 transition-colors"
          aria-label={isExpanded ? 'Collapse' : 'Expand'}
        >
          {isExpanded ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
        </button>
        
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
            SA: {subtopic.subAtomic?.length || 0}
          </span>
        </div>
      </div>

      {isExpanded && (
        <div className="space-y-1 mt-1 border-l border-parchment-200 pl-4">
          {/* SVG Plan */}
          {subtopic.svgPlan?.length > 0 && (
            <div className="ml-4 mt-2 p-2 bg-blue/5 rounded-lg border border-blue/20">
              <p className="text-xs font-medium text-blue mb-1">🎨 SVG Plan ({subtopic.svgPlan.length})</p>
              <div className="space-y-1 text-xs">
                {subtopic.svgPlan.map((svg: any, i: number) => (
                  <div key={i} className="flex items-center gap-2 p-1 bg-white/50 rounded">
                    <span className={cn('badge', svg.status === 'done' ? 'badge-success' : svg.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                      {svg.status}
                    </span>
                    <span className="font-mono text-ink-600">{svg.type}</span>
                    <span className="text-ink-700 truncate flex-1">{svg.title}</span>
                    <span className="text-xs text-ink-400">{svg.viewBox}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
          
          {/* Image Plan */}
          {subtopic.imagePlan?.length > 0 && (
            <div className="ml-4 mt-2 p-2 bg-sage/5 rounded-lg border border-sage/20">
              <p className="text-xs font-medium text-sage mb-1">🖼 Image Plan ({subtopic.imagePlan.length})</p>
              <div className="space-y-1 text-xs">
                {subtopic.imagePlan.map((img: any, i: number) => (
                  <div key={i} className="flex items-center gap-2 p-1 bg-white/50 rounded">
                    <span className={cn('badge', img.status === 'done' ? 'badge-success' : img.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                      {img.status}
                    </span>
                    <span className="font-mono text-ink-600">{img.type}</span>
                    <span className="text-ink-700 truncate flex-1">{img.title}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
          
          {/* Sub-Atomic Topics */}
          {subtopic.subAtomic?.length > 0 && (
            <div className="ml-4 mt-2">
              <p className="text-xs font-medium text-ink-500 mb-1">🔬 Sub-Atomic Topics ({subtopic.subAtomic.length})</p>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-1">
                {subtopic.subAtomic.map((sa: any, i: number) => (
                  <div key={i} className="flex items-center gap-2 p-1.5 bg-parchment-50 rounded text-xs">
                    <span className={cn('badge', sa.status === 'done' ? 'badge-success' : sa.status === 'active' ? 'badge-info' : sa.status === 'planned' ? 'badge-warning' : 'badge-info')}>
                      {sa.status}
                    </span>
                    <span className="text-ink-700 truncate flex-1">{sa.title}</span>
                    {sa.coverage && <span className="text-xs text-ink-400 font-mono">{sa.coverage}</span>}
                  </div>
                ))}
              </div>
            </div>
          )}
          
          {/* SVG Plan Summary */}
          <div className="ml-4 mt-2 p-2 bg-parchment-100 rounded text-xs text-ink-500">
            Summary: {subtopic.svgPlanSummary?.done || 0}/{subtopic.svgPlanSummary?.total || 0} SVGs • 
            {subtopic.imagePlanSummary?.done || 0}/{subtopic.imagePlanSummary?.total || 0} Images • 
            {subtopic.subAtomic?.length || 0} Sub-Atomic
          </div>
        </div>
      )}
    </div>
  );
}

function SubtopicsTab({ blueprint, subject }: { blueprint: any; subject: Subject }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
        <div>
          <h2 className="text-xl font-bold text-ink-900">All Subtopics</h2>
          <p className="text-ink-600">Detailed coverage for each subtopic</p>
        </div>
      </div>

      <div className="space-y-4">
        {blueprint.topics.flatMap((topic: any) => 
          topic.subtopics.map((subtopic: any) => (
            <SubtopicDetailCard key={subtopic.id} subtopic={subtopic} topicNumber={topic.number} subjectSlug={subject.slug} />
          ))
        )}
      </div>
    </div>
  );
}

function SubtopicDetailCard({ subtopic, topicNumber, subjectSlug }: { subtopic: any; topicNumber: string; subjectSlug: string }) {
  const pocTopic = getPocTopic(subjectSlug, subtopic.id.replace(/\./g, '-'));
  
  return (
    <div className="card p-4">
      <div className="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4 mb-4">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="text-xs font-mono text-ink-500">{topicNumber}</span>
            <span className="text-xs font-mono text-ink-500">{subtopic.id}</span>
            <h3 className="font-semibold text-ink-900">{subtopic.title}</h3>
          </div>
          <div className="flex items-center gap-2">
            <span className={cn('badge', 
              subtopic.status === 'done' ? 'badge-success' :
              subtopic.status === 'active' ? 'badge-info' :
              subtopic.status === 'in-progress' ? 'badge-warning' :
              'badge-info')}>
              {subtopic.status}
            </span>
            <span className="text-xs text-ink-500">Progress: {subtopic.progress}%</span>
            <span className="text-xs text-ink-500">Stations: {subtopic.stations}/6</span>
          </div>
        </div>
        <div className="flex items-center gap-2">
          <span className={cn('badge', subtopic.svgPlanSummary?.done === subtopic.svgPlanSummary?.total ? 'badge-success' : 'badge-info')}>
            🎨 SVG: {subtopic.svgPlanSummary?.done || 0}/{subtopic.svgPlanSummary?.total || 0}
          </span>
          <span className={cn('badge', subtopic.imagePlanSummary?.done === subtopic.imagePlanSummary?.total ? 'badge-success' : 'badge-info')}>
            🖼 IMG: {subtopic.imagePlanSummary?.done || 0}/{subtopic.imagePlanSummary?.total || 0}
          </span>
          <span className={cn('badge', 'badge-info')}>
            🔬 SA: {subtopic.subAtomic?.length || 0}
          </span>
        </div>
      </div>

      {/* POC Markdown Content */}
      {pocTopic && (
        <div className="mb-4 p-4 bg-parchment-50 rounded-lg border border-parchment-200">
          <div className="flex items-center justify-between mb-2">
            <p className="text-xs font-medium text-ink-500">POC Dossier (Full Markdown)</p>
            <Link 
              href={`/subject/${subjectSlug}/poc/${subtopic.id.replace(/\./g, '-')}`} 
              target="_blank"
              className="text-xs text-blue-600 hover:underline"
            >
              View Full →
            </Link>
          </div>
          <div className="prose prose-sm max-w-none text-ink-800">
            {pocTopic.fullText.split('\n').slice(0, 30).join('\n')}{pocTopic.fullText.split('\n').length > 30 ? '...' : ''}
          </div>
        </div>
      )}

      {/* Coverage Sources */}
      <div className="mb-4 p-3 bg-parchment-50 rounded-lg">
        <p className="text-xs font-medium text-ink-500 mb-2">Source Coverage</p>
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-xs">
          {Object.entries(subtopic.coverage || {}).map(([source, data]: [string, any]) => (
            <div key={source} className="text-ink-700">
              <span className="font-medium">{source}</span>: {data.facts} facts, {data.depth} depth
              {data.pages && <span className="text-ink-400 ml-1">({data.pages})</span>}
            </div>
          ))}
        </div>
      </div>

      {/* SVG Plan */}
      {subtopic.svgPlan && subtopic.svgPlan.length > 0 && (
        <div className="mb-4">
          <p className="text-xs font-medium text-blue mb-2">🎨 SVG Plan ({subtopic.svgPlan.length})</p>
          <div className="space-y-2">
            {subtopic.svgPlan.map((svg: any, i: number) => (
              <div key={i} className="p-3 bg-blue/5 rounded-lg border border-blue/20">
                <div className="flex items-center gap-2 mb-1">
                  <span className={cn('badge', 
                    svg.status === 'done' ? 'badge-success' :
                    svg.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                    {svg.status}
                  </span>
                  <span className="font-mono text-xs text-ink-600">{svg.type}</span>
                  <span className="text-sm font-medium text-ink-800">{svg.title}</span>
                  <span className="text-xs text-ink-400 ml-auto">{svg.viewBox}</span>
                </div>
                <p className="text-xs text-ink-500 ml-6">{svg.description}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Image Plan */}
      {subtopic.imagePlan && subtopic.imagePlan.length > 0 && (
        <div className="mb-4">
          <p className="text-xs font-medium text-sage mb-2">🖼 Image Plan ({subtopic.imagePlan.length})</p>
          <div className="space-y-2">
            {subtopic.imagePlan.map((img: any, i: number) => (
              <div key={i} className="p-3 bg-sage/5 rounded-lg border border-sage/20">
                <div className="flex items-center gap-2 mb-1">
                  <span className={cn('badge', 
                    img.status === 'done' ? 'badge-success' :
                    img.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                    {img.status}
                  </span>
                  <span className="font-mono text-xs text-ink-600">{img.type}</span>
                  <span className="text-sm font-medium text-ink-800">{img.title}</span>
                </div>
                <p className="text-xs text-ink-500 ml-6">{img.prompt?.slice(0, 100)}...</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Sub-Atomic */}
      {subtopic.subAtomic && subtopic.subAtomic.length > 0 && (
        <div>
          <p className="text-xs font-medium text-ink-500 mb-2">🔬 Sub-Atomic Topics ({subtopic.subAtomic.length})</p>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
            {subtopic.subAtomic.map((sa: any, i: number) => (
              <div key={i} className="p-2 bg-parchment-50 rounded text-xs">
                <span className={cn('badge', 
                  sa.status === 'done' ? 'badge-success' :
                  sa.status === 'active' ? 'badge-info' :
                  sa.status === 'planned' ? 'badge-warning' :
                  'badge-info')}>
                  {sa.status}
                </span>
                <span className="text-ink-700 truncate flex-1">{sa.title}</span>
                {sa.coverage && <span className="text-xs text-ink-400 font-mono">{sa.coverage}</span>}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function PipelinesTab({ blueprint }: { blueprint: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Multi-Stage Pipelines</h2>
          <p className="text-ink-600">Blueprint creation, implementation, and validation workflows</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {Object.entries(blueprint.pipelines).map(([key, pipeline]: [string, any]) => (
          <div key={key} className="card p-6">
            <h3 className="font-bold text-ink-900 mb-4">{pipeline.name}</h3>
            <div className="space-y-3">
              {pipeline.phases.map((phase: any, idx: number) => (
                <div key={idx} className="flex items-start gap-3 p-3 bg-parchment-50 rounded-lg">
                  <div className={cn(
                    'w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0 font-bold text-sm',
                    phase.status === 'done' ? 'bg-sage/20 text-sage' :
                    phase.status === 'in-progress' ? 'bg-blue/20 text-blue' :
                    'bg-parchment-200 text-ink-500'
                  )}>
                    {idx + 1}
                  </div>
                  <div className="flex-1">
                    <h4 className="font-medium text-ink-800">{phase.name}</h4>
                    <p className="text-xs text-ink-600 mt-1">{phase.desc}</p>
                    <p className="text-xs text-ink-500 mt-1">Agent: {phase.agent}</p>
                  </div>
                  <span className={cn('badge', 
                    phase.status === 'done' ? 'badge-success' :
                    phase.status === 'in-progress' ? 'badge-info' :
                    'badge-warning')}>
                    {phase.status}
                  </span>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

function ResearchTab({ blueprint, subject }: { blueprint: any; subject: Subject }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Research & Gaps</h2>
          <p className="text-ink-600">Coverage gaps, research tasks, and current affairs links</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card p-6">
          <h3 className="font-bold text-ink-900 mb-4 flex items-center gap-2">
            <span className="text-xl">🔍</span>
            Coverage Gaps
          </h3>
          <ul className="space-y-2">
            {blueprint.chapterCoverage.coverageGaps.map((gap: string, idx: number) => (
              <li key={idx} className="flex items-center gap-2 p-3 bg-parchment-50 rounded-lg">
                <span className="badge badge-warning">GAP</span>
                <span className="text-sm text-ink-800">{gap}</span>
              </li>
            ))}
          </ul>
        </div>

        <div className="card p-6">
          <h3 className="font-bold text-ink-900 mb-4 flex items-center gap-2">
            <MapPin className="w-5 h-5 text-crimson" />
            Madhya Pradesh Specific
          </h3>
          <div className="space-y-2">
            <div className="p-3 bg-parchment-50 rounded-lg">
              <p className="text-sm font-medium text-ink-800">MP Gazetteer Integration Required</p>
              <p className="text-xs text-ink-600 mt-1">Cross-reference all MP-specific facts with Gazetteer volumes</p>
            </div>
            <div className="p-3 bg-parchment-50 rounded-lg">
              <p className="text-sm font-medium text-ink-800">MPPSC PYQ Alignment</p>
              <p className="text-xs text-ink-600 mt-1">Map chapter topics to last 15 years MPPSC Mains papers</p>
            </div>
            <div className="p-3 bg-parchment-50 rounded-lg">
              <p className="text-sm font-medium text-ink-800">Current Affairs 2020-2026</p>
              <p className="text-xs text-ink-600 mt-1">Supreme Court rulings, constitutional amendments, policy changes</p>
            </div>
          </div>
        </div>

        <div className="card p-6">
          <h3 className="font-bold text-ink-900 mb-4 flex items-center gap-2">
            <span className="text-xl">📚</span>
            Sources Used
          </h3>
          <div className="grid grid-cols-2 gap-2">
            {blueprint.chapterCoverage.sourcesUsed.map((source: string, idx: number) => (
              <div key={idx} className="p-3 bg-parchment-50 rounded-lg border border-parchment-200">
                <p className="text-sm font-medium text-ink-800">{source}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="card p-6">
          <h3 className="font-bold text-ink-900 mb-4 flex items-center gap-2">
            <span className="text-xl">⚡</span>
            Research Tasks
          </h3>
          <ul className="space-y-2">
            <li className="flex items-center gap-2 p-3 bg-parchment-50 rounded-lg">
              <span className="badge badge-info">RESEARCH</span>
              <span className="text-sm text-ink-800">Verify MP-specific territorial claims</span>
            </li>
            <li className="flex items-center gap-2 p-3 bg-parchment-50 rounded-lg">
              <span className="badge badge-info">RESEARCH</span>
              <span className="text-sm text-ink-800">Cross-check Sagar/Narmada territories</span>
            </li>
            <li className="flex items-center gap-2 p-3 bg-parchment-50 rounded-lg">
              <span className="badge badge-info">RESEARCH</span>
              <span className="text-sm text-ink-800">Governor tenure 2023 clarification</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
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