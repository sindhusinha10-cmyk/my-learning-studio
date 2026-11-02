# SpecKit Master Directive: Autonomous TDD Execution Engine (Waves 3 to 5)

**Target Executor**: Implementor Agent (Kilo Code)  
**Target Repository**: `mppsc`  
**Active Working Branch**: `arena/fee670f7-mp`  
**Remote Upstream**: `origin/arena/fee670f7-mp`  
**Acceptance Ledger**: `polity/work/IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md`  
**Doubts & RCA File**: `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`  
**Invariant Rules**: Strictly zero em-dash (`\u2014`) and zero en-dash (`\u2013`); strict Senior Civil Servant register (zero informal coaching vocabulary); pure test-driven development (TDD).

---

## 1. Operating Protocol: The Autonomous Problem-Solving Loop

The agent is empowered to autonomously analyze, design, and resolve every challenge without halting. For every bug, failing test, or edge case encountered:

```
[Failing Test / Edge Case]
        │
        ▼
[1. ROOT CAUSE ANALYSIS (RCA)] ──> Identify structural cause; never mask with cosmetic hacks.
        │
        ▼
[2. DESIGN & PLAN]             ──> Choose canonical solution satisfying all 12 system gates.
        │
        ▼
[3. IMPLEMENTATION]            ──> Write clean Python/HTML/SVG; preserve word multisets.
        │
        ▼
[4. NEGATIVE & BOUNDARY TEST]  ──> Test edge cases (canvas boundaries, comment delimiters, empty labels).
        │
        ▼
[5. REGRESSION GATE TEST]      ──> Run unpiped verification command (EXIT=0 required).
        │
        ▼
[6. COMMIT & TICK LEDGER]      ──> Atomic commit with command, unpiped exit code, and doubt resolution.
```

