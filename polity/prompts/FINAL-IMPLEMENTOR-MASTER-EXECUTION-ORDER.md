# Final Master Execution Order for the Implementor

**Issued By**: Chief Architect (Antigravity) on behalf of Project CEO  
**Consolidated Inputs**:
* Antigravity Architecture Blueprints (`ARCHITECTURE-BLUEPRINT.html`, `MASTER-EXECUTION-PLAN.md`, Phase 1 to 4 Blueprints)
* Auditor 1 Verdict & Directives (Commit `3f7d0f6` & `fbb9715`, branch `arena/edcf8c4f-mp`)
* Auditor 2 Chief Verdict & Reconciliation Directives (Commit `40b4ef2c` & `96c93941`, branch `arena/861081c9-mp`)
* CEO Non-Negotiable Executive Override on the Capstone Revision Suite

**Target Executor**: Implementor Agent  
**Active Working Branch**: `arena/fee670f7-mp`  
**Execution Standard**: Senior Civil Servant Treatise. Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters. Zero coaching vocabulary (ceiling < 3.0 / 1000 words). Strict portable SVG geometry.

---

## 1. Executive Summary & Book Structure (The Settled Architecture)

The volume comprises two complementary pedagogical tiers:

1. **Tier 1: The Comprehensive Statutory Treatise (Displays 01 to 28)**
   * Follows the 28 display chapters of the locked syllabus.
   * Chapter 01 (`01a`, `01b`, `01c`) incorporates the chronological office stations for Governors-General and Viceroys as `01d` and `01e` under P38/P39.
   * Chapters 02 to 26: Living chapters containing core constitutional doctrine, institutions, and rights.
   * Displays 27 and 28: The two unbuilt units (Administration & Governance, Special Bodies).
   * Built strictly by authoring in `polity/book/src/` and compiling via `python3 tools/build_polity.py`.

2. **Tier 2: The Capstone Rapid Revision Suite (Module 6 at the back of the book)**
   * Retained at the conclusion of the volume per the CEO's executive directive for rapid pre-exam consolidation and Mains answer synthesis.
   * **Capstone Part 1**: Viceroys and Governors-General Comparative Reference Ledger (1773 to 1950, 20 entries, imperial acts, MP revolts/treaties, and exam traps).
   * **Capstone Part 2**: Master Article Concordance (Articles 1 to 395) using the 10-field auditable model linked to teaching stations (Appendix A, displays A.1 to A.7, 503 rows).
   * **Capstone Part 3**: Complete Constitutional Amendments Register (1st to 106th Amendments).
   * **Capstone Part 4**: Landmark Supreme Court Jurisprudence and 15 Constitutional Doctrines (with Constitution Bench quorums).

---

## 2. Five Consolidated Rulings to Obey

1. **1773 Regulating Act (Display 01)**:
   * Enacted statute (13 Geo. III c. 63) is the sole statutory benchmark.
   * The 1772 Burgoyne Select Committee inquiry is isolated strictly inside a **Historical Trigger Card** marked `PROPOSED, NOT LAW`, in the past conditional tense, with report date and page cited.
   * Eliminate all coequal two-column comparison grids.

2. **1858 Garrison Reorganization (Display 01, Ledger D)**:
   * Discard any common post-1858 founding narrative.
   * Mhow is officially dated to 1818, Jabalpur to 1818, Sagar to 1835, and Pachmarhi to exploration in 1862 and cantonment in 1872.
   * The 1858 transfer represents legal ownership and Crown sovereignty, not physical garrison creation.
   * Central India Agency (1854 political agency) is kept distinct from military commands. Keep the row marked `to verify` until an official gazetteer citation is anchored.

3. **Viceroys & Governors-General Chronicle**:
   * Build the chronological stations inside Chapter 01 as `01d-governors-general.html` and `01e-viceroys.html` (3 rows per page, 40 rows total).
   * In addition, construct the high-yield comparative reference card in the Capstone Revision Suite at the back of the volume.

4. **Article Concordance (Appendix A)**:
   * Construct as Appendix A (displays A.1 to A.7, 503 entries).
   * Implement the 10-field model: Article number, marginal note, statutory command, amendments, landmark SC ratios, **teaching station ID and home page**, in-force status, cross-references, word budget (60 to 90 words), and exam frequency tag.
   * Note statutory omission: Article 131A was omitted by the 43rd Amendment. Do not apply 11-marker tags unless an authentic past MPPSC question of that exact pattern is cited.

