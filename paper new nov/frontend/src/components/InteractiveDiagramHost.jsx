import React, { useMemo, useState } from 'react';
import { parseVisualShowcaseSpec } from './ChoroplethTimelineMap.jsx';

/*
 * InteractiveDiagramHost - hydration host for the interactive_spec tier.
 *
 * Same progressive-enhancement contract as ChoroplethTimelineMap: the
 * static figure passed as children (or the static SVG in the spec) renders
 * first and stays intact; the step-through diagram is an enhancement layer
 * hidden in print via .visual-showcase__interactive / .no-print rules.
 * The .sr-only text twin and <figcaption class="svg-story"> are always in
 * the DOM so screen readers and print keep the full meaning with zero JS.
 *
 * Spec shape (all fields optional except steps for the walkthrough):
 *   {
 *     tier: "interactive_spec",
 *     title?: string,
 *     caption?: string,
 *     text_twin?: string,
 *     static_svg?: string,
 *     nodes?: [{ id, label|title, x?, y?, note? }],
 *     edges?: [{ from|source, to|target, label? }],
 *     steps?: [{ id?, title|label, body|text|note?, highlight? (node ids) }]
 *   }
 *
 * Layout is computed deterministically from node order when x/y are absent;
 * no external graph layout engine and no invented relationships - edges are
 * drawn exactly as listed in the spec.
 */

function normaliseSpec(spec) {
  if (!spec || typeof spec !== 'object') return null;
  const nodesRaw = Array.isArray(spec.nodes) ? spec.nodes : [];
  const nodes = nodesRaw.map((n, i) => {
    if (!n || typeof n !== 'object') return null;
    return {
      id: String(n.id || `node-${i + 1}`),
      label: String(n.label || n.title || n.name || `Node ${i + 1}`),
      x: typeof n.x === 'number' ? n.x : null,
      y: typeof n.y === 'number' ? n.y : null,
      note: typeof n.note === 'string' ? n.note : '',
    };
  }).filter(Boolean);
  const edgesRaw = Array.isArray(spec.edges) ? spec.edges : [];
  const edges = edgesRaw.map((e) => {
    if (!e || typeof e !== 'object') return null;
    const from = String(e.from || e.source || '');
    const to = String(e.to || e.target || '');
    if (!from || !to) return null;
    return { from, to, label: typeof e.label === 'string' ? e.label : '' };
  }).filter(Boolean);
  const stepsRaw = Array.isArray(spec.steps) ? spec.steps : [];
  const steps = stepsRaw.map((s, i) => {
    if (!s || typeof s !== 'object') return null;
    return {
      id: String(s.id || `step-${i + 1}`),
      title: String(s.title || s.label || `Step ${i + 1}`),
      body: String(s.body || s.text || s.note || s.description || ''),
      highlight: Array.isArray(s.highlight) ? s.highlight.map(String) : (s.highlight ? [String(s.highlight)] : []),
    };
  }).filter(Boolean);
  return { nodes, edges, steps };
}

function laidOutNodes(nodes) {
  if (!nodes.length) return nodes;
  const hasCoords = nodes.every((n) => n.x !== null && n.y !== null);
  if (hasCoords) return nodes;
  const cols = Math.max(1, Math.ceil(Math.sqrt(nodes.length)));
  const cellW = 150;
  const cellH = 70;
  return nodes.map((n, i) => ({
    ...n,
    x: (i % cols) * cellW + cellW / 2,
    y: Math.floor(i / cols) * cellH + cellH / 2,
  }));
}

function DiagramSvg({ spec, activeStep }) {
  const nodes = laidOutNodes(spec.nodes);
  const byId = {};
  for (const n of nodes) byId[n.id] = n;
  const width = nodes.reduce((m, n) => Math.max(m, n.x + 70), 320);
  const height = nodes.reduce((m, n) => Math.max(m, n.y + 36), 140);
  const highlighted = new Set(activeStep ? activeStep.highlight : []);
  const hasHighlight = highlighted.size > 0;
  return (
    <svg viewBox={`0 0 ${width} ${height}`} role="img" aria-label={activeStep ? activeStep.title : 'Interactive diagram'} style={{ width: '100%', height: 'auto', display: 'block' }}>
      <title>{activeStep ? activeStep.title : 'Interactive diagram'}</title>
      <desc>{twinFromSpec({ nodes: spec.nodes, edges: spec.edges, steps: spec.steps }, spec)}</desc>
      {spec.edges.map((e, i) => {
        const a = byId[e.from];
        const b = byId[e.to];
        if (!a || !b) return null;
        return (
          <g key={`edge-${i}`}>
            <line x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="var(--border, #999)" strokeWidth="1.4" />
            {e.label ? (
              <text x={(a.x + b.x) / 2} y={(a.y + b.y) / 2 - 4} textAnchor="middle" fontSize="10" fill="var(--muted, #666)">
                {e.label}
              </text>
            ) : null}
          </g>
        );
      })}
      {nodes.map((n) => {
        const active = !hasHighlight || highlighted.has(n.id);
        return (
          <g key={n.id} opacity={active ? 1 : 0.4}>
            <rect x={n.x - 62} y={n.y - 20} width={124} height={40} rx={8}
              fill={highlighted.has(n.id) ? 'var(--accent, #8884d8)' : 'var(--surface-2, #eee)'}
              fillOpacity={highlighted.has(n.id) ? 0.35 : 1}
              stroke="var(--border, #999)" strokeWidth="1.2" />
            <text x={n.x} y={n.y + 4} textAnchor="middle" fontSize="11" fontWeight="600" fill="var(--text, #222)">
              {n.label}
            </text>
          </g>
        );
      })}
    </svg>
  );
}

