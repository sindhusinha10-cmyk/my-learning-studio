import React, { useState, useEffect } from 'react';
import { RefreshCw, ShieldAlert } from 'lucide-react';
import { api } from '../lib/api.js';

export default function Step2View() {
  const [state, setState] = useState(null);
  const [err, setErr] = useState('');
  const load = async () => { try { setState(await api('/api/step2/state')); setErr(''); } catch(e){ setErr(String(e.message||e)); } };
  useEffect(() => { load(); }, []);
  return (
    <section style={{ padding: 24, background: 'var(--surface)', minHeight: 400 }}>
      <div style={{ display:'flex', gap:12, alignItems:'center', marginBottom:16 }}>
        <h2 style={{ fontSize:20, fontWeight:600 }}>Step 2: Placement Preview</h2>
        <button onClick={load} style={btn()}><RefreshCw size={14}/> Refresh</button>
      </div>
      {err && <div style={{ color:'var(--danger)', marginBottom:12 }}><ShieldAlert size={14}/> {err}</div>}
      <pre style={{ whiteSpace:'pre-wrap', background:'var(--surface-2)', padding:16, borderRadius:8, border:'1px solid var(--border)', fontSize:12, color:'var(--muted)' }}>{JSON.stringify(state, null, 2)}</pre>
    </section>
  );
}
function btn(){ return { display:'inline-flex', alignItems:'center', gap:6, padding:'6px 12px', borderRadius:8, border:'1px solid var(--border)', background:'var(--surface-2)', color:'var(--text)', cursor:'pointer' }; }