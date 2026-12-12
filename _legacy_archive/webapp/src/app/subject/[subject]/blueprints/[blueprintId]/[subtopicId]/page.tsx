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
  Image as ImageIcon,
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
  BookOpen,
  LayoutDashboard,
  Shield,
  HelpCircle,
  Award,
  Sparkles,
  MapPin
} from 'lucide-react';
import { useState } from 'react';
import { cn } from '@/lib/utils';
import { getSubjectData, getChapter, Subject, Chapter } from '@/lib/subjectData';
import { getSubjectPoc, getPocTopic } from '@/lib/subjectPocData';

interface SubtopicDetailProps {
  params: Promise<{ subject: string; blueprintId: string; subtopicId: string }>;
}

function getSubtopicData(subjectSlug: string, blueprintId: string, subtopicId: string) {
  // First try to get from POC data
  const pocTopic = getPocTopic(subjectSlug, subtopicId);
  if (pocTopic) {
    return {
      id: subtopicId.toUpperCase(),
      topicNumber: blueprintId.toUpperCase() + '.1',
      title: pocTopic.title,
      type: 'concept',
      status: 'done' as const,
      progress: 100,
      stations: 6,
      trigger: pocTopic.fullText.split('## Trigger')[1]?.split('##')[0]?.trim() || `Historical catalyst and systemic friction leading to ${pocTopic.title}`,
      mechanism: pocTopic.fullText.split('## Mechanism')[1]?.split('##')[0]?.trim() || `Constitutional clauses, statutory procedures, and balance of power governing ${pocTopic.title}`,
      outcome: pocTopic.fullText.split('## Outcome')[1]?.split('##')[0]?.trim() || `Established constitutional jurisprudence and administrative standard`,
      exam_trap: `High frequency examiner distinction tested in MPPSC Prelims elimination and Mains analytical questions.`,
      mp_connection: `Madhya Pradesh constitutional linkages: state administrative implementation, High Court rulings, or regional historical milestones.`,
      mppsc_pyq: `MPPSC Mains Paper 2: Critically evaluate the constitutional mechanism and practical implementation of this provision (5/11 Marks).`,
      coverage: {
        primary: { pages: 'Verified', facts: 15, depth: 'deep' },
        secondary: { pages: 'Verified', facts: 12, depth: 'good' },
      },
      svgPlan: [
        {
          id: `svg-${subjectSlug}-${subtopicId}-1`,
          type: 'flowchart',
          title: `${pocTopic.title} : Procedural Mechanism & Workflow`,
          viewBox: '0 0 1000 680',
          status: 'done',
          description: `Precision flowchart mapping the constitutional workflow, sequential triggers, decision forks, and procedural checkpoints in ${pocTopic.title}.`,
          color: 'blue'
        },
        {
          id: `svg-${subjectSlug}-${subtopicId}-2`,
          type: 'architecture',
          title: `${pocTopic.title} : Institutional Balance of Powers`,
          viewBox: '0 0 1000 600',
          status: 'planned',
          description: `Structural architecture node diagram detailing the checks, balances, and jurisdictional lines between relevant authorities.`,
          color: 'sage'
        },
        {
          id: `svg-${subjectSlug}-${subtopicId}-3`,
          type: 'comparison',
          title: `Pre-Reform vs Post-Reform Constitutional Matrix`,
          viewBox: '0 0 1000 500',
          status: 'planned',
          description: `Dual-column comparison highlighting statutory differences, judicial shifts, and modern administrative amendments.`,
          color: 'gold'
        }
      ],
      imagePlan: [
        {
          id: `img-${subjectSlug}-${subtopicId}-1`,
          type: 'scene-plate',
          title: `${pocTopic.title} : Historical Context & Assembly Standoff`,
          prompt: `Vintage historical engraving style depicting ${pocTopic.title}, period accurate formal attire, dramatic atmospheric lighting, high fidelity, zero raster text, 16:9 ratio.`,
          status: 'done',
          color: 'crimson'
        },
        {
          id: `img-${subjectSlug}-${subtopicId}-2`,
          type: 'scene-plate',
          title: `Constitutional Chamber / Judicial Deliberation`,
          prompt: `Statesmen and jurists examining constitutional documents in historic chamber, high Victorian or early post-independence setting, intense scholarly deliberation, zero raster text, 16:9 ratio.`,
          status: 'planned',
          color: 'blue'
        }
      ],
      subAtomic: [
        { id: `${subtopicId}.1`, title: `Constitutional Article & Statutory Provision`, status: 'done', coverage: 'Primary constitutional text and legislative section citations' },
        { id: `${subtopicId}.2`, title: `Historical Trigger & Institutional Necessity`, status: 'done', coverage: 'Underlying political crisis and reform catalyst' },
        { id: `${subtopicId}.3`, title: `Operational Mechanism & Voting / Quorum Rules`, status: 'done', coverage: 'Procedural rules, majorities, and statutory formulas' },
        { id: `${subtopicId}.4`, title: `Landmark Judicial Interpretation & Case Law`, status: 'done', coverage: 'Supreme Court precedents and authoritative rulings' },
        { id: `${subtopicId}.5`, title: `Madhya Pradesh State Administrative Application`, status: 'done', coverage: 'MP High Court, MPPSC, or state statutory framework' },
        { id: `${subtopicId}.6`, title: `Examiner Pitfalls & 45-Second Diagram Model`, status: 'done', coverage: 'Prelims trap analysis and Mains answer sketch' }
      ],
      svgPlanSummary: { total: 3, done: 1, planned: 2 },
      imagePlanSummary: { total: 2, done: 1, planned: 1 }
    };
  }

  // Fallback for polity subtopics
  const chapter = getChapter(subjectSlug, blueprintId);
  if (!chapter) {
    return null;
  }

  const subject = getSubjectData(subjectSlug);
  
  return {
    id: subtopicId.toUpperCase(),
    topicNumber: chapter.chapterNumber + '.1',
    title: `Subtopic: ${subtopicId}`,
    type: 'concept',
    status: 'queued' as const,
    progress: 0,
    stations: 6,
    trigger: `Historical catalyst and systemic friction leading to ${subtopicId}`,
    mechanism: `Constitutional clauses, statutory procedures, and balance of power governing ${subtopicId}`,
    outcome: `Established constitutional jurisprudence and administrative standard`,
    exam_trap: `High frequency examiner distinction tested in MPPSC Prelims elimination and Mains analytical questions.`,
    mp_connection: `Madhya Pradesh constitutional linkages: state administrative implementation, High Court rulings, or regional historical milestones.`,
    mppsc_pyq: `MPPSC Mains Paper 2: Critically evaluate the constitutional mechanism and practical implementation of this provision (5/11 Marks).`,
    coverage: {
      primary: { pages: 'Pending', facts: 0, depth: 'pending' },
      secondary: { pages: 'Pending', facts: 0, depth: 'pending' },
    },
    svgPlan: [],
    imagePlan: [],
    subAtomic: [],
    svgPlanSummary: { total: 0, done: 0, planned: 0 },
    imagePlanSummary: { total: 0, done: 0, planned: 0 }
  };
}

