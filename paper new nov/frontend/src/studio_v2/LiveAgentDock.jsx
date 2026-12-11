import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Ban, Radio, RefreshCw } from 'lucide-react';
import { api } from '../lib/api.js';
import { DESK, btnStyle, cardStyle, tiny } from './theme.js';

const MAX_RENDERS_PER_SECOND = 4;
const FLUSH_MS = Math.ceil(1000 / MAX_RENDERS_PER_SECOND);

/**
 * LiveAgentDock listens to the v2 event stream.
 *
 * Events are buffered and flushed on a 250 ms timer, so the dock never renders
 * more than four times per second even when the server sends faster. The
 * buffer keeps only the latest copy of each job id, so a burst of updates for
 * one job cannot grow the queue without bound.
 */
export default function LiveAgentDock({
  jobId = '',
  subject = '',
  onEvent,
  streamBase = '/api/v2',
}) {
  const [events, setEvents] = useState([]);
  const [status, setStatus] = useState('idle');
  const [error, setError] = useState('');
  const [renders, setRenders] = useState(0);
  const [cancelling, setCancelling] = useState(false);
  const bufferRef = useRef(new Map());
  const timerRef = useRef(null);
  const sourceRef = useRef(null);

  const streamUrl = useMemo(() => {
    if (!streamBase) return '';
    if (jobId) return `${streamBase}/jobs/${encodeURIComponent(jobId)}/stream`;
    const query = subject ? `?subject=${encodeURIComponent(subject)}` : '';
    return `${streamBase}/events/stream${query}`;
  }, [streamBase, jobId, subject]);

  const flush = useCallback(() => {
    const buffered = bufferRef.current;
    if (buffered.size === 0) return;
    const rows = Array.from(buffered.values());
    buffered.clear();
    setEvents((previous) => [...rows, ...previous].slice(0, 50));
    setRenders((value) => value + 1);
    rows.forEach((row) => onEvent?.(row));
  }, [onEvent]);

  useEffect(() => {
    if (!streamUrl) return undefined;
    if (typeof window === 'undefined' || typeof window.EventSource === 'undefined') {
      setStatus('unavailable');
      return undefined;
    }
    setStatus('connecting');
    setError('');
    let source;
    try {
      source = new window.EventSource(streamUrl);
    } catch (err) {
      setStatus('unavailable');
      setError(String(err?.message || err));
      return undefined;
    }
    sourceRef.current = source;
    source.onopen = () => setStatus('live');
    source.onerror = () => {
      // EventSource retries by itself. Keep the last state and tell the reader.
      setStatus((value) => (value === 'live' ? 'reconnecting' : 'offline'));
    };
    source.onmessage = (message) => {
      let payload;
      try {
        payload = JSON.parse(message.data);
      } catch {
        payload = { raw: message.data };
      }
      const key = payload.job_id || payload.jobId || payload.id || `event-${Date.now()}-${Math.random()}`;
      bufferRef.current.set(key, payload);
    };
    timerRef.current = window.setInterval(flush, FLUSH_MS);
    return () => {
      try { source.close(); } catch { /* already closed */ }
      sourceRef.current = null;
      if (timerRef.current) window.clearInterval(timerRef.current);
      timerRef.current = null;
      bufferRef.current.clear();
    };
  }, [streamUrl, flush]);

  const cancel = useCallback(async () => {
    if (!jobId) return;
    setCancelling(true);
    setError('');
    try {
      await api.post(`${streamBase}/jobs/${encodeURIComponent(jobId)}/cancel`, {});
      setStatus('cancelled');
    } catch (err) {
      const code = err?.status;
      if (code === 423) setError('This block is human locked. Ask the Owner to unlock it first.');
      else if (code === 409) setError('Another job already holds the lock for this subject.');
      else setError(err?.message || 'Cancel failed.');
    } finally {
      setCancelling(false);
    }
  }, [jobId, streamBase]);

  const dotColor = status === 'live' ? DESK.ok : status === 'offline' ? DESK.danger : DESK.warn;
  const latest = events.slice(0, 6);

  return (
    <section style={cardStyle} aria-label="Live agent dock">
      <header style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 8 }}>
        <h3 style={{ margin: 0, fontSize: 14, display: 'flex', alignItems: 'center', gap: 6 }}>
          <Radio size={15} color={dotColor} />
          Live agent dock
        </h3>
        <span style={{ ...tiny, display: 'inline-flex', alignItems: 'center', gap: 5 }}>
          <span style={{ width: 7, height: 7, borderRadius: 999, background: dotColor, display: 'inline-block' }} />
          {status}
        </span>
      </header>

      <p style={{ ...tiny, margin: '6px 0 8px' }}>
        {jobId ? `Job ${jobId}` : 'Global stream'} | at most {MAX_RENDERS_PER_SECOND} renders per second | {renders} updates
      </p>

      {error && <p style={{ ...tiny, color: DESK.danger, margin: '0 0 8px' }}>{error}</p>}

      {latest.length === 0 ? (
        <p style={{ ...tiny, margin: 0 }}>No events yet.</p>
      ) : (
        <ul style={{ listStyle: 'none', margin: 0, padding: 0, maxHeight: 170, overflowY: 'auto' }}>
          {latest.map((event, index) => (
            <li key={`${event.job_id || event.id || index}-${index}`} style={{ ...tiny, padding: '4px 0', borderTop: `1px solid ${DESK.border}` }}>
              <strong style={{ color: DESK.text }}>{event.agent || event.substep || event.state || 'event'}</strong>
              {event.message ? `: ${event.message}` : event.state ? ` ${event.state}` : ''}
            </li>
          ))}
        </ul>
      )}

      <div style={{ display: 'flex', gap: 6, marginTop: 10 }}>
        <button type="button" style={btnStyle('danger', !jobId || cancelling)} disabled={!jobId || cancelling} onClick={cancel}>
          {cancelling ? <RefreshCw size={13} /> : <Ban size={13} />}
          {cancelling ? 'Cancelling' : 'Cancel job'}
        </button>
      </div>
    </section>
  );
}
