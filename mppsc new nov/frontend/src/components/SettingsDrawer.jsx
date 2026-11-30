import React, { useState } from 'react';
import { X, Lock, Unlock, Cpu } from 'lucide-react';
import { api } from '../lib/api.js';

export default function SettingsDrawer({ open, onClose }) {
  const [pass, setPass] = useState('');
  const [msg, setMsg] = useState('');
  const [lane, setLane] = useState('A');
  if (!open) return null;
  const unlock = async () => {
    setMsg('');
    try { await api('/api/vault/unlock', { passphrase: pass }); setMsg('Unlocked'); }
    catch (e) { setMsg(String(e.message || e)); }
  };
  const lock = async () => { try { await api('/api/vault/lock', {}); setMsg('Locked'); } catch(e){ setMsg(String(e.message||e)); } };
  return (
    <div style={{ position:'fixed', inset:0, background:'rgba(0,0,0,0.4)', display:'flex', justifyContent:'flex-end', zIndex:50 }}>
      <div style={{ width:380, maxWidth:'100%', background:'var(--surface)', borderLeft:'1px solid var(--border)', padding:20, overflow:'auto' }}>
        <div style={{ display:'flex', justifyContent:'space-between', alignItems:'center', marginBottom:16 }}>
          <h3 style={{ margin:0, fontSize:18 }}>Settings / Tools</h3>
          <button onClick={onClose} style={iconBtn()}><X size={16}/></button>
        </div>
        <section style={card()}>
          <div style={{ display:'flex', gap:8, alignItems:'center', marginBottom:8 }}><Lock size={16}/> <strong>AI Setup</strong></div>
          <input type='password' value={pass} onChange={e=>setPass(e.target.value)} placeholder='Vault passphrase' style={input()} />
          <div style={{ display:'flex', gap:8, marginTop:8 }}>
            <button onClick={unlock} style={btn('var(--accent)')}><Unlock size={14}/> Unlock</button>
            <button onClick={lock} style={btn('var(--surface-2)')}>Lock</button>
          </div>
          {msg && <p style={{ fontSize:12, color:'var(--muted)', marginTop:8 }}>{msg}</p>}
        </section>
        <section style={card()}>
          <div style={{ display:'flex', gap:8, alignItems:'center', marginBottom:8 }}><Cpu size={16}/> <strong>Model / Lane</strong></div>
          <label style={{ display:'block', fontSize:13, color:'var(--muted)', marginBottom:6 }}>Processing lane</label>
          <select value={lane} onChange={e=>setLane(e.target.value)} style={input()}>
            <option value='A'>Lane A - Free API models</option>
            <option value='B'>Lane B - Desktop IDE Bridge</option>
          </select>
          <p style={{ fontSize:12, color:'var(--muted)', marginTop:8 }}>Lane A uses vault keys through free_model_router. Lane B routes through IDE bridge.</p>
        </section>
      </div>
    </div>
  );
}
function card(){ return { border:'1px solid var(--border)', borderRadius:12, padding:14, background:'var(--surface-2)', marginBottom:14 }; }
function input(){ return { width:'100%', padding:'8px 10px', borderRadius:8, border:'1px solid var(--border)', background:'var(--bg)', color:'var(--text)' }; }
function btn(bg){ return { display:'inline-flex', alignItems:'center', gap:6, padding:'6px 12px', borderRadius:8, border:'1px solid var(--border)', background:bg, color:'#fff', cursor:'pointer' }; }
function iconBtn(){ return { border:'1px solid var(--border)', background:'var(--surface-2)', color:'var(--text)', borderRadius:8, padding:6, cursor:'pointer' }; }