5. **SVG Figure Portable Standards**:
   * All figures must comply with portable SVG rules: **zero `<style>` blocks and zero CSS `var()` tokens**.
   * Figures must meet both rendered width measures: **739.0 px** (normal column) and **697.2 px** (inside `.byhand` and inset blocks).
   * Rendered font size must be >= 11.00 px at both measures (zero labels below floor).
   * Prioritize the eight zero-passing pages: `08a`, `08b`, `08c`, `12`, `23`, `25`, `26`, `27`.

---

## 3. Four Concrete Workstreams for Implementation

### Workstream 1: Register Scrubbing (Ceiling < 3.0 / 1000 words)
* **Command**: `python3 tools/register_check.py --strict`
* **Target**: Scrub second-person pronouns ("you"), conversational phrases ("let us", "dive in"), and coaching slang ("trap", "hack", "trick", "earns a mark").
* **Execution Queue (Worst First)**:
  1. `polity/src/03-elite-document.html` (24.9) paired with `polity/book/src/03b-the-charges.html`
  2. `polity/src/26-elections-rpa.html` (14.8)
  3. `polity/src/27-administration-governance.html` (14.7)
  4. `polity/src/25-regulatory-quasi-judicial.html` (12.4)
  5. `polity/src/24-non-constitutional-bodies.html` (10.9)
  6. Pages `08c` (10.6), `08a` (10.3), `11` (9.0), `23` (7.6), `12` (7.6), `08b` (6.9), `21` (6.8), `22` (6.5), `20` (4.8).

### Workstream 2: Figure Remediation (Pass figcheck & check_render)
* **Commands**:
  * `python3 tools/figcheck.py --strict` (Target: 0 contract failures among the 85 failing book figures)
  * `python3 tools/check_render.py` (Target: resolve sub-11px labels on active book pages)
* **Action**:
  * Strip `<style>` and `var()` tokens.
  * Rebuild the eight zero-passing pages (`08a`, `08b`, `08c`, `12`, `23`, `25`, `26`, `27`).
  * Ensure explicit layout classification (`tree`, `flow`, `ladder`, `cascade`, `delta`, `bench`, `matrix`, `sketch`).

### Workstream 3: Gap Row Closure (G-01 to G-36) Inside Living Chapters
Edit directly in `polity/book/src/`:
* **G-23 (Lok Sabha composition)** in `13-union-legislature.html`: Print historical baseline of 545 (530 States + 13 UTs + 2 Anglo-Indian nominated under Art 331) up to 25 January 2020, followed by current 543 elective seats under the 104th Amendment.
* **G-34 (Parliament committees depth)** in `13-union-legislature.html`: Expand PAC, Estimates, and CoPU operational details.
* **G-35 (Supreme Court case law post-2021)** in `16-supreme-court.html`: Insert *Sita Soren* (2024, bribery not protected by privilege), Electoral Bonds (2024), Art 370 abrogation (2023), and *Anoop Baranwal* (2023).
* **G-36, G-06, G-07 (Non-constitutional bodies depth)** in `24-non-constitutional-bodies.html`: Expand statutory sections for NCPCR (CPCR Act 2005), NCM (NCM Act 1992), and other bodies.
* **Fact Gaps**:
  * **G-22 (Second Schedule)** in pages 12, 13, 16, 17: Name Second Schedule and print non-votable salary figures for President, Governors, Judges, and CAG.
  * **G-24 (Privy Purses)** in page 12: 26th Amendment 1971 and *Madhav Rao Scindia*.
  * **G-27 (Art 244A)** & **G-30 (Art 371J)** in page 22 (Display 21).
  * **G-28 (Art 224A)** in page 17 (Display 16).
  * **G-29 (Art 335)** in page 09 (Display 08).
  * **G-31 (Contempt Arts 129/215)** in pages 16 and 17.
  * **G-32 (Inquiry bar Arts 122/212)** & **G-33 (Privileges Arts 105/194)** in pages 13 and 15.

### Workstream 4: Construct Absent Displays & Capstone Suite
* Author in `polity/book/src/`:
  1. **Display 27**: Administration & Governance.
  2. **Display 28**: Special Bodies & Provisions.
  3. **Appendix A (Displays A.1 to A.7)**: The 503-entry Article Concordance linked to teaching stations.
  4. **Capstone Revision Suite**: The standalone high-yield review parts at the conclusion of the volume.
* Compile via: `python3 tools/build_polity.py`.

---

## 4. Verification & Audit Reporting Protocol

Before requesting a re-audit scorecard from Auditor 1 or Auditor 2, the Implementor must run and report clean exit codes for:

```bash
python3 tools/check_chapter.py --strict
python3 tools/register_check.py --strict
python3 tools/nodash.py
python3 tools/figcheck.py --strict
python3 tools/check_render.py
```

Every commit must be made directly on branch `arena/fee670f7-mp` with a descriptive commit message.

**EXECUTION STARTS NOW.**
