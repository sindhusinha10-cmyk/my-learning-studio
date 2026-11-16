# Multi-Agent Parallel Task Directives: Chapter 01A Revision & Audit Pipeline

**Subject:** Indian Polity & Constitutional History  
**Chapter:** 01A: *The Trading Company (1600 to 1757)*  
**Current Branch Context:** `arena/fee670f7-mp` at commit `069750c7`  
**Quality Standards:** Strict Zero-Dash Rule (`python tools/nodash.py`), Zero Question Marks in SVG Labels, Canonical Sourcing (Bare Acts, CAD, Laxmikanth 8e, D.D. Basu 26e, Granville Austin).

---

## AGENT 1: RESEARCHER / SQUAD RESEARCH ENGINE
**Role:** Fact-mining & Primary Source Disambiguation  
**Target File to Output:** `subjects/polity/00-source-vault/01A-PENDING-CLAIMS-RESEARCH-MEMO.md`

### Detailed Task Directive:
1. **Investigate the 4 Unresolved Chapter 01A Claims:**
   - **Claim 1 (Bombay Coinage Validity, 1717):** Check whether the Farrukhsiyar Farman of 1717 actually succeeded in making Bombay-minted coins circulate throughout Mughal Bengal, or whether Murshid Quli Khan refused acceptance and forced the EIC to melt and re-coin in Murshidabad. (Consult Wilson's *Early Annals of the English in Bengal* and Spectrum Ch. 3).
   - **Claim 2 (Calcutta 38 Villages Talukdari Purchase, 1717):** Determine the exact legal and territorial outcome: did the Company obtain the talukdari of all 38 villages around Govindpur, Sutanuti, and Kalikata, or did Murshid Quli Khan forbid local zamindars from executing sales?
   - **Claim 3 (Charter of 1726 English Law Date-Barrier):** Ascertain the exact jurisdictional boundary of Mayor's Courts in Madras, Bombay, and Calcutta established in 1726. Did their civil and criminal jurisdiction extend to Indian natives without consent, or strictly to European servants and suits where both parties submitted?
   - **Claim 4 (1756 Black Hole of Calcutta Casualty Numbers):** Contrast J.Z. Holwell's account (146 imprisoned, 123 deaths) against contemporary historians (Bipan Chandra, Jadunath Sarkar, Gupta) and determine the historiographical consensus regarding room dimensions and casualties.
2. **Output Format Requirements:**
   - For each claim, provide: (1) Exact Claim Assertion, (2) Primary Source Citation with Page Locators, (3) Supporting Quotation/Summary, (4) Key Limitations & Counter-arguments, and (5) Recommended Status (`pending` vs `verified`).
   - Strictly follow the Zero-Dash rule: zero em-dashes and zero en-dashes.

---

## AGENT 2: AUDITOR 1 & KILO
**Role:** Forensic Invariant Auditor & Blueprint Gatekeeper  
**Target Files to Inspect:** `subjects/polity/01-blueprints/canonical/part-01/ch-01a/subtopics/*.md`  
**Target File to Output:** `subjects/polity/03-handoffs/AUDITOR1-CH01A-INSPECTION-REPORT.md`

### Detailed Task Directive:
1. **Monitor & Verify Incoming Implementor 1 Blueprints:**
   - Confirm exactly 5 atom blueprint files are generated in `subjects/polity/01-blueprints/canonical/part-01/ch-01a/subtopics/`:
     - `subtopic-01A.1.md` (1600 Elizabethan Charter)
     - `subtopic-01A.2.md` (1612-1619 Swally, Surat, Roe Embassy)
     - `subtopic-01A.3.md` (1661-1726 Presidencies & 1726 Mayor's Courts)
     - `subtopic-01A.4.md` (1717-1756 Farrukhsiyar Farman & Dastak Dispute)
     - `subtopic-01A.5.md` (1756-1757 Plassey Crisis & 1765 Diwani Bridge)
2. **Forensic Gate Verification:**
   - **Heading Structure:** Ensure no empty headings or out-of-order text blocks (no splicing bug).
   - **Pending Claim Tags:** Ensure the 4 disputed claims are explicitly tagged `[STATUS: PENDING - CHIEF REVIEW NEEDED]`.
   - **Zero-Dash Compliance:** Run `python tools/nodash.py` on all touched files. No em-dashes or en-dashes allowed.
   - **Exam Answer Discipline:** Check word counts (3-marker: 15-20 words, 5-marker: 50 words, 11-marker: 200 words).
   - **Image Prompt Audit:** Verify that each unit has a comprehensive 16:9 prompt (with zero typography rules) and that NO images were generated yet.
3. **Emit Standardized Audit Report:** Output a compact markdown report detailing pass/fail on every invariant.

---

## AGENT 3: CLINE (Using Free Model e.g. Gemini 1.5 Flash / 2.0 Flash)
**Role:** Catalog Synchronization & WebApp Data Integration  
**Target Files to Update:** `subjects/polity/hierarchical_catalog.py` and `webapp/src/lib/polityData.ts`

### Detailed Task Directive:
1. **Update Chapter 01A Hierarchy in Catalog:**
   - Update `subjects/polity/hierarchical_catalog.py` under Chapter `"01A"` to reflect the 5-unit taxonomy:
     - `01A.1`: 1600 Charter & Corporate Machinery
     - `01A.2`: Surat Foothold & Roe Embassy (1612-1619)
     - `01A.3`: Presidency Triad & 1726 Mayor's Courts (1661-1726)
     - `01A.4`: 1717 Farman & Dastak Abuse (1717-1756)
     - `01A.5`: Plassey Crisis & 1765 Diwani Bridge (1756-1757)
2. **Verify Studio Viewport & Routing:**
   - Test that `http://127.0.0.1:3000/fastapi/blueprint?chapter=01a&level=subtopic` accurately displays the 5 units.
   - Ensure the Next.js blueprint detail view at `http://127.0.0.1:3000/subject/polity/blueprints/01a` renders the hierarchy tree without crashing.
   - Zero em-dashes or en-dashes in any updated Python dictionaries or TypeScript files.
