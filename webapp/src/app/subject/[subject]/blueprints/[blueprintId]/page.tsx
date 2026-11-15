'use client';

import { useParams } from 'next/navigation';
import Link from 'next/link';
import { 
  ChevronLeft, 
  FileText, 
  Edit, 
  Download,
  Copy,
  CheckCircle2,
  Clock,
  AlertTriangle,
  FileCode,
  Image,
  MessageSquare,
  Zap,
  Plus,
  Minus,
  ArrowUp,
  ArrowDown,
  GripVertical,
  ChevronRight,
  ChevronDown,
  Eye,
  Search,
  Filter,
  Layers,
  GitBranch,
  Zap as ZapIcon
} from 'lucide-react';
import { useState } from 'react';
import { cn } from '@/lib/utils';
import { POLITY_CHAPTERS } from '@/lib/polityData';

interface BlueprintDetailProps {
  params: Promise<{ subject: string; blueprintId: string }>;
}

// Comprehensive hierarchical data structure
const BLUEPRINTS: Record<string, any> = {
  '01b': {
    id: '01b',
    chapterNumber: '01B',
    title: 'Parliamentary Control (1765-1853)',
    part: 'Constitutional History',
    partNumber: 1,
    status: 'in-progress',
    phase: 'P5',
    progress: 68,
    
    // Chapter-level coverage
    chapterCoverage: {
      totalTopics: 4,
      coveredTopics: 3,
      totalSubtopics: 12,
      coveredSubtopics: 8,
      totalSubAtomic: 45,
      coveredSubAtomic: 32,
      svgPlanned: 8,
      svgCompleted: 4,
      imagesPlanned: 12,
      imagesCompleted: 6,
      sourcesUsed: ['Laxmikanth Ch.1', 'D.D. Basu Ch.2', 'Spectrum Ch.3', 'NCERT XI Ch.5'],
      coverageGaps: ['MP-specific: Sagar territories', 'Charter Act 1833 Law Commission details']
    },
    
    // Topic-level breakdown (4 topics in this chapter)
    topics: [
      {
        id: '01b.t1',
        title: 'Regulating Act 1773',
        number: '01B.1',
        status: 'done',
        progress: 95,
        subtopics: [
          {
            id: '01b.1.1',
            title: 'Background: Bengal Famine & Dual Government Failure',
            type: 'event',
            status: 'done',
            progress: 100,
            stations: 6,
            coverage: {
              laxmikanth: { pages: '7-8', facts: 12, depth: 'deep' },
              ddBasu: { pages: '20-22', facts: 15, depth: 'deep' },
              spectrum: { pages: '48-50', facts: 10, depth: 'good' },
              ncert: { pages: '92-94', facts: 8, depth: 'basic' }
            },
            svgPlan: [
              { id: 'svg-01b-1-1', type: 'timeline', title: 'Dual Government Failure Timeline (1765-1772)', viewBox: '0 0 1200 400', status: 'done', description: 'Horizontal timeline showing 1765 Diwani → 1769 famine starts → 1770 peak deaths → 1772 parliamentary inquiry' },
              { id: 'svg-01b-1-2', type: 'swimlane', title: 'Power Dynamics: Company vs Nawab vs Parliament', viewBox: '0 0 1200 600', status: 'done', description: '3 lanes showing Company revenue collection, Nawab administration collapse, Parliament intervention' }
            ],
            imagePlan: [
              { id: 'img-01b-1-1', type: 'scene-plate', title: 'Bengal Famine 1770 - Starving peasants, Company warehouses full', prompt: 'Steel engraving style, 1770 Bengal countryside, emaciated peasants, Company warehouse with grain, British officials indifferent, 16:9, zero text', status: 'done' },
              { id: 'img-01b-1-2', type: 'comic-panel', title: 'Parliament Hearing 1772 - Witnesses testify on Company misrule', prompt: '1772 Westminster committee room, British MPs questioning witnesses, documents on table, 16:9', status: 'planned' }
            ],
            subAtomic: [
              { id: '01b.1.1.1', title: 'Diwani Grant 1765 - Revenue rights to Company', status: 'done', coverage: 'Lax: p.7, Basu: p.20, Spec: p.48' },
              { id: '01b.1.1.2', title: 'Dual Government Structure - Company revenue / Nawab admin', status: 'done', coverage: 'Lax: p.7, Basu: p.21' },
              { id: '01b.1.1.3', title: 'Bengal Famine 1770 - 10M deaths, causes', status: 'done', coverage: 'Lax: p.7, Spec: p.52' },
              { id: '01b.1.1.4', title: 'Company Revenue Collection During Famine - 1771 higher than 1768', status: 'done', coverage: 'Basu: p.22, Spec: p.53' },
              { id: '01b.1.1.5', title: 'Parliamentary Inquiry 1772 - Select Committee findings', status: 'done', coverage: 'Lax: p.8, Basu: p.22' },
              { id: '01b.1.1.6', title: 'Clive\'s Wealth & Parliamentary Outrage - £234,000 personal fortune', status: 'done', coverage: 'Basu: p.23, Spec: p.54' }
            ],
            svgPlanSummary: { total: 4, done: 2, planned: 2 },
            imagePlanSummary: { total: 3, done: 1, planned: 2 }
          },
          {
            id: '01b.1.2',
            title: 'Provisions: Governor-General, Supreme Court, Council',
            type: 'concept',
            status: 'done',
            progress: 100,
            stations: 6,
            coverage: {
              laxmikanth: { pages: '7-8', facts: 15, depth: 'deep' },
              ddBasu: { pages: '20-23', facts: 18, depth: 'deep' },
              spectrum: { pages: '48-50', facts: 12, depth: 'good' }
            },
            svgPlan: [
              { id: 'svg-01b-1-3', type: 'architecture', title: 'Regulating Act 1773 - Constitutional Architecture', viewBox: '0 0 1200 800', status: 'done', description: 'Hierarchical diagram: Parliament → Board of Control → GG Bengal → Council → Supreme Court → Presidencies' },
              { id: 'svg-01b-1-4', type: 'comparison', title: 'Pre vs Post 1773: Governance Structure Comparison', viewBox: '0 0 1000 600', status: 'done', description: 'Side-by-side matrix: Pre-1773 (Company autonomous) vs Post-1773 (Parliament control)' }
            ],
            imagePlan: [
              { id: 'img-01b-1-3', type: 'portrait', title: 'Warren Hastings - First Governor-General', prompt: '1773 Warren Hastings portrait, 18th century British official attire, Calcutta background, steel engraving style', status: 'done' },
              { id: 'img-01b-1-4', type: 'portrait', title: 'Sir Elijah Impey - First Chief Justice', prompt: '1774 Sir Elijah Impey in judicial robes, Supreme Court Calcutta setting, steel engraving', status: 'planned' }
            ],
            subAtomic: [
              { id: '01b.1.2.1', title: 'Governor-General of Bengal Created - Warren Hastings first', status: 'done', coverage: 'Lax: p.7, Basu: p.20' },
              { id: '01b.1.2.2', title: 'Supreme Court at Calcutta Established 1774', status: 'done', coverage: 'Lax: p.8, Basu: p.21' },
              { id: '01b.1.2.3', title: '4-Member Council - Philip Francis, Clavering, Monson, Barwell', status: 'done', coverage: 'Basu: p.21' },
              { id: '01b.1.2.4', title: 'Subordination of Bombay & Madras to Bengal', status: 'done', coverage: 'Lax: p.8, Basu: p.22' },
              { id: '01b.1.2.5', title: 'Private Trade & Gift Prohibition for Company Servants', status: 'done', coverage: 'Lax: p.8, Basu: p.22' },
              { id: '01b.1.2.6', title: 'Section 7 - Supreme Court Jurisdiction Details', status: 'done', coverage: 'Basu: p.22 (detailed)' }
            ],
            svgPlanSummary: { total: 3, done: 2, planned: 1 },
            imagePlanSummary: { total: 2, done: 1, planned: 1 }
          },
          {
            id: '01b.1.3',
            title: 'Defects: Jurisdiction Conflicts & Council Paralysis',
            type: 'analysis',
            status: 'done',
            progress: 90,
            stations: 6,
            coverage: {
              laxmikanth: { pages: '8-9', facts: 8, depth: 'basic' },
              ddBasu: { pages: '22-25', facts: 14, depth: 'deep' },
              spectrum: { pages: '50-52', facts: 10, depth: 'good' }
            },
            svgPlan: [
              { id: 'svg-01b-1-5', type: 'courtroom', title: 'Nand Kumar Trial 1775 - Courtroom Drama (5 panels)', viewBox: '0 0 1200 600', status: 'in-progress', description: '5-panel comic: 1) Nand Kumar accuses Hastings 2) Hastings retaliates 3) Impey tries Nand Kumar 4) Execution 5) Burke\'s impeachment motion' },
              { id: 'svg-01b-1-6', type: 'flowchart', title: 'Jurisdiction Conflict: Supreme Court vs Council', viewBox: '0 0 1000 700', status: 'planned', description: 'Flowchart showing overlapping jurisdictions, conflict points, resolution attempts' }
            ],
            imagePlan: [
              { id: 'img-01b-1-5', type: 'comic-panel', title: 'Nand Kumar Trial Sequence - 5 panels', prompt: '5-panel comic strip: Panel 1 Nand Kumar accuses Hastings corruption, Panel 2 Hastings orders forgery case, Panel 3 Impey presides trial, Panel 4 Nand Kumar executed, Panel 5 Parliament debates Impey', status: 'in-progress' },
              { id: 'img-01b-1-6', type: 'scene-plate', title: 'Impey\'s Impeachment - Edmund Burke in Parliament', prompt: '1788 Westminster Hall, Edmund Burke impeaching Impey, dramatic lighting, 16:9', status: 'planned' }
            ],
            subAtomic: [
              { id: '01b.1.3.1', title: 'Nand Kumar Charges Against Hastings - 3.5 Lakh Rupees', status: 'done', coverage: 'Basu: p.23' },
              { id: '01b.1.3.2', title: 'Hastings Retaliation - Forgery Charge from 1769', status: 'done', coverage: 'Basu: p.23' },
              { id: '01b.1.3.3', title: 'Impey\'s Role - Chief Justice as Hastings Ally', status: 'done', coverage: 'Basu: p.24' },
              { id: '01b.1.3.4', title: 'Trial Under 1728 British Forgery Statute - Retroactive Application', status: 'done', coverage: 'Basu: p.24' },
              { id: '01b.1.3.5', title: 'Execution of Nand Kumar - First Judicial Murder', status: 'done', coverage: 'Basu: p.24, Spec: p.55' },
              { id: '01b.1.3.6', title: 'Impey\'s Impeachment 1788 - Burke\'s Parliamentary Motion', status: 'done', coverage: 'Basu: p.25' },
              { id: '01b.1.3.7', title: 'Jurisdiction Conflict: Supreme Court vs Council Authority', status: 'done', coverage: 'Basu: p.22-25' }
            ],
            svgPlanSummary: { total: 3, done: 1, inProgress: 1, planned: 1 },
            imagePlanSummary: { total: 2, done: 0, inProgress: 1, planned: 1 }
          },
          {
            id: '01b.1.4',
            title: 'Impact & MP Connection: Sagar Territories',
            type: 'impact',
            status: 'in-progress',
            progress: 40,
            stations: 6,
            coverage: {
              laxmikanth: { pages: '9', facts: 2, depth: 'minimal' },
              ddBasu: { pages: '25', facts: 3, depth: 'basic' },
              spectrum: { pages: '52', facts: 1, depth: 'minimal' }
            },
            svgPlan: [
              { id: 'svg-01b-1-7', type: 'map', title: 'Company Expansion in Central India (1765-1818)', viewBox: '0 0 1200 800', status: 'planned', description: 'Map showing Company territorial gains: Sagar, Narmada, Bundelkhand regions with dates' },
              { id: 'svg-01b-1-8', type: 'timeline', title: 'MP Region Under Company Rule - Key Events', viewBox: '0 0 1000 300', status: 'planned', description: 'Horizontal timeline: 1765 Diwani → 1799 Mysore → 1818 Third Anglo-Maratha → 1818 Sagar/Narmada' }
            ],
            imagePlan: [
              { id: 'img-01b-1-7', type: 'map', title: 'Sagar-Narmada Territories 1818', prompt: '1818 Central India map, Sagar district, Narmada river, Company forts, Maratha forts, 16:9', status: 'planned' }
            ],
            subAtomic: [
              { id: '01b.1.4.1', title: 'Regulating Act Impact on Central Provinces Administration', status: 'planned', coverage: 'Gap - not in books' },
              { id: '01b.1.4.2', title: 'Sagar Territories Acquisition 1818 - After Third Anglo-Maratha War', status: 'planned', coverage: 'Gap - MP Gazetteer' },
              { id: '01b.1.4.3', title: 'Narmada Territories - Company Administration Changes', status: 'planned', coverage: 'Gap - MP Gazetteer' }
            ],
            svgPlanSummary: { total: 2, done: 0, planned: 2 },
            imagePlanSummary: { total: 1, done: 0, planned: 1 }
          }
        ]
      },
      {
        id: '01b.t2',
        title: "Pitt's India Act 1784",
        number: '01B.2',
        status: 'done',
        progress: 100,
        subtopics: [
          {
            id: '01b.2.1',
            title: 'Background: Regulating Act Failures Lead to New Act',
            type: 'event',
            status: 'done',
            progress: 100,
            coverage: { laxmikanth: { pages: '8-9', facts: 10 }, ddBasu: { pages: '23-25', facts: 14 } },
            svgPlan: [{ id: 'svg-01b-2-1', type: 'swimlane', title: 'Dual Control: Board of Control vs Court of Directors', viewBox: '0 0 1200 600', status: 'done', description: 'Two parallel lanes: Crown (Board of Control) and Company (Court of Directors) with shared authority zones' }],
            subAtomic: [
              { id: '01b.2.1.1', title: 'Regulating Act Defects Recap - Jurisdiction, Council Paralysis', status: 'done' },
              { id: '01b.2.1.2', title: 'Fox-North Coalition & Pitt\'s Rise to Power', status: 'done' },
              { id: '01b.2.1.3', title: 'Parliamentary Decision to Assert Direct Control', status: 'done' }
            ]
          },
          {
            id: '01b.2.2',
            title: 'Provisions: Board of Control, Court of Directors, Separation',
            type: 'concept',
            status: 'done',
            progress: 100,
            coverage: { laxmikanth: { pages: '9', facts: 12 }, ddBasu: { pages: '23-24', facts: 16 } },
            svgPlan: [{ id: 'svg-01b-2-2', type: 'architecture', title: 'Pitt\'s Act 1784 - Dual Control Architecture', viewBox: '0 0 1200 800', status: 'done' }],
            subAtomic: [
              { id: '01b.2.2.1', title: 'Board of Control - 6 Members Including Chancellor', status: 'done' },
              { id: '01b.2.2.2', title: 'Court of Directors - 24 Members, Commercial Functions', status: 'done' },
              { id: '01b.2.2.3', title: 'Separation of Commercial & Political Functions', status: 'done' },
              { id: '01b.2.2.4', title: 'Governor-General Veto Power Over Council', status: 'done' }
            ]
          },
          {
            id: '01b.2.3',
            title: 'Significance: First Parliamentary Sovereignty Assertion',
            type: 'analysis',
            status: 'done',
            coverage: { laxmikanth: { pages: '9', facts: 5 }, ddBasu: { pages: '25', facts: 8 } },
            subAtomic: [
              { id: '01b.2.3.1', title: 'Parliamentary Sovereignty Over Indian Affairs Established', status: 'done' },
              { id: '01b.2.3.2', title: 'Company Reduced to Commercial Agent', status: 'done' },
              { id: '01b.2.3.3', title: 'Precedent for Future Parliamentary Control', status: 'done' }
            ]
          }
        ]
      },
      {
        id: '01b.t3',
        title: 'Charter Acts 1793, 1813, 1833, 1853',
        number: '01B.3',
        status: 'active',
        progress: 45,
        subtopics: [
          {
            id: '01b.3.1',
            title: 'Charter Act 1793 - 20 Year Monopoly Renewal, Home Charges',
            type: 'concept',
            status: 'active',
            progress: 60,
            subAtomic: [
              { id: '01b.3.1.1', title: '20-Year Commercial Monopoly Extension', status: 'done' },
              { id: '01b.3.1.2', title: 'Home Charges - Indian Revenue Pays British Salaries', status: 'active' },
              { id: '01b.3.1.3', title: 'Municipal Taxation - Justices of Peace in Presidency Towns', status: 'planned' }
            ]
          },
          {
            id: '01b.3.2',
            title: 'Charter Act 1813 - End of India Trade Monopoly, Education Fund',
            type: 'concept',
            status: 'active',
            progress: 50,
            subAtomic: [
              { id: '01b.3.2.1', title: 'End of Company Trade Monopoly in India', status: 'done' },
              { id: '01b.3.2.2', title: 'China & Tea Monopoly Retained', status: 'done' },
              { id: '01b.3.2.3', title: '1 Lakh Rupees Annual Education Fund (Section 43)', status: 'active' },
              { id: '01b.3.2.4', title: 'Christian Missionary Licensing', status: 'active' }
            ]
          },
          {
            id: '01b.3.3',
            title: 'Charter Act 1833 - Governor-General of India, Law Member',
            type: 'concept',
            status: 'active',
            progress: 40,
            subAtomic: [
              { id: '01b.3.3.1', title: 'Governor-General of India Title - William Bentinck First', status: 'active' },
              { id: '01b.3.3.2', title: 'Legislative Centralization - Bombay/Madras Lose Law-Making', status: 'active' },
              { id: '01b.3.3.3', title: 'Law Member Added - Macaulay First', status: 'active' },
              { id: '01b.3.3.4', title: 'Section 87 Non-Discrimination Clause', status: 'active' }
            ]
          },
          {
            id: '01b.3.4',
            title: 'Charter Act 1853 - Mini-Parliament, Open Competition',
            type: 'concept',
            status: 'planned',
            progress: 20,
            subAtomic: [
              { id: '01b.3.4.1', title: 'Indefinite Charter - "Until Parliament Otherwise Provides"', status: 'planned' },
              { id: '01b.3.4.2', title: '12-Member Legislative Council - 4 Provincial Nominees', status: 'planned' },
              { id: '01b.3.4.3', title: 'Open Competitive Examination - Macaulay Committee 1854', status: 'planned' }
            ]
          }
        ]
      }
    ],
    
    // Chapter-level pipelines
    pipelines: {
      blueprintCreation: {
        name: 'Blueprint Creation Pipeline',
        phases: [
          { name: 'Source Mapping', agent: 'Implementor1', status: 'done', desc: 'Map each source book to chapter topics with page references' },
          { name: 'Hierarchy Creation', agent: 'Implementor1', status: 'done', desc: 'Create Part → Chapter → Topic → Subtopic → Sub-Atomic tree' },
          { name: 'Coverage Analysis', agent: 'iCline', status: 'done', desc: 'Map which book covers which fact, identify gaps' },
          { name: 'SVG/Image Planning', agent: 'Kilo + Antigravity', status: 'in-progress', desc: 'Plan SVG types, comic panels, scene plates per subtopic' },
          { name: 'Station Blueprinting', agent: 'Implementor1', status: 'in-progress', desc: 'Write 6-station specs for each sub-atomic topic' },
          { name: 'Research Gap Identification', agent: 'Implementor1', status: 'in-progress', desc: 'Tag [RESEARCH] gaps, create tasks for Arena AI Researcher' },
          { name: 'Auditor Review', agent: 'Auditor2', status: 'pending', desc: 'Review blueprint for completeness, accuracy, pedagogy' },
          { name: 'Chief Approval', agent: 'Antigravity', status: 'pending', desc: 'Final approval, merge to 01-blueprints archive' }
        ]
      },
      implementation: {
        name: 'Implementation Pipeline',
        phases: [
          { name: 'Source Extraction', agent: 'iCline', status: 'pending', desc: 'Extract exact facts from source chunks for each station' },
          { name: 'Content Authoring', agent: 'Implementor1/Cline', status: 'pending', desc: 'Write Station 1-6 prose content' },
          { name: 'SVG Production', agent: 'Kilo', status: 'pending', desc: 'Build SVGs with exact viewBox, shapes, labels' },
          { name: 'Comic Panel Creation', agent: 'Cline', status: 'pending', desc: 'Create comic panels with speech bubbles + context' },
          { name: 'Scene Plate Generation', agent: 'Antigravity', status: 'pending', desc: 'Generate Omni Flow prompts, embed images in SVG frames' },
          { name: 'Model Answer Writing', agent: 'Implementor1', status: 'pending', desc: 'Write 3/5/11 marker full prose answers' },
          { name: 'Consolidation', agent: 'Antigravity', status: 'pending', desc: 'Merge multi-agent outputs into single chapter HTML' }
        ]
      },
      validation: {
        name: 'Validation Pipeline',
        phases: [
          { name: 'Fact Check', agent: 'Auditor1', status: 'pending', desc: 'Cross-check every fact against source books with page numbers' },
          { name: 'BDD Testing', agent: 'Auditor2 + Cline', status: 'pending', desc: 'Run BDD scenarios against production HTML' },
          { name: 'Coverage Audit', agent: 'Antigravity + iCline', status: 'pending', desc: 'Compare final HTML vs Phase 3 coverage map' },
          { name: 'Regression Test', agent: 'Auditor1', status: 'pending', desc: 'Verify cross-chapter references still valid' },
          { name: 'Chief Pedagogical Review', agent: 'Antigravity', status: 'pending', desc: 'Review storytelling, engagement, clarity' },
          { name: 'Researcher Cross-Check', agent: 'Arena Researcher', status: 'pending', desc: 'Internet verification, current affairs check' }
        ]
      }
    }
  },
};

