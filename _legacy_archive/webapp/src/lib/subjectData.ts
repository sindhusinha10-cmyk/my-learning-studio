// webapp/src/lib/subjectData.ts
// Unified multi-subject chapter registry for all 5 curriculum subjects.
// Zero-Dash Invariant: 0 em-dashes, 0 en-dashes across all code and copy.

export interface Chapter {
  id: string;
  title: string;
  part: string;
  partNumber: number;
  chapterNumber: string;
  status: 'completed' | 'in-progress' | 'queued' | 'blocked';
  phase: string;
  progress: number;
  tasks?: { id: string; title: string; agent: string; status: 'pending' | 'active' | 'review' | 'done'; branch: string }[];
}

export interface Subject {
  slug: string;
  name: string;
  description: string;
  color: string;
  totalChapters: number;
  completedChapters: number;
  progress: number;
  status: 'active' | 'planned';
  parts: { number: number; name: string; chapters: number }[];
  chapters: Chapter[];
}

export const SUBJECTS_DATA: Record<string, Subject> = {
  polity: {
    slug: 'polity',
    name: 'Polity & Governance',
    description: 'Constitutional Framework, Fundamental Rights & Administrative Law',
    color: 'blue',
    totalChapters: 39,
    completedChapters: 21,
    progress: 67,
    status: 'active',
    parts: [
      { number: 1, name: 'Constitutional Foundations', chapters: 3 },
      { number: 2, name: 'Constituent Assembly & Features', chapters: 4 },
      { number: 3, name: 'Rights & Principles', chapters: 5 },
      { number: 4, name: 'Union Executive & Legislature', chapters: 4 },
      { number: 5, name: 'State Government', chapters: 3 },
      { number: 6, name: 'Judiciary', chapters: 3 },
      { number: 7, name: 'Federalism & Emergency', chapters: 3 },
      { number: 8, name: 'Local & Tribal Governance', chapters: 2 },
      { number: 9, name: 'Constitutional Bodies', chapters: 4 },
      { number: 10, name: 'Elections & Reforms', chapters: 8 },
    ],
    chapters: [
      { id: '01a', title: 'Trading Company (1600-1765)', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '01A', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '01b', title: 'Parliamentary Control (1765-1853)', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '01B', status: 'in-progress', phase: 'P5', progress: 68, tasks: [
        { id: 't1', title: 'Blueprint: Regulating Act 1773', agent: 'implementor1', status: 'done', branch: 'arena/fee670f7-mp' },
        { id: 't2', title: 'Blueprint: Pitts India Act 1784', agent: 'implementor1', status: 'done', branch: 'arena/fee670f7-mp' },
        { id: 't3', title: 'Blueprint: Charter Acts 1793-1853', agent: 'kilo', status: 'active', branch: 'arena/fee670f7-mp' },
        { id: 't4', title: 'SVG: Power Shift Swimlane', agent: 'kilo', status: 'pending', branch: 'arena/fee670f7-mp' },
        { id: 't5', title: 'Research: Regulating Act Sections', agent: 'researcher', status: 'active', branch: 'arena/457a4487-mp' },
      ]},
      { id: '01c', title: 'Crown Rule (1858-1947)', part: 'Constitutional Foundations', partNumber: 1, chapterNumber: '01C', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '02', title: 'Making of Constitution', part: 'Constituent Assembly & Features', partNumber: 2, chapterNumber: '02', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '03a', title: 'Constituent Assembly Debates', part: 'Constituent Assembly & Features', partNumber: 2, chapterNumber: '03A', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '03b', title: 'Key Committees', part: 'Constituent Assembly & Features', partNumber: 2, chapterNumber: '03B', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '03c', title: 'Drafting Process', part: 'Constituent Assembly & Features', partNumber: 2, chapterNumber: '03C', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '04', title: 'Salient Features', part: 'Constituent Assembly & Features', partNumber: 2, chapterNumber: '04', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '05', title: 'Union and Territory', part: 'Citizenship & Territory', partNumber: 3, chapterNumber: '05', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '06', title: 'Citizenship', part: 'Citizenship & Territory', partNumber: 3, chapterNumber: '06', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '07', title: 'Fundamental Rights', part: 'Rights & Principles', partNumber: 4, chapterNumber: '07', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '08', title: 'Directive Principles', part: 'Rights & Principles', partNumber: 4, chapterNumber: '08', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '09', title: 'Fundamental Duties', part: 'Rights & Principles', partNumber: 4, chapterNumber: '09', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '10', title: 'Amendment Procedure', part: 'Rights & Principles', partNumber: 4, chapterNumber: '10', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '11', title: 'Basic Structure', part: 'Rights & Principles', partNumber: 4, chapterNumber: '11', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '12', title: 'Union Executive', part: 'Union Executive & Legislature', partNumber: 5, chapterNumber: '12', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '13', title: 'Union Legislature', part: 'Union Executive & Legislature', partNumber: 5, chapterNumber: '13', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '14', title: 'State Executive', part: 'Union Executive & Legislature', partNumber: 5, chapterNumber: '14', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '15', title: 'State Legislature', part: 'Union Executive & Legislature', partNumber: 5, chapterNumber: '15', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '16', title: 'Supreme Court', part: 'Judiciary', partNumber: 6, chapterNumber: '16', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '17', title: 'High Courts', part: 'Judiciary', partNumber: 6, chapterNumber: '17', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '18', title: 'Subordinate Courts', part: 'Judiciary', partNumber: 6, chapterNumber: '18', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '19', title: 'Centre State Relations', part: 'Federalism & Emergency', partNumber: 7, chapterNumber: '19', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '20', title: 'Inter State Relations', part: 'Federalism & Emergency', partNumber: 7, chapterNumber: '20', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '21', title: 'Emergency Provisions', part: 'Federalism & Emergency', partNumber: 7, chapterNumber: '21', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '22', title: 'Panchayati Raj', part: 'Local & Tribal Governance', partNumber: 8, chapterNumber: '22', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '23', title: 'Municipalities', part: 'Local & Tribal Governance', partNumber: 8, chapterNumber: '23', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '24', title: 'Constitutional Bodies', part: 'Constitutional Bodies', partNumber: 9, chapterNumber: '24', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '25', title: 'Statutory Bodies', part: 'Constitutional Bodies', partNumber: 9, chapterNumber: '25', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '26', title: 'Election Commission', part: 'Constitutional Bodies', partNumber: 9, chapterNumber: '26', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '27', title: 'Union Public Service Commission', part: 'Constitutional Bodies', partNumber: 9, chapterNumber: '27', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '28', title: 'Electoral Reforms', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '28', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '29', title: 'Anti Defection Law', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '29', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '30', title: 'Representation of People Act', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '30', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '31', title: 'Voting Behaviour', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '31', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '32', title: 'Electoral Bonds', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '32', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '33', title: 'Coalition Politics', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '33', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '34', title: 'Governance Reforms', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '34', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '35', title: 'Lokpal and Lokayukta', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '35', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '36', title: 'Right to Information', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '36', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '37', title: 'Citizen Charter', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '37', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '38', title: 'E-Governance', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '38', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '39', title: 'MPPSC Exam Laboratory', part: 'Elections & Reforms', partNumber: 10, chapterNumber: '39', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
    ],
  },
  history: {
    slug: 'history',
    name: 'History & Culture',
    description: 'Modern History Rebuild (MH-01 to MH-20, Step 1 Open - view live evidence at /subject/history/modern)',
    color: 'amber',
    totalChapters: 20,
    completedChapters: 0,
    progress: 0,
    status: 'active',
    parts: [
      { number: 1, name: 'Ancient India', chapters: 8 },
      { number: 2, name: 'Medieval India', chapters: 8 },
      { number: 3, name: 'Modern India', chapters: 12 },
    ],
    chapters: [
      { id: '01', title: 'Ancient Sources and Stone Age', part: 'Ancient India', partNumber: 1, chapterNumber: '01', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '02', title: 'Indus Valley Civilization', part: 'Ancient India', partNumber: 1, chapterNumber: '02', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '03', title: 'Vedic Age and Philosophy', part: 'Ancient India', partNumber: 1, chapterNumber: '03', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '04', title: 'Mahajanapadas, Buddhism and Jainism', part: 'Ancient India', partNumber: 1, chapterNumber: '04', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '05', title: 'Mauryan Empire and Ashoka Dhamma', part: 'Ancient India', partNumber: 1, chapterNumber: '05', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '06', title: 'Post Mauryan Dynasties and Art', part: 'Ancient India', partNumber: 1, chapterNumber: '06', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '07', title: 'Gupta Empire Classical Age', part: 'Ancient India', partNumber: 1, chapterNumber: '07', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '08', title: 'Post Gupta, Harsha and Kannauj', part: 'Ancient India', partNumber: 1, chapterNumber: '08', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '09', title: 'Delhi Sultanate', part: 'Medieval India', partNumber: 2, chapterNumber: '09', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '10', title: 'Vijayanagara and Bahmani', part: 'Medieval India', partNumber: 2, chapterNumber: '10', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '11', title: 'Mughal Empire', part: 'Medieval India', partNumber: 2, chapterNumber: '11', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '12', title: 'Bhakti and Sufi Movements', part: 'Medieval India', partNumber: 2, chapterNumber: '12', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '13', title: 'Maratha Empire', part: 'Medieval India', partNumber: 2, chapterNumber: '13', status: 'in-progress', phase: 'P6', progress: 65, tasks: [] },
      { id: '14', title: 'Late Mughal Period', part: 'Medieval India', partNumber: 2, chapterNumber: '14', status: 'in-progress', phase: 'P6', progress: 60, tasks: [] },
      { id: '15', title: 'Sikh Empire', part: 'Medieval India', partNumber: 2, chapterNumber: '15', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '16', title: 'Advent of Europeans and Expansion', part: 'Modern India', partNumber: 3, chapterNumber: '16', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '17', title: 'Great Revolt of 1857', part: 'Modern India', partNumber: 3, chapterNumber: '17', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '18', title: 'Socio Religious Reform Movements', part: 'Modern India', partNumber: 3, chapterNumber: '18', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '19', title: 'Early Nationalism and INC', part: 'Modern India', partNumber: 3, chapterNumber: '19', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '20', title: 'Gandhian Era and Mass Movements', part: 'Modern India', partNumber: 3, chapterNumber: '20', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '21', title: 'Revolutionary Movements', part: 'Modern India', partNumber: 3, chapterNumber: '21', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '22', title: 'Peasant, Tribal and Trade Union Movements', part: 'Modern India', partNumber: 3, chapterNumber: '22', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '23', title: 'Subhas Bose, INA and Final Surge', part: 'Modern India', partNumber: 3, chapterNumber: '23', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '24', title: 'Partition, Independence and Integration', part: 'Modern India', partNumber: 3, chapterNumber: '24', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '25', title: 'Major Dynasties of Madhya Pradesh', part: 'Modern India', partNumber: 3, chapterNumber: '25', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '26', title: 'Tribal and Regional Freedom Fighters of MP', part: 'Modern India', partNumber: 3, chapterNumber: '26', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '27', title: 'World Heritage and Historic Monuments of MP', part: 'Modern India', partNumber: 3, chapterNumber: '27', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '28', title: 'Art, Architecture, Festivals and Literature of MP', part: 'Modern India', partNumber: 3, chapterNumber: '28', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
    ],
  },
  economy: {
    slug: 'economy',
    name: 'Economy & Banking',
    description: 'Macroeconomics, Monetary Policy, Banking & Madhya Pradesh Economy',
    color: 'emerald',
    totalChapters: 26,
    completedChapters: 6,
    progress: 23,
    status: 'active',
    parts: [
      { number: 1, name: 'Macroeconomics and Fiscal Policy', chapters: 10 },
      { number: 2, name: 'Indian Economic Development', chapters: 16 },
    ],
    chapters: [
      { id: '01', title: 'National Income Accounting', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '01', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '02', title: 'Money and Banking', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '02', status: 'completed', phase: 'P14', progress: 100, tasks: [] },
      { id: '03', title: 'Monetary Policy and RBI', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '03', status: 'in-progress', phase: 'P6', progress: 65, tasks: [] },
      { id: '04', title: 'Fiscal Policy and Budget', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '04', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '05', title: 'Inflation and Price Indices', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '05', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '06', title: 'Balance of Payments', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '06', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '07', title: 'International Trade', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '07', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '08', title: 'Public Finance', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '08', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '09', title: 'Taxation in India', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '09', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '10', title: 'Economic Planning', part: 'Macroeconomics and Fiscal Policy', partNumber: 1, chapterNumber: '10', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '11', title: 'Agriculture and Rural Development', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '11', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '12', title: 'Industry and Infrastructure', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '12', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '13', title: 'Services Sector', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '13', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '14', title: 'Poverty and Inequality', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '14', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '15', title: 'Employment and Labour', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '15', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '16', title: 'Human Development', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '16', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '17', title: 'Financial Markets', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '17', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '18', title: 'Insurance Sector', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '18', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '19', title: 'External Sector', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '19', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '20', title: 'Economic Reforms 1991', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '20', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '21', title: 'MP Economy Overview', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '21', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '22', title: 'MP Agriculture', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '22', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '23', title: 'MP Industry', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '23', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '24', title: 'MP Tourism', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '24', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '25', title: 'MP Budget', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '25', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '26', title: 'MP Schemes and Policies', part: 'Indian Economic Development', partNumber: 2, chapterNumber: '26', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
    ],
  },
  geography: {
    slug: 'geography',
    name: 'Geography & Environment',
    description: 'Physical, Economic, Social Geography & MP Physiographic Regions',
    color: 'teal',
    totalChapters: 22,
    completedChapters: 3,
    progress: 15,
    status: 'planned',
    parts: [
      { number: 1, name: 'Physical Geography', chapters: 8 },
      { number: 2, name: 'Geography of India and MP', chapters: 14 },
    ],
    chapters: [
      { id: '01', title: 'Geomorphology', part: 'Physical Geography', partNumber: 1, chapterNumber: '01', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '02', title: 'Climatology', part: 'Physical Geography', partNumber: 1, chapterNumber: '02', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '03', title: 'Oceanography', part: 'Physical Geography', partNumber: 1, chapterNumber: '03', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '04', title: 'Biogeography', part: 'Physical Geography', partNumber: 1, chapterNumber: '04', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '05', title: 'Environmental Geography', part: 'Physical Geography', partNumber: 1, chapterNumber: '05', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '06', title: 'Disaster Management', part: 'Physical Geography', partNumber: 1, chapterNumber: '06', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '07', title: 'Cartography and GIS', part: 'Physical Geography', partNumber: 1, chapterNumber: '07', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '08', title: 'Regional Planning', part: 'Physical Geography', partNumber: 1, chapterNumber: '08', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '09', title: 'Physiography of India', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '09', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '10', title: 'Drainage System', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '10', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '11', title: 'Climate of India', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '11', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '12', title: 'Soil and Natural Vegetation', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '12', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '13', title: 'Agriculture Geography', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '13', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '14', title: 'Mineral and Energy Resources', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '14', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '15', title: 'Industry and Transport', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '15', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '16', title: 'Population and Settlement', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '16', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '17', title: 'MP Physiography: Malwa and Bundelkhand', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '17', status: 'in-progress', phase: 'P6', progress: 55, tasks: [] },
      { id: '18', title: 'MP Physiography: Narmada Son and Satpura', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '18', status: 'in-progress', phase: 'P6', progress: 55, tasks: [] },
      { id: '19', title: 'MP Climate and Soil', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '19', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '20', title: 'MP Agriculture and Resources', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '20', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '21', title: 'MP Transport and Communication', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '21', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '22', title: 'MP Regional Development', part: 'Geography of India and MP', partNumber: 2, chapterNumber: '22', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
    ],
  },
  language: {
    slug: 'language',
    name: 'General English & Precis',
    description: 'General English, Administrative Voice, Translation & Precis',
    color: 'purple',
    totalChapters: 18,
    completedChapters: 1,
    progress: 5,
    status: 'planned',
    parts: [
      { number: 1, name: 'General English', chapters: 10 },
      { number: 2, name: 'Administrative English', chapters: 8 },
    ],
    chapters: [
      { id: '01', title: 'Parts of Speech', part: 'General English', partNumber: 1, chapterNumber: '01', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '02', title: 'Tenses', part: 'General English', partNumber: 1, chapterNumber: '02', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '03', title: 'Voice Transformation', part: 'General English', partNumber: 1, chapterNumber: '03', status: 'in-progress', phase: 'P6', progress: 45, tasks: [] },
      { id: '04', title: 'Narration', part: 'General English', partNumber: 1, chapterNumber: '04', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '05', title: 'Sentence Transformation', part: 'General English', partNumber: 1, chapterNumber: '05', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '06', title: 'Vocabulary', part: 'General English', partNumber: 1, chapterNumber: '06', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '07', title: 'Idioms and Phrases', part: 'General English', partNumber: 1, chapterNumber: '07', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '08', title: 'One Word Substitution', part: 'General English', partNumber: 1, chapterNumber: '08', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '09', title: 'Spotting Errors', part: 'General English', partNumber: 1, chapterNumber: '09', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '10', title: 'Comprehension', part: 'General English', partNumber: 1, chapterNumber: '10', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '11', title: 'Official Correspondence', part: 'Administrative English', partNumber: 2, chapterNumber: '11', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '12', title: 'Precis Writing', part: 'Administrative English', partNumber: 2, chapterNumber: '12', status: 'in-progress', phase: 'P6', progress: 40, tasks: [] },
      { id: '13', title: 'Essay Writing', part: 'Administrative English', partNumber: 2, chapterNumber: '13', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '14', title: 'Translation Hindi to English', part: 'Administrative English', partNumber: 2, chapterNumber: '14', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '15', title: 'Translation English to Hindi', part: 'Administrative English', partNumber: 2, chapterNumber: '15', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '16', title: 'Drafting Notes and Memos', part: 'Administrative English', partNumber: 2, chapterNumber: '16', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '17', title: 'Report Writing', part: 'Administrative English', partNumber: 2, chapterNumber: '17', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
      { id: '18', title: 'Administrative Glossary', part: 'Administrative English', partNumber: 2, chapterNumber: '18', status: 'queued', phase: 'P5', progress: 0, tasks: [] },
    ],
  },
};

export function getSubjectData(slug: string): Subject | null {
  return SUBJECTS_DATA[slug.toLowerCase()] || null;
}

export function getSubjectChapters(slug: string): Chapter[] {
  const subject = getSubjectData(slug);
  return subject ? subject.chapters : [];
}

export function getChapter(slug: string, chapterId: string): Chapter | null {
  if (!slug || !chapterId) return null;
  const chapters = getSubjectChapters(slug);
  if (!chapters || chapters.length === 0) return null;

  const cleanId = String(chapterId).trim().toLowerCase();

  // 1. Exact match on id (case-insensitive)
  const exact = chapters.find(c => c.id.toLowerCase() === cleanId);
  if (exact) return exact;

  // 2. Exact match on chapterNumber (case-insensitive)
  const numMatch = chapters.find(c => c.chapterNumber.toLowerCase() === cleanId);
  if (numMatch) return numMatch;

  // 3. Match without leading zeros (e.g. '1' matches '01' or '01a')
  const unpadded = cleanId.replace(/^0+/, '');
  const unpaddedMatch = chapters.find(c => {
    const cUnpadded = c.id.toLowerCase().replace(/^0+/, '');
    const cNumUnpadded = c.chapterNumber.toLowerCase().replace(/^0+/, '');
    return cUnpadded === unpadded || cNumUnpadded === unpadded;
  });
  if (unpaddedMatch) return unpaddedMatch;

  // 4. Prefix match (e.g. '01' matches '01a', '03' matches '03a')
  const prefixMatch = chapters.find(c => 
    c.id.toLowerCase().startsWith(cleanId) || 
    c.chapterNumber.toLowerCase().startsWith(cleanId)
  );
  if (prefixMatch) return prefixMatch;

  // 5. Fallback: if numeric index
  const index = parseInt(cleanId, 10);
  if (!isNaN(index) && index >= 1 && index <= chapters.length) {
    return chapters[index - 1];
  }

  return null;
}