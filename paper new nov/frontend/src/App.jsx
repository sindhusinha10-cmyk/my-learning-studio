import React, { useState, useEffect, useCallback, useMemo, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  BookOpen, FileText, Layers, PenTool, BookCheck, ShieldCheck, Home,
  Settings, Cpu, Lock, Unlock, RefreshCw, Sun, Moon, FileCheck2, ChevronRight, Eye,
  GitBranch,
} from 'lucide-react';
import SettingsDrawer from './components/SettingsDrawer.jsx';
import PipelineProgressionBar from './components/PipelineProgressionBar.jsx';
import ActivityConsole from './components/ActivityConsole.jsx';
import ReportsModal from './components/ReportsModal.jsx';
import { api, ApiContext } from './lib/api.js';
import {
  STEPS, gateForStep, subjectLabel, subjectSteps, summarizeSubjects,
} from './lib/subjects.js';

const TABS = [
  { id: 'step0', label: 'Step 0: Intake & OCR', icon: BookOpen },
  { id: 'step1', label: 'Step 1: TOC & Skeleton', icon: Layers },
  { id: 'step2', label: 'Step 2: Evidence & Place', icon: FileText },
  { id: 'step3', label: 'Step 3: Teach & Check', icon: PenTool },
  { id: 'step4', label: 'Step 4: Book & Proof', icon: BookCheck },
  { id: 'step5', label: 'Step 5: Release Gate', icon: ShieldCheck },
  { id: 'lineage', label: 'Lineage View', icon: GitBranch },
];

const SUBJECT_KEY = 'mppsc_selected_subject';
const HOME_HASH = '#/home';
const STUDIO_HASH = '#/studio-v2';

// Views load on demand, so the first bundle carries only the shell. Studio v2
// is its own lazy chunk behind /studio-v2 and never enters the legacy route.
const HomeView = React.lazy(() => import('./views/HomeView.jsx'));
const Step0View = React.lazy(() => import('./views/Step0View.jsx'));
const Step1View = React.lazy(() => import('./views/Step1View.jsx'));
const Step2View = React.lazy(() => import('./views/Step2View.jsx'));
const Step3View = React.lazy(() => import('./views/Step3View.jsx'));
const Step4View = React.lazy(() => import('./views/Step4View.jsx'));
const Step5View = React.lazy(() => import('./views/Step5View.jsx'));
const LineageView = React.lazy(() => import('./views/LineageView.jsx'));
const StudioShell = React.lazy(() => import('./studio_v2/index.js'));

function readStoredSubject() {
  try {
    return localStorage.getItem(SUBJECT_KEY) || null;
  } catch {
    return null;
  }
}

/**
 * The view lives in the URL hash, so the browser Back button moves between
 * Home and the open step instead of leaving the application. An unknown or
 * empty hash is Home.
 */
