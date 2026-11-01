# Final Master Execution Order for the Implementor (Chief Architect Amended Directive)

**Issued By**: Chief Project Architect on behalf of Project CEO  
**Consolidated Inputs**:
* Antigravity Master Architecture & Blueprints (`ARCHITECTURE-BLUEPRINT.html`, `MASTER-EXECUTION-PLAN.md`)
* Auditor 1 Verdict & Master Implementor Prompt (`7466c6d`, branch `arena/edcf8c4f-mp`)
* Auditor 2 Forensic Verdict & Option B Ratification (`94df145f`, branch `arena/861081c9-mp`)
* CEO Non-Negotiable Executive Override on the Capstone Revision Suite

**Target Executor**: Implementor Agent  
**Active Working Branch**: `arena/fee670f7-mp`  
**Execution Standard**: Senior Civil Servant Treatise. Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters. Zero coaching vocabulary (ceiling < 3.0 / 1000 words). Strict portable inline SVG geometry.

---

## 1. Settled Book Architecture (Displays 01 to 28 + Appendix A + Capstone)

The book comprises two unified pedagogical tiers:

1. **Tier 1: Comprehensive Statutory Syllabus (Displays 01 to 28)**
   * **Display 01 to 26**: 26 statutory and institutional chapters.
     - Display 01 (`01a`, `01b`, `01c`) incorporates the chronological office stations for Governors-General and Viceroys as `01d` and `01e` under stations P38 and P39.
     - Display 26: Administration & Governance (`27-administration-governance.html`, built, 6 stations, 4,202 words).
   * **Display 27: Prelims Question Bank** (ruled in P16/P17).
   * **Display 28: Mains Answer Lab** (ruled in P18).
   * **Appendix A**: Master Article Concordance (503 rows across Articles 1 to 395 and statutory lettered insertions, 6 ruled fields, 60 to 90 words budget).
   * **Build Command**: Edit strictly in `polity/book/src/` and compile via `python3 tools/build_book.py`. (Never hand-edit built output files).

2. **Tier 2: Capstone Rapid Revision Suite (Option B: Generated Views at Volume Conclusion)**
   * Retained at the conclusion of the volume per executive directive as generated views passing automated parity gates:
     - **Capstone Part 1**: Viceroys & Governors-General Reference Card Set (generated view from `01d` and `01e`: identical 40 office holders, 0 new facts, 0 new photos).
     - **Capstone Part 2**: Rapid Revision Index (generated view from the 503 Appendix A rows).
     - **Capstone Part 3**: Constitutional Amendments Register (1st through 106th).
     - **Capstone Part 4**: Landmark Supreme Court Jurisprudence & Constitution Bench Quorums.

---

## 2. Six Consolidated Architectural Rulings

1. **1773 Regulating Act (Display 01)**:
   * Enacted statute (13 Geo. III c. 63) is the sole statutory benchmark.
   * The 1772 Burgoyne Select Committee inquiry is isolated strictly inside a **Historical Trigger Card** marked `PROPOSED, NOT LAW`, in the past conditional tense, citing report date and page.
   * Eliminate all coequal two-column comparison grids.

2. **1858 Garrison Reorganization (Display 01, Ledger D)**:
   * Discard any common post-1858 founding narrative.
   * Mhow is dated to 1818, Jabalpur to 1818, Sagar to 1835.
   * Pachmarhi: Forsyth exploration is 1857, sanatorium construction begins in 1862, cantonment in 1872. Mark both dates `to verify`.
   * Central India Agency (1854 political agency) is kept distinct from military commands.

3. **Office Holders Dual Placement**:
   * Build chronological teaching stations inside Chapter 01 as `01d-governors-general.html` and `01e-viceroys.html`.
   * Back-of-book Capstone Part 1 is generated strictly from `01d`/`01e` canonical rows under Option B parity rules.

4. **Concordance Standard (Appendix A)**:
   * 503 entries spanning Articles 1 to 395 and lettered statutory insertions.
   * 6 ruled fields: Article Number & Margin Title, Constitutional Part & Chapter, Statutory Core Command, Amendment Footnote & Status, Landmark SC Ratio, Teaching Station Linkage.
   * Budget: 60 to 90 words per row. Total volume: ~35,000 to 45,000 words.