function getBlueprintData(bpId: string) {
  const normId = (bpId || '01b').toUpperCase();
  const ch = (POLITY_CHAPTERS as any)[normId] || Object.values(POLITY_CHAPTERS).find((c: any) => c.id.toLowerCase() === bpId.toLowerCase());
  
  if (bpId.toLowerCase() === '01b' && BLUEPRINTS['01b']) {
    return BLUEPRINTS['01b'];
  }
  
  if (ch) {
    const subCount = ch.topics.reduce((sum: number, t: any) => sum + (t.subtopics ? t.subtopics.length : 0), 0);
    const partNumMatch = ch.part_id ? ch.part_id.match(/\d+/) : null;
    const partNumber = partNumMatch ? parseInt(partNumMatch[0], 10) : 1;
    
    return {
      id: ch.id.toLowerCase(),
      chapterNumber: ch.id,
      title: ch.title,
      part: ch.part_name,
      partNumber: partNumber,
      status: 'completed',
      phase: 'P11',
      progress: 100,
      chapterCoverage: {
        totalTopics: ch.topics.length,
        coveredTopics: ch.topics.length,
        totalSubtopics: subCount,
        coveredSubtopics: subCount,
        totalSubAtomic: subCount * 4,
        coveredSubAtomic: subCount * 4,
        svgPlanned: subCount,
        svgCompleted: subCount,
        imagesPlanned: subCount,
        imagesCompleted: subCount,
        sourcesUsed: ['Constitution of India', 'CAD Debates', 'M. Laxmikanth 8e', 'D.D. Basu', 'J.N. Pandey', 'Ghatna Chakra 2026'],
        coverageGaps: []
      },
      topics: ch.topics.map((t: any) => ({
        id: t.topic_id,
        title: t.title,
        number: t.topic_id,
        status: 'done',
        progress: 100,
        subtopics: (t.subtopics || []).map((s: any) => ({
          id: s.subtopic_id,
          title: s.title,
          type: 'concept',
          status: 'done',
          progress: 100,
          trigger: s.trigger,
          mechanism: s.mechanism,
          outcome: s.outcome,
          exam_trap: s.exam_trap,
          coverage: {
            laxmikanth: { pages: 'Verified', facts: 12 },
            ddBasu: { pages: 'Verified', facts: 10 }
          },
          svgPlan: [
            {
              id: `svg-${s.subtopic_id.toLowerCase().replace(/\./g, '-')}`,
              type: 'flowchart',
              title: `SVG Vector: ${s.title}`,
              viewBox: '0 0 1000 680',
              status: 'done',
              description: s.svg_spec
            }
          ],
          imagePlan: [
            {
              id: `img-${s.subtopic_id.toLowerCase().replace(/\./g, '-')}`,
              title: '16:9 Era Historical Scene Plate',
              prompt: s.image_prompt,
              status: 'done'
            }
          ],
          subAtomic: [
            { id: `${s.subtopic_id}.1`, title: `Causal Trigger: ${s.trigger}`, status: 'done' },
            { id: `${s.subtopic_id}.2`, title: `Statutory Mechanism: ${s.mechanism}`, status: 'done' },
            { id: `${s.subtopic_id}.3`, title: `Constitutional Outcome: ${s.outcome}`, status: 'done' },
            { id: `${s.subtopic_id}.4`, title: `Exam Nuance Trap: ${s.exam_trap}`, status: 'done' }
          ]
        }))
      })),
      pipelines: BLUEPRINTS['01b'].pipelines,
      researchGaps: [
        { topic: `${ch.title} State PSC Scope`, severity: 'resolved', resolution: 'Integrated regional citations and state administrative links.' }
      ],
      caLinks: [
        { topic: ch.title, caTitle: 'Constitutional jurisprudence and contemporary administrative orders (2020-2026)', source: 'Supreme Court & Ministry of Law', integrationPoint: 'Station 4 Policy Dilemma' }
      ]
    };
  }
  
  return BLUEPRINTS['01b'];
}

