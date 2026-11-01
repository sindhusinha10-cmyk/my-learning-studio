# Master Implementation Order: Wave 2a Execution and Creative Architecture Mandate

**Target Agent**: Implementor (branch `arena/fee670f7-mp`, starting from commit `82d33fc`).  
**Issuing Authority**: Project CEO & Chief Project Architect (Antigravity).  
**Consolidated Directives**: Auditor 1 Validation of W2 (`40923f0`), Computed Floor Formula, and Executive Creative Vision.  
**Invariant Standard**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; pure statutory and architectural register; standard hyphens and colons only.

---

## Part 1: Immediate Technical Fix: Wave 2a (Row P20a)

Auditor 1 has verified commit `82d33fc` and confirmed:
* 0 words lost across all 392 figures (verified via word multiset).
* Zero text off canvas.
* `figcheck` failures reduced from 155 to 102.
* Stale allowances reduced from 93 to 33.

The hard-coded 11-unit canvas constraint is officially revoked.

### The Single-Line Fix in `tools/figkit.py`
Change the minimum font computation to scale dynamically with the canvas width:
```python
# In tools/figkit.py:
# Dynamic font floor ensuring exactly 11.00 px rendered at 739.0 px display column
min_font = round(11.0 * W / 739.0, 2)
```
Where `W` is the drawing's own `viewBox` width:
* Width 980 canvas receives a minimum font of **14.58 units** (renders at 11.00 px).
* Width 1,240 canvas receives a minimum font of **18.46 units** (renders at 11.00 px).
* Width 739 native canvas receives a minimum font of **11.00 units**.
* Width 640 canvas receives **9.55 units** (already passing).

### Vertical Growth Rule
* **Height is free**: If text labels expand, do NOT truncate, drop, or abbreviate text.
* Expand the card, the row, or the plate downward by increasing the `viewBox` height (`viewBox="0 0 W H"`).

---

## Part 2: The Executive Creative Architecture Mandate

The Project CEO has issued a non-negotiable directive: **Our visual diagrams must NOT be dry, bare-bones wireframes with sparse words.** They must be rich, self-contained educational artworks that provide full constitutional and historical context.

Every SVG plate, card, and timeline must embody the following creative standards:

### 1. High-Context Explanatory SVGs (Timelines, Flowcharts, Trees)
- **Self-Contained Understanding**: A student looking at an SVG without reading the surrounding body text must understand the entire constitutional mechanism.
- **Visual Scaffolding**: Use clear directional arrows, categorized color tints (statutory command, judicial limit, executive exception, exam trap), numbered sequence badges (1, 2, 3), and descriptive cards.
- **No Mystery Labels**: Avoid isolated acronyms or cryptic three-word nodes. Every node must state the entity, its constitutional authority, and its statutory function.

### 2. Integrated Historical Image Plates with Structural SVGs
- When portraits or period scenes are featured (e.g. Canning 1858, Ripon 1882, Montague & Chelmsford 1919, Government of India Act 1935):
  * The image is framed within a structural card plate.
  * Below or beside the likeness, an explanatory SVG diagram provides the institutional breakdown:
    - Office held and tenure.
    - Statutory trigger (rebellion, inquiry, economic crisis).
    - Legislative enactments passed.
    - Lasting constitutional legacy and current Article counterpart.

### 3. In-Chapter Rapid Revision Section (Every Chapter)
Every chapter must conclude with a dedicated **In-Chapter Revision Panel** consisting of:
- **Key Constitutional Articles Matrix**: Table of primary and secondary articles taught.
- **Landmark Case Law Tracker**: Cases, bench quorums, ratios, and subsequent status.
- **Chronological Flow / Timeline**: Visual evolution from origin to present enactment.
- **State PSC Exam Traps (Pitfall Warnings)**: Confusing distinctions often tested in Prelims and Mains (e.g., Union of India vs Territory of India; Ordinary Bill vs Money Bill quorums).

### 4. Separate Creative Current Affairs Module
- A dedicated contemporary constitutional update layer:
  - 2021 to 2024 landmark Supreme Court Constitution Bench decisions:
    * *Electoral Bonds Verdict (2024)*: 5-judge bench striking down amendments to RPA 1951, Companies Act 2013, and IT Act 1961.
    * *Article 370 Abrogation Verdict (2023)*: 5-judge bench upholding CO 272 and CO 273.
    * *Sita Soren v. Union of India (2024)*: 7-judge bench overruling *P.V. Narasimha Rao* on legislative bribery immunity.
    * *Union of India v. Rajendra Shah (2021)*: 3-judge bench striking down Part IXB for state co-operative societies.
  - Visualized via multi-track timelines and comparative judicial ratio flowcharts.

### 5. The Exam-Ready Capstone Suite (Volume Conclusion)
The four generated cards at the end of the book (after Display 28) constitute the complete pre-exam synthesis:
- **Card B.1 (Office Holders)**: 40 Governors-General and Viceroys (1773 to 1947) comparative ledger with imperial statutes and MP historical linkages.
- **Card B.2 (Article Index)**: 503 entries spanning Articles 1 to 395 and lettered statutory insertions across 6 reader fields.
- **Card B.3 (Amendments Register)**: 1st through 106th Amendments with assent locator, provisions touched, and current operational status.
- **Card B.4 (Doctrines Index)**: 60 landmark Supreme Court doctrines (Basic Structure, Severability, Eclipse, Pith and Substance, Colorable Legislation, Pleasure Doctrine, etc.) with bench strengths and later status.

---

## Part 3: Step-by-Step Execution Protocol for Implementor

```
=====================================================================
STEP 1: EXECUTE WAVE 2a (ROW P20a)
=====================================================================
1. Update tools/figkit.py with:
   min_font = round(11.0 * W / 739.0, 2)
2. Re-render both surfaces:
   python3 tools/build_book.py
   python3 tools/build_polity.py
3. Run verification gates:
   python3 tools/check_render.py ; echo "EXIT=$?"
   python3 tools/figcheck.py --strict ; echo "EXIT=$?"
   python3 tools/plate_proof.py --write polity/work/PLATE-PROOF-01.tsv ; echo "EXIT=$?"
4. Verify word multiset: 0 words lost.
5. Verify canvas bounds: 0 text off canvas.
6. Commit as: "feat(figkit): implement dynamic canvas-proportional font floor for W2a"

=====================================================================
STEP 2: EXECUTE ROW P20b (LAYOUT ADAPTATIONS & VERTICAL GROWTH)
=====================================================================
1. For plates where labels overflow due to the 14.58 floor, expand viewBox height (grow downward).
2. Ensure every plate features rich contextual annotations, clear arrows, and high-contrast color scaffolding.
3. Commit per chapter page.

=====================================================================
STEP 3: EXECUTE WAVE 3 (THE 31 GAP ROWS & CURRENT AFFAIRS)
=====================================================================
1. Author the 31 open gap rows into their respective chapter homes.
2. Inject the post-2021 landmark Supreme Court rulings into Display 15 (Supreme Court).
3. Expand Parliamentary Committees depth in Display 12 and Non-Constitutional bodies in Display 23.

=====================================================================
STEP 4: EXECUTE WAVE 4 & 5 (DISPLAYS 27, 28, APPENDIX A & CAPSTONE)
=====================================================================
1. Build Display 27 (Prelims Question Bank) and Display 28 (Mains Answer Lab).
2. Build Appendix A (503 Article rows, 6 reader fields).
3. Generate Option B Capstone Revision Suite (Cards B.1 to B.4).
4. Run all 12 acceptance gates until every gate exits 0.
```
