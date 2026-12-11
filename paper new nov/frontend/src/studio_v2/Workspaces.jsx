import React from 'react';
import { BookOpen, FileCheck2, FileText, PenTool, ShieldCheck, Layers } from 'lucide-react';
import { DESK, cardStyle, tiny } from './theme.js';
import SubstepPipelineTrack from './SubstepPipelineTrack.jsx';
import StepReportBar from './StepReportBar.jsx';
import SuggestionCards from './SuggestionCards.jsx';

export const WORKSPACES = [
  { id: 'intake', label: '1 Intake and sources', icon: BookOpen, step: 'step0' },
  { id: 'toc', label: '2 Story and TOC', icon: Layers, step: 'step1' },
  { id: 'evidence', label: '3 Evidence and placement', icon: FileText, step: 'step2' },
  { id: 'studio', label: '4 Teaching studio', icon: PenTool, step: 'step3' },
  { id: 'proof', label: '5 Book and proof', icon: FileCheck2, step: 'step4' },
  { id: 'release', label: '6 Release gate', icon: ShieldCheck, step: 'step5' },
];

const EMPTY_HINT = 'No data from the API yet. Start a job or open a subject to fill this workspace.';

/**
 * One workspace page. Content is read from the seed payload; a missing field
 * shows a clear empty state instead of invented teaching material.
 */
export default function Workspaces({
  workspaceId = 'studio',
  seed = {},
  suggestions = [],
  substeps = [],
  reports = {},
  onApproveSuggestion,
  onRejectSuggestion,
  onOpenReport,
}) {
  const meta = WORKSPACES.find((item) => item.id === workspaceId) || WORKSPACES[0];
  const chapters = Array.isArray(seed.chapters) ? seed.chapters : [];
  const activeChapter = seed.activeChapter || chapters[0] || null;
  const assets = Array.isArray(seed.assets) ? seed.assets : [];

  return (
    <div style={{ display: 'grid', gap: 12 }}>
      <section style={cardStyle} aria-label={meta.label}>
        <p style={{ ...tiny, margin: 0, textTransform: 'uppercase', letterSpacing: '0.08em' }}>Workspace</p>
        <h2 style={{ margin: '2px 0 0', fontSize: 20 }}>{meta.label}</h2>
        <p style={{ ...tiny, margin: '4px 0 0' }}>
          {seed.subject ? `Subject: ${seed.subject}` : 'No subject selected'} |
          {' '}is_accepted_toc: {String(Boolean(seed.is_accepted_toc))}
        </p>
        <SubstepPipelineTrack substeps={substeps} />
        <div style={{ marginTop: 10 }}>
          <StepReportBar reports={reports} onOpen={onOpenReport} />
        </div>
      </section>

      {workspaceId === 'studio' ? (
        <StudioCanvas chapter={activeChapter} assets={assets} xray={seed.xray} />
      ) : (
        <section style={cardStyle} aria-label="Workspace content">
          <h3 style={{ margin: 0, fontSize: 14 }}>Overview</h3>
          {chapters.length === 0 ? (
            <p style={{ ...tiny, margin: '8px 0 0' }}>{EMPTY_HINT}</p>
          ) : (
            <ul style={{ margin: '8px 0 0', paddingLeft: 18 }}>
              {chapters.map((chapter) => (
                <li key={chapter.id || chapter.title} style={{ fontSize: 13, marginBottom: 4 }}>
                  <strong>{chapter.title}</strong>
                  {chapter.state ? ` | ${chapter.state}` : ''}
                </li>
              ))}
            </ul>
          )}
        </section>
      )}

      {workspaceId === 'release' && (
        <section style={cardStyle} aria-label="Asset provenance">
          <h3 style={{ margin: 0, fontSize: 14 }}>Asset provenance</h3>
          {assets.length === 0 ? (
            <p style={{ ...tiny, margin: '8px 0 0' }}>{EMPTY_HINT}</p>
          ) : (
            <ul style={{ margin: '8px 0 0', paddingLeft: 18 }}>
              {assets.map((asset) => (
                <li key={asset.asset_id || asset.name} style={{ fontSize: 12, marginBottom: 6 }}>
                  <strong>{asset.name || asset.asset_id}</strong>
                  <span style={{ ...tiny, display: 'block' }}>
                    sha256: {asset.sha256 || 'missing'} | license_verified: {String(Boolean(asset.license_verified))} | {asset.license || 'license missing'}
                  </span>
                </li>
              ))}
            </ul>
          )}
        </section>
      )}

      <SuggestionCards
        suggestions={suggestions}
        step={meta.step}
        onApprove={onApproveSuggestion}
        onReject={onRejectSuggestion}
      />
    </div>
  );
}

function StudioCanvas({ chapter, assets, xray }) {
  const paragraphs = Array.isArray(chapter?.paragraphs) ? chapter.paragraphs : [];
  return (
    <section style={cardStyle} aria-label="Teaching studio canvas">
      <header style={{ display: 'flex', justifyContent: 'space-between', gap: 8, flexWrap: 'wrap' }}>
        <h3 style={{ margin: 0, fontSize: 14 }}>{chapter?.title || 'No chapter open'}</h3>
        <span style={tiny}>{paragraphs.length} paragraphs | {assets.length} assets</span>
      </header>
      {paragraphs.length === 0 ? (
        <p style={{ ...tiny, margin: '8px 0 0' }}>{EMPTY_HINT}</p>
      ) : (
        <div style={{ marginTop: 8 }}>
          {paragraphs.map((paragraph, index) => (
            <p
              key={paragraph.id || index}
              data-source-page={paragraph.source?.page || ''}
              data-source-book={paragraph.source?.book_id || ''}
              style={{
                fontSize: 13,
                lineHeight: 1.6,
                margin: '0 0 10px',
                background: xray && paragraph.source ? '#FFF3C4' : 'transparent',
                outline: xray && paragraph.source ? `1px dashed ${DESK.accent2}` : 'none',
                padding: xray ? '2px 4px' : 0,
                borderRadius: 4,
              }}
              title={paragraph.source ? `Source: ${paragraph.source.book_id} page ${paragraph.source.page}` : 'No source locator'}
            >
              {paragraph.text}
            </p>
          ))}
        </div>
      )}
    </section>
  );
}
