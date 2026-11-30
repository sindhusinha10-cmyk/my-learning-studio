import React, { useState, useEffect, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  BookOpen, FileText, Layers, PenTool, Image, CheckCircle, 
  Settings, Menu, X, Activity, Cpu, Lock, Unlock, Upload,
  ChevronRight, RefreshCw, Play, AlertCircle, Check, Clock
} from 'lucide-react';
import Step0View from './views/Step0View.jsx';
import Step1View from './views/Step1View.jsx';
import Step2View from './views/Step2View.jsx';
import Step3View from './views/Step3View.jsx';
import Step4View from './views/Step4View.jsx';
import Step5View from './views/Step5View.jsx';
import SettingsDrawer from './components/SettingsDrawer.jsx';
import { api, ApiContext } from './lib/api.js';

const TABS = [
  { id: 'step0', label: 'Step 0: Intake', icon: BookOpen },
  { id: 'step1', label: 'Step 1: TOC', icon: Layers },
  { id: 'step2', label: 'Step 2: Place', icon: FileText },
  { id: 'step3', label: 'Step 3: Teach', icon: PenTool },
  { id: 'step4', label: 'Step 4: Visuals', icon: Image },
  { id: 'step5', label: 'Step 5: Final', icon: CheckCircle },
];

export default function App() {
  const [activeTab, setActiveTab] = useState('step0');
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [state, setState] = useState(null);
  const [aiStatus, setAiStatus] = useState({ status: 'idle', model: '', task: '' });
  const [vaultUnlocked, setVaultUnlocked] = useState(false);

  const refresh = useCallback(async () => {
    try {
      const s = await api('/api/state');
      setState(s);
    } catch (e) { console.error(e); }
  }, []);

  useEffect(() => {
    refresh();
    const iv = setInterval(refresh, 5000);
    return () => clearInterval(iv);
  }, [refresh]);

  const ctx = { state, refresh, aiStatus, setAiStatus, vaultUnlocked, setVaultUnlocked };

  const ActiveView = { step0: Step0View, step1: Step1View, step2: Step2View, step3: Step3View, step4: Step4View, step5: Step5View }[activeTab];

  return (
    <ApiContext.Provider value={ctx}>
      <div className="min-h-screen flex flex-col" style={{ background: 'var(--bg)', color: 'var(--text)' }}>
        {/* Top bar */}
        <header className="flex items-center justify-between px-6 py-3 border-b" style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}>
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg flex items-center justify-center" style={{ background: 'var(--accent)' }}>
              <Cpu size={18} color="white" />
            </div>
            <h1 className="text-lg font-semibold tracking-tight">MPPSC Factory Studio</h1>
            <span className="text-xs px-2 py-0.5 rounded-full" style={{ background: 'var(--surface-2)', color: 'var(--muted)' }}>v1 pipeline</span>
          </div>
          <div className="flex items-center gap-4">
            {/* AI Processing Indicator */}
            <AnimatePresence>
              {aiStatus.status === 'running' && (
                <motion.div
                  initial={{ opacity: 0, y: -8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }}
                  className="flex items-center gap-2 px-3 py-1.5 rounded-full text-sm"
                  style={{ background: 'rgba(99,102,241,0.15)', color: 'var(--accent-2)' }}
                >
                  <motion.div animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 1, ease: 'linear' }}>
                    <RefreshCw size={14} />
                  </motion.div>
                  <span>{aiStatus.model || 'AI'}: {aiStatus.task || 'Processing...'}</span>
                </motion.div>
              )}
            </AnimatePresence>
            <div className="flex items-center gap-2 text-sm" style={{ color: 'var(--muted)' }}>
              {vaultUnlocked ? <Unlock size={14} color="var(--success)" /> : <Lock size={14} />}
              <span>{vaultUnlocked ? 'AI Unlocked' : 'AI Locked'}</span>
            </div>
            <button onClick={() => setDrawerOpen(true)} className="p-2 rounded-lg hover:opacity-80" style={{ background: 'var(--surface-2)' }}>
              <Settings size={18} />
            </button>
          </div>
        </header>

        {/* Tab bar */}
        <nav className="flex gap-1 px-6 py-2 border-b overflow-x-auto" style={{ borderColor: 'var(--border)', background: 'var(--surface)' }}>
          {TABS.map(tab => {
            const Icon = tab.icon;
            const active = activeTab === tab.id;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className="flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-all whitespace-nowrap relative"
                style={{ color: active ? 'white' : 'var(--muted)', background: active ? 'var(--accent)' : 'transparent' }}
              >
                <Icon size={16} />
                {tab.label}
                {active && <motion.div layoutId="tab-indicator" className="absolute inset-0 rounded-lg" style={{ background: 'var(--accent)', zIndex: -1 }} />}
              </button>
            );
          })}
        </nav>

        {/* Main content */}
        <main className="flex-1 p-6 overflow-auto">
          <AnimatePresence mode="wait">
            <motion.div
              key={activeTab}
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -12 }}
              transition={{ duration: 0.2 }}
            >
              <ActiveView />
            </motion.div>
          </AnimatePresence>
        </main>

        <SettingsDrawer open={drawerOpen} onClose={() => setDrawerOpen(false)} />
      </div>
    </ApiContext.Provider>
  );
}
