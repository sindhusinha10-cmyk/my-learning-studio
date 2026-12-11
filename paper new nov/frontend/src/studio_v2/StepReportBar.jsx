import React from 'react';
import { FileCheck2, FileWarning, FileX2 } from 'lucide-react';
import { DESK, tiny } from './theme.js';

const REPORT_KEYS = ['implementation', 'testing', 'validation'];

function reportIcon(state) {
  const value = String(state || '').toUpperCase();
  if (value === 'PASS') return <FileCheck2 size={13} color={DESK.ok} />;
  if (value === 'FAIL') return <FileX2 size={13} color={DESK.danger} />;
  return <FileWarning size={13} color={DESK.warn} />;
}

/** Show the atomic implementation, testing and validation report state. */
export default function StepReportBar({ reports = {}, onOpen }) {
  return (
    <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }} aria-label="Step reports">
      {REPORT_KEYS.map((key) => {
        const report = reports?.[key] || {};
        const state = report.state || 'MISSING';
        return (
          <button
            key={key}
            type="button"
            onClick={() => onOpen?.(key)}
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: 5,
              padding: '4px 8px',
              borderRadius: 999,
              border: `1px solid ${DESK.border}`,
              background: DESK.surface,
              cursor: onOpen ? 'pointer' : 'default',
              ...tiny,
              color: DESK.text,
            }}
            title={report.note || `${key} report`}
          >
            {reportIcon(state)}
            <span style={{ textTransform: 'capitalize' }}>{key}</span>
            <span style={{ fontWeight: 700 }}>{state}</span>
          </button>
        );
      })}
    </div>
  );
}
