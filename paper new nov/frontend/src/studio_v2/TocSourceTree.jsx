import React, { useMemo, useState } from 'react';

// Nested TOC tree with source evidence. Nodes are grouped by `level` (1 is a
// root; a deeper level nests under the nearest previous node with a smaller
// level). Rendering is deliberately sparse: a node only ever shows a children
// count when it really has children, source details when it really has links,
// and nothing else otherwise. Roots start collapsed for large books.

function asList(value) {
  if (Array.isArray(value)) return value.filter((v) => v !== null && v !== undefined && v !== '');
  if (value === null || value === undefined || value === '') return [];
  return [value];
}

function asText(value) {
  return typeof value === 'string' ? value.trim() : '';
}

function hasSource(node) {
  return (
    asText(node.book_title).length > 0 ||
    asText(node.book_id).length > 0 ||
    node.sheet_start !== undefined ||
    node.sheet_end !== undefined ||
    Array.isArray(node.line_range) ||
    asList(node.source_headings).length > 0 ||
    asText(node.evidence_excerpt).length > 0
  );
}

function buildTree(tocNodes) {
  const entries = [];
  const list = Array.isArray(tocNodes) ? tocNodes : [];
  list.forEach((node, idx) => {
    if (!node || typeof node !== 'object') return;
    const level = Number.isFinite(Number(node.level)) && Number(node.level) >= 1 ? Number(node.level) : 1;
    entries.push({
      key: node.id !== undefined && node.id !== null ? `id:${node.id}` : `idx:${idx}`,
      level,
      node,
      children: [],
    });
  });
  const roots = [];
  const stack = [];
  for (const entry of entries) {
    while (stack.length && stack[stack.length - 1].level >= entry.level) stack.pop();
    if (stack.length) stack[stack.length - 1].children.push(entry);
    else roots.push(entry);
  }
  return roots;
}

function sheetLabel(node) {
  const start = node.sheet_start;
  const end = node.sheet_end;
  const hasStart = start !== undefined && start !== null && start !== '';
  const hasEnd = end !== undefined && end !== null && end !== '';
  if (hasStart && hasEnd && String(start) !== String(end)) return `sheets ${start}-${end}`;
  if (hasStart) return `sheet ${start}`;
  if (hasEnd) return `sheet ${end}`;
  return '';
}

function lineLabel(node) {
  const range = node.line_range;
  if (!Array.isArray(range) || range.length === 0) return '';
  const start = range[0];
  const end = range.length > 1 ? range[1] : range[0];
  if (start === undefined || start === null) return '';
  if (end === undefined || end === null || String(end) === String(start)) return `line ${start}`;
  return `lines ${start}-${end}`;
}