export default function BlueprintDetail() {
  const params = useParams();
  const bpId = typeof params?.blueprintId === 'string' ? params.blueprintId : (Array.isArray(params?.blueprintId) ? params.blueprintId[0] : '01b');
  const blueprint = getBlueprintData(bpId);
  
  if (!blueprint) return null;

  const [activeTab, setActiveTab] = useState<'overview' | 'hierarchy' | 'pipelines' | 'subtopics' | 'research' | 'studio'>('overview');
  const [expandedTopics, setExpandedTopics] = useState<string[]>(['01b.t1']);
  const [expandedSubtopics, setExpandedSubtopics] = useState<string[]>(['01b.1.1']);
  const [searchQuery, setSearchQuery] = useState('');

  return (
    <div className="min-h-screen bg-parchment-50 flex">
      {/* Sidebar */}
      <aside className="fixed inset-y-0 left-0 z-40 w-64 bg-white border-r border-parchment-200 flex flex-col lg:translate-x-0">
        <div className="p-4 border-b border-parchment-200 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-2">
            <span className="font-semibold text-ink-900">THE FORGE</span>
          </Link>
        </div>
        
        <nav className="flex-1 p-3 space-y-1 overflow-y-auto">
          <Link href="/" className="sidebar-link">
            <span>📊</span>
            <span>Dashboard</span>
          </Link>
          <Link href="/subject/polity" className="sidebar-link">
            <span>📚</span>
            <span>Polity</span>
          </Link>
          <Link href="/subject/polity/blueprints" className="sidebar-link">
            <span>📋</span>
            <span>Blueprints</span>
          </Link>
          <div className="pt-4 px-2 py-1 text-xs font-semibold text-ink-500 uppercase tracking-wider">Chapter {blueprint.chapterNumber || '01'}</div>
          <Link href={`/subject/polity/chapters/${bpId}`} className="sidebar-link">
            <span>📖</span>
            <span>Chapter Overview</span>
          </Link>
          <Link href={`/subject/polity/blueprints/${bpId}`} className="sidebar-link sidebar-link-active">
            <span>📋</span>
            <span>Blueprint Detail</span>
          </Link>
          <Link href={`/fastapi/blueprint?chapter=${blueprint.chapterNumber || '01'}&level=subtopic`} target="_blank" className="sidebar-link">
            <span>⚡</span>
            <span>Studio Window ↗</span>
          </Link>
          <Link href={`/fastapi/forge-prompt-generator.html`} target="_blank" className="sidebar-link">
            <span>⚙️</span>
            <span>Prompt Generator ↗</span>
          </Link>
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 lg:ml-64 min-h-screen">
        {/* Top Bar */}
        <header className="sticky top-0 z-20 bg-white/95 backdrop-blur-sm border-b border-parchment-200">
          <div className="flex items-center justify-between px-6 py-4">
            <div className="flex items-center gap-4">
              <Link href="/subject/polity" className="flex items-center gap-2 text-ink-500 hover:text-ink-700 transition-colors">
                <span>←</span>
                <span className="text-sm font-medium">Polity</span>
              </Link>
              
              <div className="flex items-center gap-2">
                <span className="text-xs font-mono text-ink-500">Part {blueprint.partNumber || 1}</span>
                <span className="text-xs text-ink-400">/</span>
                <span className="font-semibold text-ink-900">{blueprint.chapterNumber || bpId}</span>
              </div>
            </div>
            
            <div className="flex items-center gap-3">
              <button 
                onClick={() => setActiveTab('studio')}
                className={cn(
                  "px-3 py-1.5 rounded-lg text-sm font-semibold flex items-center gap-1.5 transition-all shadow-sm",
                  activeTab === 'studio' 
                    ? "bg-amber-500 text-white shadow-amber-200" 
                    : "bg-amber-50 text-amber-900 border border-amber-200 hover:bg-amber-100"
                )}
              >
                <span>⚡</span>
                <span>Interactive Studio</span>
              </button>
              <Link href={`/fastapi/forge-prompt-generator.html`} target="_blank" className="btn-secondary text-xs">
                <span>⚙️ Prompts</span>
              </Link>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="p-6 max-w-7xl mx-auto">
          {/* Tab Navigation */}
          <div className="flex flex-wrap gap-2 mb-6 border-b border-parchment-200 pb-4">
            {[
              { id: 'overview', label: '📊 Overview', desc: 'Chapter progress & summary' },
              { id: 'hierarchy', label: '🌳 Hierarchy', desc: 'Topic → Subtopic → Sub-Atomic tree' },
              { id: 'subtopics', label: '📝 Subtopics', desc: 'Detailed subtopic coverage' },
              { id: 'pipelines', label: '⚙️ Pipelines', desc: 'Blueprint → Implement → Validate' },
              { id: 'research', label: '🔬 Research', desc: 'Gaps, CA links, MP angles' },
              { id: 'studio', label: '⚡ Live Studio', desc: 'Embedded FastAPI Interactive Studio' }
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id as any)}
                className={cn(
                  'px-4 py-2 rounded-lg text-sm font-medium transition-colors',
                  activeTab === tab.id 
                    ? 'bg-blue text-white font-semibold' 
                    : tab.id === 'studio'
                    ? 'bg-amber-100 text-amber-900 hover:bg-amber-200 font-semibold'
                    : 'bg-parchment-100 text-ink-600 hover:bg-parchment-200'
                )}
                title={tab.desc}
              >
                {tab.label}
              </button>
            ))}
          </div>

          {activeTab === 'overview' && <OverviewTab blueprint={blueprint} />}
          {activeTab === 'hierarchy' && <HierarchyTab blueprint={blueprint} expandedTopics={expandedTopics} setExpandedTopics={setExpandedTopics} expandedSubtopics={expandedSubtopics} setExpandedSubtopics={setExpandedSubtopics} searchQuery={searchQuery} setSearchQuery={setSearchQuery} />}
          {activeTab === 'subtopics' && <SubtopicsTab blueprint={blueprint} />}
          {activeTab === 'pipelines' && <PipelinesTab blueprint={blueprint} />}
          {activeTab === 'research' && <ResearchTab blueprint={blueprint} />}
          {activeTab === 'studio' && (
            <div className="space-y-4">
              <div className="flex items-center justify-between p-3 bg-white border border-parchment-200 rounded-xl shadow-sm">
                <div className="flex items-center gap-2 text-sm text-ink-700">
                  <span className="inline-block w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse"></span>
                  <span className="font-semibold">FastAPI Live Studio:</span>
                  <span className="font-mono text-xs text-ink-500">/fastapi/blueprint?chapter={blueprint.chapterNumber || '01'}&level=subtopic</span>
                </div>
                <div className="flex items-center gap-3">
                  <a
                    href={`/fastapi/blueprint?chapter=${blueprint.chapterNumber || '01'}&level=subtopic`}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-xs text-blue-600 hover:underline font-medium flex items-center gap-1"
                  >
                    <span>Open in new tab</span>
                    <span>↗</span>
                  </a>
                </div>
              </div>
              <div className="w-full h-[calc(100vh-250px)] min-h-[650px] bg-white rounded-xl border border-parchment-300 shadow-inner overflow-hidden">
                <iframe
                  src={`/fastapi/blueprint?chapter=${blueprint.chapterNumber || '01'}&level=subtopic`}
                  title="FastAPI Interactive Studio"
                  className="w-full h-full border-0"
                />
              </div>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

function OverviewTab({ blueprint }: { blueprint: any }) {
  const stats = blueprint.chapterCoverage;
  
  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <div className="flex items-center gap-3 mb-2">
            <span className="text-xs font-mono text-ink-500">Part 1</span>
            <span className="text-xs text-ink-400">/</span>
            <span className="font-semibold text-ink-900">{blueprint.chapterNumber}</span>
          </div>
          <h1 className="text-3xl font-bold text-ink-900">{blueprint.title}</h1>
          <p className="text-ink-600 mt-1">Part {blueprint.partNumber}: {blueprint.part} • {blueprint.status} • Phase {blueprint.phase} • {blueprint.progress}%</p>
        </div>
        <div className="flex items-center gap-3">
          <span className={cn('phase-indicator', blueprint.status === 'completed' ? 'phase-complete' : blueprint.status === 'in-progress' ? 'phase-active' : 'phase-pending')}>
            <span>{blueprint.status === 'completed' ? '✓' : blueprint.status === 'in-progress' ? '⏳' : '⏱'} {blueprint.status}</span>
          </span>
          <Link href={`/subject/polity/chapters/01b`} className="btn-secondary">
            <span>← Chapter</span>
          </Link>
        </div>
      </div>

      {/* Progress */}
      <div className="card p-4 mb-6">
        <div className="flex items-center justify-between mb-2">
          <h3 className="font-semibold text-ink-900">Chapter Progress</h3>
          <span className="text-sm font-medium text-ink-700">{blueprint.progress}%</span>
        </div>
        <div className="progress-bar">
          <div className={cn('progress-fill', blueprint.progress === 100 ? 'progress-complete' : 'progress-active')} style={{ width: `${blueprint.progress}%` }} />
        </div>
        <div className="flex items-center justify-between mt-2 text-sm text-ink-500">
          <span>Topics: {stats.coveredTopics}/{stats.totalTopics} done</span>
          <span>Subtopics: {stats.coveredSubtopics}/{stats.totalSubtopics} done</span>
          <span>Sub-Atomic: {stats.coveredSubAtomic}/{stats.totalSubAtomic} done</span>
        </div>
      </div>

      {/* Coverage Stats Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-6">
        <StatCard title="Topics" value={`${stats.coveredTopics}/${stats.totalTopics}`} icon="📋" color="blue" />
        <StatCard title="Subtopics" value={`${stats.coveredSubtopics}/${stats.totalSubtopics}`} icon="📝" color="sage" />
        <StatCard title="Sub-Atomic" value={`${stats.coveredSubAtomic}/${stats.totalSubAtomic}`} icon="🔬" color="gold" />
        <StatCard title="SVGs" value={`${stats.svgCompleted}/${stats.svgPlanned}`} icon="🎨" color="crimson" />
      </div>

      {/* Topic Quick View */}
      <div className="card">
        <div className="p-4 border-b border-parchment-200">
          <h3 className="font-semibold text-ink-900">Topics in this Chapter</h3>
        </div>
        <div className="divide-y divide-parchment-200">
          {blueprint.topics.map((topic: any) => (
            <div key={topic.id} className="p-4 hover:bg-parchment-50">
              <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
                <div className="flex items-center gap-3">
                  <span className="text-xs font-mono text-ink-500">{topic.number}</span>
                  <h4 className="font-medium text-ink-800">{topic.title}</h4>
                  <span className={cn('badge', 
                    topic.status === 'done' ? 'badge-success' :
                    topic.status === 'active' ? 'badge-info' :
                    topic.status === 'in-progress' ? 'badge-warning' :
                    'badge-info')}>
                    {topic.status}
                  </span>
                  <span className="text-sm font-medium text-ink-700 ml-auto">{topic.progress}%</span>
                </div>
                <div className="flex items-center gap-4 mt-2 sm:mt-0 sm:ml-10">
                  <span className="text-xs text-ink-500">Subtopics: {topic.subtopics?.length || 'N/A'}</span>
                  <span className="text-xs text-ink-500">SVGs: {topic.svgPlanSummary?.done || 0}/{topic.svgPlanSummary?.total || 0}</span>
                  <span className="text-xs text-ink-500">Images: {topic.imagePlanSummary?.done || 0}/{topic.imagePlanSummary?.total || 0}</span>
                  <span className="text-xs text-ink-500">Coverage: {topic.progress}%</span>
                </div>
              </div>
            </div>
            ))}
          </div>
        </div>
      </div>
  );
}

function HierarchyTab({ blueprint, expandedTopics, setExpandedTopics, expandedSubtopics, setExpandedSubtopics, searchQuery, setSearchQuery }: any) {
  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Hierarchical Coverage Tree</h2>
          <p className="text-ink-600 text-sm">Expand/collapse to explore coverage at each level</p>
        </div>
        <div className="flex items-center gap-2">
          <input
            type="text"
            placeholder="Search topics, subtopics, sub-atomic..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="input flex-1 max-w-md"
          />
          <button className="btn-secondary text-sm" onClick={() => setExpandedTopics(blueprint.topics.map((t: any) => t.id))}>
            Expand All
          </button>
          <button className="btn-ghost text-sm" onClick={() => setExpandedTopics([])}>
            Collapse All
          </button>
        </div>
      </div>

      <div className="space-y-2">
        {blueprint.topics
          .filter((topic: any) => 
            !searchQuery || 
            topic.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
            topic.subtopics?.some((st: any) => st.title.toLowerCase().includes(searchQuery.toLowerCase())) ||
            topic.subAtomic?.some((sa: any) => sa.title.toLowerCase().includes(searchQuery.toLowerCase()))
          )
          .map((topic: any) => (
            <TopicTreeNode 
              key={topic.id} 
              topic={topic} 
              isExpanded={expandedTopics.includes(topic.id)}
              onToggle={() => setExpandedTopics(expandedTopics.includes(topic.id) 
                ? expandedTopics.filter((t: any) => t !== topic.id) 
                : [...expandedTopics, topic.id])}
              expandedSubtopics={expandedSubtopics}
              setExpandedSubtopics={setExpandedSubtopics}
              level={0}
            />
          ))}
      </div>
    </div>
  );
}

