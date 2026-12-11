import React, { useMemo, useState } from 'react';

/*
 * ChoroplethTimelineMap - hydration host for the data_bound_map tier.
 *
 * Contract: a visual-showcase block may embed its machine spec as
 *   <script type="application/json" class="visual-showcase-spec">...</script>
 * alongside a fully static figure (inline SVG, a .sr-only text twin, and a
 * <figcaption class="svg-story">). This component is progressive enhancement
 * only: the static figure markup passed as children (or the static SVG in
 * the spec) is rendered first and kept intact. When frames exist, a year
 * scrubber is added on top. Controls carry .no-print / aria-hidden print
 * handling, and @media print rules in index.css hide the interactive layer
 * and show only the static layer, so print and zero-JS reading are unchanged.
 *
 * Spec shape (all fields optional except frames/years for the scrubber):
 *   {
 *     tier: "data_bound_map",
 *     title?: string,
 *     caption?: string,
 *     text_twin?: string,          // .sr-only equivalent, per all frames
 *     static_svg?: string,         // optional static SVG markup fallback
 *     frames|years|timeline|periods: [
 *       {
 *         year?: number|string, label?: string,
 *         regions|districts|units: [
 *           { id?, name, path? (svg d), value?|count?|fill? }
 *         ]
 *       }
 *     ]
 *   }
 *
 * Geometry is never invented: region paths come from the spec verbatim.
 * When a frame carries counts but no paths, regions render as a labelled
 * tile grid (a schematic tile layout, not a claim about geography).
 */

export function parseVisualShowcaseSpec(raw) {
  if (!raw) return null;
  if (typeof raw === 'object') return raw;
  if (typeof raw !== 'string') return null;
  try {
    const parsed = JSON.parse(raw);
    return parsed && typeof parsed === 'object' ? parsed : null;
  } catch {
    return null;
  }
}

function frameList(spec) {
  if (!spec || typeof spec !== 'object') return [];
  const raw = spec.frames || spec.years || spec.timeline || spec.periods || [];
  if (!Array.isArray(raw)) return [];
  return raw
    .map((f, i) => {
      if (!f || typeof f !== 'object') return null;
      const regionsRaw = f.regions || f.districts || f.units || f.entries || [];
      const regions = (Array.isArray(regionsRaw) ? regionsRaw : []).map((r, j) => {
        if (!r || typeof r !== 'object') return null;
        return {
          id: String(r.id || r.name || `region-${j}`),
          name: String(r.name || r.id || `Region ${j + 1}`),
          path: typeof r.path === 'string' ? r.path : (typeof r.d === 'string' ? r.d : ''),
          value: r.value ?? r.count ?? r.district_count ?? null,
          fill: typeof r.fill === 'string' ? r.fill : '',
        };
      }).filter(Boolean);
      return {
        key: `${f.year ?? f.label ?? i}`,
        year: f.year ?? f.label ?? i + 1,
        label: String(f.label || f.year || `Frame ${i + 1}`),
        regions,
        note: typeof f.note === 'string' ? f.note : '',
      };
    })
    .filter(Boolean);
}

function frameTextTwin(frame) {
  if (!frame) return '';
  const parts = frame.regions.map((r) => (
    r.value !== null && r.value !== undefined && r.value !== ''
      ? `${r.name}: ${r.value}`
      : r.name
  ));
  const head = frame.note ? `${frame.label}. ${frame.note}` : `${frame.label}`;
  return parts.length ? `${head}. Regions: ${parts.join('; ')}.` : head;
}

function FrameSvg({ frame, title }) {
  const withPaths = frame.regions.filter((r) => r.path);
  if (withPaths.length) {
    return (
      <svg viewBox="0 0 640 360" role="img" aria-label={title || frame.label} style={{ width: '100%', height: 'auto', display: 'block' }}>
        <title>{title ? `${title} - ${frame.label}` : frame.label}</title>
      <desc>{frameTextTwin(frame)}</desc>
        <desc>{frameTextTwin(frame)}</desc>
        {withPaths.map((r) => (
          <path
            key={r.id}
            d={r.path}
            fill={r.fill || 'var(--accent, #8884d8)'}
            fillOpacity="0.55"
            stroke="var(--border, #999)"
            strokeWidth="1.2"
          >
            <title>{r.name}{r.value !== null && r.value !== undefined && r.value !== '' ? `: ${r.value}` : ''}</title>
          </path>
        ))}
      </svg>
    );
  }
  // No geometry in the spec: labelled tile grid only (schematic, not geographic).
  const cols = Math.max(1, Math.ceil(Math.sqrt(frame.regions.length || 1)));
  const cell = 86;
  const rows = Math.max(1, Math.ceil((frame.regions.length || 1) / cols));
  return (
    <svg
      viewBox={`0 0 ${cols * cell} ${rows * cell}`}
      role="img"
      aria-label={title ? `${title} - ${frame.label} (schematic tile layout)` : frame.label}
      style={{ width: '100%', height: 'auto', display: 'block' }}
    >
      <title>{title ? `${title} - ${frame.label}` : frame.label}</title>
      <desc>{frameTextTwin(frame)}</desc>
      {frame.regions.map((r, i) => {
        const x = (i % cols) * cell;
        const y = Math.floor(i / cols) * cell;
        return (
          <g key={r.id}>
            <rect x={x + 3} y={y + 3} width={cell - 6} height={cell - 6} rx={6}
              fill={r.fill || 'var(--surface-2, #eee)'} stroke="var(--border, #999)" strokeWidth="1.2" />
            <text x={x + cell / 2} y={y + cell / 2 - 4} textAnchor="middle" fontSize="11" fill="var(--text, #222)">
              {r.name}
            </text>
            {r.value !== null && r.value !== undefined && r.value !== '' ? (
              <text x={x + cell / 2} y={y + cell / 2 + 14} textAnchor="middle" fontSize="11" fontWeight="700" fill="var(--text, #222)">
                {r.value}
              </text>
            ) : null}
          </g>
        );
      })}
    </svg>
  );
}