function NodeRow({ entry, depth, unitsById, isExpanded, onToggle, onSelectNode }) {
  const node = entry.node;
  const expanded = isExpanded(entry.key);
  const childCount = entry.children.length;
  const source = hasSource(node);
  const unitIds = asList(node.unit_ids);
  const unitTitles = unitIds.map((id) => unitsById.get(String(id)) || String(id));
  const headings = asList(node.source_headings).map((h) => (typeof h === 'string' ? h : String(h)));
  const bookLabel = asText(node.book_title) || asText(node.book_id);
  const sheets = sheetLabel(node);
  const lines = lineLabel(node);
  const excerpt = asText(node.evidence_excerpt);
  const title = asText(node.title) || asText(node.id) || 'Untitled node';

  return (
    <li>
      <button
        type="button"
        className="flex w-full items-center gap-1.5 rounded px-1.5 py-1 text-left text-xs text-[var(--text)] hover:bg-[var(--surface-2)] focus:outline-none focus-visible:ring-1 focus-visible:ring-[var(--accent,var(--text))]"
        style={{ paddingLeft: `${6 + depth * 14}px` }}
        aria-expanded={expanded}
        aria-label={`${title}${childCount ? `, ${childCount} children` : ''}`}
        onClick={() => {
          onToggle(entry.key);
          if (onSelectNode) onSelectNode(node);
        }}
      >
        <span aria-hidden="true" className="w-2.5 flex-shrink-0 text-[10px] text-[var(--muted-foreground)]">
          {expanded ? 'v' : '>'}
        </span>
        <span className="min-w-0 flex-1 truncate font-medium">{title}</span>
        {childCount > 0 && (
          <span className="badge flex-shrink-0 text-[9px]">{childCount} children</span>
        )}
        {source && <span className="badge flex-shrink-0 text-[9px]">source</span>}
        {!childCount && !source && (
          <span className="flex-shrink-0 text-[9px] text-[var(--muted-foreground)]">leaf</span>
        )}
      </button>

      {expanded && (
        <div style={{ paddingLeft: `${20 + depth * 14}px` }} className="pr-1.5">
          {(bookLabel || sheets || lines || headings.length > 0 || node.ca_applicable === true) && (
            <div className="my-1 space-y-1 rounded border border-[var(--border)] bg-[var(--surface)] px-2 py-1.5 text-[11px]">
              {bookLabel && (
                <div className="text-[var(--muted-foreground)]">
                  <span className="font-semibold text-[var(--text)]">{bookLabel}</span>
                  {node.book_id && node.book_title && (
                    <span className="ml-1 opacity-70">({node.book_id})</span>
                  )}
                </div>
              )}
              {(sheets || lines) && (
                <div className="flex flex-wrap gap-1.5 text-[10px] text-[var(--muted-foreground)]">
                  {sheets && <span>{sheets}</span>}
                  {lines && <span>| {lines}</span>}
                </div>
              )}
              {headings.length > 0 && (
                <div className="flex flex-wrap gap-1">
                  {headings.map((heading, idx) => (
                    <span key={idx} className="badge text-[9px]">{heading}</span>
                  ))}
                </div>
              )}
              {node.ca_applicable === true && <span className="badge badge-accent text-[9px]">CA Applicable</span>}
            </div>
          )}

          {excerpt && (
            <blockquote className="my-1 border-l-2 border-[var(--border)] bg-[var(--muted-bg)] px-2 py-1 text-[11px] italic leading-snug text-[var(--muted-foreground)]">
              {excerpt}
            </blockquote>
          )}

          {unitTitles.length > 0 && (
            <div className="my-1 flex flex-wrap items-center gap-1 text-[10px] text-[var(--muted-foreground)]">
              <span className="font-semibold">Units:</span>
              {unitTitles.map((name, idx) => (
                <span key={idx} className="badge badge-ok text-[9px]">{name}</span>
              ))}
            </div>
          )}

          {childCount > 0 && (
            <ul className="space-y-0.5" aria-label={`Children of ${title}`}>
              {entry.children.map((child) => (
                <NodeRow
                  key={child.key}
                  entry={child}
                  depth={depth + 1}
                  unitsById={unitsById}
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

export default function TocSourceTree({ tocNodes = [], units = [], onSelectNode = null }) {
  const nodes = Array.isArray(tocNodes) ? tocNodes : [];
  // Large books start fully collapsed; small ones start expanded. Overrides
  // are kept separately so the default can follow late-arriving data.
  const defaultExpanded = nodes.length <= 30;
  const [overrides, setOverrides] = useState({});

  const roots = useMemo(() => buildTree(nodes), [nodes]);

  const unitsById = useMemo(() => {
    const map = new Map();
    for (const unit of Array.isArray(units) ? units : []) {
      if (!unit || typeof unit !== 'object') continue;
      if (unit.unit_id !== undefined && unit.unit_id !== null) {
        map.set(String(unit.unit_id), asText(unit.title) || String(unit.unit_id));
      }
    }
    return map;
  }, [units]);

  const isExpanded = (key) => (overrides[key] !== undefined ? overrides[key] : defaultExpanded);

  const onToggle = (key) => {
    setOverrides((prev) => ({ ...prev, [key]: !(prev[key] !== undefined ? prev[key] : defaultExpanded) }));
  };

  if (roots.length === 0) {
    return (
      <p className="text-[11px] text-[var(--muted-foreground)]">
        No TOC nodes were returned for this book.
      </p>
    );
  }

  return (
    <div className="text-xs" aria-label="TOC source tree">
      <ul className="space-y-0.5">
        {roots.map((entry) => (
          <NodeRow
            key={entry.key}
            entry={entry}
            depth={0}
            unitsById={unitsById}
            isExpanded={isExpanded}
            onToggle={onToggle}
            onSelectNode={onSelectNode}
          />
        ))}
      </ul>
    </div>
  );
}
