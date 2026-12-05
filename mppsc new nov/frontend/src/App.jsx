import React, { useState, useEffect, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  BookOpen, FileText, Layers, PenTool, BookCheck, ShieldCheck,
  Settings, Cpu, Lock, Unlock, RefreshCw, Sun, Moon, FileCheck2
} from 'lucide-react';
import Step0View from './views/Step0View.jsx';
import Step1View from './views/Step1View.jsx';
import Step2View from './views/Step2View.jsx';
import Step3View from './views/Step3View.jsx';
import Step4View from './views/Step4View.jsx';
import Step5View from './views/Step5View.jsx';
import SettingsDrawer from './components/SettingsDrawer.jsx';
import ActivityConsole from './components/ActivityConsole.jsx';
import ReportsModal from './components/ReportsModal.jsx';
import { api, ApiContext } from './lib/api.js';

const TABS = [
  { id: 'step0', label: 'Step 0: Intake & OCR', icon: BookOpen },
  { id: 'step1', label: 'Step 1: TOC & Skeleton', icon: Layers },
  { id: 'step2', label: 'Step 2: Evidence & Place', icon: FileText },
  { id: 'step3', label: 'Step 3: Teach & Check', icon: PenTool },
  { id: 'step4', label: 'Step 4: Book & Proof', icon: BookCheck },
  { id: 'step5', label: 'Step 5: Release Gate', icon: ShieldCheck },
];

export default function App() {
  const [activeTab, setActiveTab] = useState('step0');
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [drawerMode, setDrawerMode] = useState('ai');
  const [theme, setTheme] = useState(() => {
    try {
      return localStorage.getItem('mppsc_theme') || 'dark';
    } catch {
      return 'dark';
    }
  });
  const [state, setState] = useState(null);
  const [aiInfo, setAiInfo] = useState(null);
  const [aiStatus, setAiStatus] = useState({ status: 'idle', model: '', task: '' });
  const [activityOpen, setActivityOpen] = useState(false);
  const [reportsOpen, setReportsOpen] = useState(false);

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

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    try { localStorage.setItem('mppsc_theme', theme); } catch {}
  }, [theme]);

  useEffect(() => {
    refresh();
    refreshAiStatus();
    const iv = setInterval(refresh, 5000);
    return () => clearInterval(iv);
  }, [refresh, refreshAiStatus]);

  const vaultUnlocked = Boolean(aiInfo?.vault?.unlocked);
  const vaultConfigured = Boolean(aiInfo?.vault?.configured);

  const ctx = {
    state,
    refresh,
    aiInfo,
    refreshAiStatus,
    aiStatus,
    setAiStatus,
    vaultUnlocked,
    activeTab,
    setActiveTab,
    openSettings: (mode = 'ai') => {
      setDrawerMode(mode);
      setDrawerOpen(true);
    },
  };

  const ActiveView = {
    step0: Step0View,
    step1: Step1View,
    step2: Step2View,
    step3: Step3View,
    step4: Step4View,
    step5: Step5View,
  }[activeTab];

  return (
    <ApiContext.Provider value={ctx}>
      <div className="min-h-screen flex flex-col" style={{ background: 'var(--bg)', color: 'var(--text)' }}>
        <header className="flex items-center justify-between gap-3 flex-wrap px-6 py-3 border-b" style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}>
          <div className="flex items-center gap-3 flex-wrap">
            <div className="w-8 h-8 rounded-lg flex items-center justify-center" style={{ background: 'var(--accent)' }}>
              <Cpu size={18} color="white" />
            </div>
            <h1 className="text-lg font-semibold tracking-tight m-0">MPPSC Factory Studio</h1>
            {state && (
              <div className="flex items-center gap-2 flex-wrap">
                <span className="badge badge-ok">{state.books_with_md_count || 0}/{state.total_books || 0} MDs</span>
                {(state.running_count > 0 || state.queued_count > 0) && (
                  <span className="badge badge-accent">
                    {state.running_count || 0} running · {state.queued_count || 0} queued
                  </span>
                )}
              </div>
            )}
          </div>

          <div className="flex items-center gap-3 flex-wrap">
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
              onClick={() => setReportsOpen(true)}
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
          {TABS.map(tab => {
            const Icon = tab.icon;
            const active = activeTab === tab.id;
            return (
              <button
                key={tab.id}
                type="button"
                aria-current={active ? 'page' : undefined}
                onClick={() => setActiveTab(tab.id)}
                className="flex items-center gap-2 px-3.5 py-2 rounded-lg text-sm font-medium transition-all whitespace-nowrap relative"
                style={{
                  color: active ? '#fff' : 'var(--muted)',
                  background: active ? 'var(--accent)' : 'transparent',
                  border: 'none',
                  cursor: 'pointer',
                }}
              >
                <Icon size={15} />
                <span>{tab.label}</span>
              </button>
            );
          })}
        </nav>

        <main className="flex-1 p-6 overflow-auto">
          <div style={{ maxWidth: 1320, margin: '0 auto' }}>
            <AnimatePresence mode="wait">
              <motion.div
                key={activeTab}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -10 }}
                transition={{ duration: 0.16 }}
              >
                <ActiveView />
              </motion.div>
            </AnimatePresence>
          </div>
        </main>

        <ActivityConsole open={activityOpen} onToggle={() => setActivityOpen(o => !o)} aiStatus={aiStatus} />
        <SettingsDrawer open={drawerOpen} mode={drawerMode} onClose={() => setDrawerOpen(false)} />
        <ReportsModal open={reportsOpen} onClose={() => setReportsOpen(false)} />
      </div>
    </ApiContext.Provider>
  );
}