function twinFromSpec(norm, spec) {
  if (spec?.text_twin || spec?.sr_only) return String(spec.text_twin || spec.sr_only);
  const parts = [];
  if (norm.nodes.length) parts.push(`Nodes: ${norm.nodes.map((n) => n.label).join('; ')}.`);
  if (norm.edges.length) parts.push(`Connections: ${norm.edges.map((e) => `${e.from} to ${e.to}${e.label ? ` (${e.label})` : ''}`).join('; ')}.`);
  if (norm.steps.length) {
    parts.push(`Walkthrough: ${norm.steps.map((s) => `${s.title}${s.body ? ` - ${s.body}` : ''}`).join(' ')}`);
  }
  return parts.join(' ');
}

export default function InteractiveDiagramHost({ spec: specProp, specText, children, title, caption }) {
  const spec = useMemo(() => parseVisualShowcaseSpec(specText) || specProp || null, [specProp, specText]);
  const norm = useMemo(() => normaliseSpec(spec) || { nodes: [], edges: [], steps: [] }, [spec]);
  const [index, setIndex] = useState(0);

  const heading = title || spec?.title || '';
  const figcaptionText = caption || spec?.caption || spec?.story || '';
  const staticSvg = spec?.static_svg || spec?.staticSvg || spec?.svg || '';
  const hasStaticChildren = Boolean(children);
  const hasSteps = norm.steps.length > 0;
  const hasDiagram = norm.nodes.length > 0;
  const activeStep = hasSteps ? norm.steps[Math.min(index, norm.steps.length - 1)] : null;
  const twinText = twinFromSpec(norm, spec);

  return (
    <figure
      className="visual-showcase visual-showcase--interactive-spec"
      data-tier="interactive_spec"
      data-visual-showcase="interactive_spec"
    >
      {heading ? (
        <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 8 }}>{heading}</div>
      ) : null}

      {/* Static layer: always rendered, uses no JS state, shown in print. */}
      <div className="visual-showcase__static">
        {hasStaticChildren ? children : (staticSvg ? (
          <div dangerouslySetInnerHTML={{ __html: staticSvg }} />
        ) : (hasDiagram ? (
          <DiagramSvg spec={norm} activeStep={null} />
        ) : (
          <div className="muted" style={{ fontSize: 12 }}>No diagram data supplied (interactive_spec spec not available).</div>
        )))}
      </div>

      {/* Interactive layer: step-through enhancement, hidden entirely in print. */}
      {(hasSteps || hasDiagram) && (
        <div className="visual-showcase__interactive">
          {hasDiagram && <DiagramSvg spec={norm} activeStep={activeStep} />}
          {hasSteps && (
            <>
              <div className="visual-showcase__controls no-print">
                <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap', margin: '10px 0 6px' }}>
                  <button
                    type="button"
                    className="btn"
                    style={{ padding: '3px 9px', fontSize: 12 }}
                    onClick={() => setIndex((i) => Math.max(0, i - 1))}
                    disabled={index === 0}
                    aria-label="Previous step"
                  >
                    Prev
                  </button>
                  <span aria-live="polite" style={{ fontWeight: 600, fontSize: 13 }}>
                    Step {Math.min(index + 1, norm.steps.length)} of {norm.steps.length}: {activeStep ? activeStep.title : ''}
                  </span>
                  <button
                    type="button"
                    className="btn"
                    style={{ padding: '3px 9px', fontSize: 12 }}
                    onClick={() => setIndex((i) => Math.min(norm.steps.length - 1, i + 1))}
                    disabled={index >= norm.steps.length - 1}
                    aria-label="Next step"
                  >
                    Next
                  </button>
                </div>
                <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }} role="group" aria-label="Diagram steps">
                  {norm.steps.map((s, i) => (
                    <button
                      key={s.id}
                      type="button"
                      className={`btn ${i === index ? 'btn-primary' : ''}`}
                      style={{ padding: '2px 8px', fontSize: 11 }}
                      onClick={() => setIndex(i)}
                      aria-pressed={i === index}
                    >
                      {i + 1}. {s.title}
                    </button>
                  ))}
                </div>
              </div>
              {activeStep && activeStep.body ? (
                <div className="card-2 visual-showcase__step-body" style={{ padding: 10, fontSize: 13, marginTop: 8 }}>
                  {activeStep.body}
                </div>
              ) : null}
            </>
          )}
        </div>
      )}

      {/* Screen-reader text twin: present in the DOM regardless of JS/print. */}
      {twinText ? (
        <div className="sr-only">{twinText}</div>
      ) : null}

      {figcaptionText ? (
        <figcaption className="svg-story">{figcaptionText}</figcaption>
      ) : null}
    </figure>
  );
}
