// webapp/src/lib/mhShowcaseData.ts
// Read-only stage-evidence showcase data backed by MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.json
// (origin/arena/deepai-master-factory @ b6affc7f: 20/20 Step 1, 12/20 Step 2, 4/20 Step 3).
// Zero-Dash Invariant: 0 em-dashes, 0 en-dashes.

export interface SourceFile {
  filename: string;
  pages: number | null;
  status: string;
}

export interface ChapterFile {
  exists: boolean;
  json_ok: boolean;
  zero_dash_ok: boolean;
}

export interface ChapterRecord {
  chapter_id: string;
  title: string;
  squad: string;
  branch: string | null;
  commit_sha: string | null;
  step1_pushed: boolean;
  step2_pushed: boolean;
  step3_pushed: boolean;
  our_data_claims: number | null;
  independent_acceptance: string;
  files: {
    'c1-source-map.json': ChapterFile;
    'step1-validation.json': ChapterFile;
    'our-data.json': ChapterFile;
    'step2-validation.json': ChapterFile;
    'complete-data.json': ChapterFile;
    'step3-validation.json': ChapterFile;
  };
}

export interface SourceCorpusSummary {
  total_modern_pdfs: number;
  by_status: Record<string, number>;
  mp_gk_corpus: string;
  sources: SourceFile[];
}

export interface KiloVisualBranch {
  branch: string;
  commit_sha: string;
  status: string;
}

export interface LaneAlternateBranch {
  branch: string;
  commit_sha: string;
  status: string;
}

export interface Totals {
  step1_pushed: number;
  step2_pushed: number;
  step3_pushed: number;
  independent_accepted: number;
  json_files_checked: number;
  json_files_valid: number;
  zero_dash_files_valid: number;
}

export interface TocChapterHierarchy {
  id: string;
  title: string;
  squad: string;
  progress_status: string;
  source_derived_topics: Array<{
    heading: string;
    sources: string[];
  }>;
  proposed_gap_candidates: Array<{
    heading: string;
    tag: string;
    requires: string;
  }>;
  ocr_or_corpus_blockers: string[];
  svg_draft_crosswalk: string[];
}

export interface MhShowcaseData {
  generated_at_utc: string;
  current_gate: string;
  source_corpus_summary: SourceCorpusSummary;
  kilo_visual_branch: KiloVisualBranch;
  lane5_alternate_branch: LaneAlternateBranch;
  totals: Totals;
  chapters: ChapterRecord[];
  toc_hierarchies: Record<string, TocChapterHierarchy>;
}

