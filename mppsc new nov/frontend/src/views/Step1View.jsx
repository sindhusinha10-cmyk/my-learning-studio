import React, { useState, useEffect } from 'react';
import { AlertTriangle, CheckCircle, GitMerge, RefreshCw, ShieldAlert } from 'lucide-react';
import { api } from '../lib/api.js';

export default function Step1View() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [err, setErr] = useState('');
  const load = async () => { setLoading(true); setErr(''); try { setData(await api.get('/api/step1/state')); } catch(e){ setErr(e.message); } finally { setLoading(false); } };
  useEffect(() => { load(); }, []);
  const merge = async () => { setLoading(true); try { await api.post('/api/step1/toc/merge', {}); await load(); } catch(e){ setErr(e.message); } finally { setLoading(false); } };
  const blockers = data?.blockers || [];
  const p0Blockers = blockers.filter(b => b && b.code === 'P0_ENCRYPTED_NEEDS_AUTHORIZED_COPY');
  const accept = async () => {
    if (p0Blockers.length) { setErr(p0Blockers[0].message || 'P0 check before freeze failed.'); return; }
    if(!window.confirm('Accept consolidated TOC? This advances Station 1.')) return;
    setLoading(true);
    try { await api.post('/api/step1/toc/accept', {accepted_by:'Owner'}); await load(); }
    catch(e){ setErr(e.message); }
    finally { setLoading(false); }
  };
  return (
    <section>
      <div className='page-head'>
        <div><div className='eyebrow'>Step 1</div><h1 style={{ margin: '8px 0 0' }}>TOC Builder</h1></div>
        <div style={{ display: 'flex', gap: 8 }}>
          <button className='btn' onClick={load} disabled={loading} style={btn('var(--surface-2)')}><RefreshCw size={14}/> Refresh</button>
          <button className='btn' onClick={merge} disabled={loading} style={btn('var(--accent)')}><GitMerge size={14}/> Merge TOC</button>
          <button className='btn' onClick={accept} disabled={loading || p0Blockers.length > 0} title={p0Blockers.length ? p0Blockers[0].message : 'Accept consolidated TOC'} style={btn(p0Blockers.length ? 'var(--surface-3, #555)' : 'var(--ok)')}><CheckCircle size={14}/> Accept TOC</button>
        </div>
      </div>
      {err && <div className='error'>{err}</div>}
      {p0Blockers.length > 0 && (
        <div className='card' style={{ padding: 16, marginBottom: 12, border: '1px solid var(--warn, #c97)', background: 'rgba(180,120,40,0.08)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 700, marginBottom: 8 }}>
            <ShieldAlert size={16} /> P0 check before freeze
          </div>
          {p0Blockers.map((b, i) => (
            <div key={i} className='muted' style={{ marginBottom: 6 }}>
              <strong>{b.filename}</strong> ({b.book_id}) is <strong>{b.status} / {b.detail}</strong>. {b.message}
            </div>
          ))}
          <div className='muted'>TOC freeze/acceptance is blocked until an authorized decrypted copy is provided. This book must not be falsely completed.</div>
        </div>
      )}
      <div className='card' style={{ padding: 16 }}>
        <h3 style={{ marginTop: 0 }}>Acceptance Status</h3>
        <div className='muted'>{data ? `Status: ${data.acceptance_status || 'unknown'} | TOC: ${data.has_toc ? 'yes' : 'no'} | Blockers: ${blockers.length}` : 'Loading...'}</div>
        {blockers.length > 0 && (
          <div style={{ marginTop: 12 }}>
            {blockers.map((b, i) => (
              <div key={i} style={{ display: 'flex', gap: 8, alignItems: 'flex-start', padding: '8px 0', borderTop: '1px solid var(--border)' }}>
                <AlertTriangle size={14} style={{ marginTop: 2, flexShrink: 0 }} />
                <div className='muted' style={{ fontSize: 13 }}>
                  {b.code ? <><strong>{b.code}</strong>{b.book_id ? ` [${b.book_id}]` : ''}: </> : null}
                  {b.message || b.detail || JSON.stringify(b)}
                </div>
              </div>
            ))}
          </div>
        )}
        {data && <pre style={{ background: 'var(--bg)', padding: 12, borderRadius: 8, overflow: 'auto', maxHeight: 420, marginTop: 12 }}>{JSON.stringify({ acceptance_status: data.acceptance_status, books: data.books?.length, blockers: data.blockers, manifest: data.manifest }, null, 2)}</pre>}
      </div>
    </section>
  );
}
function btn(bg){ return { display:'inline-flex', alignItems:'center', gap:6, padding:'6px 12px', borderRadius:8, border:'1px solid var(--border)', background:bg, color:'#fff', cursor:'pointer' }; }