function readRoute() {
  const raw = String((typeof window !== 'undefined' && window.location.hash) || '')
    .replace(/^#\/?/, '')
    .toLowerCase();
  const [path, query] = raw.split('?');
  const params = new URLSearchParams(query || '');
  const subject = params.get('subject') || '';
  const pathname = String((typeof window !== 'undefined' && window.location.pathname) || '');
  if (path === 'studio-v2' || pathname === '/studio-v2' || pathname.startsWith('/studio-v2/')) {
    return { home: false, studio: true, tab: 'step0', subject: subject || null };
  }
  const tab = TABS.find((item) => item.id === path);
  return { home: !tab, studio: false, tab: tab ? tab.id : 'step0', subject: subject || null };
}

export default function App() {
  const initialRoute = useMemo(readRoute, []);
  const [showHome, setShowHome] = useState(initialRoute.home);
  const [showStudio, setShowStudio] = useState(initialRoute.studio);
  const [activeTab, setActiveTab] = useState(initialRoute.tab);
  const [selectedSubject, setSelectedSubjectState] = useState(initialRoute.subject || readStoredSubject() || 'polity');
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [drawerMode, setDrawerMode] = useState('ai');
  const [theme, setTheme] = useState(() => {
    try {
      return localStorage.getItem('mppsc_theme') || 'light';
    } catch {
      return 'light';
    }
  });
  const [state, setState] = useState(null);
  const [aiInfo, setAiInfo] = useState(null);
  const [aiStatus, setAiStatus] = useState({ status: 'idle', model: '', task: '' });
  const [activityOpen, setActivityOpen] = useState(false);
  const [reportsOpen, setReportsOpen] = useState(false);
  const [reportsStep, setReportsStep] = useState('');
  const [books, setBooks] = useState([]);
  const [subjectCatalogLoaded, setSubjectCatalogLoaded] = useState(false);
  const [pipelinePayload, setPipelinePayload] = useState(null);
  const [inspectLocked, setInspectLocked] = useState({});
  // Nothing polls unless the reader asks for it. Auto check always starts off,
  // so opening the app is one load and not a repeating process.
  const [liveChecks, setLiveChecks] = useState(false);
  const [lastCheckedAt, setLastCheckedAt] = useState(null);
  // Views register an Escape handler for their own dialog. The most recently
  // registered handler that reports it handled the key wins, so Escape closes
  // one layer at a time instead of leaving the screen doing nothing.
  const escapeStack = useRef([]);
  const registerEscape = useCallback((handler) => {
    escapeStack.current.push(handler);
    return () => {
      escapeStack.current = escapeStack.current.filter((item) => item !== handler);
    };
  }, []);

  useEffect(() => {
    if (aiStatus?.status === 'running') setActivityOpen(true);
  }, [aiStatus]);

  const refresh = useCallback(async () => {
    try {
      const s = await api('/api/state');
      setState(s);
    } catch (e) {
      console.error('Failed to load /api/state:', e);
    }
  }, []);

  const refreshAiStatus = useCallback(async () => {
    try {
      const info = await api('/api/ai/status');
      setAiInfo(info);
    } catch (e) {
      console.error('Failed to load /api/ai/status:', e);
    }
  }, []);

  /**
   * Per-subject data. /api/pipeline/subject-status is the contract described in
   * step0/subject_pipeline.py. It is not served yet, so a 404 falls back to
   * book counts only and steps 1 to 5 stay NOT_TRACKED.
   */
  const refreshSubjectData = useCallback(async () => {
    try {
      const catalog = await api.get('/api/catalog');
      setBooks(Array.isArray(catalog?.books) ? catalog.books : []);
    } catch (e) {
      console.error('Failed to load /api/catalog:', e);
    } finally {
      setSubjectCatalogLoaded(true);
    }
    try {
      const payload = await api.get('/api/pipeline/subject-status');
      if (payload && payload.subjects) setPipelinePayload(payload);
    } catch {
      setPipelinePayload(null);
    }
  }, []);

  const setSelectedSubject = useCallback((id) => {
    setSelectedSubjectState(id || null);
    try {
      if (id) localStorage.setItem(SUBJECT_KEY, id);
      else localStorage.removeItem(SUBJECT_KEY);
    } catch {
      // Storage may be unavailable; the in-memory selection still applies.
    }
    setInspectLocked({});
  }, []);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    try { localStorage.setItem('mppsc_theme', theme); } catch {}
  }, [theme]);

  const checkNow = useCallback(async () => {
    await Promise.all([refresh(), refreshAiStatus(), refreshSubjectData()]);
    setLastCheckedAt(new Date());
  }, [refresh, refreshAiStatus, refreshSubjectData]);

  useEffect(() => {
    checkNow();
  }, [checkNow]);

  useEffect(() => {
    if (!liveChecks) return undefined;
    const id = setInterval(checkNow, 30000);
    return () => clearInterval(id);
  }, [liveChecks, checkNow]);

  // Rows follow the backend subject registry once /api/pipeline/subject-status
  // answers, so a subject created from Smart Intake shows up immediately.
  const subjects = useMemo(() => summarizeSubjects(books, pipelinePayload), [books, pipelinePayload]);

  const subjectData = useMemo(() => {
    const byId = {};
    for (const summary of subjects) byId[summary.id] = subjectSteps(summary, pipelinePayload);
    return { byId, source: pipelinePayload ? 'pipeline' : 'derived' };
  }, [subjects, pipelinePayload]);

  const selectedSummary = subjects.find((s) => s.id === selectedSubject) || null;
  const selectedSteps = selectedSubject ? subjectData.byId[selectedSubject]?.steps || [] : [];
  const selectedSource = selectedSubject ? subjectData.byId[selectedSubject]?.source || 'derived' : 'derived';

  const vaultUnlocked = Boolean(aiInfo?.vault?.unlocked);
  const vaultConfigured = Boolean(aiInfo?.vault?.configured);

  const goHome = useCallback(() => {
    if (window.location.hash !== HOME_HASH) window.location.hash = HOME_HASH;
    setShowHome(true);
    setShowStudio(false);
  }, []);

  const openStep = useCallback((id) => {
    const hash = selectedSubject ? `#/${id}?subject=${selectedSubject}` : `#/${id}`;
    if (window.location.hash !== hash) window.location.hash = hash;
    setActiveTab(id);
    setShowHome(false);
    setShowStudio(false);
  }, [selectedSubject]);

  const openStudio = useCallback(() => {
    const hash = selectedSubject ? `${STUDIO_HASH}?subject=${selectedSubject}` : STUDIO_HASH;
    if (window.location.hash !== hash) window.location.hash = hash;
    setShowStudio(true);
    setShowHome(false);
  }, [selectedSubject]);

  // Seed one history entry so the first Back press lands on Home rather than
  // outside the application, then follow every hash change (Back/Forward).
  useEffect(() => {
    if (!window.location.hash) window.history.replaceState(null, '', HOME_HASH);
    const onHashChange = () => {
      const route = readRoute();
      setShowHome(route.home);
      setShowStudio(route.studio);
      setActiveTab(route.tab);
      // A subject is always resolved, so a hash without one still lands on the
      // remembered subject instead of an unscoped view.
      const resolved = route.subject || readStoredSubject() || 'polity';
      setSelectedSubjectState(resolved);
      try { localStorage.setItem(SUBJECT_KEY, resolved); } catch {}
    };
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, []);

  useEffect(() => {
    const onKeyDown = (event) => {
      if (event.key !== 'Escape' || event.defaultPrevented) return;
      if (reportsOpen) { setReportsOpen(false); return; }
      if (drawerOpen) { setDrawerOpen(false); return; }
      if (activityOpen) { setActivityOpen(false); return; }
      for (let index = escapeStack.current.length - 1; index >= 0; index -= 1) {
        if (escapeStack.current[index]()) return;
      }
      if (!showHome) goHome();
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [reportsOpen, drawerOpen, activityOpen, showHome, goHome]);

  const openReports = useCallback((stepId) => {
    setReportsStep(stepId || '');
    setReportsOpen(true);
  }, []);

  const ctx = {
    state,
    refresh,
    checkNow,
    liveChecks,
    lastCheckedAt,
    aiInfo,
    refreshAiStatus,
    aiStatus,
    setAiStatus,
    vaultUnlocked,
    activeTab,
    setActiveTab: openStep,
    setSelectedSubject,
    selectedSubject,
    selectedSummary,
    subjects,
    subjectCatalogLoaded,
    subjectData,
    subjectSteps: selectedSteps,
    subjectStepsSource: selectedSource,
    refreshSubjectData,
    goHome,
    openStudio,
    registerEscape,
    openReports,
    openSettings: (mode = 'ai') => {
      setDrawerMode(mode);
      setDrawerOpen(true);
    },
  };

  if (showStudio) {
    return (
      <ApiContext.Provider value={ctx}>
        <React.Suspense fallback={<div style={{ padding: 24, fontSize: 13 }}>Loading Studio v2...</div>}>
          <StudioShell initialSubject={selectedSubject || 'economy'} />
        </React.Suspense>
      </ApiContext.Provider>
    );
  }

  const ActiveView = {
    step0: Step0View,
    step1: Step1View,
    step2: Step2View,
    step3: Step3View,
    step4: Step4View,
    step5: Step5View,
    lineage: LineageView,
  }[activeTab] || Step0View;

  const gate = selectedSubject ? gateForStep(selectedSteps, activeTab) : null;
  const stepLocked = Boolean(!showHome && selectedSubject && gate && gate.locked && !inspectLocked[activeTab]);
  // Header numbers come from the selected subject only. There is deliberately
  // no fallback to the global /api/state counts, so the header can never show
  // an all-subjects total again.
  const headerReady = selectedSummary ? selectedSummary.ready : null;
  const headerEligible = selectedSummary ? selectedSummary.eligible : null;
  const headerJobs = selectedSummary ? selectedSummary.running + selectedSummary.queued : 0;
  const activeStepIndex = STEPS.findIndex((s) => s.id === activeTab);

  return (
    <ApiContext.Provider value={ctx}>
      <div className="min-h-screen flex flex-col" style={{ background: 'var(--bg)', color: 'var(--text)' }}>
        <header className="flex items-center justify-between gap-3 flex-wrap px-6 py-3 border-b" style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}>
          <div className="flex items-center gap-3 flex-wrap">
            <button
              type="button"
              onClick={goHome}
              className="w-8 h-8 rounded-lg flex items-center justify-center"
              style={{ background: 'var(--accent)', border: 'none', cursor: 'pointer' }}
              aria-label="Go to Home"
              title="Home"
            >
              <Cpu size={18} color="white" />
            </button>
            <h1 className="text-lg font-semibold tracking-tight m-0">Learning Studio</h1>

            <nav aria-label="Breadcrumb" className="flex items-center gap-1.5" style={{ fontSize: 12, color: 'var(--muted)' }}>
              <button
                type="button"
                onClick={goHome}
                style={{ background: 'none', border: 'none', cursor: 'pointer', color: showHome ? 'var(--text)' : 'var(--accent-2)', padding: 0, display: 'inline-flex', alignItems: 'center', gap: 4, fontSize: 12 }}
              >
                <Home size={12} /> Home
              </button>
              {!showHome && selectedSubject && (
                <>
                  <ChevronRight size={12} />
                  <span style={{ fontWeight: 600, color: 'var(--text)' }}>{subjectLabel(selectedSubject)}</span>
                  <ChevronRight size={12} />
                  <span>{STEPS[activeStepIndex]?.short || activeTab}</span>
                </>
              )}
            </nav>
          </div>

          <div className="flex items-center gap-3 flex-wrap">
            <select
              className="field"
              value={selectedSubject || 'polity'}
              onChange={(e) => setSelectedSubject(e.target.value || 'polity')}
              aria-label="Switch subject"
              title="Every step view reads only the selected subject"
              style={{ maxWidth: 190, padding: '5px 8px', fontSize: 12 }}
            >
              {subjects.map((s) => (
                <option key={s.id} value={s.id}>{s.label}</option>
              ))}
            </select>

            <div className="flex items-center gap-2 flex-wrap">
              {headerReady !== null && (
                <span className="badge badge-ok">
                  {headerReady}/{headerEligible} MDs
                </span>
              )}
              {headerJobs > 0 && (
                <span className="badge badge-accent">{headerJobs} active</span>
              )}
            </div>

            <AnimatePresence>
              {aiStatus.status === 'running' && (
                <motion.div
                  initial={{ opacity: 0, y: -8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}
                  className="flex items-center gap-2 px-3 py-1 rounded-full text-xs"
                  style={{ background: 'rgba(99,102,241,0.18)', color: 'var(--accent-2)' }}
                >
                  <motion.div animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 1, ease: 'linear' }}>
                    <RefreshCw size={13} />
                  </motion.div>
                  <span>{aiStatus.model || 'AI'}: {aiStatus.task || 'Processing...'}</span>
                </motion.div>
              )}
            </AnimatePresence>

            <button
              type="button"
              onClick={checkNow}
              className="btn"
              style={{ padding: '6px 11px', fontSize: 12 }}
              title="Fetch the current state once. Nothing repeats unless Auto check is on."
            >
              <RefreshCw size={14} />
              <span>Check now</span>
            </button>

            <button
              type="button"
              onClick={() => setLiveChecks((on) => !on)}
              className="btn"
              aria-pressed={liveChecks}
              style={{ padding: '6px 11px', fontSize: 12 }}
              title="Repeat the check every 30 seconds while this page is open"
            >
              <span>{liveChecks ? 'Auto check: On (30s)' : 'Auto check: Off'}</span>
            </button>

            {lastCheckedAt && (
              <span className="muted" style={{ fontSize: 11 }}>
                Last checked {lastCheckedAt.toLocaleTimeString()}
              </span>
            )}

            <button
              type="button"
              onClick={() => setTheme(t => (t === 'dark' ? 'light' : 'dark'))}
              className="btn"
              aria-label="Toggle Light/Dark Matte Theme"
              title={theme === 'dark' ? 'Switch to Matte Light mode' : 'Switch to Matte Dark mode'}
              style={{ padding: '7px 10px' }}
            >
              {theme === 'dark' ? <Sun size={16} /> : <Moon size={16} />}
              <span className="hidden sm:inline">{theme === 'dark' ? 'Light' : 'Dark'}</span>
            </button>

            <button
              type="button"
              onClick={openStudio}
              className="btn"
              style={{ padding: '6px 11px', fontSize: 12 }}
              title="Open the six workspace Studio v2 shell"
            >
              <Layers size={14} />
              <span>Studio v2</span>
            </button>

            <button
              type="button"
              onClick={() => openReports('')}
              className="btn"
              style={{ padding: '6px 11px', fontSize: 12 }}
              title="Inspect and download durable Step 0-5 reports"
            >
              <FileCheck2 size={14} />
              <span>Reports</span>
            </button>

            <button
              type="button"
              onClick={() => { setDrawerMode('ai'); setDrawerOpen(true); }}
              className="btn"
              style={{ padding: '6px 11px', fontSize: 12 }}
              title="Configure AI Vault, API keys & Free Models"
            >
              {vaultUnlocked ? <Unlock size={14} color="var(--success)" /> : <Lock size={14} color={vaultConfigured ? 'var(--warn)' : 'var(--muted)'} />}
              <span>{vaultUnlocked ? 'AI Vault: Unlocked' : vaultConfigured ? 'AI Vault: Locked' : 'AI Vault'}</span>
            </button>

            <button
              type="button"
              onClick={() => { setDrawerMode('settings'); setDrawerOpen(true); }}
              className="btn"
              aria-label="Open Settings"
              title="Worker Queue, IDE Bridge & Regression Tests"
              style={{ padding: '7px 10px' }}
            >
              <Settings size={16} />
              <span className="hidden sm:inline">Settings</span>
            </button>
          </div>
        </header>

        <nav aria-label="Pipeline Steps" className="flex gap-1.5 px-6 py-2 border-b overflow-x-auto" style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}>
          <button
            type="button"
            aria-current={showHome ? 'page' : undefined}
            onClick={goHome}
            className="flex items-center gap-2 px-3.5 py-2 rounded-lg text-sm font-medium whitespace-nowrap"
            style={{ color: showHome ? '#fff' : 'var(--muted)', background: showHome ? 'var(--accent)' : 'transparent', border: 'none', cursor: 'pointer' }}
          >
            <Home size={15} />
            <span>Home</span>
          </button>
          {TABS.map(tab => {
            const Icon = tab.icon;
            const active = !showHome && activeTab === tab.id;
            const tabGate = selectedSubject ? gateForStep(selectedSteps, tab.id) : null;
            const tabLocked = Boolean(selectedSubject && tabGate && tabGate.locked);
            return (
              <button
                key={tab.id}
                type="button"
                aria-current={active ? 'page' : undefined}
                onClick={() => openStep(tab.id)}
                title={tabLocked ? tabGate.reason : tab.label}
                className="flex items-center gap-2 px-3.5 py-2 rounded-lg text-sm font-medium transition-all whitespace-nowrap"
                style={{
                  color: active ? '#fff' : tabLocked ? 'var(--muted)' : 'var(--muted)',
                  background: active ? 'var(--accent)' : 'transparent',
                  border: tabLocked && !active ? '1px dashed var(--border)' : '1px solid transparent',
                  cursor: 'pointer',
                }}
              >
                {tabLocked ? <Lock size={14} /> : <Icon size={15} />}
                <span>{tab.label}</span>
              </button>
            );
          })}
        </nav>

        {/*
          The progression strip reads the selected subject only. It is fed
          selectedSteps, which is subjects[selectedSubject].steps from
          /api/pipeline/subject-status, so no step status is shared between
          subjects and no aggregate stands in for a subject gate.
        */}
        {!showHome && (
          <PipelineProgressionBar
            steps={selectedSteps}
            activeTab={activeTab}
            onNavigate={openStep}
            subjectId={selectedSubject}
            source={selectedSource}
          />
        )}

        <main className="flex-1 p-6 overflow-auto">
          <div style={{ maxWidth: 1320, margin: '0 auto' }}>
            {stepLocked && (
              <div className="alert alert-warn" style={{ alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap' }}>
                <span style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
                  <Lock size={15} />
                  <span>
                    <strong>{gate.reason}</strong>
                    {gate.missing && gate.missing.length > 0 && (
                      <span> for {subjectLabel(selectedSubject)}. Missing: {gate.missing.map((k) => k.label).join(', ')}.</span>
                    )}
                  </span>
                </span>
                <button
                  type="button"
                  className="btn"
                  style={{ padding: '4px 10px', fontSize: 12 }}
                  onClick={() => setInspectLocked((prev) => ({ ...prev, [activeTab]: true }))}
                >
                  <Eye size={13} /> Inspect anyway (read only)
                </button>
              </div>
            )}
            <AnimatePresence mode="wait">
              <motion.div
                key={showHome ? 'home' : activeTab + ':' + (selectedSubject || 'all')}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -10 }}
                transition={{ duration: 0.16 }}
                className={stepLocked ? 'step-locked' : undefined}
                aria-disabled={stepLocked || undefined}
              >
                <React.Suspense fallback={<div style={{ padding: 12, fontSize: 12 }}>Loading view...</div>}>
                  {showHome ? <HomeView /> : <ActiveView />}
                </React.Suspense>
              </motion.div>
            </AnimatePresence>
          </div>
        </main>

        <ActivityConsole open={activityOpen} onToggle={() => setActivityOpen(o => !o)} aiStatus={aiStatus} />
        <SettingsDrawer open={drawerOpen} mode={drawerMode} onClose={() => setDrawerOpen(false)} />
        <ReportsModal
          open={reportsOpen}
          onClose={() => setReportsOpen(false)}
          initialStep={reportsStep}
          subject={selectedSubject}
        />
      </div>
    </ApiContext.Provider>
  );
}
