import React, { useState, useEffect, useContext, useMemo } from 'react';
import {
  AlertTriangle, CheckCircle, GitMerge, RefreshCw, ShieldAlert,
  Hammer, Download, ArrowRight, Search, ChevronRight, X,
  ChevronDown, FolderOpen, FileText, AlertCircle, Trash2,
  Edit3, Eye, Layers, ClipboardList, FlaskConical, ShieldCheck,
  MinusCircle, Info, Brain, Zap, BookOpen
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';
import { stepReportHref } from '../lib/reports.js';
import { subjectFromPath } from '../lib/subjects.js';
import { plainCheck, statusWord, checkLabel, isAgentOnly } from '../lib/checkPlainEnglish.js';

const STEP_STAGES = [
  { key: 'build', label: 'Build TOC and Skeleton', desc: 'Extract book TOCs and map to syllabus skeleton' },
  { key: 'merge', label: 'Merge TOC', desc: 'Consolidate per-book TOCs into unified skeleton' },
  { key: 'research', label: 'Independent Research', desc: 'Current affairs, exam trends and missing subtopics scan' },
  { key: 'validate', label: 'Validate and Test', desc: 'Run deterministic validation and unit tests' },
  { key: 'accept', label: 'Owner Freeze TOC', desc: 'Explicit Owner acceptance (M4 gate)' },
];

const EXAM_OPTIONS = [
  { id: 'mppsc', label: 'MPPSC' },
  { id: 'upsc', label: 'UPSC' },
  { id: 'uppsc', label: 'UPPSC' },
  { id: 'mpsc', label: 'MPSC' },
  { id: 'other-commissions', label: 'Other commissions' },
];

function detectExamId(...values) {
  const text = values.map((value) => String(value || '')).join(' ').toLowerCase().replace(/[^a-z]/g, '');
  if (!text) return null;
  if (text.includes('mppsc')) return 'mppsc';
  if (text.includes('uppsc')) return 'uppsc';
  if (text.includes('upsc')) return 'upsc';
  if (text.includes('mpsc')) return 'mpsc';
  return null;
}

function paperValue(row) {
  return String(row?.paper_id || row?.paper || row?.exam_paper || '').trim();
}

function humanizeToken(value) {
  const known = { mppsc: 'MPPSC', upsc: 'UPSC', uppsc: 'UPPSC', mpsc: 'MPSC', psc: 'PSC', mp: 'MP' };
  const words = String(value || '').replace(/[_-]+/g, ' ').split(/\s+/).filter(Boolean)
    .map((token) => known[token.toLowerCase()] || token.toLowerCase());
  const joined = words.join(' ');
  return joined ? joined.charAt(0).toUpperCase() + joined.slice(1) : '';
}

function plainUnderscores(value) {
  return String(value || '').replace(/_+/g, ' ');
}

const C1_CRITERIA = [
  { id: 'C1-01', question: 'Does each mapped source have an identity tuple?', evidence_required: 'Source ID, file name, bytes, SHA-256, repository path' },
  { id: 'C1-02', question: 'Is the edition or version recorded?', evidence_required: 'Title page or metadata observation, not an assumed reprint' },
  { id: 'C1-03', question: 'Was the region actually readable?', evidence_required: 'Extraction method plus a rendered page sample' },
  { id: 'C1-04', question: 'Are printed page and PDF sheet separate, observed fields?', evidence_required: 'Both locator values for every mapped region' },
  { id: 'C1-05', question: 'Is region coverage complete for the assigned chapter?', evidence_required: 'Region list with mapped, partly covered, blocked, or not run states' },
  { id: 'C1-06', question: 'Are source-derived topics separated from gap candidates?', evidence_required: 'Explicit kind on every topic' },
  { id: 'C1-07', question: 'Are blockers classified with evidence?', evidence_required: 'Blocked encrypted, blocked missing corpus, or OCR pending, with paths or attempts' },
  { id: 'C1-08', question: 'Are unread regions disclosed?', evidence_required: 'Named regions and reason, not an empty list by default' },
  { id: 'C1-09', question: 'Does the chapter agree with the candidate skeleton?', evidence_required: 'Diff or explicit proposal to Chief1' },
  { id: 'C1-10', question: 'Do legacy references join to real files?', evidence_required: 'legacy_id_crosswalk_v2 join status and missing file names' },
  { id: 'C1-11', question: 'Are Step 2 and Step 3 held?', evidence_required: 'Held markers for Step 2 and Step 3' },
  { id: 'C1-12', question: 'Is the return free of invented facts and forbidden dashes?', evidence_required: 'Zero U+2013 and U+2014 in authored text; claims traced to a region' },
];

const STORY_PROVENANCE = {
  REAL: { cls: 'badge-ok', label: 'Real source', hint: 'Traced to a real source page range' },
  MIXED: { cls: 'badge-warn', label: 'Mixed source', hint: 'Partly sourced, partly authored' },
  FICTIONAL: { cls: '', label: 'Authored illustration', hint: 'Authored illustration, not source evidence' },
};

const COVERAGE_STATUS_CLASS = {
  COVERED: 'badge-ok',
  PARTIAL: 'badge-warn',
  GAP: '',
};

const COVERAGE_TH_STYLE = {
  textAlign: 'left',
  padding: '8px',
  fontSize: 10,
  textTransform: 'uppercase',
  letterSpacing: '0.04em',
  color: 'var(--muted)',
  borderBottom: '1px solid var(--border)',
  whiteSpace: 'nowrap',
};

const COVERAGE_TD_STYLE = {
  padding: '7px 8px',
  verticalAlign: 'top',
  fontSize: 11,
};

function numOr(value, fallback) {
  const n = Number(value);
  return Number.isFinite(n) ? n : fallback;
}

function countRowsByStatus(rows, status) {
  return (rows || []).filter((r) => String(r?.status || '').toUpperCase() === status).length;
}

function ProvenanceBadge({ provenance }) {
  const key = String(provenance || '').toUpperCase();
  const cfg = STORY_PROVENANCE[key] || { cls: '', label: 'Source not recorded', hint: 'Provenance not recorded' };
  const style = key === 'FICTIONAL'
    ? { background: 'var(--surface-2)', borderColor: 'var(--danger)', color: 'var(--danger)' }
    : undefined;
  return (
    <span className={`badge ${cfg.cls}`} style={style} title={cfg.hint}>
      {cfg.label}
    </span>
  );
}

function CoverageStatusBadge({ status }) {
  const key = String(status || '').toUpperCase();
  const cls = COVERAGE_STATUS_CLASS[key] !== undefined ? COVERAGE_STATUS_CLASS[key] : '';
  const label = key === 'COVERED' ? 'Covered' : key === 'PARTIAL' ? 'Partly covered' : 'Not covered';
  return <span className={`badge ${cls}`}>{label}</span>;
}

function CoverageStat({ label, value, color, note }) {
  return (
    <div style={{ padding: 12, background: 'var(--surface-2)', border: '1px solid var(--border)', borderRadius: 8 }}>
      <div style={{ fontSize: 10, fontWeight: 600, color: 'var(--muted)', textTransform: 'uppercase', letterSpacing: '0.05em', marginBottom: 4 }}>{label}</div>
      <div style={{ fontSize: 26, fontWeight: 700, lineHeight: 1.1, color: color || 'var(--text)' }}>{value}</div>
      {note && <div style={{ fontSize: 10, color: 'var(--muted)', marginTop: 2 }}>{note}</div>}
    </div>
  );
}

function plainStatusText(rows) {
  const list = Array.isArray(rows) ? rows : [];
  if (!list.length) return 'Not covered';
  const covered = list.filter((r) => String(r?.status || '').toUpperCase() === 'COVERED' && r?.counts_as_coverage !== false).length;
  if (covered === list.length) return 'Covered';
  if (covered > 0 || list.some((r) => String(r?.status || '').toUpperCase() === 'PARTIAL')) return 'Partly covered';
  return 'Not covered';
}

function plainStatusClass(rows) {
  const text = plainStatusText(rows);
  if (text === 'Covered') return 'badge-ok';
  if (text === 'Partly covered') return 'badge-warn';
  return '';
}

function plainSourceLine(row, bookLabel) {
  const evidence = Array.isArray(row?.evidence) ? row.evidence : [];
  if (!row?.matched_row_title && evidence.length === 0) return 'Not covered by any chapter in the library.';
  const parts = evidence.map((item) => {
    const book = bookLabel(item?.book_id);
    const range = item?.sheet_start === item?.sheet_end
      ? `sheet ${item?.sheet_start ?? '?'}`
      : `sheets ${item?.sheet_start ?? '?'} to ${item?.sheet_end ?? '?'}`;
    return `${book}, ${row?.matched_row_title || 'unnamed chapter'}, ${range}`;
  });
  if (parts.length === 0) return `Covered by: ${row?.matched_row_title || 'unnamed chapter'} (no page range recorded).`;
  return `Covered by: ${parts.join('; ')}`;
}

function linkQualitySentence(row) {
  const link = row?.link || row?.coverage_link || row;
  const textChecked = String(link?.text_checked || '').toUpperCase();
  const fullyCovered = typeof link?.fully_covered === 'string'
    ? link.fully_covered.toUpperCase()
    : link?.fully_covered;
  const tokensTotal = numOr(link?.tokens_total, 0);
  const tokensFound = numOr(link?.tokens_found_count, 0);
  const textMatchPct = link?.text_match_pct;
  const scope = String(link?.scope || '').toUpperCase();
  const locator = String(link?.locator || '').toUpperCase();

  if (locator === 'MISSING') {
    return 'No real book and sheet range is linked, so the cited pages could not be read.';
  }
  if (scope === 'REFUSED' || scope === 'LINK_SCOPE_REFUSED') {
    return 'The cited chapter is outside the scope this subtopic names, so this link does not count as coverage.';
  }
  if (textChecked !== 'READ') {
    return 'The cited pages could not be read, so whether the subtopic is covered is unknown.';
  }
  if (fullyCovered === true || fullyCovered === 'ALL_UNIT_WORDS_IN_LINKED_RANGE') {
    return 'Every word of this subtopic appears in the cited pages.';
  }
  if (tokensTotal > 0 && tokensFound > 0) {
    const pct = typeof textMatchPct === 'number' ? ` (${textMatchPct}%)` : '';
    return `${tokensFound} of ${tokensTotal} subtopic words appear there${pct}; title match only, not proof the subtopic is taught.`;
  }
  if (tokensTotal > 0 && tokensFound === 0) {
    return 'None of the subtopic words appear in the cited pages.';
  }
  if (tokensTotal === 0) {
    return 'No subtopic words were available to check in the cited pages.';
  }
  return 'Link quality not determined.';
}

const STATUS_BADGE = {
  PASS: { cls: 'badge-ok', icon: CheckCircle, label: 'Pass' },
  FAIL: { cls: 'badge-error', icon: AlertTriangle, label: 'Fail' },
  GAP: { cls: 'badge-warn', icon: AlertTriangle, label: 'Not covered' },
  BLOCKED: { cls: 'badge-warn', icon: ShieldAlert, label: 'Blocked' },
  NOT_RUN: { cls: 'badge-warn', icon: MinusCircle, label: 'Not run' },
  PENDING: { cls: 'badge-warn', icon: AlertCircle, label: 'Pending' },
  FROM_BOOK: { cls: '', icon: FileText, label: 'From book' },
  SYLLABUS_TOPIC: { cls: 'badge-warn', icon: BookOpen, label: 'Syllabus topic' },
  NO_SOURCE: { cls: '', icon: MinusCircle, label: 'No source yet' },
};

function nodeBadgeStatus(node) {
  const status = String(node.status || '').toUpperCase();
  if (status === 'BLOCKED') return 'BLOCKED';
  const sourceMap = Array.isArray(node?.source_map) ? node.source_map : [];
  const hasSource = sourceMap.length > 0 || node?.matched_row_title || node?.matched_row_id || (Array.isArray(node?.evidence) && node.evidence.length > 0);
  if (!hasSource) return 'NO_SOURCE';
  const kind = String(node.kind || '').toUpperCase();
  const hasSyllabus = kind.includes('SYLLABUS') || node?.syllabus_topic_id || node?.topic_id || node?.unit_id;
  if (hasSyllabus) return 'SYLLABUS_TOPIC';
  return 'FROM_BOOK';
}

function StatusBadge({ status }) {
  const cfg = STATUS_BADGE[status] || STATUS_BADGE.PENDING;
  const Icon = cfg.icon;
  return (
    <span className={`badge ${cfg.cls}`} style={{ display: 'inline-flex', alignItems: 'center', gap: 4 }}>
      <Icon size={10} />
      {cfg.label}
    </span>
  );
}

function ValidationBadge({ check, showTechnical = false }) {
  const pc = plainCheck(check?.check);
  const showDetail = showTechnical || pc.you_do !== null || !isAgentOnly(check?.check);
  return (
    <div className="card-2" style={{ padding: 10, fontSize: 12, borderLeft: `4px solid ${check.ok ? 'var(--success)' : 'var(--error)'}` }}>
      <div style={{ fontWeight: 600, fontSize: 11, marginBottom: 4 }}>{pc.means}</div>
      {pc.you_do && <div style={{ fontSize: 11, color: 'var(--accent)', marginBottom: 4, fontWeight: 500 }}>{pc.you_do}</div>}
      <div style={{ fontSize: 11, color: 'var(--muted)' }}>{check.detail}</div>
      {showDetail && <div style={{ fontSize: 9, color: 'var(--muted)', marginTop: 2 }}>{checkLabel(check?.check)}: {pc.id}</div>}
      <StatusBadge status={check.ok ? 'PASS' : 'FAIL'} />
    </div>
  );
}

function TestBadge({ test }) {
  return (
    <div className="card-2" style={{ padding: 10, fontSize: 12, borderLeft: `4px solid ${test.ok ? 'var(--success)' : 'var(--error)'}` }}>
      <div style={{ fontWeight: 600, fontSize: 11 }}>{test.file}</div>
      <div style={{ fontSize: 11, marginTop: 2, color: test.ok ? 'var(--success)' : 'var(--error)' }}>
        {test.ok ? 'Passed' : `Failed: ${test.error || test.stderr?.slice(0, 100) || 'unknown error'}`}
      </div>
    </div>
  );
}

function ReportBadge({ kind, report, onClick }) {
  const statusText = statusWord(report?.status);
  const STATUS_STYLE = {
    PASSED: { cls: 'badge-ok', Icon: CheckCircle },
    ACCEPTED: { cls: 'badge-ok', Icon: CheckCircle },
    FAILED: { cls: 'badge-error', Icon: AlertTriangle },
    MISSING: { cls: 'badge-warn', Icon: MinusCircle },
    READY: { cls: 'badge-warn', Icon: MinusCircle },
    NOT_TRACKED: { cls: '', Icon: MinusCircle },
    LOCKED: { cls: '', Icon: AlertCircle },
  };
  const style = STATUS_STYLE[report?.status] || STATUS_STYLE.NOT_TRACKED;
  const Icon = style.Icon;
  const detail = report?.counts
    ? ` (${report.counts.passed || 0}/${report.counts.total || 0})`
    : '';
  return (
    <button type="button" className="btn" onClick={onClick} style={{ padding: '5px 10px', fontSize: 12, gap: 6 }}>
      <Icon size={13} />
      <span style={{ fontWeight: 600 }}>{kind.label.replace(' Report', '')}</span>
      <span className={'badge ' + style.cls} style={{ fontSize: 10 }}>
        <Icon size={10} /> {statusText}{detail}
      </span>
    </button>
  );
}

export default function Step1View() {
  const ctx = useContext(ApiContext);
  const setActiveTab = ctx?.setActiveTab;
  const aiInfo = ctx?.aiInfo;
  const selectedSubject = ctx?.selectedSubject || null;

  const [data, setData] = useState(null);
  const state = data;
  const [acceptance, setAcceptance] = useState(null);
  const [prepared, setPrepared] = useState(null);
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null);

  const [selectedBookId, setSelectedBookId] = useState('');
  const [includeAi, setIncludeAi] = useState(false);
  const [model, setModel] = useState('');
  const [acceptedBy, setAcceptedBy] = useState('Owner');
  const [rejectReason, setRejectReason] = useState('');
  const [ackBlockers, setAckBlockers] = useState('');
  const [validation, setValidation] = useState(null);
  const [testing, setTesting] = useState(null);
  const [research, setResearch] = useState(null);
  const [showGapPrompt, setShowGapPrompt] = useState(false);
  const [promptCopied, setPromptCopied] = useState(false);

  const copyGapPrompt = async (promptText) => {
    if (!promptText) return;
    try {
      await navigator.clipboard.writeText(promptText);
      setPromptCopied(true);
      setTimeout(() => setPromptCopied(false), 2500);
    } catch {
      setShowGapPrompt(true);
    }
  };
  const [researching, setResearching] = useState(false);
  const [amending, setAmending] = useState(false);
  const [pendingPdfs, setPendingPdfs] = useState([]);
  const [currentIndex, setCurrentIndex] = useState(null);
  const [dirtyUnitsInfo, setDirtyUnitsInfo] = useState(null);
  const [pipelineStateInfo, setPipelineStateInfo] = useState(null);
  const [linkedMaterials, setLinkedMaterials] = useState(null);
  const [deltaRunning, setDeltaRunning] = useState(false);
  const [repairing, setRepairing] = useState(false);
  const [validating, setValidating] = useState(false);
  const [testingStep1, setTestingStep1] = useState(false);
  const [nodeSearch, setNodeSearch] = useState('');
  const [activeTab, setActiveTabLocal] = useState('toc'); // 'toc' | 'blockers' | 'checklist'
  const [showOptions, setShowOptions] = useState(false);
  const [gapOnly, setGapOnly] = useState(false);
  const [showTechnical, setShowTechnical] = useState(false);
  const [selectedStorySegment, setSelectedStorySegment] = useState('');
  const [selectedExam, setSelectedExam] = useState('mppsc');
  const [selectedPaper, setSelectedPaper] = useState('all');

  // Reset paper and story segment selection when subject or exam changes
  useEffect(() => { setSelectedPaper('all'); setSelectedStorySegment(''); setPendingPdfs([]); }, [selectedSubject, selectedExam]);
  const [planMode, setPlanMode] = useState('syllabus');
  const [coverageFilter, setCoverageFilter] = useState('ALL');
  const [coverageSearch, setCoverageSearch] = useState('');
  const load = async () => {
    setLoading(true);
    try {
      const subjectParam = selectedSubject ? `?subject=${selectedSubject}` : '';
      const [st, acc, prep, curIdxRes, dirtyRes, linkedRes] = await Promise.all([
        api.get(`/api/step1/state${subjectParam}`),
        api.get(`/api/step1/acceptance-status${subjectParam}`).catch(() => null),
        selectedSubject
          ? api.get(`/api/step1/prepared-toc${subjectParam}`).catch(() => null)
          : Promise.resolve(null),
        api.get(`/api/step0/current-index${subjectParam}`).catch(() => null),
        api.get(`/api/step1/dirty-units${subjectParam}`).catch(() => null),
        selectedSubject
          ? api.get(`/api/step0/linked-materials?subject=${encodeURIComponent(selectedSubject)}`).catch(() => null)
          : Promise.resolve(null),
      ]);
      setData(st);
      setAcceptance(acc);
      setPrepared(prep);
      setCurrentIndex(curIdxRes?.current_index || null);
      setDirtyUnitsInfo(dirtyRes?.dirty_units || null);
      setPipelineStateInfo(dirtyRes?.pipeline_state || null);
      setLinkedMaterials(linkedRes || null);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { load(); }, [selectedSubject]);

  const blockers = data?.blockers || [];
  const p0Blockers = blockers.filter((b) => b && b.code === 'P0_ENCRYPTED_NEEDS_AUTHORIZED_COPY');
  const supersededBooks = blockers.filter((b) => b && b.code === 'P0_ENCRYPTED_SUPERSEDED_BY_UNLOCKED');
  const isAccepted = Boolean(acceptance?.is_accepted || acceptance?.acceptance_status === 'ACCEPTED_M4' || prepared?.is_accepted);
  const preparedReady = Boolean(selectedSubject && prepared && Number(prepared.book_count) > 0);
  const preparedC1 = prepared?.c1_checklist || [];
  const preparedC1Blocked = preparedC1.filter((row) => ['FAIL', 'NOT_RUN', 'BLOCKED'].includes(String(row.verdict || row.status || '').toUpperCase()));
  const c1AckOk = preparedC1Blocked.length === 0 || ackBlockers.trim().length >= 12;
  const canAccept = !isAccepted && p0Blockers.length === 0 && (preparedReady || Boolean(data?.toc?.consolidated_id && validation?.ok && testing?.ok)) && c1AckOk;
  const books = data?.books || [];
  const scopedBooks = selectedSubject
    ? books.filter((b) => subjectFromPath(b.relative_path || b.title || '') === selectedSubject)
    : books;
  const nodes = data?.nodes || [];
  const gaps = data?.gaps || [];
  const coverage = data?.coverage || {};
  const packetFiles = data?.export?.files || [];
  const availableModels = aiInfo?.models?.models || [];
  const researchReport = data?.independent_research || research;
  const currentAffairsSlots = researchReport?.current_affairs_slots || [];
  const examTrendSlots = researchReport?.exam_trend_slots || [];
  const missingSubtopicSlots = researchReport?.missing_subtopic_slots || [];
  const totalResearchSlots = researchReport?.total_slots_added || 0;

  // Story TOC and syllabus coverage artifacts (both may be null for unbuilt subjects)
  const story = data?.story || null;
  const coverageMap = data?.coverage_map || null;
  const storySegments = useMemo(() => {
    const list = Array.isArray(story?.segments) ? story.segments : [];
    return [...list].sort((a, b) => numOr(a?.order, 0) - numOr(b?.order, 0));
  }, [data]);
  const coverageRows = Array.isArray(coverageMap?.rows) ? coverageMap.rows : [];
  const coverageTotals = coverageMap?.totals || {};
  const syllabusInfo = coverageMap?.syllabus || data?.syllabus || {};
  const loadedExamId = detectExamId(syllabusInfo?.title, syllabusInfo?.file, syllabusInfo?.status)
    || (syllabusInfo?.file ? 'mppsc' : null);
  const selectedExamOption = EXAM_OPTIONS.find((exam) => exam.id === selectedExam) || EXAM_OPTIONS[0];
  const selectedExamView = useMemo(() => {
    const sources = [data?.exam_views, data?.coverage_by_exam, coverageMap?.exam_views, coverageMap?.coverage_by_exam, coverageMap?.by_exam, coverageMap?.exams];
    for (const source of sources) {
      if (!source) continue;
      if (Array.isArray(source)) {
        const hit = source.find((item) => {
          const itemExam = detectExamId(item?.exam_id, item?.id, item?.exam, item?.label, item?.exam_label, item?.title);
          return itemExam === selectedExam || String(item?.exam_id || item?.id || '').toLowerCase() === selectedExam;
        });
        if (hit) return hit;
      } else if (typeof source === 'object') {
        const direct = source[selectedExam] || source[selectedExamOption?.label] || source[selectedExamOption?.label?.toUpperCase()];
        if (direct) return direct;
        const hit = Object.values(source).find((item) => detectExamId(item?.exam_id, item?.id, item?.exam, item?.label, item?.exam_label, item?.title) === selectedExam);
        if (hit) return hit;
      }
    }
    return null;
  }, [data, coverageMap, selectedExam, selectedExamOption?.label]);
  const examHasLoadedSyllabus = Boolean(selectedExamView || (coverageMap && (selectedExam === loadedExamId || (selectedExam === 'mppsc' && syllabusInfo?.file))));
  const examPaperSourceRows = Array.isArray(selectedExamView?.rows) ? selectedExamView.rows : coverageRows;
  const paperOptions = useMemo(() => {
    const values = new Map([['all', { id: 'all', label: 'All papers' }]]);
    const add = (value, label) => {
      const id = String(value || '').trim();
      if (id && !values.has(id)) values.set(id, { id, label: String(label || id) });
    };
    const collect = (source) => {
      if (Array.isArray(source)) {
        source.forEach((item) => {
          if (typeof item === 'string') add(item);
          else if (item) add(item.id || item.paper_id || item.paper || item.name || item.label, item.label || item.name || item.title);
        });
      } else if (source && typeof source === 'object') {
        Object.entries(source).forEach(([key, value]) => add(key, typeof value === 'string' ? value : key));
      }
    };
    collect(selectedExamView?.papers);
    collect(coverageMap?.papers);
    collect(data?.papers);
    examPaperSourceRows.forEach((row) => add(paperValue(row)));
    return [...values.values()];
  }, [selectedExamView, coverageMap, data, examPaperSourceRows]);
  const effectivePaper = paperOptions.some((paper) => paper.id === selectedPaper) ? selectedPaper : 'all';
  const examCoverageRows = useMemo(() => {
    if (!examHasLoadedSyllabus) return [];
    const baseRows = Array.isArray(selectedExamView?.rows) ? selectedExamView.rows : coverageRows;
    if (effectivePaper === 'all') return baseRows;
    return baseRows.filter((row) => paperValue(row) === effectivePaper);
  }, [selectedExamView, coverageRows, examHasLoadedSyllabus, effectivePaper]);
  const examTotals = selectedExamView?.totals || (examHasLoadedSyllabus ? coverageTotals : {});
  const storyCoverageBySegment = useMemo(() => {
    const list = Array.isArray(story?.coverage_by_segment) ? story.coverage_by_segment : [];
    const map = new Map();
    list.forEach((entry) => {
      const id = String(entry?.segment_id || entry?.id || '');
      if (id) map.set(id, entry);
    });
    return map;
  }, [data]);
  const storySummary = coverageMap?.story || story?.coverage_summary || null;
  const storyRowsBySegment = useMemo(() => {
    const map = new Map();
    storySegments.forEach((segment) => map.set(String(segment?.id || ''), []));
    const childToSegment = new Map();
    storySegments.forEach((segment) => {
      (Array.isArray(segment?.children) ? segment.children : []).forEach((child) => {
        childToSegment.set(String(child), String(segment?.id || ''));
      });
    });
    examCoverageRows.forEach((row) => {
      let segmentId = String(row?.story_segment || '');
      if (!segmentId) segmentId = childToSegment.get(String(row?.matched_row_id || '')) || '';
      if (segmentId) {
        if (!map.has(segmentId)) map.set(segmentId, []);
        map.get(segmentId).push(row);
      }
    });
    return map;
  }, [examCoverageRows, storySegments]);
  const storyTreeParts = useMemo(() => {
    const parts = [];
    const byPart = new Map();
    storySegments.forEach((segment) => {
      const partName = segment?.part || 'Story';
      let part = byPart.get(partName);
      if (!part) {
        part = { name: partName, segments: [] };
        byPart.set(partName, part);
        parts.push(part);
      }
      const joined = storyCoverageBySegment.get(String(segment?.id || '')) || {};
      const rows = storyRowsBySegment.get(String(segment?.id || '')) || [];
      const derived = { full: 0, partly: 0, none: 0 };
      rows.forEach((row) => {
        const verdict = String(row?.verdict || '').toUpperCase();
        const status = String(row?.status || '').toUpperCase();
        if (verdict === 'FULL' || verdict === 'COVERED' || status === 'COVERED') derived.full += 1;
        else if (verdict === 'PARTLY' || verdict === 'PARTIAL' || status === 'PARTIAL') derived.partly += 1;
        else derived.none += 1;
      });
      part.segments.push({
        ...segment,
        beat: joined.beat || segment?.beat,
        coverageCounts: {
          full: numOr(joined.full, derived.full),
          partly: numOr(joined.partly, derived.partly),
          none: numOr(joined.none, derived.none),
        },
        rows,
      });
    });
    return parts;
  }, [storySegments, storyCoverageBySegment, storyRowsBySegment]);
  const coveredRealCount = effectivePaper !== 'all'
    ? countRowsByStatus(examCoverageRows, 'COVERED')
    : numOr(examTotals.covered_real, countRowsByStatus(examCoverageRows, 'COVERED'));
  const partialCount = effectivePaper !== 'all'
    ? countRowsByStatus(examCoverageRows, 'PARTIAL')
    : numOr(examTotals.partial, countRowsByStatus(examCoverageRows, 'PARTIAL'));
  const gapCount = effectivePaper !== 'all'
    ? countRowsByStatus(examCoverageRows, 'GAP')
    : numOr(examTotals.gap, countRowsByStatus(examCoverageRows, 'GAP'));
  const coverageUnitTotal = effectivePaper !== 'all'
    ? examCoverageRows.length
    : numOr(examTotals.units, numOr(syllabusInfo?.units, examCoverageRows.length));
  // A subject without an authored syllabus tree is measured on scaffold topic
  // nodes instead, so the reader must not be told those rows are the syllabus.
  const unitsNote = String(data?.units_note || '');
  const unitLabel = unitsNote ? 'scaffold units' : 'syllabus units';
  const rowLabel = unitsNote ? 'scaffold row(s)' : 'syllabus row(s)';
  const coveragePct = numOr(
    effectivePaper === 'all' ? examTotals.topic_coverage_pct : undefined,
    coverageUnitTotal > 0 ? Math.round((coveredRealCount / coverageUnitTotal) * 100) : 0,
  );
  const draftTreeTotal = numOr(data?.coverage?.nodes_total, nodes.length);
  const draftTreeCovered = numOr(data?.coverage?.nodes_covered, 0);
  const draftTreePct = draftTreeTotal > 0 ? Math.round((draftTreeCovered / draftTreeTotal) * 1000) / 10 : 0;
  const effectiveStorySegmentId = selectedStorySegment && storySegments.some((segment) => String(segment?.id || '') === selectedStorySegment)
    ? selectedStorySegment
    : '';
  const shownCoverageRows = examCoverageRows.filter((row) => {
    if (effectiveStorySegmentId) {
      const segmentRows = storyRowsBySegment.get(String(effectiveStorySegmentId)) || [];
      if (!segmentRows.includes(row)) return false;
    }
    const status = String(row?.status || '').toUpperCase();
    if (coverageFilter === 'PARTIAL') return status === 'PARTIAL';
    if (coverageFilter === 'GAP') return status === 'GAP';
    return true;
  });

  // Check if coverage exists but story has no segments (economy infinite loading fix)
  const hasCoverageButNoStory = examCoverageRows.length > 0 && storySegments.length === 0;

  // Real book titles, so a coverage line names a book a reader can find.
  const bookTitles = useMemo(() => {
    const map = {};
    const tocBooks = Array.isArray(data?.toc?.books) ? data.toc.books : [];
    const list = tocBooks.length ? tocBooks : books;
    (list || []).forEach((book) => {
      const id = book?.book_id || book?.id;
      if (id) map[String(id)] = String(book?.title || book?.relative_path || id);
    });
    return map;
  }, [data, books]);
  const bookLabel = (id) => bookTitles[String(id || '')] || (id ? String(id).slice(0, 10) : 'unknown book');

  const segmentParts = useMemo(() => {
    const map = {};
    storySegments.forEach((segment) => {
      if (segment?.id) map[String(segment.id)] = segment.part || 'Story';
    });
    return map;
  }, [storySegments]);

  // H1 part, H2 topic, H3 subtopic, taken from the coverage rows themselves.
  const planParts = useMemo(() => {
    const parts = [];
    const byPart = new Map();
    examCoverageRows.forEach((row) => {
      const partName = segmentParts[String(row.story_segment || '')]
        || (row.story_segment ? 'Story part' : 'Not placed in the story yet');
      let part = byPart.get(partName);
      if (!part) {
        part = { name: partName, topics: new Map() };
        byPart.set(partName, part);
        parts.push(part);
      }
      const key = row.topic_id || row.topic || 'topic';
      let topic = part.topics.get(key);
      if (!topic) {
        topic = { id: key, name: row.topic || 'Untitled topic', subtopics: [] };
        part.topics.set(key, topic);
      }
      topic.subtopics.push(row);
    });
    return parts.map((part) => ({ name: part.name, topics: [...part.topics.values()] }));
  }, [examCoverageRows, segmentParts]);

  const coverageGroups = useMemo(() => {
    const query = coverageSearch.trim().toLowerCase();
    const groups = new Map();
    shownCoverageRows.forEach((row) => {
      const hay = `${row.topic || ''} ${row.subtopic || ''} ${row.matched_row_title || ''}`.toLowerCase();
      if (query && !hay.includes(query)) return;
      const key = row.topic_id || row.topic || 'topic';
      if (!groups.has(key)) {
        groups.set(key, { key, name: row.topic || 'Untitled topic', rows: [], covered: 0 });
      }
      const group = groups.get(key);
      group.rows.push(row);
      if (String(row.status || '').toUpperCase() === 'COVERED' && row.counts_as_coverage !== false) {
        group.covered += 1;
      }
    });
    return [...groups.values()];
  }, [shownCoverageRows, coverageSearch]);

  const filteredNodes = useMemo(() => {
    const q = nodeSearch.trim().toLowerCase();
    if (!q) return nodes;
    return nodes.filter((n) => `${n.id || ''} ${n.title || ''}`.toLowerCase().includes(q));
  }, [nodes, nodeSearch]);

  // Build tree structure for TOC accordion
  const nodeTree = useMemo(() => {
    const roots = filteredNodes.filter((n) => !n.parent_id || n.level === 1);
    const childrenMap = {};
    filteredNodes.forEach((n) => {
      if (n.parent_id) {
        if (!childrenMap[n.parent_id]) childrenMap[n.parent_id] = [];
        childrenMap[n.parent_id].push(n);
      }
    });
    return roots.map((root) => ({ ...root, children: childrenMap[root.id] || [] }));
  }, [filteredNodes]);

  const runBuild = async () => {
    setLoading(true);
    setBanner(null);
    if (ctx?.setAiStatus) {
      ctx.setAiStatus({
        status: 'running',
        model: includeAi ? (model || 'Step 1 AI') : 'Step 1 Builder',
        task: `Building Step 1 TOC (${selectedBookId || 'all ready books'})...`,
      });
    }
    try {
      const payload = { include_ai: includeAi };
      if (selectedBookId) payload.book_id = selectedBookId;
      if (includeAi && model) payload.model = model;
      const st = await api.post('/api/step1/build', payload);
      setData(st);
      const acc = await api.get('/api/step1/acceptance-status').catch(() => null);
      setAcceptance(acc);
      setBanner({ type: 'ok', text: `Built Step 1 skeleton: ${st.nodes?.length || 0} nodes, ${st.gaps?.length || 0} gap(s).` });
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
      if (ctx?.setAiStatus) ctx.setAiStatus({ status: 'idle', model: '', task: '' });
    }
  };

  const runDeltaMatch = async () => {
    if (!selectedSubject) {
      setBanner({
        type: 'warn',
        text: 'Select a subject first before running Delta Match / Independent Research.',
      });
      return;
    }
    setDeltaRunning(true);
    setBanner(null);
    try {
      const targetSubj = selectedSubject;
      const res = await api.post('/api/step1/build', {
        mode: 'delta',
        subject: targetSubj,
      });
      if (res?.dirty_units) setDirtyUnitsInfo(res.dirty_units);
      if (res?.pipeline_state) setPipelineStateInfo(res.pipeline_state);
      const dirtyCount = res?.dirty_units?.dirty_count ?? 0;
      const frozenLabel = res?.toc_frozen ? 'Frozen TOC preserved' : 'TOC stays manual (Owner Gate untouched)';
      setBanner({
        type: 'ok',
        text: `Delta match completed (${dirtyCount} dirty unit(s)). ${frozenLabel}.`,
      });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setDeltaRunning(false);
    }
  };

  const runRepairToc = async () => {
    if (!selectedSubject) {
      setBanner({
        type: 'warn',
        text: 'Select a subject first before running Repair TOC (C1-06).',
      });
      return;
    }
    setRepairing(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step1/repair', {
        subject: selectedSubject,
      });
      const stamped = res?.c1_06_stamped ?? 0;
      const quarantined = res?.promoted_quarantined ?? 0;
      setBanner({
        type: res?.ok === false ? 'warn' : 'ok',
        text: `Repair TOC (C1-06) completed for ${selectedSubject}: ${stamped} c1_06_stamped, ${quarantined} promoted_quarantined. Owner Accept TOC stays manual (PENDING).`,
      });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setRepairing(false);
    }
  };

  const merge = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step1/toc/merge', selectedSubject ? { subject: selectedSubject } : {});
      setBanner({ type: 'ok', text: `Merged TOC (#${res.consolidated_id}). Review nodes and gaps, then accept.` });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runResearch = async () => {
    if (!selectedSubject) {
      setBanner({
        type: 'warn',
        text: 'Select a subject first before running Delta Match / Independent Research.',
      });
      return;
    }
    setResearching(true);
    setBanner(null);
    if (ctx?.setAiStatus) {
      ctx.setAiStatus({
        status: 'running',
        model: 'Independent Researcher',
        task: 'Scanning current affairs, exam trends and missing subtopics...',
      });
    }
    try {
      const subjectParam = selectedSubject ? `?subject=${selectedSubject}` : '';
      const report = await api.post(`/api/step1/independent-research${subjectParam}`, {
        subject: selectedSubject || undefined,
      });
      setResearch(report);
      const createdCount = (report.created_books || []).length;
      const covDelta = (report.coverage_before_pct != null && report.coverage_after_pct != null)
        ? ` | Coverage: ${report.coverage_before_pct}% -> ${report.coverage_after_pct}%`
        : '';
      setBanner({
        type: report.ok ? 'ok' : 'warn',
        text: `Independent Research ${report.ok ? 'completed' : 'failed'}: ${createdCount} sourced .md book(s) written (${report.total_slots_added || 0} slots)${covDelta}.`,
      });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setResearching(false);
      if (ctx?.setAiStatus) ctx.setAiStatus({ status: 'idle', model: '', task: '' });
    }
  };

  const sanitizePendingPdfs = (value) => (Array.isArray(value) ? value.filter((p) => typeof p === 'string' && p.trim()) : []);

  const amendSubject = async (extractPdfs = false) => {
    if (!selectedSubject) return;
    setAmending(true);
    setBanner(null);
    if (ctx?.setAiStatus) {
      ctx.setAiStatus({
        status: 'running',
        model: 'Step 0 + 1 Amend',
        task: `Incrementally amending ${selectedSubject} books and rebuilding Step 1...`,
      });
    }
    try {
      const report = await api.post('/api/step0/amend-subject', {
        subject: selectedSubject,
        run_step1: true,
        validate: true,
        ...(extractPdfs ? { extract_pdfs: true } : {}),
      });
      if (report?.ok === false) {
        setBanner({ type: 'error', text: report.error || 'Step 0 + 1 amend failed.' });
        return;
      }
      const s0 = report?.step0 || {};
      const s1 = report?.step1 || {};
      const countOf = (v) => (Array.isArray(v) ? v.length : Number(v || 0));
      const addedCount = countOf(s0.added);
      const updatedCount = countOf(s0.updated);
      const unchangedCount = countOf(s0.unchanged);
      const covPct = s1.topic_coverage_pct;
      const covText = covPct != null ? ` | Coverage: ${covPct}%` : '';
      setBanner({
        type: 'ok',
        text: `Amended ${selectedSubject}: ${addedCount} added, ${updatedCount} updated, ${unchangedCount} unchanged book(s)${covText}.`,
      });
      const nextPendingPdfs = sanitizePendingPdfs(s0.pending_pdfs);
      setPendingPdfs(nextPendingPdfs);
      const extractionErrors = sanitizePendingPdfs(s0.extraction_errors);
      if (s0.extraction_triggered && extractionErrors.length > 0) {
        setBanner({
          type: 'warn',
          text: `Amended ${selectedSubject}: PDF extraction reported ${extractionErrors.length} error(s). ${nextPendingPdfs.length ? `${nextPendingPdfs.length} PDF(s) still pending conversion.` : ''}`,
        });
      }
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setAmending(false);
      if (ctx?.setAiStatus) ctx.setAiStatus({ status: 'idle', model: '', task: '' });
    }
  };

  const convertPendingPdfs = () => amendSubject(true);

  const exportPacket = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const pkt = await api.post('/api/step1/export', {});
      setBanner({ type: 'ok', text: `Exported review packet (${(pkt.files || []).length} files).` });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runValidate = async () => {
    setValidating(true);
    setBanner(null);
    try {
      const subjectParam = selectedSubject ? `?subject=${selectedSubject}` : '';
      const report = await api.post(`/api/step1/validate${subjectParam}`, {});
      setValidation(report);
      setBanner({ type: report.ok ? 'ok' : 'warn', text: `Step 1 validation ${report.ok ? 'passed' : 'failed'} (${report.checks?.length || 0} checks).` });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setValidating(false);
    }
  };

  const runTest = async () => {
    setTestingStep1(true);
    setBanner(null);
    try {
      const subjectParam = selectedSubject ? `?subject=${selectedSubject}` : '';
      const report = await api.post(`/api/step1/test${subjectParam}`, {});
      setTesting(report);
      setBanner({ type: report.ok ? 'ok' : 'warn', text: `Step 1 tests ${report.ok ? 'passed' : 'failed'} (${report.tests?.length || 0} test files).` });
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setTestingStep1(false);
    }
  };

  const accept = async () => {
    if (p0Blockers.length) {
      setBanner({ type: 'error', text: p0Blockers[0].message || 'P0 freeze check failed.' });
      return;
    }
    const actor = acceptedBy.trim();
    if (!actor) {
      setBanner({ type: 'warn', text: 'Enter Owner / reviewer name before accepting TOC.' });
      return;
    }
    if (preparedC1Blocked.length && ackBlockers.trim().length < 12) {
      setBanner({ type: 'warn', text: 'Acknowledge the disclosed C1 blockers (at least 12 characters) before accepting.' });
      return;
    }
    const ackNote = preparedC1Blocked.length ? ` with ${preparedC1Blocked.length} disclosed C1 blocker(s)` : '';
    if (!window.confirm(`Record explicit acceptance by "${actor}"${ackNote}? This unlocks Step 2 Evidence and Placement.`)) return;
    setLoading(true);
    setBanner(null);
    try {
      if (selectedSubject) {
        const res = await api.post('/api/step1/prepared-toc/accept', {
          accepted_by: actor,
          subject: selectedSubject,
          acknowledge_blockers: ackBlockers.trim(),
        });
        const acc = res?.acceptance || {};
        setBanner({
          type: 'ok',
          text: `Prepared ${selectedSubject} TOC accepted by ${actor} (${prepared?.toc_node_count || 0} TOC nodes, ${prepared?.book_count || 0} books, sha ${String(acc.prepared_toc_sha256 || prepared?.prepared_toc_sha256 || '').slice(0, 12)}). Step 2 unlocked.`,
        });
      } else {
        await api.post('/api/step1/toc/accept', { accepted_by: actor });
        setBanner({ type: 'ok', text: `Consolidated TOC accepted by ${actor}. Step 2 unlocked.` });
      }
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const reject = async () => {
    const actor = acceptedBy.trim();
    if (!actor) {
      setBanner({ type: 'warn', text: 'Enter Owner / reviewer name before rejecting TOC.' });
      return;
    }
    if (!rejectReason.trim()) {
      setBanner({ type: 'warn', text: 'Enter a rejection reason before rejecting TOC.' });
      return;
    }
    if (!window.confirm(`Reject TOC by "${actor}"? Reason: ${rejectReason.trim()}. This will require revision before acceptance.`)) return;
    setLoading(true);
    setBanner(null);
    try {
      if (selectedSubject) {
        const res = await api.post('/api/step1/prepared-toc/reject', {
          rejected_by: actor,
          subject: selectedSubject,
          reject_reason: rejectReason.trim(),
        });
        const rej = res?.rejection || {};
        setBanner({
          type: 'ok',
          text: `TOC rejected by ${actor} (${selectedSubject}): ${rejectReason.trim()}. Revision required before acceptance.`,
        });
      } else {
        setBanner({ type: 'warn', text: 'Select a subject before rejecting the TOC.' });
        return;
      }
      await load();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const currentStageIndex = isAccepted ? 4 : (validation?.ok && testing?.ok ? 4 : (research?.ok ? 3 : (data?.has_skeleton ? (data?.toc?.consolidated_id ? 2 : 1) : 0)));

  return (
    <section style={{ fontFamily: 'inherit' }}>
      <StepGateBar step="step1" />
      <div className="page-head" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 16, marginBottom: 20, flexWrap: 'wrap' }}>
        <div>
  <div className="eyebrow" style={{ fontSize: 12, textTransform: 'uppercase', letterSpacing: '0.05em', color: 'var(--muted)', marginBottom: 6 }}>
    Step 1 - TOC Extraction, Merge and M4 Freeze Gate
  </div>
            <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700, color: 'var(--text)' }}>
              TOC and Master Skeleton Builder
            </h2>
          <p className="muted" style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
            Extract book TOCs, map them to the syllabus skeleton, validate, and explicitly freeze TOC acceptance for Step 2.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          <button type="button" className="btn" onClick={load} disabled={loading} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
            <RefreshCw size={14} /> Refresh
          </button>
          {isAccepted && setActiveTab && (
            <button type="button" className="btn btn-success" onClick={() => setActiveTab('step2')} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              Proceed to Step 2 <ArrowRight size={14} />
            </button>
          )}
        </div>
      </div>

      {banner && (
        <div className={`alert alert-${banner.type}`} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16, padding: 12, borderRadius: 8, background: `var(--${banner.type === 'error' ? 'destructive' : banner.type === 'warn' ? 'warning' : 'success'})`, color: 'var(--background)' }}>
          <span>{banner.text}</span>
          <button type="button" onClick={() => setBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer' }} aria-label="Dismiss">
            <X size={15} />
          </button>
        </div>
      )}

      {/* 4-Stage Workflow Stepper */}
      <div className="card" style={{ padding: 16, marginBottom: 16, background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 10 }}>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center', marginBottom: 12 }}>
          <div style={{ fontWeight: 600, fontSize: 13, color: 'var(--text)' }}>Workflow:</div>
          {STEP_STAGES.map((stage, idx) => (
            <React.Fragment key={stage.key}>
              <div style={{ display: 'inline-flex', alignItems: 'center', gap: 6, opacity: idx <= currentStageIndex ? 1 : 0.5 }}>
                <div style={{
                  width: 28, height: 28, borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center',
                  fontSize: 12, fontWeight: 700,
                  background: idx < currentStageIndex ? 'var(--success)' : idx === currentStageIndex ? 'var(--accent)' : 'var(--border)',
                  color: idx < currentStageIndex ? 'var(--success-foreground)' : idx === currentStageIndex ? 'var(--accent-foreground)' : 'var(--muted)',
                  border: idx === currentStageIndex ? '2px solid var(--accent)' : 'none',
                }}>
                  {idx < currentStageIndex ? <CheckCircle size={14} /> : idx + 1}
                </div>
                <div style={{ fontSize: 11, color: idx <= currentStageIndex ? 'var(--text)' : 'var(--muted)' }}>
                  <div style={{ fontWeight: 600 }}>{stage.label}</div>
                  <div style={{ fontSize: 10, color: 'var(--muted)' }}>{stage.desc}</div>
                </div>
              </div>
              {idx < STEP_STAGES.length - 1 && <ChevronRight size={14} style={{ color: 'var(--border)' }} />}
            </React.Fragment>
          ))}
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
          <button type="button" className={`btn ${currentStageIndex === 0 ? 'btn-primary' : ''}`} onClick={runBuild} disabled={loading || books.length === 0} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
            <Hammer size={14} /> Build Skeleton
          </button>
          <button type="button" className={`btn ${currentStageIndex === 1 ? 'btn-primary' : ''}`} onClick={merge} disabled={loading || nodes.length === 0} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
            <GitMerge size={14} /> Merge TOC
          </button>
            <button type="button" className={`btn ${currentStageIndex === 2 ? 'btn-primary' : ''}`} onClick={runResearch} disabled={researching} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              <Brain size={14} /> Independent research
            </button>
          <button type="button" className="btn" onClick={amendSubject} disabled={!selectedSubject || amending || loading} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
            <RefreshCw size={14} /> {amending ? 'Amending...' : 'Amend subject (Step 0 + 1)'}
          </button>
          <button type="button" className="btn" onClick={() => setShowOptions(!showOptions)} style={{ display: 'inline-flex', alignItems: 'center', gap: 6, marginLeft: 'auto' }}>
            <ChevronDown size={14} /> Options
          </button>
        </div>
        <div
          style={{
            display: 'flex',
            gap: 10,
            flexWrap: 'wrap',
            alignItems: 'center',
            marginTop: 10,
            padding: '8px 12px',
            background: 'var(--surface-2)',
            border: '1px solid var(--border)',
            borderRadius: 8,
            fontSize: 12,
          }}
        >
          <span className="badge" style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
            <FileText size={12} /> Current Affairs Index: {currentIndex?.count ?? 0}
          </span>
          <span
            className={`badge ${(dirtyUnitsInfo?.dirty_count ?? 0) > 0 ? 'badge-warn' : 'badge-ok'}`}
            style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}
          >
            <Layers size={12} /> Dirty Units: {dirtyUnitsInfo?.dirty_count ?? 0}
          </span>
          {linkedMaterials && (() => {
            const lm = linkedMaterials;
            const rawItems = Array.isArray(lm.items) ? lm.items : (Array.isArray(lm.materials) ? lm.materials : null);
            const booksCount = Array.isArray(lm.books)
              ? lm.books.length
              : Array.isArray(lm.newly_linked_books)
                ? lm.newly_linked_books.length
                : typeof lm.books_count === 'number'
                  ? lm.books_count
                  : rawItems
                    ? rawItems.filter((it) => String(it?.kind || it?.type || it?.material_type || '').toLowerCase() === 'book').length
                    : 0;
            const notesCount = Array.isArray(lm.notes)
              ? lm.notes.length
              : Array.isArray(lm.newly_linked_notes)
                ? lm.newly_linked_notes.length
                : typeof lm.notes_count === 'number'
                  ? lm.notes_count
                  : rawItems
                    ? rawItems.filter((it) => String(it?.kind || it?.type || it?.material_type || '').toLowerCase() === 'note').length
                    : 0;
            const totalCount = typeof lm.count === 'number'
              ? lm.count
              : typeof lm.linked_count === 'number'
                ? lm.linked_count
                : (rawItems ? rawItems.length : booksCount + notesCount);
            const label = (booksCount > 0 || notesCount > 0 || !rawItems)
              ? `Step 0 Linked: ${booksCount} book(s), ${notesCount} note(s)`
              : `Step 0 Linked: ${totalCount} item(s)`;
            return (
              <span
                className={`badge ${totalCount > 0 ? 'badge-ok' : ''}`}
                style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}
                title="Read-only Step 0 newly linked books and notes"
              >
                <BookOpen size={12} /> {label}
              </span>
            );
          })()}
          {pipelineStateInfo?.stage && (
            <span className="muted" style={{ fontSize: 11 }}>
              Stage: {pipelineStateInfo.stage}{pipelineStateInfo.toc_frozen ? ' (TOC Frozen)' : ''}
            </span>
          )}
          <div style={{ display: 'inline-flex', gap: 8, flexWrap: 'wrap', marginLeft: 'auto' }}>
            <button
              type="button"
              className="btn"
              onClick={runRepairToc}
              disabled={repairing || loading}
              style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12 }}
              title="Run deterministic C1-06 TOC repair without auto-accepting Owner gate"
            >
              <ShieldCheck size={13} /> {repairing ? 'Repairing TOC...' : 'Repair TOC (C1-06)'}
            </button>
            <button
              type="button"
              className="btn"
              onClick={runDeltaMatch}
              disabled={deltaRunning || loading}
              style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12 }}
            >
              <RefreshCw size={13} /> {deltaRunning ? 'Running Delta Match...' : 'Run Delta Match (Keep Frozen TOC)'}
            </button>
          </div>
        </div>
        {showOptions && (
          <div className="card" style={{ padding: 12, marginTop: 12, background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 8 }}>
            <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))' }}>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, marginBottom: 4, display: 'block' }}>Export Packet</label>
                <button type="button" className="btn" onClick={exportPacket} disabled={loading || !data?.has_skeleton} style={{ width: '100%', display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: 6 }}>
                  <Download size={14} /> Export Review Packet
                </button>
              </div>
              <div>
                <label style={{ fontSize: 12, fontWeight: 600, marginBottom: 4, display: 'block' }}>AI Model</label>
                <label style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, cursor: 'pointer' }}>
                  <input type="checkbox" checked={includeAi} onChange={(e) => setIncludeAi(e.target.checked)} />
                  Include free AI skeleton refinement
                </label>
              </div>
              {includeAi && (
                <div style={{ gridColumn: '1 / -1' }}>
                  <select className="field" value={model} onChange={(e) => setModel(e.target.value)} style={{ width: '100%' }}>
                    <option value="">Auto-select verified free model</option>
                    {availableModels.map((m) => (
                      <option key={m.id || m.model} value={m.id || m.model}>{m.label || m.id || m.model}</option>
                    ))}
                  </select>
                </div>
              )}
            </div>
          </div>
        )}
      </div>

      {/* P0 Freeze Gate Alert */}
      {p0Blockers.length > 0 && (
        <div className="alert alert-warn" style={{ padding: 14, marginBottom: 16, background: 'var(--warning)', color: 'var(--warning-foreground)', borderRadius: 8, border: '1px solid var(--border)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 700, marginBottom: 8 }}>
            <ShieldAlert size={16} /> P0 Freeze Blocker Active
          </div>
          {p0Blockers.map((b, i) => (
            <div key={i} style={{ fontSize: 13, marginBottom: 6, padding: 8, background: 'rgba(0,0,0,0.05)', borderRadius: 6 }}>
              <strong>{b.filename}</strong> ({b.book_id}) - {humanizeToken(b.status)} - {humanizeToken(b.detail)}: {b.message}
            </div>
          ))}
          <div style={{ fontSize: 12, opacity: 0.9, marginTop: 8 }}>
            TOC acceptance remains blocked until an authorized decrypted copy replaces encrypted P0 books.
          </div>
        </div>
      )}

      {/* Superseded Books Notice */}
      {supersededBooks.length > 0 && (
        <div className="alert" style={{ padding: 12, marginBottom: 16, background: 'var(--info)', color: 'var(--info-foreground)', borderRadius: 8, border: '1px solid var(--border)' }}>
          <div style={{ fontWeight: 600, marginBottom: 6, display: 'flex', alignItems: 'center', gap: 6 }}>
            <Info size={14} /> Superseded Books (non-blocking)
          </div>
          {supersededBooks.map((b, i) => (
            <div key={i} style={{ fontSize: 12, marginBottom: 4 }}>
              <strong>{b.filename}</strong> replaced by unlocked copy {b.superseded_by} in Step 0.
            </div>
          ))}
        </div>
      )}

      {/* Independent Research Results */}
      {(researchReport && totalResearchSlots > 0) && (
        <div className="card" style={{ padding: 16, marginBottom: 16, background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 10 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, flexWrap: 'wrap', gap: 8 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <Brain size={20} style={{ color: 'var(--accent)' }} />
              <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>Independent Researcher Pass Results</h3>
            </div>
            <span className="badge badge-ok">{totalResearchSlots} slots added</span>
          </div>
          <div style={{ fontSize: 12, color: 'var(--muted)', marginBottom: 12 }}>
            Subject: {researchReport.subject || 'Unknown'} - TOC Rows: {researchReport.toc_rows || 0} - Skeleton Nodes: {researchReport.skeleton_nodes || 0} - Generated: {researchReport.generated_at || 'N/A'}
          </div>
          <div style={{ display: 'grid', gap: 12, gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))' }}>
            {currentAffairsSlots.length > 0 && (
              <div style={{ padding: 12, background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 8 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 8, fontWeight: 600, color: 'var(--success)' }}>
                  <Zap size={14} /> Current Affairs Slots ({currentAffairsSlots.length})
                </div>
                <div style={{ display: 'grid', gap: 6, maxHeight: 200, overflow: 'auto' }}>
                  {currentAffairsSlots.map((slot, i) => (
                    <div key={i} style={{ padding: 8, background: 'var(--surface)', borderRadius: 6, fontSize: 11, borderLeft: '3px solid var(--success)' }}>
                      <div style={{ fontWeight: 600, marginBottom: 4 }}>{slot.topic}</div>
                      <div style={{ color: 'var(--muted)', fontSize: 10, marginBottom: 4 }}>{humanizeToken(slot.domain)} - {humanizeToken(slot.source_type)} - {slot.date_identified} - {slot.exam_relevance}</div>
                      <ul style={{ margin: 0, paddingLeft: 16, fontSize: 10 }}>
                        {slot.subtopics?.map((st, si) => <li key={si}>{st}</li>)}
                      </ul>
                    </div>
                  ))}
                </div>
              </div>
            )}
            {examTrendSlots.length > 0 && (
              <div style={{ padding: 12, background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 8 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 8, fontWeight: 600, color: 'var(--info)' }}>
                  <BookOpen size={14} /> Exam Trend Slots ({examTrendSlots.length})
                </div>
                <div style={{ display: 'grid', gap: 6, maxHeight: 200, overflow: 'auto' }}>
                  {examTrendSlots.map((slot, i) => (
                    <div key={i} style={{ padding: 8, background: 'var(--surface)', borderRadius: 6, fontSize: 11, borderLeft: '3px solid var(--info)' }}>
                      <div style={{ fontWeight: 600, marginBottom: 4 }}>{slot.topic}</div>
                      <div style={{ color: 'var(--muted)', fontSize: 10, marginBottom: 4 }}>{humanizeToken(slot.domain)} - {humanizeToken(slot.source_type)} - {slot.date_identified} - {slot.exam_relevance}</div>
                      <ul style={{ margin: 0, paddingLeft: 16, fontSize: 10 }}>
                        {slot.subtopics?.map((st, si) => <li key={si}>{st}</li>)}
                      </ul>
                    </div>
                  ))}
                </div>
              </div>
            )}
            {missingSubtopicSlots.length > 0 && (
              <div style={{ padding: 12, background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 8 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 8, fontWeight: 600, color: 'var(--warning)' }}>
                  <AlertTriangle size={14} /> Missing Subtopic Slots ({missingSubtopicSlots.length})
                </div>
                <div style={{ display: 'grid', gap: 6, maxHeight: 200, overflow: 'auto' }}>
                  {missingSubtopicSlots.map((slot, i) => (
                    <div key={i} style={{ padding: 8, background: 'var(--surface)', borderRadius: 6, fontSize: 11, borderLeft: '3px solid var(--warning)' }}>
                      <div style={{ fontWeight: 600, marginBottom: 4 }}>{slot.canonical_topic}</div>
                      <div style={{ color: 'var(--muted)', fontSize: 10 }}>{slot.reason} - Level: {slot.canonical_level} - Identified: {slot.date_identified}</div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
          {researchReport.owner_gate_note && (
            <div style={{ marginTop: 12, padding: 10, background: 'var(--warning)', color: 'var(--warning-foreground)', borderRadius: 6, fontSize: 11, fontStyle: 'italic' }}>
              {researchReport.owner_gate_note}
            </div>
          )}
        </div>
      )}

      {/* Exam selector */}
      <div className="card" style={{ padding: 12, marginBottom: 16, background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 10 }}>
        <div style={{ display: 'flex', gap: 12, alignItems: 'center', flexWrap: 'wrap' }}>
          <label style={{ fontSize: 12, fontWeight: 600 }}>
            Exam:
            <select
              className="field"
              value={selectedExam}
              onChange={(e) => setSelectedExam(e.target.value)}
              style={{ marginLeft: 8, fontSize: 12, padding: '4px 6px' }}
            >
              {EXAM_OPTIONS.map((exam) => (
                <option key={exam.id} value={exam.id}>{exam.label}</option>
              ))}
            </select>
          </label>
          <label style={{ fontSize: 12, fontWeight: 600 }}>
            Paper:
            <select
              className="field"
              value={effectivePaper}
              onChange={(e) => setSelectedPaper(e.target.value)}
              disabled={paperOptions.length <= 1}
              style={{ marginLeft: 8, fontSize: 12, padding: '4px 6px' }}
            >
              {paperOptions.map((paper) => (
                <option key={paper.id} value={paper.id}>{paper.label}</option>
              ))}
            </select>
          </label>
          <span className="muted" style={{ fontSize: 11 }}>
            {examHasLoadedSyllabus
              ? `Loaded syllabus tree for ${selectedExamOption.label}`
              : 'No official syllabus loaded for this exam yet.'}
            {examHasLoadedSyllabus && paperOptions.length <= 1 ? ' No papers are tagged in the loaded coverage yet.' : ''}
          </span>
        </div>
      </div>

      {/* Story TOC and syllabus coverage */}
      <div className="card" style={{ padding: 16, marginBottom: 16, background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 10 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginBottom: 6 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <BookOpen size={18} style={{ color: 'var(--accent)' }} />
            <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>The plan and how it is covered</h3>
          </div>
          {data && (
            <span className="badge">
              {storySegments.length} segment(s) / {coverageRows.length} {rowLabel}
            </span>
          )}
        </div>

        {!data ? (
          <div className="muted" style={{ fontSize: 12, padding: '8px 0' }}>Loading Step 1 story and coverage artifacts.</div>
        ) : !story && !coverageMap ? (
          <div className="muted" style={{ fontSize: 12, padding: '8px 0' }}>
            No story or coverage artifact for this subject yet.
          </div>
        ) : (
          <>
            <div style={{ padding: 12, marginBottom: 12, background: 'var(--surface-2)', border: '1px solid var(--border)', borderRadius: 10 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8, flexWrap: 'wrap', marginBottom: 8 }}>
                <div>
                  <div style={{ fontWeight: 700, fontSize: 13 }}>Story tree</div>
                  <div className="muted" style={{ fontSize: 11, marginTop: 2 }}>
                    Read in story order. Counts below are for the selected exam only.
                    {examHasLoadedSyllabus ? '' : ' No official syllabus loaded for this exam yet.'}
                  </div>
                </div>
                {selectedStorySegment && (
                  <button
                    type="button"
                    className="btn"
                    onClick={() => setSelectedStorySegment('')}
                    style={{ fontSize: 11, padding: '4px 8px' }}
                  >
                    Show all segments
                  </button>
                )}
              </div>
              {storySegments.length === 0 ? (
                <div className="muted" style={{ fontSize: 12 }}>
                  {examHasLoadedSyllabus
                    ? 'No story has been built for this subject yet. Coverage below is based on matched chapters.'
                    : 'No official syllabus loaded for this exam yet.'}
                </div>
              ) : (
                <div style={{ display: 'grid', gap: 6 }}>
                  {storyTreeParts.map((part, pi) => (
                    <details
                      key={`${part.name}-${pi}`}
                      open={pi === 0 || part.segments.some((segment) => String(segment.id || '') === effectiveStorySegmentId)}
                      style={{ background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 8, padding: '8px 10px' }}
                    >
                      <summary style={{ cursor: 'pointer', fontWeight: 700, fontSize: 13, color: 'var(--text)' }}>
                        {part.name}
                        <span className="muted" style={{ fontWeight: 400, fontSize: 11 }}>{` | ${part.segments.length} ${part.segments.length === 1 ? 'segment' : 'segments'}`}</span>
                      </summary>
                      <div style={{ display: 'grid', gap: 6, marginTop: 8 }}>
                        {part.segments.map((seg, si) => {
                          const segId = String(seg.id || '');
                          const provKey = String(seg.provenance || '').toUpperCase();
                          const showNote = Boolean(seg.fiction_note) && (provKey === 'FICTIONAL' || provKey === 'MIXED');
                          const isSelected = effectiveStorySegmentId === segId;
                          return (
                            <div
                              key={segId || si}
                              style={{
                                padding: 10,
                                background: 'var(--surface-2)',
                                border: '1px solid var(--border)',
                                borderRadius: 8,
                                borderLeft: `3px solid ${isSelected ? 'var(--accent)' : provKey === 'REAL' ? 'var(--success)' : provKey === 'MIXED' ? 'var(--warn)' : 'var(--muted)'}`,
                              }}
                            >
                              <button
                                type="button"
                                onClick={() => setSelectedStorySegment(isSelected ? '' : segId)}
                                aria-pressed={isSelected}
                                style={{
                                  display: 'block',
                                  width: '100%',
                                  textAlign: 'left',
                                  background: 'none',
                                  border: 'none',
                                  padding: 0,
                                  cursor: 'pointer',
                                  color: 'var(--text)',
                                  fontWeight: 600,
                                  fontSize: 13,
                                }}
                              >
                                {seg.order ? `${seg.order}. ` : ''}{seg.title || seg.id || 'Untitled segment'}
                              </button>
                              <div style={{ marginTop: 4, display: 'flex', gap: 6, alignItems: 'center', flexWrap: 'wrap' }}>
                                <ProvenanceBadge provenance={seg.provenance} />
                                {examHasLoadedSyllabus ? (
                                  <span className="muted" style={{ fontSize: 11 }}>
                                    {seg.coverageCounts.full} covered, {seg.coverageCounts.partly} partly covered, {seg.coverageCounts.none} not covered
                                  </span>
                                ) : (
                                  <span className="muted" style={{ fontSize: 11 }}>No official syllabus loaded for this exam yet.</span>
                                )}
                              </div>
                              {seg.beat && (
                                <div style={{ fontSize: 12, marginTop: 4, lineHeight: 1.5 }}>{seg.beat}</div>
                              )}
                              <div className="muted" style={{ fontSize: 10, marginTop: 4 }}>
                                {seg.rows.length} subtopic row(s) assigned to this segment
                                {isSelected ? ' - coverage below is narrowed to this segment' : ''}
                              </div>
                              {showNote && (
                                <div
                                  className="muted"
                                  style={{ fontSize: 11, fontStyle: 'italic', marginTop: 6, paddingTop: 6, borderTop: '1px dashed var(--border)', lineHeight: 1.5 }}
                                >
                                  {seg.fiction_note}
                                </div>
                              )}
                            </div>
                          );
                        })}
                      </div>
                    </details>
                  ))}
                </div>
              )}
            </div>
            {!examHasLoadedSyllabus ? (
              <div style={{ padding: 10, background: 'var(--warn)', color: 'var(--warning-foreground)', borderRadius: 8, border: '1px solid var(--border)', marginBottom: 10, fontSize: 12, fontWeight: 600 }}>
                No official syllabus loaded for this exam yet. Coverage for {selectedExamOption.label} is not measured here.
              </div>
            ) : coverageMap ? (
              <>
                <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', margin: '10px 0 6px' }}>
                  <CoverageStat label="Covered with real source" value={coveredRealCount} color="var(--success)" />
                  <CoverageStat label="Partly covered" value={partialCount} color="var(--warn)" />
                  <CoverageStat label="Not covered" value={gapCount} color="var(--muted)" />
                </div>
                {(coverageUnitTotal > 0 || draftTreeTotal > 0) && (
                  <div style={{ display: 'grid', gap: 10, gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', margin: '0 0 10px' }}>
                    {coverageUnitTotal > 0 && (
                      <div style={{ padding: 12, background: 'var(--surface-2)', border: '1px solid var(--border)', borderRadius: 8 }}>
                        <div className="muted" style={{ fontSize: 10, fontWeight: 600, textTransform: 'uppercase', letterSpacing: '0.05em', marginBottom: 4 }}>
                          {unitsNote ? 'Scaffold units we authored' : `Loaded syllabus tree - ${selectedExamOption.label}`}
                        </div>
                        <div style={{ fontSize: 26, fontWeight: 700, lineHeight: 1.1, color: 'var(--accent)' }}>{coveragePct}%</div>
                        <div style={{ fontSize: 11, marginTop: 4 }}>{coveredRealCount} of {coverageUnitTotal} {unitLabel}</div>
                        <div className="muted" style={{ fontSize: 10, marginTop: 2 }}>
                          {syllabusInfo?.title || syllabusInfo?.file || 'Loaded syllabus file not recorded in payload'}
                          {syllabusInfo?.status ? ` - ${humanizeToken(syllabusInfo.status)}` : ''}
                        </div>
                      </div>
                    )}
                    {draftTreeTotal > 0 && (
                      <div style={{ padding: 12, background: 'var(--surface-2)', border: '1px solid var(--border)', borderRadius: 8 }}>
                        <div className="muted" style={{ fontSize: 10, fontWeight: 600, textTransform: 'uppercase', letterSpacing: '0.05em', marginBottom: 4 }}>
                          Coverage of the draft tree we authored
                        </div>
                        <div style={{ fontSize: 26, fontWeight: 700, lineHeight: 1.1 }}>{draftTreePct}%</div>
                        <div style={{ fontSize: 11, marginTop: 4 }}>{draftTreeCovered} of {draftTreeTotal} draft-tree nodes</div>
                        <div className="muted" style={{ fontSize: 10, marginTop: 2 }}>
                          This is not official syllabus coverage.
                        </div>
                      </div>
                    )}
                  </div>
                )}
              </>
            ) : (
              <div className="muted" style={{ fontSize: 12, padding: '8px 0' }}>No coverage map for this subject yet.</div>
            )}
            {examHasLoadedSyllabus && coverageMap && (
              <div className="muted" style={{ fontSize: 10, marginBottom: 10 }}>
                These counts come from coverage rows only. Story segment or node counts are not coverage.
              </div>
            )}
            {examHasLoadedSyllabus && coverageMap && unitsNote && (
              <div style={{ fontSize: 11, marginBottom: 10, color: 'var(--warn)' }}>{unitsNote}</div>
            )}
            {examHasLoadedSyllabus && coverageMap && (() => {
              const textCheckedUnits = numOr(examTotals.text_checked_units, 0);
              const wordCompleteUnits = numOr(examTotals.word_complete_units, 0);
              const linkScopeRefused = numOr(examTotals.link_scope_refused, 0);
              const linkLocatorMissing = numOr(examTotals.link_locator_missing, 0);
              const totalUnits = coverageUnitTotal || examCoverageRows.length;
              const properlyLinked = wordCompleteUnits;
              const notReadable = Math.max(0, totalUnits - textCheckedUnits);
              if (totalUnits > 0) {
                return (
                  <div style={{ fontSize: 11, marginBottom: 10, color: 'var(--muted)' }}>
                    Properly linked {properlyLinked} of {totalUnits}; Link not readable {notReadable}.
                    {linkScopeRefused > 0 ? ` Outside named scope ${linkScopeRefused}.` : ''}
                    {linkLocatorMissing > 0 ? ` No locator ${linkLocatorMissing}.` : ''}
                  </div>
                );
              }
              return null;
            })()}
            {hasCoverageButNoStory && (
              <div style={{ padding: 10, background: 'var(--info)', color: 'var(--info-foreground)', borderRadius: 8, border: '1px solid var(--border)', marginBottom: 10, fontSize: 12 }}>
                No story has been built for this subject yet. Coverage below is based on matched chapters.
              </div>
            )}
            {story && storySegments.length > 0 && planParts.some((p) => p.name === 'Not placed in the story yet') && (
              <div style={{ padding: 10, background: 'var(--warn)', color: 'var(--warning-foreground)', borderRadius: 8, border: '1px solid var(--border)', marginBottom: 10, fontSize: 12, fontWeight: 600 }}>
                {(() => {
                  const unplacedPart = planParts.find((p) => p.name === 'Not placed in the story yet');
                  const topicCount = unplacedPart ? unplacedPart.topics.length : 0;
                  return `Not placed in the story yet | ${topicCount} ${topicCount === 1 ? 'topic' : 'topics'}`;
                })()}
              </div>
            )}

            <div style={{ display: 'flex', gap: 14, alignItems: 'flex-start', flexWrap: 'wrap' }}>
              {/* Left pane: the plan as headings */}
              <div style={{ flex: '1 1 420px', minWidth: 300, background: 'var(--surface-2)', border: '1px solid var(--border)', borderRadius: 10, padding: 12 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginBottom: 8 }}>
                  <div style={{ fontWeight: 600, fontSize: 13 }}>The plan</div>
                  <div style={{ display: 'inline-flex', border: '1px solid var(--border)', borderRadius: 6, overflow: 'hidden' }}>
                    {[
                      { key: 'syllabus', label: 'Syllabus plan' },
                      { key: 'chapters', label: 'Book chapters' },
                    ].map((mode) => (
                      <button
                        key={mode.key}
                        type="button"
                        onClick={() => setPlanMode(mode.key)}
                        style={{
                          padding: '4px 10px',
                          fontSize: 11,
                          cursor: 'pointer',
                          border: 'none',
                          background: planMode === mode.key ? 'var(--accent)' : 'transparent',
                          color: planMode === mode.key ? 'var(--accent-foreground)' : 'var(--muted)',
                          fontWeight: planMode === mode.key ? 600 : 400,
                        }}
                      >
                        {mode.label}
                      </button>
                    ))}
                  </div>
                </div>
                {planMode === 'syllabus' ? (
                  planParts.length === 0 ? (
                    <div className="muted" style={{ fontSize: 12 }}>
                      {!examHasLoadedSyllabus ? 'No official syllabus loaded for this exam yet.' : 'No plan rows for this subject yet.'}
                    </div>
                  ) : (
                    <div style={{ display: 'grid', gap: 6, maxHeight: 620, overflow: 'auto' }}>
                      {planParts.map((part, pi) => (
                        <details
                          key={`${part.name}-${pi}`}
                          open={pi === 0}
                          style={{ background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 8, padding: '8px 10px' }}
                        >
                          <summary style={{ cursor: 'pointer', fontWeight: 700, fontSize: 13, color: 'var(--text)' }}>
                            {part.name}
                            <span className="muted" style={{ fontWeight: 400, fontSize: 11 }}>{` | ${part.topics.length} topic(s)`}</span>
                          </summary>
                          <div style={{ display: 'grid', gap: 4, marginTop: 6 }}>
                            {part.topics.map((topic) => (
                              <details key={topic.id} style={{ borderLeft: '2px solid var(--accent-2)', paddingLeft: 8 }}>
                                <summary style={{ cursor: 'pointer', fontSize: 12, fontWeight: 600 }}>
                                  {topic.name}
                                  <span className={`badge ${plainStatusClass(topic.subtopics)}`} style={{ marginLeft: 8, fontSize: 9 }}>
                                    {plainStatusText(topic.subtopics)}
                                  </span>
                                </summary>
                                <div style={{ display: 'grid', gap: 2, marginTop: 4, paddingLeft: 8 }}>
                                  {topic.subtopics.map((row, ri) => (
                                    <div
                                      key={row.unit_id || `${topic.id}-${ri}`}
                                      style={{ display: 'flex', gap: 8, alignItems: 'baseline', fontSize: 11, color: 'var(--muted)' }}
                                    >
                                      <span style={{ color: 'var(--text)' }}>{row.subtopic || 'Entire topic'}</span>
                                      <span style={{ fontSize: 10 }}>{plainStatusText([row])}</span>
                                    </div>
                                  ))}
                                </div>
                              </details>
                            ))}
                          </div>
                        </details>
                      ))}
                    </div>
                  )
                ) : nodes.length === 0 ? (
                  <div className="muted" style={{ fontSize: 12 }}>No extracted book chapters for this subject yet.</div>
                ) : (
                  <div style={{ display: 'grid', gap: 6, maxHeight: 620, overflow: 'auto' }}>
                    {nodeTree.map((root, idx) => (
                      <NodeAccordion key={root.id || idx} node={root} depth={0} allNodes={nodeTree} />
                    ))}
                  </div>
                )}
              </div>

              {/* Right pane: how each topic is covered */}
              <div style={{ flex: '1 1 460px', minWidth: 300, background: 'var(--surface-2)', border: '1px solid var(--border)', borderRadius: 10, padding: 12 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginBottom: 8 }}>
                  <div style={{ fontWeight: 600, fontSize: 13 }}>How each topic is covered</div>
                  <div style={{ display: 'flex', gap: 6, alignItems: 'center', flexWrap: 'wrap' }}>
                    <select
                      className="field"
                      value={coverageFilter}
                      onChange={(e) => setCoverageFilter(e.target.value)}
                      style={{ fontSize: 11, padding: '4px 6px' }}
                      aria-label="Coverage filter"
                    >
                      <option value="ALL">All</option>
                      <option value="PARTIAL">Partly covered</option>
                      <option value="GAP">Not covered</option>
                    </select>
                    <input
                      type="search"
                      className="field"
                      value={coverageSearch}
                      onChange={(e) => setCoverageSearch(e.target.value)}
                      placeholder="Search topic or subtopic"
                      style={{ fontSize: 11, padding: '4px 6px', width: 180 }}
                    />
                  </div>
                </div>
                {!examHasLoadedSyllabus ? (
                  <div className="muted" style={{ fontSize: 12 }}>No official syllabus loaded for this exam yet.</div>
                ) : !coverageMap ? (
                  <div className="muted" style={{ fontSize: 12 }}>No coverage map for this subject yet.</div>
                ) : coverageGroups.length === 0 ? (
                  <div className="muted" style={{ fontSize: 12 }}>
                    {coverageFilter === 'ALL' && !coverageSearch.trim()
                      ? 'Coverage map has no rows yet.'
                      : 'No coverage row matches this filter or search.'}
                  </div>
                ) : (
                  <div style={{ display: 'grid', gap: 8, maxHeight: 620, overflow: 'auto' }}>
                    {coverageGroups.map((group) => (
                      <div
                        key={group.key}
                        style={{ background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 8, padding: 10 }}
                      >
                        <div style={{ display: 'flex', justifyContent: 'space-between', gap: 8, flexWrap: 'wrap', marginBottom: 6 }}>
                          <div style={{ fontWeight: 600, fontSize: 12 }}>{group.name}</div>
                          <div className="muted" style={{ fontSize: 10 }}>{`${group.covered} of ${group.rows.length} covered`}</div>
                        </div>
                        <div style={{ display: 'grid', gap: 4 }}>
                          {group.rows.map((row, ri) => (
                            <div
                              key={row.unit_id || `${group.key}-${ri}`}
                              style={{
                                fontSize: 11,
                                paddingTop: 4,
                                borderTop: ri === 0 ? 'none' : '1px dashed var(--border)',
                                opacity: row.counts_as_coverage === false ? 0.8 : 1,
                              }}
                            >
                              <div style={{ color: 'var(--text)' }}>{row.subtopic || 'Entire topic'}</div>
                              <div style={{ color: 'var(--muted)', marginTop: 2 }}>{plainSourceLine(row, bookLabel)}</div>
                              <div style={{ color: 'var(--muted)', marginTop: 2, fontSize: 10, fontStyle: 'italic' }}>{linkQualitySentence(row)}</div>
                              <div style={{ marginTop: 3, display: 'flex', gap: 6, alignItems: 'center', flexWrap: 'wrap' }}>
                                <CoverageStatusBadge status={row.status} />
                                {row.counts_as_coverage === false && (
                                  <span className="muted" style={{ fontSize: 9 }}>does not count toward coverage</span>
                                )}
                                {String(row.provenance || '').toUpperCase() !== 'REAL' && (
                                  <ProvenanceBadge provenance={row.provenance} />
                                )}
                              </div>
                            </div>
                          ))}
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </>
        )}
      </div>

      {/* Story tree is rendered above with coverage. */}

      {pendingPdfs.length > 0 && (
        <div
          className="card alert alert-warn"
          style={{
            marginBottom: 14,
            padding: '12px 16px',
            borderRadius: 10,
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, flexWrap: 'wrap' }}>
            <div style={{ flex: 1, minWidth: 260 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 600, fontSize: 13 }}>
                <AlertTriangle size={15} style={{ flexShrink: 0 }} />
                <span>Pending PDFs not converted ({pendingPdfs.length})</span>
              </div>
              <p style={{ margin: '6px 0 0', fontSize: 12.5, lineHeight: 1.5 }}>
                These PDF files exist under the subject books/current folders but were not converted to book.md, so they are not included in this Step 1 build yet.
              </p>
              <ul style={{ margin: '8px 0 0', paddingLeft: 18, fontSize: 12, lineHeight: 1.6 }}>
                {pendingPdfs.map((pdfPath) => {
                  const parts = pdfPath.split('/');
                  const bookFolder = parts.length > 1 ? parts[parts.length - 2] : '';
                  const basename = parts[parts.length - 1] || pdfPath;
                  return (
                    <li key={pdfPath} title={pdfPath}>
                      {bookFolder ? `${bookFolder}/` : ''}{basename}
                    </li>
                  );
                })}
              </ul>
            </div>
            <button
              type="button"
              className="btn primary"
              disabled={amending || !selectedSubject}
              onClick={convertPendingPdfs}
              style={{ fontSize: 12, padding: '6px 10px', display: 'inline-flex', alignItems: 'center', gap: 6 }}
            >
              <RefreshCw size={13} /> {amending ? 'Converting...' : 'Convert pending PDFs'}
            </button>
          </div>
        </div>
      )}

      {/* Subject-Specific Missing-Content Notice (Non-Blocking) */}
      {state?.gap_notification?.has_gaps && (
        <div
          className="card"
          style={{
            marginBottom: 14,
            padding: '12px 16px',
            background: 'var(--surface)',
            border: '1px solid var(--border)',
            borderLeft: '4px solid var(--accent)',
            borderRadius: 10,
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, flexWrap: 'wrap' }}>
            <div style={{ flex: 1, minWidth: 260 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 600, fontSize: 13 }}>
                <Info size={15} style={{ color: 'var(--accent)', flexShrink: 0 }} />
                <span>{state.gap_notification.headline}</span>
              </div>
              <p style={{ margin: '6px 0 0', fontSize: 12.5, lineHeight: 1.5, color: 'var(--text)' }}>
                {state.gap_notification.user_message}
              </p>
            </div>
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
              <button
                type="button"
                className="btn"
                onClick={() => copyGapPrompt(state.gap_notification.assisted_research_prompt)}
                style={{ fontSize: 12, padding: '6px 10px', display: 'inline-flex', alignItems: 'center', gap: 6 }}
              >
                {promptCopied ? <CheckCircle size={13} /> : <FileText size={13} />}
                {promptCopied ? 'Prompt copied' : 'Copy AI research prompt'}
              </button>
              <button
                type="button"
                className="btn"
                onClick={() => setShowGapPrompt((v) => !v)}
                style={{ fontSize: 12, padding: '6px 10px', display: 'inline-flex', alignItems: 'center', gap: 4 }}
              >
                {showGapPrompt ? <ChevronDown size={13} /> : <ChevronRight size={13} />}
                {showGapPrompt ? 'Hide prompt' : 'View prompt'}
              </button>
              <button
                type="button"
                className="btn primary"
                disabled={researching}
                onClick={runResearch}
                style={{ fontSize: 12, padding: '6px 10px', display: 'inline-flex', alignItems: 'center', gap: 6 }}
              >
                <Brain size={13} /> {researching ? 'Searching...' : 'Try internet research'}
              </button>
            </div>
          </div>
          {showGapPrompt && state.gap_notification.assisted_research_prompt && (
            <pre
              style={{
                marginTop: 10,
                padding: 10,
                background: 'var(--card)',
                border: '1px solid var(--border)',
                borderRadius: 6,
                fontSize: 11.5,
                whiteSpace: 'pre-wrap',
                wordBreak: 'break-word',
                maxHeight: 240,
                overflow: 'auto',
              }}
            >
              {state.gap_notification.assisted_research_prompt}
            </pre>
          )}
        </div>
      )}

      {/* 3-Tab Content Area */}
      <div className="card" style={{ background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 10, overflow: 'hidden' }}>
        {/* Tab Navigation */}
        <div style={{ display: 'flex', borderBottom: '1px solid var(--border)', background: 'var(--card)' }}>
          {[
            { key: 'toc', label: 'Extracted headings from source books', icon: Layers },
            { key: 'blockers', label: `Blockers and Gaps (${p0Blockers.length + gaps.length})`, icon: AlertCircle },
            { key: 'research', label: totalResearchSlots > 0 ? `Independent research (${totalResearchSlots})` : 'Independent research', icon: Brain },
            { key: 'checklist', label: 'Checklist and QA', icon: ClipboardList },
          ].map((tab) => (
            <button
              key={tab.key}
              type="button"
              onClick={() => setActiveTabLocal(tab.key)}
              style={{
                padding: '10px 16px',
                border: 'none',
                background: activeTab === tab.key ? 'var(--surface)' : 'transparent',
                color: activeTab === tab.key ? 'var(--accent)' : 'var(--muted)',
                fontWeight: activeTab === tab.key ? 600 : 400,
                fontSize: 12,
                cursor: 'pointer',
                display: 'inline-flex',
                alignItems: 'center',
                gap: 6,
                borderBottom: activeTab === tab.key ? '2px solid var(--accent)' : 'none',
                marginBottom: '-1px',
                transition: 'all 0.15s ease',
              }}
            >
              <tab.icon size={14} /> {tab.label}
            </button>
          ))}
        </div>

        {/* Tab Panels */}
        <div style={{ padding: 16, maxHeight: '70vh', overflow: 'auto' }}>

          {/* Tab 1: Syllabus and Book TOC Tree */}
          {activeTab === 'toc' && (
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 12, flexWrap: 'wrap', marginBottom: 12 }}>
                <div>
                  <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>Table of Contents: Topics and Subtopics</h3>
                  <div className="muted" style={{ fontSize: 11, marginTop: 2 }}>
                    {filteredNodes.length} / {nodes.length} nodes - Extracted from Markdown books and syllabus outline, indented by Topic / Subtopic level.
                  </div>
                </div>
                <div style={{ position: 'relative', flexShrink: 0 }}>
                  <Search size={14} style={{ position: 'absolute', left: 9, top: '50%', transform: 'translateY(-50%)', color: 'var(--muted)' }} />
                  <input
                    type="search"
                    className="field"
                    value={nodeSearch}
                    onChange={(e) => setNodeSearch(e.target.value)}
                    placeholder="Search topic or subtopic..."
                    style={{ paddingLeft: 28, width: 260, fontSize: 12 }}
                  />
                </div>
              </div>
              {nodes.length === 0 ? (
                <div style={{ padding: 32, textAlign: 'center', color: 'var(--muted)' }}>
                  {books.length === 0 ? (
                    'Complete at least one book extraction in Step 0 first, then return here to build the TOC.'
                  ) : (
                    'Click "Build Skeleton" above to extract TOC headings and generate syllabus topics.'
                  )}
                </div>
              ) : (
                <div style={{ display: 'grid', gap: 4 }}>
                  {nodeTree.map((root, idx) => (
                    <NodeAccordion key={root.id || idx} node={root} depth={0} allNodes={nodeTree} />
                  ))}
                </div>
              )}
            </div>
          )}

          {/* Tab 2: Blockers and Uncovered Gaps */}
          {activeTab === 'blockers' && (
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
                <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>Blockers and Uncovered Gaps</h3>
                <span className="badge badge-warn">{p0Blockers.length + supersededBooks.length + gaps.length} items</span>
              </div>
              {p0Blockers.length > 0 && (
                <div style={{ marginBottom: 16 }}>
                  <div style={{ fontWeight: 600, fontSize: 13, marginBottom: 8, color: 'var(--destructive)', display: 'flex', alignItems: 'center', gap: 6 }}>
                    <ShieldAlert size={14} /> Active P0 Blockers ({p0Blockers.length})
                  </div>
                  <div style={{ display: 'grid', gap: 6 }}>
                    {p0Blockers.map((b, i) => (
                      <div key={i} className="card-2" style={{ padding: 12, borderLeft: '4px solid var(--destructive)', fontSize: 12 }}>
                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8 }}>
                          <div style={{ flex: 1 }}>
                            <div style={{ fontWeight: 600, marginBottom: 4 }}>{b.filename} ({b.book_id})</div>
                            <div style={{ color: 'var(--muted)', fontSize: 11 }}>{humanizeToken(b.status)} - {humanizeToken(b.detail)}</div>
                            <div style={{ marginTop: 6, fontSize: 11 }}>{b.message}</div>
                          </div>
                          <StatusBadge status="BLOCKED" />
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
              {supersededBooks.length > 0 && (
                <div style={{ marginBottom: 16 }}>
                  <div style={{ fontWeight: 600, fontSize: 13, marginBottom: 8, color: 'var(--info)', display: 'flex', alignItems: 'center', gap: 6 }}>
                    <Info size={14} /> Superseded / Non-Blocking Notices ({supersededBooks.length})
                  </div>
                  <div style={{ display: 'grid', gap: 6 }}>
                    {supersededBooks.map((b, i) => (
                      <div key={i} className="card-2" style={{ padding: 10, borderLeft: '4px solid var(--info)', fontSize: 12 }}>
                        <div style={{ fontWeight: 600, marginBottom: 2 }}>{b.filename} replaced by unlocked copy {b.superseded_by}</div>
                        <div style={{ color: 'var(--muted)', fontSize: 11 }}>{b.detail}</div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
              {gaps.length > 0 && (
                <div>
                  <div style={{ fontWeight: 600, fontSize: 13, marginBottom: 8, display: 'flex', alignItems: 'center', gap: 6 }}>
                    <FileText size={14} /> Uncovered Skeleton Gaps ({gaps.length})
                  </div>
                  <div style={{ display: 'grid', gap: 6, maxHeight: 300, overflow: 'auto' }}>
                    {gaps.map((g, i) => (
                      <div key={i} className="card-2" style={{ padding: 10, fontSize: 12, display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
                        <div style={{ flex: 1, minWidth: 0 }}>
                          <div style={{ fontWeight: 500 }}>{g.detail || g.title || g.reason || 'Uncovered section'}</div>
                          <div className="muted" style={{ fontSize: 11 }}>{humanizeToken(g.kind || 'Not covered')} - {g.book_id || 'no book'} - sheet: {g.sheet ?? 'N/A'}</div>
                        </div>
                        <StatusBadge status={g.kind === 'BLOCKER' ? 'BLOCKED' : 'PENDING'} />
                      </div>
                    ))}
                  </div>
                </div>
              )}
              {(p0Blockers.length === 0 && supersededBooks.length === 0 && gaps.length === 0) && (
                <div style={{ padding: 24, textAlign: 'center', color: 'var(--muted)' }}>
                  <CheckCircle size={32} style={{ color: 'var(--success)', marginBottom: 8 }} />
                  <div style={{ fontWeight: 600, marginBottom: 4 }}>No blockers or gaps</div>
                  <div className="muted" style={{ fontSize: 12 }}>All skeleton nodes are covered or documented.</div>
                </div>
              )}
            </div>
          )}

          {/* Tab 3: Independent Research Details */}
          {activeTab === 'research' && (
            <div>
              {researchReport && (totalResearchSlots > 0 || (researchReport.created_books || []).length > 0) ? (
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16, flexWrap: 'wrap', gap: 8 }}>
                    <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>Independent Researcher Pass Details</h3>
                    <span className="badge badge-ok">{totalResearchSlots} total slots</span>
                  </div>
                  <div style={{ marginBottom: 16, padding: 12, background: 'var(--card)', borderRadius: 8, border: '1px solid var(--border)' }}>
                    <div style={{ fontWeight: 600, fontSize: 12, marginBottom: 8 }}>Research Summary</div>
                    <div style={{ display: 'grid', gap: 4, gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', fontSize: 11 }}>
                      <div><strong>Subject:</strong> {researchReport.subject || 'Unknown'}</div>
                      <div><strong>TOC Rows Inspected:</strong> {researchReport.toc_rows || 0}</div>
                      <div><strong>Skeleton Nodes Inspected:</strong> {researchReport.skeleton_nodes || 0}</div>
                      <div><strong>Research domains:</strong> {(researchReport.research_domains || []).map(humanizeToken).filter(Boolean).join(', ') || 'N/A'}</div>
                      <div><strong>Generated:</strong> {researchReport.generated_at || 'N/A'}</div>
                      <div><strong>Status:</strong> {statusWord(researchReport.ok ? 'PASSED' : 'FAILED')}</div>
                      {researchReport.coverage_before_pct != null && (
                        <div><strong>Coverage:</strong> {researchReport.coverage_before_pct}% -&gt; {researchReport.coverage_after_pct ?? researchReport.coverage_before_pct}%</div>
                      )}
                      {researchReport.rebuild_status && (
                        <div><strong>Step 1 Rebuild:</strong> {researchReport.rebuild_status}</div>
                      )}
                    </div>
                  </div>
                  {(researchReport.created_books || []).length > 0 && (
                    <div style={{ marginBottom: 16 }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 8, fontWeight: 600, color: 'var(--success)' }}>
                        <BookOpen size={14} /> Created Sourced Markdown Books ({researchReport.created_books.length})
                      </div>
                      <div style={{ display: 'grid', gap: 8 }}>
                        {researchReport.created_books.map((bk, i) => (
                          <div key={i} className="card-2" style={{ padding: 12, borderLeft: '4px solid var(--success)', fontSize: 12 }}>
                            <div style={{ fontWeight: 600, marginBottom: 4 }}>{bk.title || bk.book_id}</div>
                            <div style={{ color: 'var(--muted)', fontSize: 10, marginBottom: 4 }}>
                              Book ID: <code>{bk.book_id}</code> | Path: <code>{bk.book_md_path}</code> | Pages: {bk.pages_count || 1} | Route: {bk.provider || 'free_router'} ({bk.model_used || 'auto'})
                            </div>
                            {(bk.source_urls || []).length > 0 && (
                              <ul style={{ margin: 0, paddingLeft: 18, fontSize: 11 }}>
                                {bk.source_urls.map((u, ui) => (
                                  <li key={ui}><a href={u} target="_blank" rel="noreferrer">{u}</a></li>
                                ))}
                              </ul>
                            )}
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                  {currentAffairsSlots.length > 0 && (
                    <div style={{ marginBottom: 16 }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 8, fontWeight: 600, color: 'var(--success)' }}>
                        <Zap size={14} /> Current Affairs Slots ({currentAffairsSlots.length})
                      </div>
                      <div style={{ display: 'grid', gap: 8 }}>
                        {currentAffairsSlots.map((slot, i) => (
                          <div key={i} className="card-2" style={{ padding: 12, borderLeft: '4px solid var(--success)', fontSize: 12 }}>
                            <div style={{ fontWeight: 600, marginBottom: 6 }}>{slot.topic}</div>
                            <div style={{ color: 'var(--muted)', fontSize: 10, marginBottom: 6 }}>
                              Domain: {humanizeToken(slot.domain)} - Source: {humanizeToken(slot.source_type)} - Date: {slot.date_identified} - Relevance: {slot.exam_relevance}
                            </div>
                            <ul style={{ margin: 0, paddingLeft: 18, fontSize: 11 }}>
                              {slot.subtopics?.map((st, si) => <li key={si} style={{ marginBottom: 2 }}>{st}</li>)}
                            </ul>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                  {examTrendSlots.length > 0 && (
                    <div style={{ marginBottom: 16 }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 8, fontWeight: 600, color: 'var(--info)' }}>
                        <BookOpen size={14} /> Exam Trend Slots ({examTrendSlots.length})
                      </div>
                      <div style={{ display: 'grid', gap: 8 }}>
                        {examTrendSlots.map((slot, i) => (
                          <div key={i} className="card-2" style={{ padding: 12, borderLeft: '4px solid var(--info)', fontSize: 12 }}>
                            <div style={{ fontWeight: 600, marginBottom: 6 }}>{slot.topic}</div>
                            <div style={{ color: 'var(--muted)', fontSize: 10, marginBottom: 6 }}>
                              Domain: {humanizeToken(slot.domain)} - Source: {humanizeToken(slot.source_type)} - Date: {slot.date_identified} - Relevance: {slot.exam_relevance}
                            </div>
                            <ul style={{ margin: 0, paddingLeft: 18, fontSize: 11 }}>
                              {slot.subtopics?.map((st, si) => <li key={si} style={{ marginBottom: 2 }}>{st}</li>)}
                            </ul>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                  {missingSubtopicSlots.length > 0 && (
                    <div style={{ marginBottom: 16 }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 8, fontWeight: 600, color: 'var(--warning)' }}>
                        <AlertTriangle size={14} /> Missing Subtopic Slots ({missingSubtopicSlots.length})
                      </div>
                      <div style={{ display: 'grid', gap: 8 }}>
                        {missingSubtopicSlots.map((slot, i) => (
                          <div key={i} className="card-2" style={{ padding: 12, borderLeft: '4px solid var(--warning)', fontSize: 12 }}>
                            <div style={{ fontWeight: 600, marginBottom: 4 }}>{slot.canonical_topic}</div>
                            <div style={{ color: 'var(--muted)', fontSize: 10 }}>
                              Reason: {slot.reason} - Canonical Level: {slot.canonical_level} - Canonical ID: {slot.canonical_id} - Identified: {slot.date_identified}
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                  {researchReport.owner_gate_note && (
                    <div style={{ padding: 12, background: 'var(--warning)', color: 'var(--warning-foreground)', borderRadius: 8, fontSize: 11, fontStyle: 'italic' }}>
                      {researchReport.owner_gate_note}
                    </div>
                  )}
                </div>
              ) : (
                <div style={{ padding: 32, textAlign: 'center', color: 'var(--muted)' }}>
                  <Brain size={48} style={{ marginBottom: 12, color: 'var(--accent)' }} />
                  <div style={{ fontWeight: 600, marginBottom: 4 }}>No Independent Research Run Yet</div>
                  <div style={{ fontSize: 12, marginBottom: 16 }}>Click "Independent Research" in the workflow to scan for current affairs, exam trends, and missing subtopics.</div>
                  <button type="button" className="btn btn-primary" onClick={runResearch} disabled={researching} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                    <Brain size={14} /> Run Independent Research
                  </button>
                </div>
              )}
            </div>
          )}

          {/* Tab 4: Checklist and QA Reports */}
          {activeTab === 'checklist' && (
            <div>
              {/* C1 Checklist */}
              <div style={{ marginBottom: 20 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, gap: 8, flexWrap: 'wrap' }}>
                  <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>Step 1 Checklist</h3>
                  <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
                    <button type="button" className="btn" onClick={() => setShowTechnical(!showTechnical)} style={{ fontSize: 11, padding: '4px 10px' }}>
                      {showTechnical ? 'Hide technical checks' : 'Show technical checks'}
                    </button>
                    {data?.c1_checklist && (() => {
                      const backendList = data.c1_checklist;
                      const passCount = backendList.filter((c) => String(c.status || c.verdict || '').toUpperCase() === 'PASS').length;
                      const totalCount = backendList.length;
                      const badgeCls = passCount === totalCount ? 'badge-ok' : 'badge-warn';
                      return <span className={`badge ${badgeCls}`} style={{ fontSize: 11 }}>{passCount} / {totalCount} Pass</span>;
                    })()}
                  </div>
                </div>
                {data?.c1_checklist && data.c1_checklist.length > 0 ? (
                  <div style={{ display: 'grid', gap: 6 }}>
                    {data.c1_checklist.map((item) => {
                      const st = String(item.status || item.verdict || 'PENDING').toUpperCase();
                      const pc = plainCheck(item.id);
                      const showDetail = showTechnical || pc.you_do !== null || !isAgentOnly(item.id);
                      return (
                        <div key={item.id} className="card-2" style={{ padding: 10, fontSize: 12, display: 'flex', flexDirection: 'column', gap: 6, borderLeft: `4px solid ${st === 'PASS' ? 'var(--success)' : st === 'FAIL' || st === 'BLOCKED' ? 'var(--error)' : 'var(--warning)'}` }}>
                          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                            <div style={{ display: 'flex', alignItems: 'center', gap: 8, flex: 1, minWidth: 0 }}>
                              <span style={{ fontWeight: 500, color: 'var(--text)' }}>{pc.means}</span>
                              {showDetail && <span style={{ fontSize: 9, color: 'var(--muted)' }}>({pc.id})</span>}
                            </div>
                            <StatusBadge status={st} />
                          </div>
                          {pc.you_do && <div style={{ fontSize: 11, color: 'var(--accent)', fontWeight: 500 }}>{pc.you_do}</div>}
                          {(item.detail || item.reason || item.evidence) && (
                            <div style={{ color: 'var(--muted)', fontSize: 11, lineHeight: 1.5 }}>{item.detail || item.reason || item.evidence}</div>
                          )}
                          {item.evidence_required && (
                            <div style={{ color: 'var(--muted)', fontSize: 10, fontStyle: 'italic' }}>Required: {plainUnderscores(item.evidence_required)}</div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                ) : (
                  <div className="muted" style={{ textAlign: 'center', padding: 16 }}>Run validation to populate checklist from backend.</div>
                )}
              </div>

              {/* Validation and Testing Reports */}
              {(validation || testing) && (
                <div style={{ marginTop: 16, paddingTop: 16, borderTop: '1px solid var(--border)' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, gap: 8, flexWrap: 'wrap' }}>
                    <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>Validation and Testing Report</h3>
                    <span className={`badge ${(validation?.ok && testing?.ok) ? 'badge-ok' : 'badge-warn'}`}>
                      {(validation?.ok ? 'Validation Passed' : 'Validation Failed')} - {(testing?.ok ? 'Tests Passed' : 'Tests Failed')}
                    </span>
                  </div>
                  {validation && (
                    <div style={{ marginBottom: 12, padding: 12, background: 'var(--card)', borderRadius: 8, border: '1px solid var(--border)' }}>
                      <div style={{ fontWeight: 600, marginBottom: 8, fontSize: 12 }}>Validation Results ({validation.checks?.length || 0} checks)</div>
                      <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))' }}>
                        {validation.checks?.map((check, i) => (
                          <ValidationBadge key={i} check={check} showTechnical={showTechnical} />
                        ))}
                      </div>
                    </div>
                  )}
                  {testing && (
                    <div style={{ padding: 12, background: 'var(--card)', borderRadius: 8, border: '1px solid var(--border)' }}>
                      <div style={{ fontWeight: 600, marginBottom: 8, fontSize: 12 }}>Test Results ({testing.tests?.length || 0} test files)</div>
                      <div style={{ display: 'grid', gap: 6, gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))' }}>
                        {testing.tests?.map((test, i) => (
                          <TestBadge key={i} test={test} />
                        ))}
                      </div>
                    </div>
                  )}
                  <div style={{ display: 'flex', gap: 8, marginTop: 12, flexWrap: 'wrap' }}>
                    <a href={stepReportHref('step1', selectedSubject)} target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: 'none', display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                      <Eye size={14} /> Open Step 1 Allure Report
                    </a>
                  </div>
                </div>
              )}

              {/* Per-Subject Step Status */}
              <div style={{ marginTop: 16, paddingTop: 16, borderTop: '1px solid var(--border)' }}>
                <h3 style={{ margin: '0 0 12px', fontSize: 14, fontWeight: 600 }}>Step 1 Readiness Summary</h3>
                <div style={{ display: 'grid', gap: 8, gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))' }}>
                  <ReadinessItem label="Checklist questions" value={data?.c1_checklist ? (() => {
                    const list = data.c1_checklist;
                    const passed = list.filter(c => String(c.status || c.verdict || '').toUpperCase() === 'PASS').length;
                    return passed === list.length ? 'All pass' : `${passed}/${list.length} Pass`;
                  })() : 'Not run'} status={data?.c1_checklist && data.c1_checklist.every(c => String(c.status || c.verdict || '').toUpperCase() === 'PASS') ? 'pass' : 'warn'} />
                  <ReadinessItem label="Step 1 Tests" value={testing?.ok ? 'Passed' : testing ? 'Failed' : 'Not run'} status={testing?.ok ? 'pass' : testing ? 'fail' : 'warn'} />
                  <ReadinessItem label="Consolidated TOC" value={data?.toc?.consolidated_id ? `Merged (#${data.toc.consolidated_id})` : 'Not merged'} status={data?.toc?.consolidated_id ? 'pass' : 'warn'} />
                  <ReadinessItem label="P0 Blockers" value={p0Blockers.length === 0 ? 'Clear' : `${p0Blockers.length} active`} status={p0Blockers.length === 0 ? 'pass' : 'fail'} />
                </div>
              </div>
            </div>
          )}

        </div>
      </div>

      {/* Owner Freeze Gate Card */}
      <div className="card" style={{ padding: 16, marginTop: 16, background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 10 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12, flexWrap: 'wrap', gap: 8 }}>
          <h3 style={{ margin: 0, fontSize: 15, fontWeight: 600 }}>Owner Freeze Gate: Accept TOC and Unlock Step 2</h3>
          <button type="button" className="btn" onClick={() => setShowTechnical(!showTechnical)} style={{ fontSize: 11, padding: '4px 10px' }}>
            {showTechnical ? 'Hide technical checks' : 'Show technical checks'}
          </button>
          <span className={`badge ${isAccepted ? 'badge-ok' : p0Blockers.length ? 'badge-error' : 'badge-warn'}`}>
            {isAccepted ? 'Accepted M4' : p0Blockers.length ? 'Blocked' : 'Pending'}
          </span>
        </div>
        <div style={{ display: 'grid', gap: 8, gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', marginBottom: 12 }}>
          <ReadinessItem label="P0 Blockers Clear" value={p0Blockers.length === 0 ? 'Yes' : `No (${p0Blockers.length} active)`} status={p0Blockers.length === 0 ? 'pass' : 'fail'} />
          <ReadinessItem label="Consolidated TOC Merged" value={data?.toc?.consolidated_id ? 'Yes' : 'No'} status={data?.toc?.consolidated_id ? 'pass' : 'warn'} />
          <ReadinessItem label="Validation and Tests Passed" value={(validation?.ok && testing?.ok) ? 'Yes' : 'No'} status={(validation?.ok && testing?.ok) ? 'pass' : 'warn'} />
          {prepared && (
            <>
              <ReadinessItem label="Prepared Subject TOC" value={`${prepared.book_count || 0} books, ${prepared.toc_node_count || 0} nodes`} status={preparedReady ? 'pass' : 'fail'} />
              <ReadinessItem label="Skeleton Nodes" value={String(prepared.skeleton_node_count || 0)} status={Number(prepared.skeleton_node_count) > 0 ? 'pass' : 'fail'} />
              <ReadinessItem label="Checklist" value={preparedC1Blocked.length === 0 ? `All ${preparedC1.length} checks pass` : showTechnical ? `${preparedC1Blocked.length} blocked: ${preparedC1Blocked.map((r) => r.id).slice(0, 4).join(', ')}` : `${preparedC1Blocked.length} check(s) need a disclosure`} status={preparedC1Blocked.length === 0 ? 'pass' : 'fail'} />
            </>
          )}
        </div>
        {prepared && (
          <div className="card-2" style={{ padding: 10, marginBottom: 12, fontSize: 11, color: 'var(--muted)' }}>
            <div><strong style={{ color: 'var(--text)' }}>Prepared artifact:</strong> {prepared.prepared_toc_path}</div>
            <div><strong style={{ color: 'var(--text)' }}>SHA-256:</strong> {prepared.prepared_toc_sha256}</div>
            <div><strong style={{ color: 'var(--text)' }}>Books:</strong> {(prepared.book_ids || []).join(', ')}</div>
            <div><strong style={{ color: 'var(--text)' }}>Generated:</strong> {prepared.generated_at || 'not recorded'}</div>
          </div>
        )}
        {preparedC1Blocked.length > 0 && (
          <div className="card-2" style={{ padding: 10, marginBottom: 12, border: '1px solid var(--warning)', borderRadius: 8 }}>
            <div style={{ fontSize: 12, fontWeight: 600, marginBottom: 6 }}>Disclosed C1 blockers (Owner decision required)</div>
            <ul style={{ margin: '0 0 8px 16px', padding: 0, fontSize: 11, color: 'var(--muted)' }}>
              {preparedC1Blocked.map((row) => {
                const pc = plainCheck(row.id);
                const showDetail = showTechnical || pc.you_do !== null || !isAgentOnly(row.id);
                return (
                  <li key={row.id}>
                    <span style={{ fontWeight: 500, color: 'var(--text)' }}>{pc.means}</span>
                    {pc.you_do && <span style={{ color: 'var(--accent)', fontWeight: 500, marginLeft: 8 }}>{pc.you_do}</span>}
                    {showDetail && <span style={{ fontSize: 9, color: 'var(--muted)', marginLeft: 8 }}>({pc.id})</span>}
                  </li>
                );
              })}
            </ul>
            <input
              type="text"
              className="field"
              value={ackBlockers}
              onChange={(e) => setAckBlockers(e.target.value)}
              placeholder="Owner acknowledgment of the disclosed blockers (min 12 characters)"
              style={{ width: '100%', fontSize: 12 }}
            />
            <div className="muted" style={{ fontSize: 11, marginTop: 6 }}>
              Your text is stored in the accepted handoff and stays visible to Steps 2 to 5. Nothing is auto-accepted.
            </div>
          </div>
        )}
        <div style={{ display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
          <input
            type="text"
            className="field"
            value={acceptedBy}
            onChange={(e) => setAcceptedBy(e.target.value)}
            placeholder="Reviewer name"
            style={{ flex: 1, minWidth: 160, fontSize: 13 }}
          />
          <input
            type="text"
            className="field"
            value={rejectReason}
            onChange={(e) => setRejectReason(e.target.value)}
            placeholder="Rejection reason (required)"
            style={{ flex: 1, minWidth: 200, fontSize: 13 }}
          />
          <button
            type="button"
            className="btn btn-danger"
            onClick={reject}
            disabled={loading || !rejectReason.trim() || !acceptedBy.trim()}
            style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 13 }}
            title={isAccepted ? 'TOC already accepted' : 'Reject TOC and require revision'}
          >
            <MinusCircle size={14} /> {isAccepted ? 'TOC already accepted' : 'Reject TOC'}
          </button>
          <button
            type="button"
            className="btn btn-success"
            onClick={accept}
            disabled={loading || !canAccept}
            style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 13 }}
            title={isAccepted ? 'TOC already accepted' : p0Blockers.length ? p0Blockers[0].message : preparedReady ? `Freeze prepared ${selectedSubject} TOC` : !(validation?.ok && testing?.ok) ? 'Run Validation and Tests first' : 'Freeze consolidated TOC'}
          >
            <CheckCircle size={14} /> {preparedReady && !isAccepted ? 'Accept Prepared Subject TOC' : 'Accept TOC'}
          </button>
        </div>
        <div className="muted" style={{ fontSize: 11, marginTop: 8 }}>
          Never auto-accepted. Explicit Owner sign-off required. This action writes the Step 2 handoff and unlocks Evidence and Placement.
        </div>
      </div>

      {/* Packet downloads */}
      {packetFiles.length > 0 && (
        <div className="card" style={{ padding: 14, marginTop: 16, background: 'var(--surface)', border: '1px solid var(--border)', borderRadius: 10 }}>
          <div style={{ fontWeight: 600, marginBottom: 10 }}>Exported Review Packet ({data?.export?.export_dir || 'runtime/step1/export'})</div>
          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
            {packetFiles.map((f) => (
              <a key={f.name} className="btn" href={f.url} download={f.name} style={{ textDecoration: 'none', fontSize: 12, display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                <Download size={13} /> {f.name} ({f.bytes} B)
              </a>
            ))}
          </div>
        </div>
      )}
    </section>
  );
}

function NodeAccordion({ node, depth, allNodes }) {
  const [open, setOpen] = useState(depth === 0);
  const children = allNodes.find(n => n.id === node.id)?.children || [];

  return (
    <div style={{ marginLeft: Math.min(48, depth * 20) }}>
      <div
        className="card-2"
        style={{
          padding: '8px 12px',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          gap: 10,
          borderLeft: depth === 0 ? '3px solid var(--accent)' : '3px solid var(--accent-2)',
          cursor: children.length ? 'pointer' : 'default',
        }}
        onClick={() => children.length && setOpen(!open)}
      >
        <div style={{ minWidth: 0, display: 'flex', alignItems: 'center', gap: 8, flex: 1 }}>
          {children.length && (
            <ChevronRight size={12} style={{ color: 'var(--muted)', transition: 'transform 0.15s', transform: open ? 'rotate(90deg)' : 'rotate(0deg)' }} />
          )}
          {!children.length && <span style={{ width: 20 }} />}
          <div style={{ fontSize: depth === 0 ? 13.5 : 12.5, fontWeight: depth === 0 ? 700 : 500, color: 'var(--text)' }}>
            {node.title || node.id}
          </div>
          <div className="muted" style={{ fontSize: 11 }}>
            {depth === 0 ? 'Main topic' : `Subtopic (level ${node.level || 1})`} - {(node.source_map || []).length > 0 ? `${(node.source_map || []).length} passage(s) from the source books` : 'No passage from the source books mapped yet'}
          </div>
        </div>
        <StatusBadge status={nodeBadgeStatus(node)} />
      </div>
      {open && children.length > 0 && (
        <div style={{ display: 'grid', gap: 2 }}>
          {children.map((child) => (
            <NodeAccordion key={child.id} node={child} depth={depth + 1} allNodes={allNodes} />
          ))}
        </div>
      )}
    </div>
  );
}

function ReadinessItem({ label, value, status }) {
  const statusConfig = {
    pass: { bg: 'var(--success)', color: 'var(--success-foreground)', icon: CheckCircle },
    warn: { bg: 'var(--warning)', color: 'var(--warning-foreground)', icon: AlertTriangle },
    fail: { bg: 'var(--destructive)', color: 'var(--destructive-foreground)', icon: X },
  };
  const cfg = statusConfig[status] || statusConfig.warn;
  const Icon = cfg.icon;
  return (
    <div style={{ padding: 12, background: 'var(--card)', border: '1px solid var(--border)', borderRadius: 8, display: 'flex', flexDirection: 'column', gap: 6 }}>
      <div style={{ fontSize: 11, fontWeight: 600, color: 'var(--muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>{label}</div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 6 }}>
        <Icon size={14} style={{ color: cfg.color }} />
        <span style={{ fontWeight: 600, fontSize: 13, color: 'var(--text)' }}>{value}</span>
      </div>
    </div>
  );
}