export const MH_SHOWCASE_DATA: MhShowcaseData = {
  "generated_at_utc": "2026-11-27T17:58:40.816183+00:00",
  "current_gate": "STEP_1_OPEN / NO_BOOK_PASS / NO_DOWNSTREAM_PROMOTION",
  "source_corpus_summary": {
    "total_modern_pdfs": 25,
    "by_status": {
      "SCAN_OR_WATERMARK_OCR_NEEDED": 11,
      "TEXT_EXTRACTABLE": 13,
      "UNREADABLE_ERROR": 1
    },
    "mp_gk_corpus": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ does not exist)",
    "sources": [
      { "filename": "1.MODERNHISTORYSlides (1).pdf", "pages": 215, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "10.ModernHistory-1927-35supM.pdf", "pages": 29, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "11.ModernHistory-1935-47supM.pdf", "pages": 30, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "12.NewspapersandJournals.pdf", "pages": 2, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "13.reformers.pdf", "pages": 8, "status": "TEXT_EXTRACTABLE" },
      { "filename": "14.TheRevoltof1857.pdf", "pages": 7, "status": "TEXT_EXTRACTABLE" },
      { "filename": "15.tribalandpeasantsrevolt.pdf", "pages": 2, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "2.ModernHistory-syllabus (1).pdf", "pages": 15, "status": "TEXT_EXTRACTABLE" },
      { "filename": "3.Governors1773-1828infographic.pdf", "pages": 5, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "4.GGofIndia1833-1856infographics.pdf", "pages": 4, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "5.Viceroys1856-1948infographics.pdf", "pages": 10, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf", "pages": 26, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "7.ModeratePhase1858-1905.pdf", "pages": 11, "status": "TEXT_EXTRACTABLE" },
      { "filename": "8.ModernHistory-1905-1918supM.pdf", "pages": 14, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "9.ModernHistory-1918-27supM.pdf", "pages": 9, "status": "SCAN_OR_WATERMARK_OCR_NEEDED" },
      { "filename": "B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf", "pages": 616, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Ishita_Banerjee_Dube_History_of_Modern_India.pdf", "pages": 481, "status": "TEXT_EXTRACTABLE" },
      { "filename": "NCERT_Class_12_History_Part3_Modern.pdf", "pages": 178, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf", "pages": 805, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Spectrum_Modern_India_2020_Edition.pdf", "pages": 879, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Spectrum_Revision_Notes_Ch1_to_Ch38.pdf", "pages": 156, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Spectrum_Short_Notes.pdf", "pages": 83, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Tamil_Nadu_Board_Class_12_History_Modern.pdf", "pages": 203, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Udaan_Modern_History_2021.pdf", "pages": 104, "status": "TEXT_EXTRACTABLE" },
      { "filename": "Vision_2021_Modern_History.pdf", "pages": null, "status": "UNREADABLE_ERROR" }
    ]
  },
  "kilo_visual_branch": {
    "branch": "origin/arena/f3417d95-mp",
    "commit_sha": "0459f016",
    "status": "13 Modern History SVG compositions + webapp stage-evidence showcase pushed"
  },
  "lane5_alternate_branch": {
    "branch": "origin/arena/deepai-lane5-mh17-20",
    "commit_sha": "90cb7d50",
    "status": "Preserved partial Step 1/2 draft + MH-19/20 audit notes (superseding producer work is on origin/arena/squad-5-4-modern-history)"
  },
  "totals": {
    "step1_pushed": 20,
    "step2_pushed": 12,
    "step3_pushed": 4,
    "independent_accepted": 0,
    "json_files_checked": 56,
    "json_files_valid": 56,
    "zero_dash_files_valid": 56
  },
  "chapters": [
    {
      "chapter_id": "MH-01",
      "title": "Historiography, Sources & Advent of Europeans (1498-1740s)",
      "squad": "Squad 1",
      "branch": "origin/arena/deepai-squad1-mh01-04-v2",
      "commit_sha": "2d260ddc",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": true,
      "our_data_claims": 30,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step3-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true }
      }
    },
    {
      "chapter_id": "MH-02",
      "title": "Decline of Mughals, 18th Century Regional Polities & Early MP States",
      "squad": "Squad 1",
      "branch": "origin/arena/deepai-squad1-mh01-04-v2",
      "commit_sha": "2d260ddc",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": true,
      "our_data_claims": 32,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step3-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true }
      }
    },
    {
      "chapter_id": "MH-03",
      "title": "British Conquest of Bengal, Mysore & the Marathas (1757-1818)",
      "squad": "Squad 1",
      "branch": "origin/arena/deepai-squad1-mh01-04-v2",
      "commit_sha": "2d260ddc",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": true,
      "our_data_claims": 30,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step3-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true }
      }
    },
    {
      "chapter_id": "MH-04",
      "title": "Expansionist Machinery, Land Revenue & Economic Transformation (1773-1856)",
      "squad": "Squad 1",
      "branch": "origin/arena/deepai-squad1-mh01-04-v2",
      "commit_sha": "2d260ddc",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": true,
      "our_data_claims": 30,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step3-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true }
      }
    },
    {
      "chapter_id": "MH-05",
      "title": "Pre-1857 People's Resistance & Early Uprisings (1763-1856)",
      "squad": "Squad 2",
      "branch": "origin/arena/deepai-squad2-mh05-08",
      "commit_sha": null,
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 30,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-06",
      "title": "The Great Revolt of 1857 (Pan-India & Madhya Pradesh Epicenters)",
      "squad": "Squad 2",
      "branch": "origin/arena/deepai-squad2-mh05-08",
      "commit_sha": null,
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 24,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-07",
      "title": "The 1858 Settlement & Crown Administrative Evolution (1858-1905)",
      "squad": "Squad 2",
      "branch": "origin/arena/deepai-squad2-mh05-08",
      "commit_sha": null,
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 16,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-08",
      "title": "Socio-Religious & Cultural Reform Movements (19th Century)",
      "squad": "Squad 2",
      "branch": "origin/arena/deepai-squad2-mh05-08",
      "commit_sha": null,
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 18,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-09",
      "title": "Birth of Indian Nationalism & the Moderate Phase (1885-1905)",
      "squad": "Squad 3",
      "branch": "origin/arena/deepai-squad3-mh09-12",
      "commit_sha": "fcec2602",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-10",
      "title": "Militant Nationalism, Swadeshi Movement & Morley-Minto (1905-1909)",
      "squad": "Squad 3",
      "branch": "origin/arena/deepai-squad3-mh09-12",
      "commit_sha": "fcec2602",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-11",
      "title": "First Phase Revolutionary Activities & Home Rule League (1907-1918)",
      "squad": "Squad 3",
      "branch": "origin/arena/deepai-squad3-mh09-12",
      "commit_sha": "fcec2602",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-12",
      "title": "Emergence of Gandhi, Montford 1919 & Khilafat-Non-Cooperation (1915-1927)",
      "squad": "Squad 3",
      "branch": "origin/arena/deepai-squad3-mh09-12",
      "commit_sha": "fcec2602",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-13",
      "title": "Simon Commission, Poorna Swaraj & Civil Disobedience (1927-1934)",
      "squad": "Squad 4",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-14",
      "title": "GOI Act 1935, Congress Ministries & the Tripuri Crisis (1935-1939)",
      "squad": "Squad 4",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-15",
      "title": "Second Phase Revolutionaries, Left, Peasant, Tribal & Labour Movements (1920-1945)",
      "squad": "Squad 4",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-16",
      "title": "World War II, Cripps Mission, Quit India 1942 & Parallel Governments (1939-1944)",
      "squad": "Squad 4",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-17",
      "title": "Subhas Chandra Bose, Azad Hind Fauj (INA), Red Fort Trials & RIN Mutiny (1943-1946)",
      "squad": "Squad 5",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 14,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-18",
      "title": "Post-War Transfers, Cabinet Mission, Partition, Independence & Integration (1944-1948)",
      "squad": "Squad 5",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 12,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-19",
      "title": "Evolution of Indian Press, Education, Civil Services & Judiciary (Colonial Pillars)",
      "squad": "Squad 5",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 15,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-20",
      "title": "Madhya Pradesh & Subaltern Freedom Fighters Master Chronicle (1818-1956)",
      "squad": "Squad 5",
      "branch": "origin/arena/squad-5-4-modern-history",
      "commit_sha": "800468b8",
      "step1_pushed": true,
      "step2_pushed": true,
      "step3_pushed": false,
      "our_data_claims": 6,
      "independent_acceptance": "PENDING",
      "files": {
        "c1-source-map.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step1-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "our-data.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "step2-validation.json": { "exists": true, "json_ok": true, "zero_dash_ok": true },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    }
  ],
  "toc_hierarchies": {
    "MH-01": {
      "id": "MH-01",
      "title": "Historiography, Sources & Advent of Europeans (1498-1740s)",
      "squad": "Squad 1",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Sources, Archives, Travelogues & Periodicals",
          "sources": ["Spectrum 2020 Ch.1 (pr.1, sh.32)", "Spectrum 2017 Ch.1 (pr.3, sh.34)", "Banerjee-Dube Prologue (p.xv)"]
        },
        {
          "heading": "Major Historiographical Schools (Colonial, Nationalist, Marxist, Subaltern)",
          "sources": ["Spectrum 2020 Ch.2 (pr.13, sh.44)", "Spectrum 2017 Ch.2 (pr.15, sh.46)", "Banerjee-Dube Ch.1 (pr.2, sh.18)"]
        },
        {
          "heading": "Portuguese, Dutch, English, French & Danish Arrivals and Carnatic Rivalry",
          "sources": ["Spectrum 2020 Ch.3 (pr.21, sh.52)", "Spectrum 2017 Ch.3 (pr.25, sh.55)", "Banerjee-Dube Ch.2 (pr.42, sh.58)", "Udaan Ch.1 (pr.1, sh.5)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Institutional Comparison: Joint-Stock EIC vs State-Backed Iberian/French Models",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "Owner TOC confirmation + Step 2 source synthesis"
        }
      ],
      "ocr_or_corpus_blockers": ["6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf (26p, OCR pending)", "B_L_Grover (616p, OCR pending)"],
      "svg_draft_crosswalk": []
    },
    "MH-02": {
      "id": "MH-02",
      "title": "Decline of Mughals, 18th Century Regional Polities & Early MP States",
      "squad": "Squad 1",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Mughal Decline Debate & Successor/Rebel Polities (Bengal, Awadh, Hyderabad, Mysore, Marathas, Sikhs)",
          "sources": ["Spectrum 2020 Ch.4 (pr.59, sh.90)", "Spectrum 2017 Ch.4 (pr.64, sh.94)", "Banerjee-Dube Ch.1 (pr.2-41, sh.18-57)", "Udaan Ch.1 (pr.1)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "18th-Century Malwa, Holkar (Indore), Scindia (Gwalior), Bhopal & Baghelkhand Statecraft",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent) + archival verification"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)", "B_L_Grover (OCR pending)", "6.ModernHistory-EuropeanExpansionbefore1857supM (OCR pending)"],
      "svg_draft_crosswalk": ["mh-25-mp-dynasties-statecraft.svg (colonial Holkar/Scindia/Bhopal/Rewa slice only)"]
    },
    "MH-03": {
      "id": "MH-03",
      "title": "British Conquest of Bengal, Mysore & the Marathas (1757-1818)",
      "squad": "Squad 1",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Plassey 1757, Buxar 1764, Treaty of Allahabad 1765 & Dual Government",
          "sources": ["Spectrum 2020 Ch.5 (pr.81, sh.112)", "Spectrum 2017 Ch.5 (pr.88, sh.118)", "Banerjee-Dube Ch.2 (pr.42-79, sh.58-95)", "TN Class 12 L.1 (pr.1, sh.6)"]
        },
        {
          "heading": "Anglo-Mysore Wars, Anglo-Maratha Wars (Salbai 1782, Bassein 1802, 1817-18) & Pindari/Sagar-Narmada Transition",
          "sources": ["Spectrum 2020 Ch.5 (pr.81, sh.112)", "Spectrum 2017 Ch.5 (pr.88, sh.118)", "TN Class 12 L.3-4 (pr.24, 37; sh.18, 25)", "Udaan Ch.2 (pr.7)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Battle of Mahidpur (1817), Mandasor Treaty & Appa Saheb Bhonsle in Mahakoshal",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "MP sources + Owner TOC confirmation"
        }
      ],
      "ocr_or_corpus_blockers": ["B_L_Grover (OCR pending)", "history/resource/mp_gk/ ABSENT"],
      "svg_draft_crosswalk": ["mh-02-dual-government-1765-flow.svg (conflict: currently named mh-02)"]
    },
    "MH-04": {
      "id": "MH-04",
      "title": "Expansionist Machinery, Land Revenue & Economic Transformation (1773-1856)",
      "squad": "Squad 1",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Regulating Act 1773, Pitt's India Act 1784 & Charter Acts 1813, 1833, 1853",
          "sources": ["Spectrum 2020 Ch.26 (pr.501, sh.532)", "Spectrum 2017 Ch.26 (pr.563, sh.586)", "TN Class 12 L.1-6 (pr.1-56, sh.6-35)", "Udaan Ch.18 (pr.72)"]
        },
        {
          "heading": "Ring-Fence, Subsidiary Alliance, Doctrine of Lapse, Sindh & Sikh Wars",
          "sources": ["Spectrum 2020 Ch.5 (pr.81, sh.112)", "Spectrum 2017 Ch.5 (pr.88, sh.118)", "TN Class 12 L.3-6 (pr.24-56)"]
        },
        {
          "heading": "Permanent Settlement, Ryotwari, Mahalwari, Deindustrialization & Economic Impact",
          "sources": ["Spectrum 2020 Ch.27-28 (pr.532, 541; sh.563, 572)", "Spectrum 2017 Ch.27-28 (pr.597, 607; sh.620, 630)", "TN Class 12 L.7 (pr.66, sh.40)", "Udaan Ch.15-16 (pr.66, 68)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Mahalwari Operations in Saugor & Nerbudda Territories Pre-1857",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "MP/district gazetteer evidence"
        }
      ],
      "ocr_or_corpus_blockers": ["NCERT Part III Theme 10 (printed 257 / sheet 3 headers readable only, OCR pending)", "3.Governors1773-1828infographic.pdf (5p, OCR pending)"],
      "svg_draft_crosswalk": ["mh-01-regulating-act-1773-comparison.svg (renamed target)", "mh-03-pitt-india-act-1784-board.svg (renamed target)", "mh-04-charter-acts-1813-1853-timeline.svg"]
    },
    "MH-05": {
      "id": "MH-05",
      "title": "Pre-1857 People's Resistance & Early Uprisings (1763-1856)",
      "squad": "Squad 2",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Santhal Hul 1855-56, Bhil Uprisings, Paika Rebellion 1817, Wahabi/Faraizi Movements",
          "sources": ["Spectrum 2020 Ch.8 (pr.154, sh.169)", "Spectrum 2017 Ch.8 (pr.165, sh.179)", "Banerjee-Dube Ch.3 (pr.103, sh.124)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "MP Tribal Resistance Links (Bundelkhand, Mahakoshal Pre-1857)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)", "15.tribalandpeasantsrevolt.pdf (2p, OCR pending)"],
      "svg_draft_crosswalk": []
    },
    "MH-06": {
      "id": "MH-06",
      "title": "The Great Revolt of 1857 (Pan-India & Madhya Pradesh Epicenters)",
      "squad": "Squad 2",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Causes, Course, Leaders & Suppression of the Revolt of 1857",
          "sources": ["Spectrum 2020 Ch.9 (pr.173, sh.188)", "Spectrum 2017 Ch.9 (pr.188, sh.204)", "Banerjee-Dube Ch.3 (pr.124-145, sh.145-166)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "MP Revolt Centers (Indore, Gwalior, Mandla, Sagar, Vidisha)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)", "14.TheRevoltof1857.pdf (7p)"],
      "svg_draft_crosswalk": []
    },
    "MH-07": {
      "id": "MH-07",
      "title": "The 1858 Settlement & Crown Administrative Evolution (1858-1905)",
      "squad": "Squad 2",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "GOI Act 1858, Queen's Proclamation, Secretary of State, Viceroy, Indian Civil Service",
          "sources": ["Spectrum 2020 Ch.26 (pr.501, sh.532)", "Spectrum 2017 Ch.26 (pr.563, sh.586)", "Banerjee-Dube Ch.4 (pr.167, sh.189)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Section 41 Majority Financial Concurrence Verification",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "GOI Act 1858 Section 41 + Section 11 tenure verification"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-08": {
      "id": "MH-08",
      "title": "Socio-Religious & Cultural Reform Movements (19th Century)",
      "squad": "Squad 2",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Brahmo Samaj, Arya Samaj, Ramakrishna Mission, Prarthana Samaj, Theosophical Society",
          "sources": ["Spectrum 2020 Ch.10 (pr.195, sh.210)", "Spectrum 2017 Ch.10 (pr.208, sh.223)", "Banerjee-Dube Ch.4 (pr.167-189, sh.189-211)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "MP Reform Links (Gwalior, Indore, Bhopal)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-09": {
      "id": "MH-09",
      "title": "Birth of Indian Nationalism & the Moderate Phase (1885-1905)",
      "squad": "Squad 3",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "INC Foundation 1885, Moderate Leaders, Methods, Achievements & Limitations",
          "sources": ["Spectrum 2020 Ch.13 (pr.253, sh.272)", "Spectrum 2017 Ch.13 (pr.273, sh.292)", "Banerjee-Dube Ch.5 (pr.211, sh.234)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Moderate Phase MP Delegates & Early Provincial Links",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "MP records + INC session proceedings verification"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-10": {
      "id": "MH-10",
      "title": "Militant Nationalism, Swadeshi Movement & Morley-Minto (1905-1909)",
      "squad": "Squad 3",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Swadeshi & Boycott, Surat Split 1907, Morley-Minto Reforms 1909, Muslim League",
          "sources": ["Spectrum 2020 Ch.14-15 (pr.275, 294; sh.299, 319)", "Spectrum 2017 Ch.14-15 (pr.295, 317; sh.315, 338)", "Banerjee-Dube Ch.5 (pr.234-255, sh.234-255)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Swadeshi in MP (Jabalpur, Nagpur, Nagpuri Links)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-11": {
      "id": "MH-11",
      "title": "First Phase Revolutionary Activities & Home Rule League (1907-1918)",
      "squad": "Squad 3",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Revolutionary Activities (India House, Ghadar, Bengal), Home Rule League (Tilak, Besant)",
          "sources": ["Spectrum 2020 Ch.16-17 (pr.322, 340; sh.347, 371)", "Spectrum 2017 Ch.16-17 (pr.347, 379; sh.370, 404)", "Banerjee-Dube Ch.5 (pr.255-277, sh.255-277)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Revolutionary Links to MP (India House, Ghadar)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "Archival verification"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-12": {
      "id": "MH-12",
      "title": "Emergence of Gandhi, Montford 1919 & Khilafat-Non-Cooperation (1915-1927)",
      "squad": "Squad 3",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Gandhi's Return 1915, Champaran, Ahmedabad, Kheda, Rowlatt Act, Jallianwala Bagh, Non-Cooperation",
          "sources": ["Spectrum 2020 Ch.18-19 (pr.357, 366; sh.388, 397)", "Spectrum 2017 Ch.18-19 (pr.398, 408; sh.423, 433)", "Banerjee-Dube Ch.6 (pr.277-303, sh.277-303)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Non-Cooperation in MP (Jabalpur, Nagpur)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-13": {
      "id": "MH-13",
      "title": "Simon Commission, Poorna Swaraj & Civil Disobedience (1927-1934)",
      "squad": "Squad 4",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Simon Commission 1927, Nehru Report 1928, Lahore 1929, Dandi March, Civil Disobedience",
          "sources": ["Spectrum 2020 Ch.20-21 (pr.388, 416; sh.419, 447)", "Spectrum 2017 Ch.20-21 (pr.427, 467; sh.452, 491)", "Banerjee-Dube Ch.8 (pr.320-346, sh.320-362)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Civil Disobedience in MP (Salt Satyagraha, Jungle Satyagraha)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["10.ModernHistory-1927-35supM.pdf (29p, OCR pending)", "history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-14": {
      "id": "MH-14",
      "title": "GOI Act 1935, Congress Ministries & the Tripuri Crisis (1935-1939)",
      "squad": "Squad 4",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "GOI Act 1935, 1937 Elections, Congress Ministries, Tripuri Crisis 1939",
          "sources": ["Spectrum 2020 Ch.20-21 & Ch.26", "Spectrum 2017 Ch.20-21 & Ch.26", "Banerjee-Dube Ch.9 (pr.346, sh.362)", "TN Class 12 L.19 (pr.194)", "Udaan Ch.13 & 18"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "CP & Berar Khare-Shukla Ministerial Crisis 1938 & 1939 Tripuri Session (Jabalpur MP)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "MP records + Tripuri proceedings verification"
        }
      ],
      "ocr_or_corpus_blockers": ["10.ModernHistory-1927-35supM.pdf (OCR pending)", "11.ModernHistory-1935-47supM.pdf (30p, OCR pending)", "history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-15": {
      "id": "MH-15",
      "title": "Second Phase Revolutionaries, Left, Peasant, Tribal & Labour Movements (1920-1945)",
      "squad": "Squad 4",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "HRA/HSRA (Bhagat Singh, Azad), Chittagong Armoury, CPI/CSP Left, Peasant Movements, AITUC",
          "sources": ["Spectrum 2020 Ch.17, 31-32 (pr.340, 574, 585; sh.371, 605, 616)", "Spectrum 2017 Ch.17, 31-32 (pr.379, 644, 657; sh.404, 667, 680)", "Banerjee-Dube Ch.8", "Udaan Ch.17 (pr.70)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "1931 Jhansi-Orchha/Pranpura MP Revolutionary Linkages & Chandrashekhar Azad (Alirajpur/Orchha)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["15.tribalandpeasantsrevolt.pdf (2p, OCR pending)", "history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-16": {
      "id": "MH-16",
      "title": "World War II, Cripps Mission, Quit India 1942 & Parallel Governments (1939-1944)",
      "squad": "Squad 4",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "WWII Resignations, August Offer 1940, Individual Satyagraha, Cripps Mission 1942",
          "sources": ["Spectrum 2020 Ch.22 (pr.416, sh.447)", "Spectrum 2017 Ch.22 (pr.467, sh.491)", "Banerjee-Dube Ch.10 (pr.386, sh.402)", "Udaan Ch.14 (pr.56)"]
        },
        {
          "heading": "Quit India 1942, Underground Networks, Parallel Governments",
          "sources": ["Spectrum 2020 Ch.23 (pr.447, sh.478)", "Spectrum 2017 Ch.23 (pr.501, sh.525)", "TN Class 12 L.16 (pr.158)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "1942 Quit India in Jabalpur, Betul, Mandla, Sagar, Vidisha & Rewa (Chawal Andolan)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["11.ModernHistory-1935-47supM.pdf (30p, OCR pending)", "history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": ["mh-20-gandhian-mass-movements.svg (Quit India overlap; legacy H20 ID)"]
    },
    "MH-17": {
      "id": "MH-17",
      "title": "Subhas Chandra Bose, Azad Hind Fauj (INA), Red Fort Trials & RIN Mutiny (1943-1946)",
      "squad": "Squad 5",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "INA Evolution, Provisional Government of Free India, Red Fort Trials (1945) & RIN Mutiny (Feb 1946)",
          "sources": ["Spectrum 2020 Ch.23-24 (pr.447, 462; sh.478, 493)", "Spectrum 2017 Ch.23-24 (pr.501, 518; sh.525, 542)", "Banerjee-Dube Ch.10 (pr.386, sh.402)", "Udaan Ch.14 (pr.56)", "2.ModernHistory-syllabus p.14"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "MP INA Cadres (Colonel Gurbaksh Singh Dhillon settlement in Shivpuri / MP connections)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "Archival verification"
        }
      ],
      "ocr_or_corpus_blockers": ["11.ModernHistory-1935-47supM.pdf (OCR pending)"],
      "svg_draft_crosswalk": []
    },
    "MH-18": {
      "id": "MH-18",
      "title": "Post-War Transfers, Cabinet Mission, Partition, Independence & Integration (1944-1948)",
      "squad": "Squad 5",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "CR Formula, Desai-Liaquat, Wavell Plan, Cabinet Mission 1946, Direct Action, Mountbatten Plan & Indian Independence Act 1947",
          "sources": ["Spectrum 2020 Ch.24-25 (pr.462, 491; sh.493, 522)", "Spectrum 2017 Ch.24-25 (pr.518, 550; sh.542, 574)", "Banerjee-Dube Ch.10-11 (pr.386, 436)"]
        },
        {
          "heading": "Princely States Integration, Constitution Making & Early Post-Independence Consolidation",
          "sources": ["Spectrum 2020 Ch.33-39 (pr.590-653, sh.621-684)", "Spectrum 2017 Ch.33-38 (pr.665-713, sh.687-735)", "TN Class 12 L.20 (pr.206, sh.115)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Bhopal Merger Movement (1949) & Part-C/Part-B Integration Leading to 1956 MP Reorganization",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ absent)"
        }
      ],
      "ocr_or_corpus_blockers": ["NCERT Part III Theme 14-15 (printed 376, 405; sheets 122, 151, OCR pending)", "11.ModernHistory-1935-47supM.pdf (OCR pending)", "history/resource/mp_gk/ ABSENT (BLOCKED_MISSING_CORPUS)"],
      "svg_draft_crosswalk": []
    },
    "MH-19": {
      "id": "MH-19",
      "title": "Evolution of Indian Press, Education, Civil Services & Judiciary (Colonial Pillars)",
      "squad": "Squad 5",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Development of Indian Press (Hickey 1780, Metcalfe, Vernacular Press Act 1878, Press Acts)",
          "sources": ["Spectrum 2020 Ch.29 (pr.557, sh.588)", "Spectrum 2017 Ch.29 (pr.625, sh.648)", "Udaan Ch.19 (pr.80)"]
        },
        {
          "heading": "Education Policies (Macaulay 1835, Wood's Despatch 1854, Hunter, Sadler, Wardha) & Judiciary/Civil Services",
          "sources": ["Spectrum 2020 Ch.26 & Ch.30 (pr.501, 563; sh.532, 594)", "Spectrum 2017 Ch.26 & Ch.30 (pr.563, 632; sh.586, 655)", "TN Class 12 L.8 (pr.76)", "Udaan Ch.18 & 20 (pr.72, 84)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Statutory Transitions (BNS/BNSS/BSA 2023 effective 1 July 2024 vs 1860/1872 colonial codes, with dated source review)",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "Primary bare-act texts + Step 4 current-affairs dating gate"
        }
      ],
      "ocr_or_corpus_blockers": ["12.NewspapersandJournals.pdf (2p chart, OCR pending)"],
      "svg_draft_crosswalk": []
    },
    "MH-20": {
      "id": "MH-20",
      "title": "Madhya Pradesh & Subaltern Freedom Fighters Master Chronicle (1818-1956)",
      "squad": "Squad 5",
      "progress_status": "STEP_1_PROPOSAL_UNACCEPTED",
      "source_derived_topics": [
        {
          "heading": "Limited National-Book Mentions of MP Archives (Gwalior, Indore, Bhopal, Rewa in Spectrum Ch.1) & National Tribal Frame",
          "sources": ["Spectrum 2020 Ch.1", "Spectrum 2017 Ch.1 (sh.37, pr.6)", "Udaan Ch.22 (Bhils/regional notes)"]
        }
      ],
      "proposed_gap_candidates": [
        {
          "heading": "Unified MP Timeline (Mahakoshal, Malwa/Madhya Bharat, Vindhya Pradesh, Bhopal 1818-1956): Chain Singh, Bundela 1842, 1857 MP Centers, Tantya Bhil, Flag Satyagraha 1923, Jungle Satyagraha 1930, Charan Paduka 1931, Tripuri 1939, Quit India MP 1942, Bhopal Merger 1949, 1 Nov 1956 State Formation",
          "tag": "PROPOSED_GAP_CANDIDATE",
          "requires": "BLOCKED_MISSING_CORPUS (history/resource/mp_gk/ ABSENT) + MP gazetteer/primary evidence"
        }
      ],
      "ocr_or_corpus_blockers": ["history/resource/mp_gk/ ABSENT (CRITICAL BLOCKER for entire MP regional spine)", "15.tribalandpeasantsrevolt.pdf (2p, OCR pending)"],
      "svg_draft_crosswalk": ["mh-26-mp-resistance-timeline.svg (legacy H26 ID; belongs here)"]
    }
  }
};
