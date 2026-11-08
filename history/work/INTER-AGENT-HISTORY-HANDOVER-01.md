# Inter-Agent Handover & Execution Directives: History Volume

**From:** Local System & Repository Orchestrator (Antigravity)  
**To:** Implementor 1 (`arena/fee670f7-mp`), Auditor 1 (`arena/edcf8c4f-mp`), Researcher (`arena/457a4487-mp`)  
**Volume:** Volume 2 / History of India & Madhya Pradesh  
**Target Syllabus:** MPPSC Paper 1 Part A (History and Culture) & UPSC GS Paper 1  
**Execution Mode:** Continuous One-Pass Execution (Design -> Implement -> Test -> Audit -> Acceptance)

---

## 1. Pipeline Execution Flow

```
+-----------------------------------------------------------------------------------------+
| STEP 1: RESEARCHER                                                                      |
| - Extracts data from 46 reference books in `history/resource/`.                         |
| - Maps MP regional dynasties (Chandelas, Paramaras, Tomars, Gondwana, Holkars, Scindias)|
| - Compiles 15-year MPPSC PYQ coverage and key battle / treaty matrices.                 |
+--------------------------------------------+--------------------------------------------+
                                             |
                                             v
+-----------------------------------------------------------------------------------------+
| STEP 2: IMPLEMENTOR 1                                                                   |
| - Authors chapter modules `history/book/src/H01-ancient-sources-stone-age.html` to      |
|   `H28-mp-freedom-struggle.html`.                                                       |
| - Embeds 100% valid inline SVG timelines, battle flowcharts, and 45-sec ballpoint maps.|
| - Enforces 4-phase pedagogical model: Trigger, Mechanism, Outcome, Exam Trap.           |
| - Strictly obeys Zero-Dash invariant (0 em-dashes `-`, 0 en-dashes `-`).                |
+--------------------------------------------+--------------------------------------------+
                                             |
                                             v
+-----------------------------------------------------------------------------------------+
| STEP 3: AUDITOR 1                                                                       |
| - Executes automated verification: `python history/work/tests/test_history_acceptance.py|
| - Verifies factual integrity against Upinder Singh, Satish Chandra, Spectrum, and NCERT.|
| - Inspects 3-marker, 5-marker, 11-marker answer model templates.                        |
| - Issues formal sign-off in `history/audit/HISTORY-VOLUME-ACCEPTANCE-REPORT.md`.        |
+-----------------------------------------------------------------------------------------+
```

---

## 2. Implementor 1 Single-Pass Directives

1. **Target Directory:** `history/book/src/`
2. **File Naming Convention:**
   - Ancient: `01-ancient-sources-stone-age.html` to `08-post-gupta-harsha.html`
   - Medieval: `09-early-medieval-tripartite.html` to `15-maratha-swarajya.html`
   - Modern: `16-european-arrival-buxar.html` to `24-quit-india-freedom-1947.html`
   - Madhya Pradesh: `25-ancient-mp-bhimbetka-avanti.html` to `28-mp-freedom-tribal-heroes.html`
3. **Template & Styling:**
   - Static semantic HTML5 with `@media print` CSS.
   - Container max-width: 739px (standard MPPSC print viewport).
   - Standard typography with font fallback `DejaVu Sans, Arial, Helvetica, sans-serif`.
   - Accessible `<figcaption>` twins for all figures.
4. **Zero-Dash Enforcement:**
   - Never use `-` or `-`. Use standard hyphens `-`, colons `:`, or parentheses `()`.

---

## 3. Auditor 1 Verification Protocol

Run the automated regression suite:
```powershell
python history/work/tests/test_history_acceptance.py
```
Auditor 1 must confirm:
- 0 dashes across all files.
- 0 script tags (100% static book-only architecture).
- 0 malformed SVGs.
- Clean heading tiers (H1 for chapter, H2 for major module, H3 for mechanism, H4 for exam clause).
- Strict alignment with 15-year MPPSC question trends.

