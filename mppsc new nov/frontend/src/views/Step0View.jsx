import React, { useState, useRef } from 'react';
import { Upload, FileText, ShieldAlert } from 'lucide-react';
import { api } from '../lib/api.js';

const P0_ENCRYPTED_BOOKS = [
  {
    bookId: 'd4d12604517e87b077bf3ebe',
    filename: 'Vision_2021_Modern_History.pdf',
    status: 'ENCRYPTED',
    detail: 'NEEDS_AUTHORIZED_COPY',
  },
];

export default function Step0View() {
  const [subject, setSubject] = useState('modern');
  const [status, setStatus] = useState('');
  const [uploading, setUploading] = useState(false);
  const [copied, setCopied] = useState(false);
  const fileRef = useRef(null);
  const [paste, setPaste] = useState('');

  const upload = async () => {
    const files = fileRef.current?.files;
    if (!files?.length) return;
    setUploading(true);
    setStatus('Uploading...');
    const form = new FormData();
    form.append('subject', subject);
    Array.from(files).forEach(f => form.append('file', f));
    try {
      await api.post('/api/step0/ingest', form);
      setStatus('Upload complete. Files queued for inspection.');
    } catch (e) { setStatus('Error: ' + e.message); }
    finally { setUploading(false); }
  };

  const pasteNote = async () => {
    if (!paste.trim()) return;
    try {
      await api.post('/api/step0/note', { subject, content: paste, source: 'paste' });
      setStatus('Note saved.');
      setPaste('');
    } catch(e) { setStatus('Error: ' + e.message); }
  };

  return (
    <section>
      <div className='page-head'>
        <div>
          <div className='eyebrow'>Step 0</div>
          <h1 style={{ margin: '8px 0 0' }}>Intake &amp; Inspection</h1>
          <p className='muted'>Upload source books/PDFs and coaching notes. Subject is required.</p>
        </div>
      </div>

      <div className='card' style={{ padding: 16, marginBottom: 12, border: '1px solid var(--warn, #c97)', background: 'rgba(180,120,40,0.08)' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontWeight: 700, marginBottom: 8 }}>
          <ShieldAlert size={16} /> P0 check before freeze
        </div>
        {P0_ENCRYPTED_BOOKS.map((b) => (
          <div key={b.bookId} className='muted' style={{ marginBottom: 6 }}>
            <strong>{b.filename}</strong> (<code>{b.bookId}</code>) is <strong>{b.status} / {b.detail}</strong>.
            This book must remain surfaced in BookState and Step 0 UI without false completion.
          </div>
        ))}
        <div className='muted'>Do not mark this book complete or accept/freeze TOC while it remains encrypted. Provide an authorized decrypted copy before advancing.</div>
      </div>

      <div className='card' style={{ padding: 20, marginBottom: 16 }}>
        <h3 style={{ marginTop: 0 }}><Upload size={16} style={{ verticalAlign: 'middle' }}/> Upload Files</h3>
        <div style={{ display: 'flex', gap: 12, alignItems: 'center', flexWrap: 'wrap' }}>
          <label>Subject <select value={subject} onChange={e => setSubject(e.target.value)} style={{ marginLeft: 6 }}><option value='modern'>Modern History</option><option value='ancient'>Ancient History</option></select></label>
          <input ref={fileRef} type='file' multiple accept='.pdf,.md,.txt' />
          <button className='btn' onClick={upload} disabled={uploading} style={{ padding: '8px 14px', background: 'var(--accent)', color: '#fff', border: 'none', borderRadius: 8, cursor: 'pointer' }}>{uploading ? 'Uploading...' : 'Upload'}</button>
        </div>
        {status && <p className='muted' style={{ marginTop: 10 }}>{status}</p>}
      </div>

      <div className='card' style={{ padding: 20 }}>
        <h3 style={{ marginTop: 0 }}><FileText size={16} style={{ verticalAlign: 'middle' }}/> Paste Coaching Note</h3>
        <textarea value={paste} onChange={e => setPaste(e.target.value)} rows={6} placeholder='Paste coaching notes or raw text...' style={{ width: '100%', background: 'var(--bg)', color: 'var(--text)', border: '1px solid var(--border)', borderRadius: 8, padding: 10 }} />
        <div style={{ marginTop: 8 }}><button className='btn' onClick={pasteNote} style={{ padding: '8px 14px', background: 'var(--surface-2)', color: 'var(--text)', border: '1px solid var(--border)', borderRadius: 8, cursor: 'pointer' }}>Save Note</button></div>
      </div>
    </section>
  );
}
