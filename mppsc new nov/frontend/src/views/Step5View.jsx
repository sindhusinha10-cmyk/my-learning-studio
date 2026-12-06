import React, { useState, useEffect, useContext } from 'react';
import {
  RefreshCw, ShieldCheck, CheckCircle, AlertTriangle,
  FileCheck2, UserCheck, X, ShieldAlert
} from 'lucide-react';
import { api, ApiContext } from '../lib/api.js';
import StepGateBar from '../components/StepGateBar.jsx';

export default function Step5View() {
  const ctx = useContext(ApiContext);
  const selectedSubject = ctx?.selectedSubject || null;

  const [state, setState] = useState(null);
  const [signedBy, setSignedBy] = useState('Owner');
  const [loading, setLoading] = useState(false);
  const [banner, setBanner] = useState(null);

  const loadState = async () => {
    setLoading(true);
    try {
      const st = await api.get('/api/step5/state' + (selectedSubject ? '?subject=' + encodeURIComponent(selectedSubject) : ''));
      setState(st);
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { loadState(); }, []);

  const buildManifest = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step5/manifest', {});
      setBanner({ type: 'ok', text: `Built release manifest (${(res.manifest?.artifacts || []).length} artifact(s)). Verdict: ${res.verdict}.` });
      await loadState();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const signOwner = async () => {
    const actor = signedBy.trim();
    if (!actor) {
      setBanner({ type: 'warn', text: 'Enter Owner name to record explicit release sign-off.' });
      return;
    }
    if (!window.confirm(`Record explicit Owner acceptance by "${actor}" for current book.html SHA-256?`)) return;
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step5/sign-off', { signed_by: actor });
      setBanner({ type: res.verdict === 'ACCEPTED' ? 'ok' : 'warn', text: `Sign-off saved. Evaluated verdict: ${res.verdict}` });
      await loadState();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const revokeOwner = async () => {
    if (!window.confirm('Revoke current owner_acceptance.json and return gate to HELD_STEP3?')) return;
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step5/sign-off', { revoke: true });
      setBanner({ type: 'warn', text: `Owner acceptance revoked. Verdict: ${res.verdict}` });
      await loadState();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const runEvaluate = async () => {
    setLoading(true);
    setBanner(null);
    try {
      const res = await api.post('/api/step5/evaluate', {});
      setBanner({
        type: res.verdict === 'ACCEPTED' ? 'ok' : res.verdict === 'HELD_STEP3' ? 'warn' : 'error',
        text: `Persisted verdict: ${res.verdict}`,
      });
      await loadState();
    } catch (e) {
      setBanner({ type: 'error', text: e.message || String(e) });
    } finally {
      setLoading(false);
    }
  };

  const verdict = state?.verdict || 'REJECTED';
  const verdictAlert = verdict === 'ACCEPTED' ? 'ok' : verdict === 'HELD_STEP3' ? 'warn' : 'error';
  const reasons = state?.reasons || [];
  const artifacts = state?.manifest?.artifacts || [];
  const checkers = state?.checkers || {};
  const owner = state?.owner || {};
  const book = state?.book || {};

  return (
    <section>
      <StepGateBar step="step5" />
      <div className="page-head">
        <div>
          <div className="eyebrow">Step 5 · Fail-Closed Release Acceptance Gate</div>
          <h2 style={{ margin: '6px 0 4px', fontSize: 24, fontWeight: 700 }}>Final Verification &amp; Release Sign-Off</h2>
          <p className="muted" style={{ margin: 0 }}>
            Enforces SHA-256 manifest verification, Step 3 passing checkers, and explicit Owner sign-off before issuing an ACCEPTED verdict.
          </p>
        </div>
        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          <button type="button" className="btn" onClick={loadState} disabled={loading}>
            <RefreshCw size={14} /> Refresh
          </button>
          <button type="button" className="btn btn-primary" onClick={runEvaluate} disabled={loading}>
            <ShieldCheck size={14} /> Evaluate &amp; Persist Verdict
          </button>
          <a href="/api/reports/html?step=step5" target="_blank" rel="noreferrer" className="btn" style={{ textDecoration: "none" }}>Open Step 5 Allure Report</a>
        </div>
      </div>

      {banner && (
        <div className={`alert alert-${banner.type}`} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <span>{banner.text}</span>
          <button type="button" onClick={() => setBanner(null)} style={{ background: 'none', border: 'none', color: 'inherit', cursor: 'pointer' }} aria-label="Dismiss">
            <X size={15} />
          </button>
        </div>
      )}

      {/* Verdict Banner */}
      {state && (
        <div className={`alert alert-${verdictAlert}`} style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 8 }}>
            <div style={{ fontSize: 16, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}>
              {verdict === 'ACCEPTED' ? <CheckCircle size={18} /> : <ShieldAlert size={18} />}
              Current Gate Verdict: {verdict}
            </div>
            {state.persisted_verdict?.verdict && (
              <span className="badge">Persisted verdict.json: {state.persisted_verdict.verdict}</span>
            )}
          </div>
          {reasons.length > 0 && (
            <ul style={{ margin: '8px 0 0', paddingLeft: 18, fontSize: 13, display: 'grid', gap: 4 }}>
              {reasons.map((r, i) => <li key={i}>{r}</li>)}
            </ul>
          )}
        </div>
      )}

      {/* 3 Gate Cards */}
      <div style={{ display: 'grid', gap: 14, gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))' }}>
        {/* Gate 1: Manifest */}
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
            <h3 style={{ margin: 0, fontSize: 16 }}><FileCheck2 size={15} style={{ verticalAlign: 'middle', marginRight: 6 }} />1. Artifact Manifest</h3>
            <span className={`badge ${state?.manifest?.exists && artifacts.every((a) => a.ok) ? 'badge-ok' : 'badge-danger'}`}>
              {state?.manifest?.exists ? `${artifacts.filter((a) => a.ok).length}/${artifacts.length} OK` : 'Missing'}
            </span>
          </div>
          <div className="muted" style={{ fontSize: 12, marginBottom: 10 }}>
            Verifies exact SHA-256 digests of assembled <code>book.html</code> and Step 3 chapter HTMLs.
          </div>
          <button type="button" className="btn btn-primary" onClick={buildManifest} disabled={loading || !book.exists} style={{ marginBottom: 10 }}>
            Build / Refresh Manifest
          </button>
          {artifacts.length > 0 && (
            <div style={{ maxHeight: 200, overflow: 'auto', display: 'grid', gap: 6 }}>
              {artifacts.map((a) => (
                <div key={a.path} className="card-2" style={{ padding: 8, fontSize: 11, display: 'flex', justifyContent: 'space-between', gap: 8 }}>
                  <span style={{ wordBreak: 'break-all' }}>{a.path}</span>
                  <span className={`badge ${a.ok ? 'badge-ok' : 'badge-danger'}`}>{a.ok ? 'OK' : a.error || 'FAIL'}</span>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Gate 2: Step 3 Checkers */}
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
            <h3 style={{ margin: 0, fontSize: 16 }}>2. Step 3 Quality Checkers</h3>
            <span className={`badge ${checkers.ok ? 'badge-ok' : 'badge-danger'}`}>
              {checkers.ok ? `${checkers.count || 0} Passed` : 'Not Passed'}
            </span>
          </div>
          <div className="muted" style={{ fontSize: 12, marginBottom: 8 }}>
            Reads <code>{checkers.path || 'runtime/step3/checker_results.json'}</code>. All recorded checkers must report <code>ok: true</code>.
          </div>
          {Array.isArray(checkers.failed) && checkers.failed.length > 0 && (
            <div className="card-2" style={{ padding: 10, fontSize: 12, color: 'var(--danger)' }}>
              <AlertTriangle size={13} style={{ verticalAlign: 'middle', marginRight: 6 }} />
              Failed checkers: {checkers.failed.join(', ')}
            </div>
          )}
        </div>

        {/* Gate 3: Owner Acceptance */}
        <div className="card" style={{ padding: 16 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
            <h3 style={{ margin: 0, fontSize: 16 }}><UserCheck size={15} style={{ verticalAlign: 'middle', marginRight: 6 }} />3. Explicit Owner Sign-Off</h3>
            <span className={`badge ${owner.status === 'signed' ? 'badge-ok' : 'badge-warn'}`}>
              {owner.status === 'signed' ? `Signed (${owner.signed_by})` : 'Unsigned / Held'}
            </span>
          </div>
          <div className="muted" style={{ fontSize: 12, marginBottom: 10 }}>
            Binds Owner signature strictly to current <code>book.html</code> SHA-256 ({book.sha256 ? `${book.sha256.slice(0, 12)}...` : 'missing'}).
          </div>
          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
            <input
              type="text"
              className="field"
              value={signedBy}
              onChange={(e) => setSignedBy(e.target.value)}
              placeholder="Owner name"
              style={{ flex: 1, minWidth: 120 }}
            />
            <button type="button" className="btn btn-success" onClick={signOwner} disabled={loading || !book.exists}>
              Sign Acceptance
            </button>
            {owner.status === 'signed' && (
              <button type="button" className="btn btn-danger" onClick={revokeOwner} disabled={loading}>
                Revoke
              </button>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
