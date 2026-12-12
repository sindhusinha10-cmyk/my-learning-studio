import React, { useState } from 'react';

// Nested TOC tree with source evidence from the step1.evidence.v1 payload.
// `tree` is already nested (each node carries children, child_count,
// passages, coverage_units and ca_applicable). Rendering is deliberately
// sparse: a node only ever shows a children count when it really has
// children, source details when it really has passages, and nothing else
// otherwise. Roots start collapsed for large books.

function asList(value) {
  if (Array.isArray(value)) return value.filter((v) => v !== null && v !== undefined && v !== '');
  if (value === null || value === undefined || value === '') return [];
  return [value];
}

function asText(value) {
  return typeof value === 'string' ? value.trim() : '';
}

function sheetLabel(start, end) {
  const hasStart = start !== undefined && start !== null && start !== '';
  const hasEnd = end !== undefined && end !== null && end !== '';
  if (hasStart && hasEnd && String(start) !== String(end)) return `sheets ${start}-${end}`;
  if (hasStart) return `sheet ${start}`;
  if (hasEnd) return `sheet ${end}`;
  return '';
}

function PassageRow({ passage }) {
  const book = asText(passage.book_title) || asText(passage.book_id);
  const sheets = sheetLabel(passage.sheet_start, passage.sheet_end);
  const printed = asText(passage.printed_label);
  return (
    <div className="flex flex-wrap items-center gap-1.5 text-[10px] text-[var(--muted-foreground)]">
      {book && <span className="font-semibold text-[var(--text)]">{book}</span>}
      {passage.book_id && passage.book_title && <span className="opacity-70">({passage.book_id})</span>}
      {sheets && <span>{sheets}</span>}
      {printed && <span className="badge text-[9px]">{printed}</span>}
    </div>
  );
}

function NodeRow({ node, depth, isExpanded, onToggle, onSelectNode }) {
  const key = String(node.id);
  const expanded = isExpanded(key);
  const children = Array.isArray(node.children) ? node.children.filter((c) => c && typeof c === 'object') : [];
  const childCount = Number.isFinite(Number(node.child_count)) ? Number(node.child_count) : children.length;
  const passages = Array.isArray(node.passages) ? node.passages.filter((p) => p && typeof p === 'object') : [];
  const units = Array.isArray(node.coverage_units) ? node.coverage_units.filter((u) => u && typeof u === 'object') : [];
  const title = asText(node.title) || asText(node.id) || 'Untitled node';

  return (
    <li>
      <button
        type="button"
        className="flex w-full items-center gap-1.5 rounded px-1.5 py-1 text-left text-xs text-[var(--text)] hover:bg-[var(--surface-2)] focus:outline-none focus-visible:ring-1 focus-visible:ring-[var(--accent,var(--text))]"
        style={{ paddingLeft: `${6 + depth * 14}px` }}
        aria-expanded={expanded}
        aria-label={`${title}${childCount > 0 ? `, ${childCount} children` : ''}`}
        onClick={() => {
          onToggle(key);
          if (onSelectNode) onSelectNode(node);
        }}
      >
        <span aria-hidden="true" className="w-2.5 flex-shrink-0 text-[10px] text-[var(--muted-foreground)]">
          {expanded ? 'v' : '>'}
        </span>
        <span className="min-w-0 flex-1 break-words font-medium">{title}</span>
        {childCount > 0 && (
          <span className="badge flex-shrink-0 text-[9px]">{childCount} children</span>
        )}
        {passages.length > 0 && <span className="badge flex-shrink-0 text-[9px]">source</span>}
        {units.length > 0 && <span className="badge flex-shrink-0 text-[9px]">{units.length} units</span>}
        {node.ca_applicable === true && <span className="badge badge-accent flex-shrink-0 text-[9px]">CA</span>}
        {!childCount && !passages.length && !units.length && (
          <span className="flex-shrink-0 text-[9px] text-[var(--muted-foreground)]">leaf</span>
        )}
      </button>

      {expanded && (
        <div style={{ paddingLeft: `${20 + depth * 14}px` }} className="pr-1.5">
          {passages.length > 0 && (
            <div className="my-1 space-y-1 rounded border border-[var(--border)] bg-[var(--surface)] px-2 py-1.5">
              {passages.map((passage, idx) => (
                <PassageRow key={idx} passage={passage} />
              ))}
            </div>
          )}

          {units.length > 0 && (
            <div className="my-1 flex flex-wrap items-center gap-1 text-[10px] text-[var(--muted-foreground)]">
              <span className="font-semibold">Units:</span>
              {units.map((unit, idx) => {
                const label = asText(unit.topic) || asText(unit.unit_id) || `unit ${idx + 1}`;
                const status = String(unit.status || '').toUpperCase();
                const tone = status === 'COVERED' ? 'badge-ok' : status === 'GAP' ? 'badge-danger' : 'badge-warn';
                return (
                  <span key={unit.unit_id || idx} className={`badge ${tone} text-[9px]`}>
                    {label} {status}
                  </span>
                );
              })}
            </div>
          )}

          {children.length > 0 && (
            <ul className="space-y-0.5" aria-label={`Children of ${title}`}>
              {children.map((child) => (
                <NodeRow
                  key={String(child.id)}
                  node={child}
                  depth={depth + 1}
                  isExpanded={isExpanded}
                  onToggle={onToggle}
                  onSelectNode={onSelectNode}
                />
              ))}
            </ul>
          )}
        </div>
      )}
    </li>
  );
}

function countNodes(list) {
  let total = 0;
  for (const node of list) {
    if (!node || typeof node !== 'object') continue;
    total += 1;
    if (Array.isArray(node.children)) total += countNodes(node.children);
  }
  return total;
}

export default function TocSourceTree({ tree = [], onSelectNode = null }) {
  const nodes = Array.isArray(tree) ? tree.filter((n) => n && typeof n === 'object') : [];
  // Large books start fully collapsed; small ones start expanded. Overrides
  // are kept separately so the default can follow late-arriving data.
  const defaultExpanded = countNodes(nodes) <= 30;
  const [overrides, setOverrides] = useState({});

  const isExpanded = (key) => (overrides[key] !== undefined ? overrides[key] : defaultExpanded);

  const onToggle = (key) => {
    setOverrides((prev) => ({ ...prev, [key]: !(prev[key] !== undefined ? prev[key] : defaultExpanded) }));
  };

  if (nodes.length === 0) {
    return (
      <p className="text-[11px] text-[var(--muted-foreground)]">
        No TOC nodes were returned for this book.
      </p>
    );
  }

  return (
    <div className="text-xs" aria-label="TOC source tree">
      <ul className="space-y-0.5">
        {nodes.map((node) => (
          <NodeRow
            key={String(node.id)}
            node={node}
            depth={0}
            isExpanded={isExpanded}
            onToggle={onToggle}
            onSelectNode={onSelectNode}
          />
        ))}
      </ul>
    </div>
  );
}
