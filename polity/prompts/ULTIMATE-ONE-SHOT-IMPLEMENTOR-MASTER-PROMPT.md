# The Ultimate One-Shot Master Implementation Directive for the Implementor

**Target Repository**: `sindhusinha10-cmyk/mp`  
**Active Working Branch**: `arena/fee670f7-mp` (Do not switch branches, do not merge planner or auditor branches)  
**Execution Objective**: Take the repository from 55% baseline to 100% Press Acceptance in one continuous, uninterrupted run.  
**Strict Invariants**: Zero em-dashes (`\u2014`), zero en-dashes (`\u2013`), zero third-party coaching slang (< 3.0 / 1000 words), pure portable inline SVG (>= 11.00 px rendered font size at 739.0 px), zero direct hand-edits of built HTML.

---

## 0. Pre-Flight Tree Verification and Missing Tool Setup

Run these commands immediately before editing any file:
```bash
git log -1 --format='%h %ci %s'
git rev-parse --abbrev-ref HEAD
python3 tools/check_all.py ; echo "EXIT=$?"
python3 tools/figcheck.py --strict ; echo "EXIT=$?"
```

If `tools/check_copy.py` or any ledger file is missing, extract it by path from `arena/edcf8c4f-mp` using `git show arena/edcf8c4f-mp:<path> > <path>` and commit it immediately:
- `tools/check_copy.py`
- `polity/blueprints/WORK-UNITS-01.tsv`
- `polity/blueprints/PORTRAIT-REGISTER-01.tsv`
- `polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md`
- `polity/blueprints/MASTER-PROMPT-SYSTEM-01.md`