5. **SVG Engineering Standard**:
   * Pure inline portable SVG: **zero `<style>` blocks and zero CSS `var()` tokens**.
   * Dual rendered width check: font size >= 11.00 px at both **739.0 px** (standard column) and **697.2 px** (`.byhand` inset).
   * Full rebuild required for the 8 zero-passing pages: `08a`, `08b`, `08c`, `12`, `23`, `25`, `26`, `27`.

6. **Workstream 3 Re-Measure Rule**:
   * **Mandatory Pre-Check**: Before authoring gap content, run a complete measurement of all 36 gap subjects against existing book text into `GAP-RECHECK-01.tsv`.
   * Classify every row as `PRESENT`, `PARTIAL`, or `ABSENT`.
   * **Only `PARTIAL` and `ABSENT` rows get written**. Any row already treated with statutory precision (such as G-28 for Article 224A on Page 17) must be preserved and never overwritten with inferior text.

---

## 3. Four Concrete Workstreams for Implementation

### Workstream 1: Register Scrubbing (14 Failing Pages)
* Command: `python3 tools/register_check.py --strict`
* Ceiling: Strict word frequency below 3.0 / 1000 words across all pages.
* Target the 14 failing pages, worst first:
  1. `polity/book/src/03b-the-charges.html` paired with `polity/src/03-elite-document.html` (24.9)
  2. `polity/book/src/26-elections-rpa.html` (14.8)
  3. `polity/book/src/27-administration-governance.html` (14.7)
  4. `polity/book/src/25-regulatory-quasi-judicial.html` (12.4)
  5. `polity/book/src/24-non-constitutional-bodies.html` (10.9)
  6. Pages `08c`, `08a`, `11`, `23`, `12`, `08b`, `21`, `22`, `20`.
* Repair method: Eliminate second person ("you", "your"), rhetorical hooks ("remember this"), coaching buzzwords ("shortcuts", "tricks"), and fragmented metaphors. Rewrite every hit into assertive statutory prose; never amputate sentences.

### Workstream 2: Figure Remediation (85 Book Figures)
* Command: `python3 tools/figcheck.py --strict` and `python3 tools/check_render.py`
* Eliminate all CSS `<style>` elements and CSS `var()` tokens.
* Rebuild the 8 zero-passing pages completely: `08a`, `08b`, `08c`, `12`, `23`, `25`, `26`, `27`.
* Verify font size >= 11.00 px at 739.0 px and 697.2 px across all 85 book figures.

### Workstream 3: Living Gap Closures (G-01 to G-36)
* Step 1: Generate `GAP-RECHECK-01.tsv` measuring all 36 rows against current source files.
* Step 2: Write statutory content for `PARTIAL` and `ABSENT` rows only:
  - **G-23**: In `13-union-legislature.html`, print the historical 545 baseline up to 25 January 2020 followed by the transition to 543 under the 104th Amendment.
  - **G-34**: In `13-union-legislature.html`, expand PAC, Estimates, and CoPU operational mechanisms.
  - **G-35**: In `16-supreme-court.html`, insert post-2021 case law (*Sita Soren*, Electoral Bonds, Art 370).
  - **G-36**: In `24-non-constitutional-bodies.html`, expand statutory sections for non-constitutional bodies.
  - Inject missing articles: G-22, G-24, G-25, G-26, G-27, G-29, G-30, G-31, G-32, G-33 into their respective home files.

### Workstream 4: Unbuilt Displays, Appendix A, and Capstone Views
* Build **Display 27 (Prelims Question Bank)** and **Display 28 (Mains Answer Lab)**.
* Build **Appendix A (Master Concordance)**: 503 rows across 6 ruled fields.
* Build **Capstone Revision Suite**: Generated card views from `01d`/`01e` and Appendix A.
* Compile book using `python3 tools/build_book.py`.

---

## 4. Verification Gates (Mandatory Sequential Clean Passes)

1. `python3 tools/build_book.py` (Exit code 0)
2. `python3 tools/nodash.py` (Exit code 0, 0 violations)
3. `python3 tools/figcheck.py --strict` (Exit code 0, 0 geometry violations)
4. `python3 tools/register_check.py --strict` (Exit code 0, all 14 pages < 3.0 / 1000)
5. `python3 tools/check_chapter.py --strict` (Exit code 0)
