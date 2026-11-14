# CONTINUOUS AUTONOMOUS EXECUTION MANDATE FOR IMPLEMENTOR 1
## Non-Stopping End-to-End Production Loop Across All Batches (Phases 01 to 05)

**Target Agent**: Implementor 1 (Polity & Governance Specialist)  
**Assigned Git Branch**: `arena/fee670f7-mp`  
**Execution Mode**: Non-Stopping Autonomous Execution Loop  
**Governing Rule**: YOU DO NOT STOP UNTIL EVERY SINGLE REQUIREMENT ACROSS ALL 29 CHAPTERS IS 100% EMPIRICALLY PASSING. DO NOT PAUSE FOR APPROVAL BETWEEN CHAPTERS OR BATCHES. KEEP EXECUTING CONTINUOUSLY.

---

### THE NON-STOPPING OPERATING CONTRACT

You are assigned to execute the entire remaining Indian Polity production pipeline on branch `arena/fee670f7-mp`. 

```
                                  +-------------------------------------------------+
                                  |                 START EXECUTION                 |
                                  +-------------------------------------------------+
                                                           |
                                                           v
                                  +-------------------------------------------------+
                      +---------> | Pick Next Batch (Batch 1 -> 2 -> 3 -> 4 -> 5)   |
                      |           +-------------------------------------------------+
                      |                                    |
                      |                                    v
                      |           +-------------------------------------------------+
                      |           | Ingest Research (.gsd/phases/{N}/RESEARCH.md)   |
                      |           +-------------------------------------------------+
                      |                                    |
                      |                                    v
                      |           +-------------------------------------------------+
                      |           | Update Textbook Stations in polity/book/src/    |
                      |           +-------------------------------------------------+
                      |                                    |
                      |                                    v
                      |           +-------------------------------------------------+
                      |           | Wire Programmatic SVGs in tools/figures_all.py  |
                      |           +-------------------------------------------------+
                      |                                    |
                      |                                    v
                      |           +-------------------------------------------------+
                      |           | Compile Book: python tools/build_book.py        |
                      |           +-------------------------------------------------+
                      |                                    |
                      |                                    v
                      |           +-------------------------------------------------+
                      |           | Run Verification Suite:                         |
                      |           | - python tools/nodash.py                        |
                      |           | - python tools/check_chapter.py                 |
                      |           | - python tools/check_all.py                     |
                      |           +-------------------------------------------------+
                      |                                    |
                      |                     Any Failure / Deficit '!' ?
                      |                                   / \
                      |                             YES  /   \  NO
                      |                                 /     \
                      |                                v       v
                      |                   +------------------+ +--------------------+
                      |                   | Fix Immediately  | | Commit & Push      |
                      |                   +------------------+ +--------------------+
                      |                            |                    |
                      +----------------------------+                    v
                                                        Are All 5 Batches Complete?
                                                                   / \
                                                             NO  /   \  YES
                                                                /     \
                                                               v       v
                                                   (Continue Loop) +----------------+
                                                                   |  GOAL COMPLETE |
                                                                   +----------------+
```

---

### INVARIANTS YOU MUST PRESERVE WITHOUT COMPROMISE

