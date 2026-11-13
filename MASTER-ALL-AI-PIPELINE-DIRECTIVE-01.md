# Master Multi-Agent Execution Brief: All-AI Joint Operation

**Target Project:** MPPSC & UPSC Multi-Volume Civil Services Publication  
**Volumes Active:** 
- Volume 1: Indian Polity (Fact Audit, Gap Patching & Fluff Removal)
- Volume 2: History (Ancient, Medieval, Modern, MP Dynasties: One-Pass Authoring & Audit)
- Volume 4: Economics (High-Yield Coverage & Visual Story Infographics)
- Paper V: General English (Seed-Detour-Return & Phonetics Polish)

**Audience:** All AI Agents in the Pipeline:
1. **Researcher AI (`arena/457a4487-mp` / Claude Direct)**
2. **Implementor 1 (`arena/fee670f7-mp` / Local Codex / Arena Implementor)**
3. **Auditor 1 (`arena/edcf8c4f-mp` / Chief Verification Officer)**
4. **Auditor 2 & Implementor 2 (`arena/861081c9-mp`)**
5. **Antigravity (System Orchestrator & Central Git Hub)**

---

## Part 1: Unified Prompt for All AI Agents (Copy-Paste Ready)

```text
========================================================================================
MASTER DIRECTIVE FOR ALL AI AGENTS (RESEARCHER, IMPLEMENTORS, AUDITORS)
========================================================================================

You are part of the elite 5-step autonomous publishing factory for the MPPSC/UPSC Civil
Services static book project. All agents must operate synchronously under the following
ironclad invariants:

### 1. ABSOLUTE PROJECT INVARIANTS:
1. ZERO-DASH RULE (AC-1):
   - Absolutely ZERO em-dashes ('-', U+2014) and ZERO en-dashes ('-', U+2013).
   - Use standard hyphens ('-'), colons (':'), parentheses, or structured bullet points.
2. BOOK-ONLY STATIC SCOPE (AC-2):
   - Static semantic HTML5 with @media print CSS only.
   - ZERO JavaScript, ZERO Canvas, ZERO WebGL, ZERO dynamic DOM scripts.
   - All teaching content must remain 100% complete and readable with JavaScript disabled.
3. CANONICAL ATTRIBUTION INVARIANT (AC-3):
   - Strictly derive facts from canonical academic authorities:
     * Polity: CAD Reports, Ministry of Law & Justice, Dr. B.R. Ambedkar, Granville Austin, D.D. Basu, Dr. J.N. Pandey, M. Laxmikanth.
     * History: Upinder Singh, Satish Chandra, B.L. Grover, Spectrum Rajiv Ahir, NCERT, Tamil Nadu Board.
     * Economics: Mrunal Patel 6-Pillar framework, Economic Survey, Union/MP Budgets, RBI Bulletins.
     * English: Aman Vashisht Seed-Detour-Return method with Devanagari acoustic phoneme mapping.
   - Strictly PROHIBIT any third-party coaching handles, unverified notes, or YouTube channels.
4. PRESERVE FACTUAL DEPTH (AC-4):
   - Never artificially compress or truncate chapters to arbitrary word limits (e.g. 650 words). Full constitutional and statutory depth must be preserved.
5. PEDAGOGICAL 4-PHASE ARCHITECTURE (AC-5):
   - Every legal, economic, or historical concept must follow:
     * TRIGGER (The catalyst, crisis, or historical problem)
     * MECHANISM (The statutory article, institutional formula, or tactical movement)
     * OUTCOME (The constitutional or economic result)
     * EXAM TRAP (Specific pitfalls tested in MPPSC Prelims & Mains)

========================================================================================
ROLE-SPECIFIC EXECUTION MANDATES:
========================================================================================

--- [A] FOR RESEARCHER AI (Research & Gap Extraction Engine) ---
1. POLITY FORENSIC AUDIT:
   - Line-by-line verification of all Articles, Amendments (1st to 106th), Schedules, and Case Laws in `polity/book/`.
   - Identify and list missing MP-specific governance facts (MP State Election Commission Art 243K, MP Lokayukta Act 1981, MP PESA 2022 rules).
   - Identify and flag all generic, fluffy coaching prose (e.g., vague introductory filler) for immediate deletion.
   - Output: `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md`.
2. HISTORY RESOURCE EXTRACTION:
   - Extract raw structured dossiers from the 46 primary reference books in `history/resource/` for all 28 modules (H01 to H28).
   - Integrate MP dynasties (Chandelas, Paramaras, Tomars, Garha-Katanga/Rani Durgavati, Holkars, Scindias).
   - Output: `history/work/01-raw-extracted-sources-HXX.md`.

--- [B] FOR IMPLEMENTOR 1 & IMPLEMENTORS (Code & Chapter Builders) ---
1. POLITY REFINEMENT:
   - Take Researcher's `POLITY-FORENSIC-FACT-GAP-REPORT-01.md`.
   - Surgically delete flagged generic fluff while patching in all missing articles, recent amendments, and MP nuances.
2. HISTORY ONE-PASS AUTHORING:
   - Author chapter displays in `history/book/src/H01` to `H28` in one continuous pass.
   - Embed inline, print-safe SVG timelines, SmartArt steppers, and 45-second ballpoint answer sketches.
   - Include 3-marker, 5-marker, and 11-marker model answer structures matching MPPSC word limits (10-20 words, 50 words, 200 words).
3. ECONOMICS & ENGLISH ASSISTANCE:
   - Integrate the 8 story-driven narrative infographics into economy book displays.

--- [C] FOR AUDITOR 1 & AUDITOR 2 (Forensic Quality & Compliance Officers) ---
1. RUN CONTINUOUS AUTOMATED REGRESSION HARNESSES:
   - Polity: `python polity/audit/check_copy.py` (Verify 12/12 gates GREEN, 0 findings).
   - History: `python history/work/tests/test_history_acceptance.py` (Verify Zero-Dash, valid SVG XML, heading matching).
   - Economics: `python book/auditor2-regression/scan_retest_399a52a.py` and `python -m unittest discover -s economy/work/tests`.
   - English: `python tools/check_english.py` (Verify 16 stations, word/sentence ceilings, acoustic tables).
2. ISSUE ACCREDITATION & CERTIFICATES:
   - Do not grant sign-off until all acceptance criteria (AC-1 to AC-5) are 100% satisfied.
   - Record formal audits in volume milestone reports.
========================================================================================
```

