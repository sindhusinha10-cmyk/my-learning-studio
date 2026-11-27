// webapp/src/lib/mhShowcaseData.ts
// Read-only stage-evidence showcase data backed by MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.json
// (origin/arena/deepai-master-factory @ 97ae4a7d). Zero-Dash Invariant: 0 em-dashes, 0 en-dashes.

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

export interface MhShowcaseData {
  generated_at_utc: string;
  current_gate: string;
  source_corpus_summary: SourceCorpusSummary;
  kilo_visual_branch: KiloVisualBranch;
  lane5_alternate_branch: LaneAlternateBranch;
  totals: Totals;
  chapters: ChapterRecord[];
}

export const MH_SHOWCASE_DATA: MhShowcaseData = {
  "generated_at_utc": "2026-11-27T17:51:20.896320+00:00",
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
    "commit_sha": "45c53bca",
    "status": "13 Modern History SVG compositions + manifest pushed; webapp stage-evidence UI NOT YET BUILT/PUSHED"
  },
  "lane5_alternate_branch": {
    "branch": "origin/arena/deepai-lane5-mh17-20",
    "commit_sha": "90cb7d50",
    "status": "Preserved partial Step 1/2 draft + MH-19/20 audit notes (superseding producer work is on origin/arena/squad-5-4-modern-history)"
  },
  "totals": {
    "step1_pushed": 16,
    "step2_pushed": 8,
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
      "branch": null,
      "commit_sha": null,
      "step1_pushed": false,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "NOT_PUSHED",
      "files": {
        "c1-source-map.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step1-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-06",
      "title": "The Great Revolt of 1857 (Pan-India & Madhya Pradesh Epicenters)",
      "squad": "Squad 2",
      "branch": null,
      "commit_sha": null,
      "step1_pushed": false,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "NOT_PUSHED",
      "files": {
        "c1-source-map.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step1-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-07",
      "title": "The 1858 Settlement & Crown Administrative Evolution (1858-1905)",
      "squad": "Squad 2",
      "branch": null,
      "commit_sha": null,
      "step1_pushed": false,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "NOT_PUSHED",
      "files": {
        "c1-source-map.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step1-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "complete-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step3-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false }
      }
    },
    {
      "chapter_id": "MH-08",
      "title": "Socio-Religious & Cultural Reform Movements (19th Century)",
      "squad": "Squad 2",
      "branch": null,
      "commit_sha": null,
      "step1_pushed": false,
      "step2_pushed": false,
      "step3_pushed": false,
      "our_data_claims": null,
      "independent_acceptance": "NOT_PUSHED",
      "files": {
        "c1-source-map.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step1-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "our-data.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
        "step2-validation.json": { "exists": false, "json_ok": false, "zero_dash_ok": false },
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
  ]
};