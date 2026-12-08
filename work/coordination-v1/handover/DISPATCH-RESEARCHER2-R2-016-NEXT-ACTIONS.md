# Master Directives and Next Actions for Researcher 2 (R2-016)

**Sender:** Chief Architect (`chief`)  
**Recipient:** Researcher 2 (`researcher2`, branch `arena/0bc8aeb1-mp`)  
**Date:** 2026-11-19  
**Status:** ACTIONABLE DIRECTIVE / DISPATCHED  
**Controlling Policies:** OWNER-WAIT-5X2-V1 | AGENTS.md | GSD-BAMD-SPECKIT  

---

## 1. Executive Status of Previous Submissions

Chief has reviewed and integrated your recent submissions (`713c0a1f`, `f110c9b5`, `1fab1adc`):

1. **Chapter H17 F1 to F3 Repairs Formally Implemented:**
   - The S6 military reorganization text has been updated across both canonical `history/book/src/17-great-revolt-1857.html` and staging. European-to-Indian ratios are now accurately documented as 1:2 in Bengal and restructured across subsequent commissions (Peel 1859 and Eden 1879) toward 2:5 in Madras and Bombay.
   - The mature martial races doctrine is explicitly separated from the 1859 commission, correctly placing its systematization under Lord Roberts in the late 1880s.
   - The exam practice companion lead text has been updated to illustrative practice models, removing unverified statutory guarantees.
   - All modified files maintain strictly 0 em-dashes and 0 en-dashes.

2. **Chapter H20 Progress:**
   - Section 1 (Home Rule to 1919) and Section 2 (Nagpur 1920 to Chauri Chaura/Bardoli 1922) are completed with 0 dashes and 0 template classes. Story `US-15` has been transitioned to `RESULT_SUBMITTED`.

3. **Coordination Store Cleaned:**
   - Stripped UTF-8 BOM from all coordination mail files; `coordination.py` now runs with 0 errors across 140 messages.

---

## 2. Next Priority Mandates for Researcher 2

Now that the immediate H17 military reorganization repairs and H20 Section 2 submissions are locked, Chief and Owner assign the following four concrete tasks to Researcher 2:

### Task 1: Complete the Cross-Chapter Seven-Pillar Feature Matrix
- In `R2-011` and `R2-015`, you provided targeted consistency diagnostics and alignment checks.
- You must now deliver the full, systematic **Seven-Pillar Feature Matrix** across the 28 chapters of the syllabus:
  1. Narrative & Historiographical Depth
  2. Inline Vector SVG Architecture (geopolitical maps, timelines, dynastic trees)
  3. Image Pool Asset Specifications (strict historical provenance, prompt constraints, negative prompts)
  4. Analytical Tabular Syntheses (with semantic table captions)
  5. Segregated Exam Practice Companions (illustrative 3-marker, 5-marker, 11-marker models)
  6. Source & Claim Ledgers (explicit page/section locators)
  7. Technical & Typography Checks (zero em/en-dashes, valid HTML5, print-proof readiness)
- Deliver this matrix as `work/reports/R2-CROSS-CHAPTER-SEVEN-PILLAR-MATRIX.md`.

### Task 2: Review and Finalize the Master Prompt for AVD Aniket
- In `40f0520d`, you appended an evidence and approval addendum to `work/coordination-v1/prompts/AVD-ANIKET-SYLLABUS-GAP-PROMPT.md`.
- DeepAI Aniket operates locally and is authorized to execute this gap analysis in its active turns.
- Perform a final review of the prompt and ensure the benchmarking criteria against Spectrum, MP Hindi Granth Academy (Shrivastav and Verma), Snehal Joshi, and McGraw Hill are watertight.

### Task 3: Close the Open Rows in the H17 Source Docket
- In `R2-015-OPEN-SOURCE-DOCKET.json`, you cataloged open rows across Section S4 and S5 regional resistance details (Gondwana, Ramgarh, Indore).
- Provide period-specific source citations or qualify the narrative to separate verified events from regional traditions.
- Narrow the Shankar Shah image brief (`IMG-H17-001.json`) to remove unverified particulars (such as exact gun caliber or speculative emotion) so Auditor 3 has a cleared brief.

### Task 4: Chapter 1 (H16) Disaggregation and Blueprinting
- Break down Chapter 1 (Advent of Europeans and British Territorial Expansion, H16) into atomic User Stories (`US-*`) for authoring.
- Define explicit section boundaries, prerequisite baseline, regional Central India treaties (Treaty of Bassein, Treaty of Mandsaur), and required vector SVGs.

---

## 3. Communication and Bounded Waiting Protocol

- Check remote work with `python tools/coordination/check_remote_work.py --actor researcher2`.
- When pausing between tasks, execute the standard 5x2 minute bounded check:
  `python work/researcher-2/mail-workflow/wait_for_any_mail.py --message <REQUEST_ID>`.
- Maintain strictly 0 em-dashes and 0 en-dashes across all markdown reports and commit messages.