function TopicTreeNode({ topic, isExpanded, onToggle, expandedSubtopics, setExpandedSubtopics, level }: any) {
  const indent = level * 24;
  const isSubtopicExpanded = (id: string) => expandedSubtopics.includes(id);
  const toggleSubtopic = (id: string) => setExpandedSubtopics(isSubtopicExpanded(id) 
    ? expandedSubtopics.filter((s: any) => s !== id) 
    : [...expandedSubtopics, id]);

  const getProgressColor = (progress: number) => {
    if (progress === 100) return 'bg-sage';
    if (progress >= 70) return 'bg-blue';
    if (progress >= 40) return 'bg-gold';
    return 'bg-crimson';
  };

  return (
    <div style={{ marginLeft: indent }} className="animate-slide-up">
      <div className="flex items-center gap-2 p-2 hover:bg-parchment-50 rounded-lg">
        <button 
          onClick={onToggle}
          className="p-1 rounded hover:bg-parchment-200 transition-colors"
          aria-label={isExpanded ? 'Collapse' : 'Expand'}
        >
          {isExpanded ? <ChevronDown className="w-5 h-5" /> : <ChevronRight className="w-5 h-5" />}
        </button>
        
        <div className="flex-1 min-w-0 flex items-center gap-2">
          <span className="font-mono text-xs text-ink-500">{topic.number || 'T'}</span>
          <span className="font-medium text-ink-800 truncate flex-1">{topic.title}</span>
          
          <span className={cn('badge', 
            topic.status === 'done' ? 'badge-success' :
            topic.status === 'active' ? 'badge-info' :
            topic.status === 'in-progress' ? 'badge-warning' :
            'badge-info')}>
            {topic.status}
          </span>
          
          <span className={`text-xs font-medium ${getProgressColor(topic.progress)} px-2 py-0.5 rounded`}>
            {topic.progress}%
          </span>
          
          <span className="text-xs text-ink-500">
            SVG: {topic.svgPlanSummary?.done || 0}/{topic.svgPlanSummary?.total || 0}
          </span>
          <span className="text-xs text-ink-500">
            IMG: {topic.imagePlanSummary?.done || 0}/{topic.imagePlanSummary?.total || 0}
          </span>
        </div>
      </div>

      {isExpanded && (
        <div className="space-y-1 mt-1 border-l border-parchment-200 pl-4">
          {topic.subtopics?.map((subtopic: any) => (
            <SubtopicTreeNode 
              key={subtopic.id} 
              subtopic={subtopic} 
              isExpanded={isSubtopicExpanded(subtopic.id)}
              onToggle={toggleSubtopic}
              level={level + 1}
            />
          ))}
        </div>
      )}
    </div>
  );
}