### Doubt Handling Rule:
If you encounter any ambiguous instruction or data conflict, do NOT halt and do NOT guess. Log the exact issue in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` with:
`[Doubt Number] | [File & Line] | [Reading A] | [Reading B] | [Chosen Reading] | [Resolution Factor]`
Then immediately proceed with execution.

---

## 1. The Build Command Protocol

Always use the correct build script for the target surface:
- **Book Chapters**: Authored source is in `polity/book/src/*.html`. Compile strictly using:
  ```bash
  python3 tools/build_book.py
  python3 tools/build_book.py --check
  ```
- **Notes Site**: Authored source is in `polity/src/*.html`. Compile strictly using:
  ```bash
  python3 tools/build_polity.py
  python3 tools/build_polity.py --check
  ```
- **Rule**: Never run `build_polity.py` after editing `polity/book/src/`. Never hand-edit files in `polity/book/*.html` or `polity/*.html`.

---

## 2. Workstream 1: Register Scrubbing (Bring 14 Pages Below 3.0 / 1000)

Run `python3 tools/register_check.py --strict`. Scrub coaching vocabulary, second person ("you", "your"), rhetorical hooks, and meta-commentary in this exact order:
1. `polity/src/03-elite-document.html` (Current: 24.9 - SITE page, worst in the repository)
2. `polity/book/src/26-elections-rpa.html` (Current: 14.8)
3. `polity/book/src/27-administration-governance.html` (Current: 14.7)
4. `polity/book/src/25-regulatory-quasi-judicial.html` (Current: 12.4)
5. `polity/book/src/24-non-constitutional-bodies.html` (Current: 10.9)
6. `polity/book/src/08c-exploitation-religion-minorities.html` (Current: 10.6)
7. `polity/book/src/08a-architecture-of-rights.html` (Current: 10.3)
8. `polity/book/src/11-system-of-government.html` (Current: 9.0)
9. `polity/book/src/23-constitutional-bodies.html` (Current: 7.6)
10. `polity/book/src/12-union-executive.html` (Current: 7.6)
11. `polity/book/src/08b-equality-and-freedom.html` (Current: 6.9)
12. `polity/book/src/21-local-government.html` (Current: 6.8)
13. `polity/book/src/22-uts-scheduled-tribal-areas.html` (Current: 6.5)
14. `polity/book/src/20-inter-state-relations.html` (Current: 4.8)

**Scrubbing Standard**: Rewrite into third-person statutory legal prose. Never delete a fact, a case ratio, an actor, or a gloss. Target: `register_check.py --strict` must exit with code 0.

---

## 3. Workstream 2: Eliminate Meta-Copy (The 43 Offending Lines)

Run `python3 tools/check_copy.py`.
Locate all 43 copy lines talking about the page (e.g., "in this chapter", "seconds to read", "word count", component names, apologies for missing images).
Rewrite every hit so that text states only substantive constitutional and historical facts. Target: `check_copy.py` must exit with code 0.

---

## 4. Workstream 3: Rebuild Figures (Bring 66/392 to 392/392 at Render Floor)

### Step A: The Contract Gate (`python3 tools/figcheck.py --strict`)
Rebuild all figures failing structural contracts, starting with the 8 zero-passing pages:
- `08a` (5 figures), `08b` (5 figures), `08c` (7 figures), `12` (13 figures)
- `23` (6 figures), `25` (3 figures), `26` (3 figures), `27` (3 figures)
- Contract rules: At least one arrow or node connection; no more than 22 text nodes; `role="img"` with descriptive `aria-label`; zero `<style>`, zero `var()`, zero `<foreignObject>`.

### Step B: The Rendered Floor Gate (`python3 tools/check_render.py`)
- Rebuild plates at **739.0 native width** (where 1 unit = 1 pixel).
- Set label font sizes to **11.00 px or larger**.
- If a figure is crowded, move text into the station's ruled fact block or split into two figures. Never amputate facts.
- Target: Zero below-floor lines in `check_render.py`.

---

## 5. Workstream 4: Complete the 36 Gap Rows & Contemporary Case Law

### Step A: Measurement Pre-Check
Re-measure all 36 gap rows from `polity/work/GAPS.md` against `polity/book/src/` into `polity/work/GAP-RECHECK-01.tsv`. Classify each as `TREATED`, `TREATED ELSEWHERE`, `PARTIAL`, or `ABSENT`.

### Step B: Author Only PARTIAL and ABSENT Rows
1. **G-34 (Page 13, Display 12: Union Legislature)**:
   Expand Parliamentary Committees (Public Accounts Committee, Estimates Committee, Committee on Public Undertakings) into full operational subsections: composition, proportional representation by single transferable vote, Speaker / Chairman role, committee tenure, quorum, and Comptroller & Auditor General report examination.
2. **G-35 (Page 16, Display 15: Supreme Court)**:
   Author post-2021 landmark jurisprudence:
   - *Association for Democratic Reforms v. Union of India* (2024): 5-judge bench striking down the Electoral Bond Scheme under Article 19(1)(a).
   - *In Re: Article 370 of the Constitution* (2023): 5-judge bench upholding constitutional validity of CO 272 and CO 273.
   - *Sita Soren v. Union of India* (2024): 7-judge bench overruling *P.V. Narasimha Rao* (1998) on Articles 105(2) and 194(2) legislative bribery immunity.
3. **G-36 (Page 24, Display 23: Non-Constitutional Bodies)**:
   Expand the 14 summarised bodies (NHRC, SHRC, CIC, SIC, CVC, CBI, Lokpal, NCPCR under CPCR Act 2005, NCM under NCM Act 1992, NIA under NIA Act 2008, NDMA under DMA 2005, Bar Council of India under Advocates Act 1961, Law Commission, UIDAI under Aadhaar Act 2016) into full standalone statutory profiles.
4. **G-23 (Page 13, Display 12: Lok Sabha Composition)**:
   State the current law: maximum strength 550, present working strength 543. State that Anglo-Indian nominated seats under Article 331 ceased on 25 January 2020 by virtue of the 104th Constitutional Amendment Act, 2019.
5. **Constitutional Injections**:
   - G-22: Name Second Schedule and print exact statutory salaries for President, Governors, Judges, and CAG.
   - G-24: 26th Amendment Act, 1971 abolishing Privy Purses and *Madhav Rao Scindia v. Union of India* (1971).
   - G-25: 21st Amendment Act, 1967 adding Sindhi to the 8th Schedule.
   - G-26: 92nd Amendment Act, 2003 adding Bodo, Dogri, Maithili, Santhali to the 8th Schedule.
   - G-27: Article 244A autonomous state provisions inserted by 22nd Amendment Act, 1969.
   - G-28: Article 224A retired HC judges (verify and preserve existing coverage on Page 17).
   - G-29: Article 335 efficiency standard and 82nd Amendment Act, 2000 relaxation proviso.
   - G-30: Article 371J Hyderabad-Karnataka development board inserted by 98th Amendment Act, 2012.
   - G-31: Name Articles 129 and 215 as Courts of Record with inherent contempt powers.
   - G-32: Name Articles 122 and 212 prohibiting courts from inquiring into legislative proceedings.
   - G-33: Name Articles 105 and 194 for parliamentary and state legislative privileges.
   - G-01 to G-21: Author as specified in `GAPS.md`.

---

## 6. Workstream 5: Author the Unbuilt Displays and Appendix A

### Step A: Appendix A (Master Article Concordance)
- Source: `polity/research/ARTICLE-LEDGER-01.tsv`.
- Files: `04a` through `04g` in `polity/book/src/` (Displays A.1 to A.7, 31 teaching stations, 503 rows).
- Display Model (6 Reader Fields from 10 Source Fields): Article Number & Official Heading, Constitutional Part & Chapter, Status (in force, amended, repealed), Operative Rule (one clear sentence), Amendment History, Home Station & Page Linkage.
- Word Budgets:
  * Tier A (316 in-force unamended rows): 75 words ceiling.
  * Tier B (154 in-force amended rows): 140 words ceiling.
  * Tier C (33 spent/repealed rows): 35 words ceiling.
  * Total volume: ~46,415 words.

### Step B: The Question Bank and Mains Answer Lab
1. **Display 27 (Prelims Question Bank)**:
   - File: `polity/book/src/28-prelims-question-bank.html` (Parts 28a to 28e, 9 stations).
   - Content: Past MPPSC Prelims questions first, UPSC second (never mixed). Official key and reasoned explanation printed for every item.
2. **Display 28 (Mains Answer Lab)**:
   - File: `polity/book/src/29-mains-answer-lab.html` (Parts 29a to 29e).
   - Content: 29a contains the answer writing method (4 stations, 2 figures). 29b through 29e contain 12 facsimile model answers (5-markers and 11-markers) with hand-drawn style diagrams inside exact facsimile word bands.

### Step C: Office Chapter 01 Expansion
- Files: `polity/book/src/01d-governors-general.html` (20 rows, 1773 to 1858) and `polity/book/src/01e-viceroys.html` (20 rows, 1858 to 1947).
- Content: 40 office holder rows with sourced portrait, tenure, major acts, administrative impact, and constitutional comparisons. Sourced from `PORTRAIT-REGISTER-01.tsv`.

---

## 7. Workstream 6: Generate Option B Capstone Revision Suite

The Capstone Revision Module resides at the conclusion of the volume after Display 28 as generated views from canonical rows:
- `30a-office-cards.html` (Card B.1): 40 revision cards generated from `01d` and `01e` (zero pictures, canonical metrics only).
- `30b-article-index.html` (Card B.2): 503 index rows generated from Appendix A.
- `30c-amendments-register.html` (Card B.3): 106 rows generated from `AMENDMENTS-REGISTER-01.tsv`.
- `30d-doctrines-index.html` (Card B.4): 60 landmark Supreme Court doctrine rows.
- Engine: `tools/build_capstone.py` (single generator).
- Parity Gate: `tools/check_parity.py` (7 rules showing 100% data parity between canonical sources and generated views).

---

## 8. Verification and Acceptance (The 12 Mechanical Gates)

Execute and verify exit code 0 on all commands sequentially:
```bash
python3 tools/build_book.py --check ; echo "EXIT=$?"
python3 tools/build_polity.py --check ; echo "EXIT=$?"
python3 tools/check_all.py ; echo "EXIT=$?"
python3 tools/nodash.py ; echo "EXIT=$?"
python3 tools/register_check.py --strict ; echo "EXIT=$?"
python3 tools/figcheck.py --strict ; echo "EXIT=$?"
python3 tools/check_render.py ; echo "EXIT=$?"
python3 tools/check_copy.py ; echo "EXIT=$?"
python3 tools/check_chapter.py --strict ; echo "EXIT=$?"
python3 tools/station_words.py ; echo "EXIT=$?"
python3 tools/coverage_audit.py --gaps --strict ; echo "EXIT=$?"
python3 tools/check_parity.py ; echo "EXIT=$?"
```

All 12 gates must return `EXIT=0`. Push all commits to `arena/fee670f7-mp` with a clean git status.