export default function ChoroplethTimelineMap({ spec: specProp, specText, children, title, caption }) {
  const spec = useMemo(() => parseVisualShowcaseSpec(specText) || specProp || null, [specProp, specText]);
  const frames = useMemo(() => frameList(spec), [spec]);
  const [index, setIndex] = useState(0);

  const heading = title || spec?.title || '';
  const figcaptionText = caption || spec?.caption || spec?.story || '';
  const staticSvg = spec?.static_svg || spec?.staticSvg || spec?.svg || '';
  const hasStaticChildren = Boolean(children);
  const activeFrame = frames.length ? frames[Math.min(index, frames.length - 1)] : null;
  const defaultFrame = frames.length ? frames[frames.length - 1] : null;

  const allFramesTwin = frames.map(frameTextTwin).filter(Boolean).join(' ');
  const twinText = spec?.text_twin || spec?.sr_only || spec?.textTwin || allFramesTwin || (activeFrame ? frameTextTwin(activeFrame) : '');

  return (
    <figure
      className="visual-showcase visual-showcase--data-bound-map"
      data-tier="data_bound_map"
      data-visual-showcase="data_bound_map"
    >
      {heading ? (
        <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 8 }}>{heading}</div>
      ) : null}

      {/* Static layer: always rendered, uses no JS state, shown in print. */}
      <div className="visual-showcase__static">
        {hasStaticChildren ? children : (staticSvg ? (
          <div dangerouslySetInnerHTML={{ __html: staticSvg }} />
        ) : (defaultFrame ? (
          <FrameSvg frame={defaultFrame} title={heading} />
        ) : (
          <div className="muted" style={{ fontSize: 12 }}>No map frame data supplied (data_bound_map spec not available).</div>
        )))}
      </div>

      {/* Interactive layer: enhancement only, hidden entirely in print. */}
      {frames.length > 0 && (
        <div className="visual-showcase__interactive">
          <div className="visual-showcase__controls no-print">
            <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap', margin: '10px 0 6px' }}>
              <button
                type="button"
                className="btn"
                style={{ padding: '3px 9px', fontSize: 12 }}
                onClick={() => setIndex((i) => Math.max(0, i - 1))}
                disabled={index === 0}
                aria-label="Previous year"
              >
                Prev
              </button>
              <input
                type="range"
                className="visual-showcase__scrubber"
                min={0}
                max={frames.length - 1}
                step={1}
                value={Math.min(index, frames.length - 1)}
                onChange={(e) => setIndex(Number(e.target.value))}
                aria-label="Year scrubber"
                aria-valuetext={activeFrame ? activeFrame.label : ''}
                style={{ flex: 1, minWidth: 140 }}
              />
              <button
                type="button"
                className="btn"
                style={{ padding: '3px 9px', fontSize: 12 }}
                onClick={() => setIndex((i) => Math.min(frames.length - 1, i + 1))}
                disabled={index >= frames.length - 1}
                aria-label="Next year"
              >
                Next
              </button>
              <span className="badge badge-accent" aria-live="polite">{activeFrame ? activeFrame.label : ''}</span>
            </div>
            <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }} role="group" aria-label="Map years">
              {frames.map((f, i) => (
                <button
                  key={f.key}
                  type="button"
                  className={`btn ${i === index ? 'btn-primary' : ''}`}
                  style={{ padding: '2px 8px', fontSize: 11 }}
                  onClick={() => setIndex(i)}
                  aria-pressed={i === index}
                >
                  {f.label}
                </button>
              ))}
            </div>
          </div>
          <FrameSvg frame={activeFrame} title={heading} />
          {activeFrame && activeFrame.regions.length > 0 && (
            <div className="muted" style={{ fontSize: 12, marginTop: 6 }}>
              {activeFrame.label}: {activeFrame.regions.length} region(s)
              {activeFrame.note ? ` - ${activeFrame.note}` : ''}
            </div>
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
