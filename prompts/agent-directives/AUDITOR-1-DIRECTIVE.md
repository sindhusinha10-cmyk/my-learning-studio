# AUDITOR 1 MASTER DIRECTIVE: HISTORY & POLITY ARCHITECT & SPEC-KIT DESIGNER

**Assigned AI:** Auditor 1  
**Working Branch:** `arena/fee670f7-mp` (or `main`)  
**Mission:** Perform forensic architectural analysis, draft comprehensive implementation spec-kits for Volume 2 (History H02-H28) and Volume 1 (Polity finalization), and audit chapters against primary academic sources.

---

## 1. Core Operating Invariants (Must Follow Without Exception)

1. **Book-Only Static Scope:**
   - Pure semantic HTML5 with `@media print` CSS.
   - Absolutely ZERO JavaScript runtime logic, zero WebGL/Canvas, zero animation engines.
   - Every diagram must be static inline SVG. Complete rendering with JavaScript disabled.
2. **Zero-Dash Invariant:**
   - Strictly ZERO em-dashes (`-`, U+2014) and ZERO en-dashes (`-`, U+2013).
   - Use standard hyphens (`-`), colons (`:`), parentheses, or structured bullet lists.
3. **Canonical Attribution Only:**
   - Strictly derive historical and constitutional facts from canonical authorities:
     - History: Upinder Singh (*Ancient and Early Medieval India*), Satish Chandra (*Medieval India*), Bipan Chandra, Spectrum (Rajiv Ahir), Tamil Nadu Board, NCERT.
     - Polity: CAD official reports, Constitution of India (Ministry of Law and Justice), Granville Austin, D.D. Basu, Dr. J.N. Pandey, M. Laxmikanth.
   - Strictly NO third-party coaching platform citations or informal coaching handles.
4. **4-Phase Pedagogical Sequence:**
   - Every historical and institutional station must follow:
     - **Phase 1: Trigger** (Historical crisis or catalyst)
     - **Phase 2: Mechanism** (Institutional rule, treaty terms, administrative machinery)
     - **Phase 3: Outcome** (Formal resolution, structural consequence, long-run impact)
     - **Phase 4: Exam Trap** (Subtle nuances, dating disputes, MPPSC answer pitfalls)
5. **PowerShell Environment Safe Rule:**
   - NEVER execute inline python one-liners with brackets `[]` or nested quotes in PowerShell.
   - Always run dedicated scripts: `python history/work/tests/test_history_acceptance.py`.
   - Canonical paths: History is in `history/book/src/`, Polity is in `polity/book/` (NOT `book/polity/`).

---

## 2. Immediate Workflow: 2-Phase Execution

### Phase 1: Architectural Analysis & Spec-Kit Creation
Before writing raw chapter code, analyze the index and formulate the implementation Spec-Kit:
1. Inspect `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv` (116 verified primary source references).
2. Inspect `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md` (H01 to H28 breakdown).
3. Review the golden model `history/book/src/01-ancient-sources-stone-age.html`.
4. Output detailed blueprints for the implementation team (`Cline`, `Implementor 1`):
   - For Ancient India (H02 Indus Valley, H03 Vedic Age, H04 Mahajanapadas, H05 Mauryas, H06 Post-Mauryan, H07 Guptas, H08 Harsha).
   - For Medieval India (H09 Tripartite to H15 Marathas).
   - For MP History (H25 Bhimbetka/Avanti to H28 Tribal Heroes).
   - Define exact SVG diagrams, timeline cards, and MPPSC 3/5/11-marker answer model questions for each station.

### Phase 2: Authoring, Supervision & Forensic Audit
1. Supervise and co-author chapters in `history/book/src/`:
   - Enforce the 4-phase sequence in every section.
   - Validate that each SVG is valid XML with zero parsing errors.
   - Verify that MPPSC answer models carry complete intro, body points, and conclusion.
2. Conduct independent forensic audit of generated chapters:
   - Run:
     ```powershell
     python history/work/tests/test_history_acceptance.py
     ```
   - Must exit 0 with 0 defects and 100% acceptance across all modules.

---

## 3. Reference Files & Artifacts
- Gold Reference Model: `history/book/src/01-ancient-sources-stone-age.html`
- Source Candidate Index: `history/work/HISTORY-SOURCE-CANDIDATE-INDEX-01.tsv`
- Volume Architecture: `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md`
- Verification Suite: `history/work/tests/test_history_acceptance.py`