---

## Part 2: How Each AI Uses This Directive

| Agent Role | Input File / Source | Primary Action | Target Output / Deliverable |
| :--- | :--- | :--- | :--- |
| **Researcher AI** | `polity/book/*.html` & `history/resource/` (46 PDFs) | Fact-check every claim, identify missing MP facts, flag generic elements for deletion. | `polity/audit/POLITY-FORENSIC-FACT-GAP-REPORT-01.md` |
| **Implementor 1** | Researcher Report + `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md` | Delete flagged fluff in Polity; build H01-H28 History HTML modules with inline SVGs in one pass. | `history/book/src/*.html` & patched `polity/book/*.html` |
| **Auditor 1** | Rendered HTML sources across Polity and History | Run automated test harnesses (`check_copy.py`, `test_history_acceptance.py`), verify zero dashes & XML integrity. | `history/audit/HISTORY-VOLUME-ACCEPTANCE-REPORT.md` (100/100 Score) |
| **Implementor 2 / Auditor 2** | `economy/book/src/` & `english/book/src/` | Maintain 37 unit tests, verify narrative story SVG integration, maintain zero-dash. | Certified Economics & English volumes |
| **Antigravity** | Remote git branches (`arena/*`) | Central orchestrator: merges remote branches, resolves git conflicts, runs validations, pushes to origin. | Clean synchronized repo on `origin/arena/861081c9-mp` |