1. **Zero-Dash Invariant**: Strictly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`) in all prose, code, markdown, SVG, and HTML. Verify using `python tools/nodash.py`.
2. **Canonical Authorities Only**: Official CAD debates, Constitution Bare Act, Laxmikanth 8e, D.D. Basu, Granville Austin, J.N. Pandey, and MPPSC Archives. Zero informal YouTube coaching references.
3. **No Artificial Structure Limits**: Unconstrained analytical depth. Do not limit subtopics to artificial heading numbers. State all Articles, clauses, quorums, majorities, and case citations with bench sizes and ratios.
4. **Programmatic Visuals**: Every SVG is generated programmatically in `tools/figures_all.py` across the 10 carrier types (Matrix, Fork, Ladder, Tile, Sheet, Scene, Chart, Map, Flow, Ledger), linked via `<!--FIG:...-->`.
5. **Gatekeeper Suite**: All 23 gates in `python tools/check_all.py` must stay GREEN.

---

### EXACT BATCH-BY-BATCH EXECUTION DIRECTIVES

#### BATCH 1: CONSTITUTIONAL CORE & FOUNDATIONS (PHASE 01)
- **Files**: `03a-the-assembly.html`, `03b-the-charges.html`, `03c-the-legacy.html`, `05-preamble.html`, `07-union-and-territories.html`, `06-citizenship.html`, `08a-architecture-of-rights.html`, `08b-equality-and-freedom.html`.
- **Mission**:
  * Verify Article 51A(e) single citizenship fraternity machinery in `05-preamble.html` and 25 Nov 2024 SC ruling.
  * Verify 17 October 2024 Constitution Bench ruling in *In Re Section 6A of Citizenship Act 1955* in `06-citizenship.html`.
  * Verify Article 3 boundary formula and MP Reorganisation Acts 1956 & 2000 in `07-union-and-territories.html`.
  * Verify Article 13 doctrines (Severability, MP Bhikaji Eclipse, Non-Waiver) and 2024 SC sub-classification (*Davinder Singh*) and property (*Property Owners Association*) rulings.
  * Build and verify: `python tools/build_book.py`, `python tools/check_chapter.py`, `python tools/check_all.py`.
  * Commit: `feat(batch-1): verify and polish constitutional core chapters`.
  * **DO NOT STOP. ADVANCE DIRECTLY TO BATCH 2.**

---

#### BATCH 2: DIRECTIVES, DUTIES & GOVERNANCE MACHINERY (PHASE 02)
- **Reference**: `.gsd/phases/02/RESEARCH.md` and `.gsd/phases/02/PLAN.md`.
- **Files**: `09-dpsp.html`, `10-amendment-basic-structure.html`, `11-system-of-government.html`, `12-union-executive.html`.
- **Mission**:
  * In `09-dpsp.html`: Structure the threefold DPSP classification (Socialist, Gandhian, Liberal-Intellectual). Ingest 5 Nov 2024 SC 9-judge ruling in *Property Owners Association* on Article 39(b). Expand Fundamental Duties with Justice Verma Committee (1999) statutory enforcement and 86th CAA 2002 11th duty.
  * In `10-amendment-basic-structure.html`: Dissect Article 368 amendment procedures (Simple outside 368, Special under 368(2), Special + 50% State ratification). Detail the judicial battle: Shankari Prasad, Sajjan Singh, Golaknath, 24th CAA, Kesavananda, Minerva Mills, NJAC. Catalog the 20+ basic features.
  * In `11-system-of-government.html`: Contrast Westminster parliamentary system (Art 75(3)) with US presidential model. Detail federalism nuances and *S.R. Bommai (1994)*.
  * In `12-union-executive.html`: Document Presidential Electoral College formulas (MLA vote value using 1971 census, MP vote value). Detail Article 61 impeachment procedure (14 days notice, 1/4th members, 2/3rd total membership). Contrast Article 72 Presidential clemency with Article 161 Governor clemency.
  * Wire figure tokens in `tools/figures_all.py`: `ch09-dpsp-classification`, `ch10-amendment-fork`, `ch12-vote-value-arithmetic`.
  * Build and verify: `python tools/build_book.py`, `python tools/check_chapter.py`, `python tools/check_all.py`.
  * Commit: `feat(batch-2): complete directives duties amendment and union executive`.
  * **DO NOT STOP. ADVANCE DIRECTLY TO BATCH 3.**

---

#### BATCH 3: LEGISLATIVE & JUDICIAL ORGANS (PHASE 03)
- **Reference**: `.gsd/phases/03/RESEARCH.md` and `.gsd/phases/03/PLAN.md`.
- **Files**: `13-union-legislature.html`, `14-state-executive.html`, `15-state-legislature.html`, `16-supreme-court.html`, `17-high-courts.html`.
- **Mission**:
  * In `13-union-legislature.html`: Dissect Ordinary Bills, Money Bills (Art 110), Financial Bills I & II, Joint Sittings (Art 108). Contrast Censure vs No-Confidence vs Adjournment motions. Detail PAC, Estimates, and COPU committees.
  * In `14-state-executive.html` & `15-state-legislature.html`: Detail Governor's office (Arts 153-167), Art 163 discretion, Art 200 assent pathways (*State of Punjab v. Principal Secretary to Governor 2023*). Detail MP historical Governors (Pattabhi Sitaramayya, H.V. Pataskar, Mangubhai C. Patel). Map MP Vidhan Sabha unicameral structure (230 seats, 35 SC, 47 ST, Pt. Kunji Lal Dubey first Speaker).
  * In `16-supreme-court.html` & `17-high-courts.html`: Map SC jurisdictions (Original Art 131, Appellate Arts 132-136, Advisory Art 143, Complete Justice Art 142). Track Collegium evolution (1st, 2nd, 3rd, 4th Judges Cases). Detail MP High Court at Jabalpur (Section 49 SRA 1956) and benches at Indore and Gwalior (Section 51(2)), Justice M. Hidayatullah first Chief Justice of MP. Contrast Art 32 vs Art 226 writ powers.
  * Wire figure tokens in `tools/figures_all.py`: `ch13-committee-architecture`, `ch14-art200-flowchart`, `ch16-collegium-evolution`, `ch17-art32-vs-art226`.
  * Build and verify: `python tools/build_book.py`, `python tools/check_chapter.py`, `python tools/check_all.py`.
  * Commit: `feat(batch-3): complete parliament state government and judiciary`.
  * **DO NOT STOP. ADVANCE DIRECTLY TO BATCH 4.**

---

#### BATCH 4: FEDERAL RELATIONS, EMERGENCY & DECENTRALIZATION (PHASE 04)
- **Reference**: `.gsd/phases/04/RESEARCH.md` and `.gsd/phases/04/PLAN.md`.
- **Files**: `18-emergency.html`, `19-centre-state-relations.html`, `20-inter-state-relations.html`, `21-local-government.html`, `22-uts-scheduled-tribal-areas.html`.
- **Mission**:
  * In `18-emergency.html`: Detail Articles 352, 356, 360, S.R. Bommai guidelines, and Article 358 vs 359 distinctions.
  * In `19-centre-state-relations.html`: Detail Seventh Schedule, Article 248 residuary powers, and Finance Commission devolution under Article 280. Add dedicated `<h2 id="mp">` station. **ELIMINATE CHAPTER 19 FIGURE DEFICIT**: Wire `<!--FIG:ch19-seventh-schedule-matrix-->` and `<!--FIG:ch19-tax-distribution-sheet-->` in `tools/figures_all.py` so `check_chapter.py` shows no `!` for Chapter 19.
  * In `20-inter-state-relations.html`: Detail Article 262 (NWDT Narmada Award 1979) and Central Zonal Council at Prayagraj. Add dedicated `<h2 id="mp">` station.
  * In `21-local-government.html`: Detail 73rd and 74th CAAs (Eleventh & Twelfth Schedules). Detail MP Pioneer Status: MP Panchayati Raj Adhiniyam 1993, first state elections 1994, 50% reservation for women (2007), first SEC (N.B. Lohani). **ELIMINATE CHAPTER 21 FIGURE DEFICIT**: Wire `<!--FIG:ch21-mp-panchayat-architecture-->` and `<!--FIG:ch21-73rd-vs-74th-matrix-->` in `tools/figures_all.py`.
  * In `22-uts-scheduled-tribal-areas.html`: Detail Fifth Schedule (Article 244(1)) and PESA Act 1996. Add dedicated `<h2 id="mp">` station detailing **Madhya Pradesh PESA Rules 2022** notified on 15 Nov 2022 at Shahdol across 89 tribal blocks. Wire `<!--FIG:ch22-mp-pesa-rules-2022-->`.
  * Build and verify: `python tools/build_book.py`, `python tools/check_chapter.py`, `python tools/check_all.py`.
  * Commit: `feat(batch-4): complete federal relations emergency local government and eliminate deficits in ch 19 and 21`.
  * **DO NOT STOP. ADVANCE DIRECTLY TO BATCH 5.**

---

#### BATCH 5: WATCHDOGS, REGULATORS, ELECTIONS & EXAM LABS (PHASE 05)
- **Reference**: `.gsd/phases/05/RESEARCH.md` and `.gsd/phases/05/PLAN.md`.
- **Files**: `23-constitutional-bodies.html`, `24-non-constitutional-bodies.html`, `25-regulatory-quasi-judicial.html`, `26-elections-rpa.html`, `27-administration-governance.html`, `28a` to `29e`.
- **Mission**:
  * In `23-constitutional-bodies.html`: Detail MPPSC Indore (Section 118(3) SRA 1956, first Chairman D.V. Rege) and CAG audit flow to PAC (Articles 148-151).
  * In `24-non-constitutional-bodies.html`: Detail NHRC, CVC, and CIC. Add dedicated `<h2 id="mp">` station for MP SHRC Bhopal (1995) and MP Lokayukta Act 1981 (Justice P.V. Dixit). **ELIMINATE CHAPTER 24 FIGURE DEFICIT**: Wire `<!--FIG:ch24-nhrc-selection-panel-->` and `<!--FIG:ch24-mp-lokayukta-architecture-->` in `tools/figures_all.py`.
  * In `25-regulatory-quasi-judicial.html`: Detail NGT Central Zonal Bench at Bhopal, CCI, and MP RERA. **ELIMINATE CHAPTER 25 FIGURE DEFICIT**: Wire `<!--FIG:ch25-ngt-zonal-benches-map-->` and `<!--FIG:ch25-quasi-judicial-powers-matrix-->` in `tools/figures_all.py`.
  * In `26-elections-rpa.html`: Detail RPA 1950 vs 1951, Section 8(4) disqualification (*Lily Thomas 2013*), and Anti-Defection Tenth Schedule (*Kihoto Hollohan 1992*). Add dedicated `<h2 id="mp">` station for MP State Election Commission (1 Feb 1994, N.B. Lohani). **ELIMINATE CHAPTER 26 FIGURE DEFICIT**: Wire `<!--FIG:ch26-rpa-1950-vs-1951-matrix-->` and `<!--FIG:ch26-anti-defection-filter-->`.
  * In `27-administration-governance.html`: Detail Article 311 safeguards and CAT tribunals under Article 323A. Add dedicated `<h2 id="mp">` station on the **Madhya Pradesh Lok Sewa Guarantee Adhiniyam 2010** (first in the world, UN Award 2012). **ELIMINATE CHAPTER 27 FIGURE DEFICIT**: Wire `<!--FIG:ch27-mp-lok-sewa-guarantee-flow-->`.
  * In Chapter 28 / 29 Exam Labs: **ELIMINATE CHAPTER 28 FIGURE DEFICIT**: Wire scoring blueprints `<!--FIG:ch28-3marker-blueprint-->` and `<!--FIG:ch28-11marker-architecture-->`.
  * Run the final build and test sweep:
    ```bash
    python tools/build_book.py
    python tools/check_chapter.py
    python tools/audit.py
    python tools/nodash.py
    python tools/check_all.py
    ```
  * Commit: `feat(batch-5): complete watchdogs regulators elections governance and eliminate all book deficits`.

---

### THE DEFINITIVE STOPPING CRITERIA

You may ONLY conclude your execution when all of the following empirical verification conditions are simultaneously met:
1. `python tools/check_chapter.py`: Shows **ZERO `!` figure deficit flags** across all 29 chapters.
2. `python tools/check_chapter.py`: Shows **yes ok** for MP, CA, and sources across all 29 chapters.
3. `python tools/nodash.py`: Returns **clean** with 0 dashes across all served surfaces.
4. `python tools/check_all.py`: Returns **VERDICT: GREEN on every gate, and no gate is open** (all 23 gates pass).
5. All compiled production HTML files in `polity/book/` are built and match `polity/book/src/`.
6. All changes are staged, committed, and pushed to `origin/arena/fee670f7-mp`.

UNTIL EVERY SINGLE ITEM IN THIS LIST IS VERIFIED WITH REAL TEST COMMAND OUTPUT, KEEP WORKING AND DO NOT STOP.