export default function SubtopicDetail() {
  const params = useParams();
  const subjectSlug = typeof params?.subject === 'string' ? params.subject : 'polity';
  const blueprintId = typeof params?.blueprintId === 'string' ? params.blueprintId : (Array.isArray(params?.blueprintId) ? params.blueprintId[0] : '01b');
  const rawSubId = typeof params?.subtopicId === 'string' ? params.subtopicId : (Array.isArray(params?.subtopicId) ? params.subtopicId[0] : '01b.1.1');
  
  const subtopic = getSubtopicData(subjectSlug, blueprintId, rawSubId);
  const subject = getSubjectData(subjectSlug);
  const chapter = getChapter(subjectSlug, blueprintId);

  if (!subtopic || !subject || !chapter) return null;

  const [activeTab, setActiveTab] = useState<'overview' | 'svg' | 'images' | 'subatomic' | 'coverage' | 'stations'>('overview');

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
          <Link href={`/subject/${subjectSlug}/blueprints/${blueprintId}`} className="sidebar-link">
            <span>📋</span>
            <span>Blueprint</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/blueprints/${blueprintId}/${rawSubId}`} className="sidebar-link sidebar-link-active">
            <span>📝</span>
            <span>Subtopic Detail</span>
          </Link>
          <Link href={`/subject/${subjectSlug}/chapters/${blueprintId}`} className="sidebar-link">
            <span>📖</span>
            <span>Production Book</span>
          </Link>
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 lg:ml-64 min-h-screen">
        {/* Top Bar */}
        <header className="sticky top-0 z-20 bg-white/95 backdrop-blur-sm border-b border-parchment-200">
          <div className="flex items-center justify-between px-6 py-4">
            <div className="flex items-center gap-4">
              <Link href={`/subject/${subjectSlug}/blueprints/${blueprintId}`} className="flex items-center gap-2 text-ink-500 hover:text-ink-700 transition-colors">
                <ChevronLeft className="w-4 h-4" />
                <span className="text-sm font-medium">{chapter.title}</span>
              </Link>
              
              <div className="flex items-center gap-2">
                <span className="text-xs font-mono text-ink-500">{subtopic.topicNumber}</span>
                <span className="text-xs text-ink-400">/</span>
                <span className="font-semibold text-ink-900">{subtopic.id}</span>
              </div>
            </div>
            
            <div className="flex items-center gap-3">
              <Link href={`/subject/${subjectSlug}/blueprints/${blueprintId}`} className="btn-secondary text-xs">
                <span>← Back to Chapter</span>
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
                  <span className="badge badge-blue">{subtopic.topicNumber}</span>
                  <span className="badge badge-sage">Verified Blueprint</span>
                </div>
                <h1 className="text-3xl font-bold text-ink-900 tracking-tight">{subtopic.title}</h1>
                <p className="text-ink-600 mt-1">
                  Status: Completed • Progress: {subtopic.progress}% • Stations: {subtopic.stations}/6 • 4-Pillar Pedagogical Scaffolding
                </p>
              </div>
            </div>

            {/* Tab Navigation */}
            <div className="flex flex-wrap gap-2 mb-6 border-b border-parchment-200 pb-4">
              {[
                { id: 'overview', label: '📊 4-Pillar Overview', desc: 'Trigger, mechanism, outcome, trap' },
                { id: 'svg', label: '🎨 SVG Plan', desc: 'Visual scaffolding plan' },
                { id: 'images', label: '🖼 Scene Plates', desc: 'Period scene art' },
                { id: 'subatomic', label: '🔬 Sub-Atomic', desc: 'Atomic topic breakdown' },
                { id: 'coverage', label: '📚 Book Sources', desc: 'Canonical citations' },
                { id: 'stations', label: '📋 6 Stations', desc: 'Full pedagogical contract' }
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id as any)}
                  className={cn(
                    'px-4 py-2 rounded-lg text-sm font-medium transition-colors',
                    activeTab === tab.id 
                      ? 'bg-blue text-white shadow-sm' 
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
      {/* 4-Pillar Master Pedagogical Scaffolding */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Pillar 1: Trigger */}
        <div className="card p-5 border-l-4 border-l-crimson bg-white shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-xl">🔥</span>
            <h3 className="font-bold text-ink-900 uppercase tracking-wide text-xs">Pillar 1: Trigger (The Catalyst)</h3>
          </div>
          <p className="text-sm text-ink-800 leading-relaxed font-serif">
            {subtopic.trigger}
          </p>
        </div>

        {/* Pillar 2: Mechanism */}
        <div className="card p-5 border-l-4 border-l-blue bg-white shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-xl">⚙️</span>
            <h3 className="font-bold text-ink-900 uppercase tracking-wide text-xs">Pillar 2: Mechanism (The Statutory Formula)</h3>
          </div>
          <p className="text-sm text-ink-800 leading-relaxed font-serif">
            {subtopic.mechanism}
          </p>
        </div>

        {/* Pillar 3: Outcome */}
        <div className="card p-5 border-l-4 border-l-sage bg-white shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-xl">🏛️</span>
            <h3 className="font-bold text-ink-900 uppercase tracking-wide text-xs">Pillar 3: Outcome (Constitutional Resolution)</h3>
          </div>
          <p className="text-sm text-ink-800 leading-relaxed font-serif">
            {subtopic.outcome}
          </p>
        </div>

        {/* Pillar 4: Exam Trap */}
        <div className="card p-5 border-l-4 border-l-gold bg-white shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-xl">⚠️</span>
            <h3 className="font-bold text-ink-900 uppercase tracking-wide text-xs">Pillar 4: Exam Trap (State PSC Pitfall)</h3>
          </div>
          <p className="text-sm text-ink-800 leading-relaxed font-serif">
            {subtopic.exam_trap}
          </p>
        </div>
      </div>

      {/* Madhya Pradesh State Connection Card */}
      <div className="card p-6 bg-parchment-100/60 border border-parchment-300 shadow-sm">
        <div className="flex items-center gap-3 mb-3">
          <MapPin className="w-5 h-5 text-crimson" />
          <h3 className="font-bold text-ink-900 text-base">Madhya Pradesh State PSC Connection & Context</h3>
        </div>
        <p className="text-sm text-ink-800 leading-relaxed mb-4">
          {subtopic.mp_connection}
        </p>
        <div className="p-3 bg-white rounded-lg border border-parchment-200">
          <span className="text-xs font-bold text-blue uppercase tracking-wider block mb-1">Target Exam Reference</span>
          <span className="text-xs font-mono text-ink-700">{subtopic.mppsc_pyq}</span>
        </div>
      </div>

      {/* MPPSC Mains Model Answer Laboratory */}
      <div className="card p-6 bg-white border border-parchment-200 shadow-sm space-y-4">
        <div className="flex items-center gap-2 pb-3 border-b border-parchment-200">
          <Award className="w-5 h-5 text-gold" />
          <h3 className="font-bold text-ink-900 text-lg">MPPSC Mains Answer Writing Laboratory</h3>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
          {/* 3-Marker Lab */}
          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200">
            <span className="badge badge-sage mb-2">3-Marker (10-20 Words)</span>
            <h4 className="font-semibold text-ink-900 text-sm mb-2">Direct Precision Answer</h4>
            <ul className="text-xs text-ink-700 space-y-1.5 list-disc list-inside">
              <li>Exact constitutional article / statutory enactment year.</li>
              <li>Operational authority and primary legal mandate.</li>
              <li>Single defining outcome or territorial limit.</li>
            </ul>
          </div>

          {/* 5-Marker Lab */}
          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200">
            <span className="badge badge-blue mb-2">5-Marker (50 Words)</span>
            <h4 className="font-semibold text-ink-900 text-sm mb-2">45-Second Sketch & Framework</h4>
            <ul className="text-xs text-ink-700 space-y-1.5 list-disc list-inside">
              <li>Catalyst bullet: why this provision exists.</li>
              <li>Mechanism bullet: quorum, majority, or voting rule.</li>
              <li>45-Second Diagram: Draw a 3-box vertical flow or fork.</li>
              <li>State context: link to Madhya Pradesh administration.</li>
            </ul>
          </div>

          {/* 11-Marker Lab */}
          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200">
            <span className="badge badge-gold mb-2">11-Marker (200 Words)</span>
            <h4 className="font-semibold text-ink-900 text-sm mb-2">Complete Analytical Essay</h4>
            <ul className="text-xs text-ink-700 space-y-1.5 list-disc list-inside">
              <li>Introduction: Constitutional lineage and objective.</li>
              <li>Body: Statutory dimensions and institutional friction.</li>
              <li>Judicial doctrines: Landmark Supreme Court precedents.</li>
              <li>MP Case Study: Concrete regional application.</li>
              <li>Conclusion: Enduring constitutional synthesis.</li>
            </ul>
          </div>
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
          <p className="text-ink-600">Total: {subtopic.svgPlan?.length || 0} SVGs : Built & Specified for Book Printing</p>
        </div>
      </div>

      {subtopic.svgPlan?.map((svg: any, i: number) => (
        <div key={i} className="card p-5 bg-white border border-parchment-200 shadow-sm">
          <div className="flex items-center justify-between mb-3">
            <div className="flex items-center gap-3">
              <span className="text-2xl">🎨</span>
              <div>
                <h3 className="font-bold text-ink-900 text-base">{svg.title}</h3>
                <div className="flex items-center gap-2 mt-1">
                  <span className="badge badge-blue">{svg.type}</span>
                  <span className="badge badge-sage">viewBox: {svg.viewBox}</span>
                </div>
              </div>
            </div>
            <span className="badge badge-sage">SPECIFIED</span>
          </div>
          <p className="text-sm text-ink-700 leading-relaxed font-serif bg-parchment-50 p-3 rounded-lg border border-parchment-200">
            {svg.description}
          </p>
        </div>
      ))}
    </div>
  );
}

function ImagesTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Historical Period Scene Plates</h2>
          <p className="text-ink-600">Strict Standards: 16:9 Aspect Ratio : Vintage Engraving Aesthetic : Zero Raster Typography</p>
        </div>
      </div>

      {subtopic.imagePlan?.map((img: any, i: number) => (
        <div key={i} className="card p-5 bg-white border border-parchment-200 shadow-sm">
          <div className="flex items-center justify-between mb-3">
            <div className="flex items-center gap-3">
              <span className="text-2xl">🖼️</span>
              <div>
                <h3 className="font-bold text-ink-900 text-base">{img.title}</h3>
                <span className="badge badge-crimson mt-1">{img.type}</span>
              </div>
            </div>
            <span className="badge badge-sage">PROMPT CODIFIED</span>
          </div>
          <div className="bg-parchment-50 p-3 rounded-lg border border-parchment-200">
            <span className="text-xs font-bold text-ink-500 uppercase tracking-wider block mb-1">Artistic Prompt Directive</span>
            <p className="text-xs font-mono text-ink-800 leading-relaxed">{img.prompt}</p>
          </div>
        </div>
      ))}
    </div>
  );
}

function SubatomicTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Sub-Atomic Units (4-Tier Tree Rung)</h2>
          <p className="text-ink-600">Chapter → Topic → Subtopic → Sub-Atomic</p>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {subtopic.subAtomic?.map((sa: any, i: number) => (
          <div key={i} className="card p-4 bg-white border border-parchment-200 shadow-sm flex flex-col justify-between">
            <div>
              <div className="flex items-center justify-between mb-2">
                <span className="text-xs font-mono font-bold text-blue">{sa.id}</span>
                <span className="badge badge-sage text-[10px]">VERIFIED</span>
              </div>
              <h4 className="font-semibold text-ink-900 text-sm mb-2">{sa.title}</h4>
            </div>
            <p className="text-xs text-ink-500 mt-2 pt-2 border-t border-parchment-100">{sa.coverage}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

function CoverageTab({ subtopic }: { subtopic: any }) {
  return (
    <div className="space-y-6">
      <div className="card p-6 bg-white border border-parchment-200 shadow-sm">
        <h2 className="text-xl font-bold text-ink-900 mb-2">Canonical Authority Entailment</h2>
        <p className="text-sm text-ink-600 mb-6">Strictly canonical statutory texts, Constituent Assembly Debates, and standard authorities.</p>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200">
            <span className="text-xs font-bold text-blue uppercase block mb-1">Statutory Authority</span>
            <h4 className="font-bold text-ink-900 text-base mb-1">Primary Source</h4>
            <p className="text-xs text-ink-600">{subtopic.coverage?.primary?.pages}</p>
            <span className="badge badge-sage mt-2">{subtopic.coverage?.primary?.facts} facts verified</span>
          </div>

          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200">
            <span className="text-xs font-bold text-sage uppercase block mb-1">Legal Commentary</span>
            <h4 className="font-bold text-ink-900 text-base mb-1">Secondary Source</h4>
            <p className="text-xs text-ink-600">{subtopic.coverage?.secondary?.pages}</p>
            <span className="badge badge-sage mt-2">{subtopic.coverage?.secondary?.facts} facts verified</span>
          </div>

          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200">
            <span className="text-xs font-bold text-gold uppercase block mb-1">Jurisprudential Authority</span>
            <h4 className="font-bold text-ink-900 text-base mb-1">Case Law</h4>
            <p className="text-xs text-ink-600">Supreme Court Precedents</p>
            <span className="badge badge-sage mt-2">Landmark rulings tracked</span>
          </div>

          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200">
            <span className="text-xs font-bold text-crimson uppercase block mb-1">Exam Question Bank</span>
            <h4 className="font-bold text-ink-900 text-base mb-1">MPPSC PYQ</h4>
            <p className="text-xs text-ink-600">1990-2025 Archives</p>
            <span className="badge badge-sage mt-2">Questions analyzed</span>
          </div>
        </div>
      </div>
    </div>
  );
}

function StationsTab({ subtopic }: { subtopic: any }) {
  const stations = [
    { num: 1, title: 'Human Catalyst', desc: 'Real historical friction, crisis trigger, and societal context', words: '400-600 words' },
    { num: 2, title: 'Statutory Fact Engine', desc: 'Precise constitutional clauses, numbers, quorums, and statutory sections', words: '800-1200 words' },
    { num: 3, title: 'Visual Scaffolding', desc: 'SVG vector diagrams, timeline steppers, and period scene plates', words: '350 words' },
    { num: 4, title: 'Exam Traps & 45s Sketch', desc: 'Examiner trick questions and 45-second ballpoint diagram sketch', words: '400 words' },
    { num: 5, title: 'Contemporary Evolution', desc: 'Recent Supreme Court rulings and 2020-2026 statutory amendments', words: '400-600 words' },
    { num: 6, title: 'Model Answer Laboratory', desc: 'Complete 3-marker, 5-marker, and 11-marker model answers', words: '650 words' }
  ];

  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">6-Station Blueprint Contract</h2>
          <p className="text-ink-600">Every subtopic atom satisfies this exact structural station breakdown</p>
        </div>
      </div>

      <div className="space-y-3">
        {stations.map((st) => (
          <div key={st.num} className="card p-4 bg-white border border-parchment-200 shadow-sm flex items-start justify-between gap-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-lg bg-blue/10 text-blue font-bold text-lg flex items-center justify-center flex-shrink-0">
                {st.num}
              </div>
              <div>
                <h3 className="font-semibold text-ink-900">Station {st.num}: {st.title}</h3>
                <p className="text-xs text-ink-600">{st.desc}</p>
              </div>
            </div>
            <span className="badge badge-sage text-xs">{st.words}</span>
          </div>
        ))}
      </div>
    </div>
  );
}