### Non-Halting Invariant:
If an architectural ambiguity arises, the Implementor must:
1. Log the doubt in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`.
2. Document the Root Cause Analysis (RCA).
3. Select the most conservative canonical interpretation that protects legal precision.
4. Continue execution without pausing or asking for interactive confirmation until all Acceptance Criteria are met.

---

## 2. User Stories & Acceptance Criteria (SpecKit Framework)

### User Story 1: Mechanical Figure Validation (`tools/figcheck.py`)
> **As a** Polity student and State PSC aspirant,  
> **I want** every diagram to show an authentic constitutional relation with legible typography,  
> **So that** I understand institutional mechanisms without encountering cramped or uninformative boxes.

- **Acceptance Criteria (AC 1.7)**:
  - **AC 1.7.1 (Ceiling Rule)**: `tools/figcheck.py` ceiling is updated to 26 text nodes at the 980 standard canvas (`ceiling = 90 if 'data-kind="plate"' in svg else 26`).
  - **AC 1.7.2 (Grid Test)**: A ruled grid counts as axes ONLY when it carries at least FOUR labels attached to it. The tool prints the label count on failure.
  - **AC 1.7.3 (Failure Transparency)**: Failure line prints exact node count against the ceiling (e.g. `24 of 26`).
  - **AC 1.7.4 (Relational Integrity)**: Every served chapter figure (62 unique figures) satisfies one of three canonical forms:
    - *Form A*: Shows a verified constitutional relation (directional arrow or axis) named explicitly in the `aria-label`.
    - *Form B*: Converted to a structured data table (`_table`) or card stack (`figkit.card`) if no relation exists between elements.
    - *Form C*: Satisfies the 4-label grid test.
  - **AC 1.7.5 (No Placeholders)**: Zero fake or placeholder arrows. Every arrow must represent authentic statutory or procedural movement.
  - **AC 1.7.6 (Split Panels)**: The 7 drawings exceeding 26 nodes (32, 43, 69, 91, 102, 116, 202) are cleanly split into modular sub-figures or legitimately declared as `data-kind="plate"` satisfying `check_plate_context`.
- **Negative & Boundary Test Cases**:
  - *Negative Test 1*: An SVG with a bordered rectangle and zero arrows/axes must FAIL `figcheck` with `no arrow or decision shape`.
  - *Negative Test 2*: A ruled grid with only 3 labels must FAIL with `grid has 3 labels (minimum 4 required)`.
  - *Negative Test 3*: An SVG with 27 text nodes without `data-kind="plate"` must FAIL with `27 text nodes (panel, not figure)`.
- **Pass Verification**: `python3 tools/figcheck.py --strict` exits 0 on all chapter pages.

---

### User Story 2: Dash Invariant & Comment Scrubbing (`tools/check_chapter.py`)
> **As an** editor and validator,  
> **I want** the zero-dash rule enforced exclusively on served reader prose,  
> **So that** legitimate HTML comment closers (`-->`) do not generate false-positive errors.

- **Acceptance Criteria (AC 1.10)**:
  - **AC 1.10.1 (Comment Filtering)**: `tools/check_chapter.py` strips or ignores HTML comments (`<!-- ... -->`) before checking for double hyphens (`--`).
  - **AC 1.10.2 (Prose Integrity)**: Zero em-dashes (`\u2014`) and zero en-dashes (`\u2013`) in all served prose.
- **Negative & Boundary Test Cases**:
  - *Boundary Test 1*: A file containing `<!-- end of station -->` must PASS.
  - *Negative Test 2*: A file containing `power -- authority` in served text must FAIL.
- **Pass Verification**: `python3 tools/check_chapter.py --strict` exits 0.

---

### User Story 3: Statutory Gap Closure (G-01 to G-36)
> **As an** advanced UPSC/MPPSC candidate,  
> **I want** exhaustive coverage of landmark 2024 judgments, parliamentary committees, and constitutional amendments,  
> **So that** I have complete, up-to-date legal coverage without statutory blind spots.

- **Acceptance Criteria (AC 3.1 to 3.7)**:
  - **AC 3.1 (Parliament Transition G-23)**: In `13-union-legislature.html`, explain the 550 maximum strength, the current 543 elected seats, and the historical cessation of Anglo-Indian nominations on 25 January 2020 by the 104th Amendment.
  - **AC 3.2 (Financial Committees G-34)**: In `13-union-legislature.html`, detail the operation of PAC (22 members, single transferable vote, minister bar, CAG report audit), Estimates Committee (30 members, Lok Sabha only, budget post-mortem), and CoPU (22 members, PSU autonomy review).
  - **AC 3.3 (Supreme Court 2024 Rulings G-35)**: In `16-supreme-court.html`, incorporate *Sita Soren v. Union of India* (2024, bribery immunity denied under Arts 105/194), Electoral Bonds Verdict (2024, Art 19(1)(a) voter right to information), Article 370 Abrogation Affirmation (2023), and *Rajendra Shah* (2021, Part IX-B multi-state cooperatives).
  - **AC 3.4 (Non-Constitutional Bodies G-36)**: In `24-non-constitutional-bodies.html`, expand 14 statutory bodies with complete appointment committee formulas, tenure, and statutory parent acts.
  - **AC 3.5 (Article Injections)**: Ensure Articles 105, 122, 129, 194, 212, 215, 244A, 335 (efficiency proviso), and 371J are substantively integrated.
- **Negative & Boundary Test Cases**:
  - *Negative Test 1*: Missing any required statutory gap row causes `coverage_audit.py` to exit 1.
  - *Boundary Test 2*: Re-running word multiset check must confirm 0 words lost from baseline.
- **Pass Verification**: `python3 tools/coverage_audit.py --gaps --strict` exits 0.

---

### User Story 4: Final 12-Gate Press Acceptance
> **As the** Chief Press Auditor,  
> **I want** all 12 mechanical quality gates to run sequentially and pass with EXIT=0,  
> **So that** the volume is 100% verified for press publication.

- **Acceptance Criteria (AC 6.1)**:
  - All 12 gates must return unpiped `EXIT=0`:
    1. `python3 tools/build_book.py --check` (EXIT=0)
    2. `python3 tools/build_polity.py --check` (EXIT=0)
    3. `python3 tools/check_all.py` (EXIT=0)
    4. `python3 tools/nodash.py` (EXIT=0)
    5. `python3 tools/register_check.py --strict` (EXIT=0)
    6. `python3 tools/figcheck.py --strict` (EXIT=0)
    7. `python3 tools/check_render.py` (EXIT=0)
    8. `python3 tools/check_copy.py` (EXIT=0)
    9. `python3 tools/check_chapter.py --strict` (EXIT=0)
    10. `python3 tools/station_words.py` (EXIT=0)
    11. `python3 tools/coverage_audit.py --gaps --strict` (EXIT=0)
    12. `python3 tools/check_plate_context.py --strict` (EXIT=0)

---

## 3. Step-by-Step Execution Plan for Implementor

1. **Step 1: Check Out & Sync Branch**
   - Work exclusively on `arena/fee670f7-mp`.
   - Run initial gate baseline and log starting state.
2. **Step 2: Execute Wave 3 (AC 1.7)**
   - Update `tools/figcheck.py` with 26-node ceiling and 4-label grid condition (Commit: `P22a`).
   - Settle 62 unique chapter figures page by page: add arrows/axes, convert bordered text to tables/cards, or pass grid test (Commit: `P22b`).
   - Split or declare the 7 figures over 26 nodes (Commit: `P22c`).
   - Verify `figcheck --strict` exits 0.
3. **Step 3: Execute Wave 4 (AC 1.10 & AC 3.1 to 3.7)**
   - Patch `tools/check_chapter.py` for comment terminators (Commit: `P24a`).
   - Author statutory gap text for G-23, G-34, G-35, G-36 and missing articles (Commit: `P24b`).
   - Verify `coverage_audit --gaps --strict` exits 0.
4. **Step 4: Final 12-Gate Sweep & Push**
   - Execute all 12 gates. Confirm all 12 exit 0.
   - Update `polity/work/IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md` marking completed AC items `[x]`.
   - Push to `origin/arena/fee670f7-mp`.