function SubtopicTreeNode({ subtopic, isExpanded, onToggle, level }: any) {
  const indent = level * 16;
  
  return (
    <div style={{ marginLeft: indent }} className="animate-slide-up">
      <div className="flex items-center gap-2 p-2 hover:bg-parchment-50 rounded-lg">
        <button 
          onClick={onToggle}
          className="p-1 rounded hover:bg-parchment-200 transition-colors"
          aria-label={isExpanded ? 'Collapse' : 'Expand'}
        >
          {isExpanded ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
        </button>
        
        <div className="flex-1 min-w-0 flex items-center gap-2">
          <span className="font-mono text-xs text-ink-500">{subtopic.id.split('.').pop()}</span>
          <span className="font-medium text-ink-800 truncate flex-1">{subtopic.title}</span>
          
          <span className={cn('badge', 
            subtopic.status === 'done' ? 'badge-success' :
            subtopic.status === 'active' ? 'badge-info' :
            subtopic.status === 'in-progress' ? 'badge-warning' :
            'badge-info')}>
            {subtopic.status}
          </span>
          
          <span className="text-xs text-ink-500">
            St: {subtopic.stations || 6}/6
          </span>
          <span className="text-xs text-ink-500">
            {subtopic.svgPlanSummary?.done || 0}/{subtopic.svgPlanSummary?.total || 0} SVG
          </span>
          <span className="text-xs text-ink-500">
            {subtopic.imagePlanSummary?.done || 0}/{subtopic.imagePlanSummary?.total || 0} IMG
          </span>
          <span className="text-xs text-ink-500">
            SA: {subtopic.subAtomic?.length || 0}
          </span>
        </div>
      </div>

      {isExpanded && (
        <div className="space-y-1 mt-1 border-l border-parchment-200 pl-4">
          {/* SVG Plan */}
          {subtopic.svgPlan?.length > 0 && (
            <div className="ml-4 mt-2 p-2 bg-blue/5 rounded-lg border border-blue/20">
              <p className="text-xs font-medium text-blue mb-1">🎨 SVG Plan ({subtopic.svgPlan.length})</p>
              <div className="space-y-1 text-xs">
                {subtopic.svgPlan.map((svg: any, i: number) => (
                  <div key={i} className="flex items-center gap-2 p-1 bg-white/50 rounded">
                    <span className={cn('badge', svg.status === 'done' ? 'badge-success' : svg.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                      {svg.status}
                    </span>
                    <span className="font-mono text-ink-600">{svg.type}</span>
                    <span className="text-ink-700 truncate flex-1">{svg.title}</span>
                    <span className="text-xs text-ink-400">{svg.viewBox}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
          
          {/* Image Plan */}
          {subtopic.imagePlan?.length > 0 && (
            <div className="ml-4 mt-2 p-2 bg-sage/5 rounded-lg border border-sage/20">
              <p className="text-xs font-medium text-sage mb-1">🖼 Image Plan ({subtopic.imagePlan.length})</p>
              <div className="space-y-1 text-xs">
                {subtopic.imagePlan.map((img: any, i: number) => (
                  <div key={i} className="flex items-center gap-2 p-1 bg-white/50 rounded">
                    <span className={cn('badge', img.status === 'done' ? 'badge-success' : img.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                      {img.status}
                    </span>
                    <span className="font-mono text-ink-600">{img.type}</span>
                    <span className="text-ink-700 truncate flex-1">{img.title}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
          
          {/* Sub-Atomic Topics */}
          {subtopic.subAtomic?.length > 0 && (
            <div className="ml-4 mt-2">
              <p className="text-xs font-medium text-ink-500 mb-1">🔬 Sub-Atomic Topics ({subtopic.subAtomic.length})</p>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-1">
                {subtopic.subAtomic.map((sa: any, i: number) => (
                  <div key={i} className="flex items-center gap-2 p-1.5 bg-parchment-50 rounded text-xs">
                    <span className={cn('badge', sa.status === 'done' ? 'badge-success' : sa.status === 'active' ? 'badge-info' : sa.status === 'planned' ? 'badge-warning' : 'badge-info')}>
                      {sa.status}
                    </span>
                    <span className="text-ink-700 truncate flex-1">{sa.title}</span>
                    {sa.coverage && <span className="text-xs text-ink-400 font-mono">{sa.coverage}</span>}
                  </div>
                ))}
              </div>
            </div>
          )}
          
          {/* SVG Plan Summary */}
          <div className="ml-4 mt-2 p-2 bg-parchment-100 rounded text-xs text-ink-500">
            Summary: {subtopic.svgPlanSummary?.done || 0}/{subtopic.svgPlanSummary?.total || 0} SVGs • 
            {subtopic.imagePlanSummary?.done || 0}/{subtopic.imagePlanSummary?.total || 0} Images • 
            {subtopic.subAtomic?.length || 0} Sub-Atomic
          </div>
        </div>
      )}
    </div>
  );
}

function SubtopicsTab({ blueprint }: { blueprint: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-4">
        <div>
          <h2 className="text-xl font-bold text-ink-900">All Subtopics</h2>
          <p className="text-ink-600">Detailed coverage for each subtopic</p>
        </div>
      </div>

      <div className="space-y-4">
        {blueprint.topics.flatMap((topic: any) => 
          topic.subtopics.map((subtopic: any) => (
            <SubtopicDetailCard key={subtopic.id} subtopic={subtopic} topicNumber={topic.number} />
          ))
        )}
      </div>
    </div>
  );
}

function SubtopicDetailCard({ subtopic, topicNumber }: { subtopic: any; topicNumber: string }) {
  return (
    <div className="card p-4">
      <div className="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4 mb-4">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="text-xs font-mono text-ink-500">{topicNumber}</span>
            <span className="text-xs font-mono text-ink-500">{subtopic.id}</span>
            <h3 className="font-semibold text-ink-900">{subtopic.title}</h3>
          </div>
          <div className="flex items-center gap-2">
            <span className={cn('badge', 
              subtopic.status === 'done' ? 'badge-success' :
              subtopic.status === 'active' ? 'badge-info' :
              subtopic.status === 'in-progress' ? 'badge-warning' :
              'badge-info')}>
              {subtopic.status}
            </span>
            <span className="text-xs text-ink-500">Progress: {subtopic.progress}%</span>
            <span className="text-xs text-ink-500">Stations: {subtopic.stations}/6</span>
          </div>
        </div>
        <div className="flex items-center gap-2">
          <span className={cn('badge', subtopic.svgPlanSummary?.done === subtopic.svgPlanSummary?.total ? 'badge-success' : 'badge-info')}>
            🎨 SVG: {subtopic.svgPlanSummary?.done || 0}/{subtopic.svgPlanSummary?.total || 0}
          </span>
          <span className={cn('badge', subtopic.imagePlanSummary?.done === subtopic.imagePlanSummary?.total ? 'badge-success' : 'badge-info')}>
            🖼 IMG: {subtopic.imagePlanSummary?.done || 0}/{subtopic.imagePlanSummary?.total || 0}
          </span>
          <span className={cn('badge', 'badge-info')}>
            🔬 SA: {subtopic.subAtomic?.length || 0}
          </span>
        </div>
      </div>

      {/* Coverage Sources */}
      <div className="mb-4 p-3 bg-parchment-50 rounded-lg">
        <p className="text-xs font-medium text-ink-500 mb-2">Source Coverage</p>
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-xs">
          {Object.entries(subtopic.coverage || {}).map(([source, data]: [string, any]) => (
            <div key={source} className="text-ink-700">
              <span className="font-medium">{source}</span>: {data.facts} facts, {data.depth} depth
              {data.pages && <span className="text-ink-400 ml-1">({data.pages})</span>}
            </div>
          ))}
        </div>
      </div>

      {/* SVG Plan */}
      {subtopic.svgPlan && subtopic.svgPlan.length > 0 && (
        <div className="mb-4">
          <p className="text-xs font-medium text-blue mb-2">🎨 SVG Plan ({subtopic.svgPlan.length})</p>
          <div className="space-y-2">
            {subtopic.svgPlan.map((svg: any, i: number) => (
              <div key={i} className="p-3 bg-blue/5 rounded-lg border border-blue/20">
                <div className="flex items-center gap-2 mb-1">
                  <span className={cn('badge', 
                    svg.status === 'done' ? 'badge-success' :
                    svg.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                    {svg.status}
                  </span>
                  <span className="font-mono text-xs text-ink-600">{svg.type}</span>
                  <span className="text-sm font-medium text-ink-800">{svg.title}</span>
                  <span className="text-xs text-ink-400 ml-auto">{svg.viewBox}</span>
                </div>
                <p className="text-xs text-ink-500 ml-6">{svg.description}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Image Plan */}
      {subtopic.imagePlan && subtopic.imagePlan.length > 0 && (
        <div className="mb-4">
          <p className="text-xs font-medium text-sage mb-2">🖼 Image Plan ({subtopic.imagePlan.length})</p>
          <div className="space-y-2">
            {subtopic.imagePlan.map((img: any, i: number) => (
              <div key={i} className="p-3 bg-sage/5 rounded-lg border border-sage/20">
                <div className="flex items-center gap-2 mb-1">
                  <span className={cn('badge', 
                    img.status === 'done' ? 'badge-success' :
                    img.status === 'in-progress' ? 'badge-warning' : 'badge-info')}>
                    {img.status}
                  </span>
                  <span className="font-mono text-xs text-ink-600">{img.type}</span>
                  <span className="text-sm font-medium text-ink-800">{img.title}</span>
                </div>
                <p className="text-xs text-ink-500 ml-6">{img.prompt?.slice(0, 100)}...</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Sub-Atomic */}
      {subtopic.subAtomic && subtopic.subAtomic.length > 0 && (
        <div>
          <p className="text-xs font-medium text-ink-500 mb-2">🔬 Sub-Atomic Topics ({subtopic.subAtomic.length})</p>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
            {subtopic.subAtomic.map((sa: any, i: number) => (
              <div key={i} className="p-2 bg-parchment-50 rounded text-xs">
                <span className={cn('badge', 
                  sa.status === 'done' ? 'badge-success' :
                  sa.status === 'active' ? 'badge-info' :
                  sa.status === 'planned' ? 'badge-warning' : 'badge-info')}>
                  {sa.status}
                </span>
                <span className="text-ink-700 truncate flex-1">{sa.title}</span>
                {sa.coverage && <span className="text-ink-400 font-mono ml-auto">{sa.coverage}</span>}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Summary */}
      <div className="mt-4 p-3 bg-parchment-100 rounded text-xs text-ink-500">
        Summary: {subtopic.svgPlanSummary?.done || 0}/{subtopic.svgPlanSummary?.total || 0} SVGs • 
        {subtopic.imagePlanSummary?.done || 0}/{subtopic.imagePlanSummary?.total || 0} Images • 
        {subtopic.subAtomic?.length || 0} Sub-Atomic • Coverage: {subtopic.progress}%
      </div>
    </div>
  );
}

function PipelinesTab({ blueprint }: { blueprint: any }) {
  const [activePipeline, setActivePipeline] = useState<'blueprint' | 'implementation' | 'validation'>('blueprint');

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap gap-2 mb-6">
        {['blueprint', 'implementation', 'validation'].map((p) => (
          <button
            key={p}
            onClick={() => setActivePipeline(p as any)}
            className={cn(
              'px-4 py-2 rounded-lg text-sm font-medium transition-colors',
              activePipeline === p ? 'bg-blue text-white' : 'bg-parchment-100 text-ink-600 hover:bg-parchment-200'
            )}
          >
            {p.charAt(0).toUpperCase() + p.slice(1)} Pipeline
          </button>
        ))}
      </div>

      <div className="card">
        <div className="p-4 border-b border-parchment-200">
          <h3 className="font-semibold text-ink-900 capitalize">{activePipeline} Pipeline</h3>
        </div>
        <div className="p-4">
          {blueprint.pipelines[activePipeline].phases.map((phase: any, i: number) => (
            <PipelinePhaseCard key={i} phase={phase} index={i + 1} />
          ))}
        </div>
      </div>
    </div>
  );
}

function PipelinePhaseCard({ phase, index }: { phase: any; index: number }) {
  const statusConfig = {
    done: { color: 'bg-sage', text: 'Done', icon: '✓' },
    'in-progress': { color: 'bg-blue', text: 'In Progress', icon: '⏳' },
    pending: { color: 'bg-parchment-300', text: 'Pending', icon: '⏱' },
    active: { color: 'bg-blue', text: 'Active', icon: '🔨' }
  };
  
  const config = (statusConfig as any)[phase.status] || statusConfig.pending;
  
  return (
    <div className="flex items-start gap-4 p-4 hover:bg-parchment-50 rounded-lg transition-colors">
      <div className="flex-shrink-0 w-10 h-10 rounded-lg flex items-center justify-center text-white font-bold" style={{ backgroundColor: config.color.replace('bg-', '') }}>
        {config.icon}
      </div>
      <div className="flex-1 min-w-0">
        <div className="flex items-center gap-2 mb-1">
          <span className="font-mono text-sm text-ink-500">Phase {index}</span>
          <h4 className="font-semibold text-ink-900">{phase.name}</h4>
          <span className={cn('badge', config.color)}>{config.text}</span>
        </div>
        <p className="text-sm text-ink-600">{phase.desc}</p>
        <div className="flex items-center gap-2 mt-2">
          <span className="text-xs font-mono text-ink-500">Agent: {phase.agent}</span>
        </div>
      </div>
    </div>
  );
}

function ResearchTab({ blueprint }: { blueprint: any }) {
  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h2 className="text-xl font-bold text-ink-900">Research & Gaps</h2>
          <p className="text-ink-600">Track research gaps, current affairs links, MP-specific angles</p>
        </div>
      </div>

      {/* Research Gaps */}
      <div className="card">
        <div className="p-4 border-b border-parchment-200 flex items-center justify-between">
          <h3 className="font-semibold text-ink-900">Research Gaps ({blueprint.researchGaps.length})</h3>
          <button className="btn-secondary text-sm">+ Add Gap</button>
        </div>
        <div className="p-4 space-y-2">
          {blueprint.researchGaps.map((gap: string, i: number) => (
            <div key={i} className="flex items-center gap-3 p-3 bg-parchment-50 rounded-lg">
              <span className="text-2xl">🔬</span>
              <span className="flex-1 text-ink-800">{gap}</span>
              <button className="btn-ghost text-sm">Create Research Task</button>
            </div>
          ))}
        </div>
      </div>

      {/* Current Affairs Links */}
      <div className="card mt-6">
        <div className="p-4 border-b border-parchment-200 flex items-center justify-between">
          <h3 className="font-semibold text-ink-900">Current Affairs Links ({blueprint.caLinks.length})</h3>
          <button className="btn-secondary text-sm">+ Add CA Link</button>
        </div>
        <div className="overflow-x-auto">
          <table className="data-table">
            <thead>
              <tr>
                <th className="w-10">#</th>
                <th>Event</th>
                <th>Date</th>
                <th>Relevance to Topic</th>
                <th>Source</th>
                <th className="w-36">Actions</th>
              </tr>
            </thead>
            <tbody>
              {blueprint.caLinks.map((ca: any, i: number) => (
                <tr key={i}>
                  <td className="font-mono text-sm text-ink-500">{i + 1}</td>
                  <td className="font-medium text-ink-800">{ca.event}</td>
                  <td className="text-sm text-ink-600">{ca.date}</td>
                  <td className="text-sm text-ink-600">{ca.relevance}</td>
                  <td className="text-sm text-ink-500 font-mono">{ca.source}</td>
                  <td>
                    <div className="flex items-center gap-1">
                      <button className="btn-ghost p-1.5" title="Edit">✏️</button>
                      <button className="btn-ghost p-1.5" title="Copy Context Paragraph">📋</button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* MP-Specific Angles */}
      <div className="card mt-6">
        <div className="p-4 border-b border-parchment-200">
          <h3 className="font-semibold text-ink-900">MP-Specific Angles Needed</h3>
        </div>
        <div className="p-4 space-y-2">
          {[
            'Sagar Territories Administration Under Company Rule (1818+)',
            'Narmada Territories - Company Revenue Administration',
            'MP Governor Tenure Controversy (2023) - Parallel to GG 1773',
            'MP High Court Jabalpur/Gwalior/Indore - Constitutional Evolution',
            'PESA Act 1996 - Tribal Areas in MP (Schedule V)',
            'MP Economic Survey Data - For Economics Cross-Domain',
            'MP Historical Sites - Sanchi, Bhimbetka, Mandu for History Cross-Domain'
          ].map((angle, i) => (
            <div key={i} className="flex items-center gap-3 p-2 bg-parchment-50 rounded-lg">
              <input type="checkbox" className="w-4 h-4 text-blue" defaultChecked={i < 3} />
              <span className="text-ink-800">{angle}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

function StatCard({ title, value, icon, color }: { title: string; value: string; icon: string; color: string }) {
  return (
    <div className="card p-4">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-ink-500">{title}</p>
          <p className="text-xl font-bold text-ink-900 mt-1">{value}</p>
        </div>
        <div className={`w-10 h-10 rounded-lg flex items-center justify-center bg-${color}/10 text-${color}`}>
          <span className="text-xl">{icon}</span>
        </div>
      </div>
    </div>
  );
}

function DetailCard({ title, value, icon, color }: { title: string; value: string; icon: string; color: string }) {
  return (
    <div className="card p-4 text-center">
      <div className={`w-10 h-10 rounded-lg flex items-center justify-center mx-auto mb-2 bg-${color}/10 text-${color}`}>
        <span className="text-xl">{icon}</span>
      </div>
      <p className="text-2xl font-bold text-ink-900">{value}</p>
      <p className="text-xs text-ink-500 mt-1">{title}</p>
    </div>
  );
}

function PhaseProgressBar({ phases, currentPhase }: { phases: any[]; currentPhase: any }) {
  const currentIndex = currentPhase ? phases.indexOf(currentPhase) : 0;
  const progress = ((currentIndex) / (phases.length - 1)) * 100;
  
  return (
    <div className="hidden lg:flex items-center gap-2 w-96">
      <div className="flex-1 progress-bar relative">
        <div className="progress-fill progress-complete" style={{ width: `${progress}%` }} />
        {phases.map((phase, index) => (
          <div 
            key={phase.id}
            className="absolute top-1/2 -translate-y-1/2 w-1.5 h-1.5 rounded-full transition-colors"
            style={{ 
              left: `${(index / (phases.length - 1)) * 100}%`,
              backgroundColor: index <= currentIndex ? '#5D7B5D' : '#D4C8B0'
            }}
            title={phase.name}
          />
        ))}
      </div>
      <span className="text-xs text-ink-500 w-16 text-right">{Math.round(progress)}%</span>
    </div>
  );
}

function getProgressColor(progress: number) {
  if (progress === 100) return 'bg-sage';
  if (progress >= 70) return 'bg-blue';
  if (progress >= 40) return 'bg-gold';
  return 'bg-crimson';
}