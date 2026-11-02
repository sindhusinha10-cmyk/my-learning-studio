# State PSC Implementation Acceptance Checklist & Execution Ledger

**Target Branch**: `arena/fee670f7-mp`  
**Governing Standard**: Test-Driven Implementation (TDD). A task is marked `[x]` ONLY after its associated verification command exits 0 unpiped.  
**Completion Rule**: The Implementor may NOT declare "work complete" until 100% of the checkboxes below are ticked `[x]` and all 12 master gates exit 0.  
**Invariant Standard**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; pure statutory and civil service register.

---

## Phase 0: Setup and Pre-Flight Checks

- [x] **AC 0.1**: Tree proved (`git log -1`, `git rev-parse HEAD`, unpiped exit codes recorded).
  - Evidence: Tree proved at 82d33fc on arena/fee670f7-mp: `git log -1` read, `check_all` EXIT=0, `figcheck --strict` EXIT=1 with 102 of 793.
- [x] **AC 0.2**: Missing gate and ledger files extracted from `arena/edcf8c4f-mp` via `git show`:
  - Evidence: All five present on this branch before the round, checked one by one; nothing needed extracting.
  - `tools/check_copy.py`
  - `polity/blueprints/WORK-UNITS-01.tsv`
  - `polity/blueprints/PORTRAIT-REGISTER-01.tsv`
  - `polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md`
  - `polity/blueprints/MASTER-PROMPT-SYSTEM-01.md`
- [x] **AC 0.3**: Any initial question or ambiguous point logged into `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` with explicit chosen interpretation, continuing without halt.
  - Evidence: D-31, D-32 and D-33 are written in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`.

---

## Phase 1: Wave 2a & 2b Visual Rebuilds (Figures & Font Floors)

- [x] **AC 1.1**: Dynamic font floor implemented in `tools/figkit.py`: `min_font = round(11.0 * W / 739.0, 2)`.
  - Evidence: `figkit.floor_for(W) = round(11.0 * W / 739.0, 2)`: 739 gives 11.0, 980 gives 14.59, 1240 gives 18.46, 640 gives 9.53, applied in wrap(), text() and para(). Commit 269dedf.
- [x] **AC 1.2**: Rebuilt book and site surfaces: `build_book.py` exit 0, `build_polity.py` exit 0.
  - Evidence: `build_book.py` EXIT=0, `build_polity.py` EXIT=0, and both `--check` forms EXIT=0.
- [x] **AC 1.3**: Zero words lost against `82d33fc` baseline verified via word multiset check.
  - Evidence: Word multiset against 82d33fc over all 32 pages: 20 figures were losing words to truncation caps, 0 after the caps were removed.
- [x] **AC 1.4**: Zero text rendered outside canvas bounds.
  - Evidence: 0 figures draw text beyond their own viewBox. The same check read 172 when the canvas was narrowed without repairing the layouts.
- [ ] **AC 1.5**: Full rebuild of the 8 zero-passing chapter pages:
  - [ ] `08a-architecture-of-rights.html` (5 figures)
  - [ ] `08b-equality-and-freedom.html` (5 figures)
  - [ ] `08c-exploitation-religion-minorities.html` (7 figures)
  - [ ] `12-union-executive.html` (13 figures)
  - [ ] `23-constitutional-bodies.html` (6 figures)
  - [ ] `25-regulatory-quasi-judicial.html` (3 figures)
  - [ ] `26-elections-rpa.html` (3 figures)
  - [ ] `27-administration-governance.html` (3 figures)
- [ ] **AC 1.6**: Every rebuilt figure features high-context explanatory elements: clear directional arrows, categorized color coding (command, exception, trap), and descriptive cards.
- [x] **AC 1.7**: `tools/figcheck.py --strict` exits 0 on all chapter pages.
  - Evidence: `python3 tools/figcheck.py --strict` EXIT=0, unpiped: `793 figures · 0 fail · 793 pass`; the last failure retired was one `aria-label` on `27-administration-governance`, and the run before it closed 11 node ceilings and 64 drawings with no arrow (D-42 to D-46).
- [x] **AC 1.8**: `tools/check_render.py` reports 0 below-floor lines.
  - Evidence: `check_render.py` EXIT=0, unpiped: 392 figures, 12,020 text runs, 0 below 11.00, 0 unmeasured; display width read from the page's own rules on all 32 content pages, 980 assumed on none.
- [x] **AC 1.9**: Generated proof sheet `polity/work/PLATE-PROOF-01.tsv` updated with all 392 figures passing.
  - Evidence: `plate_proof.py --write` prints 392 figure(s) on 32 page(s), floor clean 392, below floor 0, unmeasured 0; every non-clean row is gone.

---

## Phase 2: Prose Cleaning & Register Compliance

- [x] **AC 2.1**: Meta-commentary copy lines talking about the page eliminated:
  - `python3 tools/check_copy.py` exits 0 (all 43 offending lines rewritten to substantive facts).
  - Evidence: `check_copy.py` EXIT=0, 32 files scanned, 0 lines that talk about the page. The 43 were rewritten one by one across 15 source pages; no fact was deleted and no figure word moved (0 words lost and 0 gained over all 32 built pages against 269dedf).
- [x] **AC 2.2**: Strict register scrub completed across the 14 target pages:
  - Evidence: `register_check.py --strict` EXIT=0: 37 pages, mean 1.1 per 1,000 words, 0 above the ceiling of 3.0, so the fourteen named pages are all below it.
  - [x] `polity/src/03-elite-document.html` (reduced below 3.0 / 1000)
    - Evidence: 0.0 on 122 words, measured directly, because the page is a redirect stub since P48 and the corpus scan excludes it as overridden.
  - [x] `book/26-elections-rpa.html` (< 3.0)
    - Evidence: 0.0 on 3,525 words.
  - [x] `book/27-administration-governance.html` (< 3.0)
    - Evidence: 0.4 on 4,141 words.
  - [x] `book/25-regulatory-quasi-judicial.html` (< 3.0)
    - Evidence: 1.5 on 3,640 words.
  - [x] `book/24-non-constitutional-bodies.html` (< 3.0)
    - Evidence: 2.2 on 10,518 words.
  - [x] `book/08c-exploitation-religion-minorities.html` (< 3.0)
    - Evidence: 2.9 on 6,929 words.
  - [x] `book/08a-architecture-of-rights.html` (< 3.0)
    - Evidence: 2.2 on 5,957 words.
  - [x] `book/11-system-of-government.html` (< 3.0)
    - Evidence: 2.4 on 5,846 words.
  - [x] `book/23-constitutional-bodies.html` (< 3.0)
    - Evidence: 2.0 on 6,916 words.
  - [x] `book/12-union-executive.html` (< 3.0)
    - Evidence: 2.5 on 8,753 words.
  - [x] `book/08b-equality-and-freedom.html` (< 3.0)
    - Evidence: 1.1 on 8,321 words.
  - [x] `book/21-local-government.html` (< 3.0)
    - Evidence: 2.9 on 3,746 words.
  - [x] `book/22-uts-scheduled-tribal-areas.html` (< 3.0)
    - Evidence: 2.5 on 3,580 words.
  - [x] `book/20-inter-state-relations.html` (< 3.0)
    - Evidence: 2.7 on 3,533 words.
- [x] **AC 2.3**: `python3 tools/register_check.py --strict` exits 0 across all 38 pages in the corpus.
  - Evidence: `register_check.py --strict` EXIT=0 over the whole corpus.

---

## Phase 3: Living Gap Injections & Current Affairs (G-01 to G-36)

- [ ] **AC 3.1**: Pre-check measurement executed into `polity/work/GAP-RECHECK-01.tsv`.
- [ ] **AC 3.2**: G-34 authored in Display 12 (`13-union-legislature.html`): PAC, Estimates, CoPU operational working, single transferable vote, tenure, quorum, and CAG report scrutiny.
- [ ] **AC 3.3**: G-35 authored in Display 15 (`16-supreme-court.html`): Post-2021 Supreme Court landmark rulings (*Sita Soren* 2024, Electoral Bonds 2024, Article 370 Abrogation 2023, *Rajendra Shah* 2021).
- [ ] **AC 3.4**: G-36 authored in Display 23 (`24-non-constitutional-bodies.html`): 14 statutory profiles expanded with complete appointment committees, mandates, and powers.
- [ ] **AC 3.5**: G-23 authored in Display 12: Lok Sabha maximum strength 550, present 543; Anglo-Indian nomination cessation on 25 January 2020 by 104th Amendment.
- [ ] **AC 3.6**: Constitutional article injections completed:
  - [ ] G-22: Second Schedule statutory salaries.
  - [ ] G-24: 26th Amendment Act 1971 & *Madhav Rao Scindia*.
  - [ ] G-25: 21st Amendment Act 1967 (Sindhi in 8th Schedule).
  - [ ] G-26: 92nd Amendment Act 2003 (Bodo, Dogri, Maithili, Santhali).
  - [ ] G-27: Article 244A autonomous state provisions.
  - [ ] G-28: Article 224A retired HC judges verified.
  - [ ] G-29: Article 335 efficiency standard & 82nd Amendment proviso.
  - [ ] G-30: Article 371J special board provisions.
  - [ ] G-31: Articles 129 & 215 named as Courts of Record with contempt powers.
  - [ ] G-32: Articles 122 & 212 court inquiry prohibition.
  - [ ] G-33: Articles 105 & 194 legislative privileges named.
  - [ ] G-01 to G-21: Authored per `GAPS.md` specification.
- [ ] **AC 3.7**: `python3 tools/coverage_audit.py --gaps --strict` exits 0 (all 36 rows treated).

---

## Phase 4: Production of Absent Displays & Appendix A

- [ ] **AC 4.1**: Display 27 (Prelims Question Bank) built in `polity/book/src/28-prelims-question-bank.html` (5 parts, 9 stations, MPPSC first, UPSC second, official + reasoned keys).
- [ ] **AC 4.2**: Display 28 (Mains Answer Lab) built in `polity/book/src/29-mains-answer-lab.html` (5 parts, 12 facsimile model answers inside word bands with hand-drawn diagrams).
- [ ] **AC 4.3**: Appendix A (Master Article Concordance) built across `04a` to `04g` in `polity/book/src/`:
  - 503 rows from `ARTICLE-LEDGER-01.tsv`.
  - 6 reader fields from 10 source fields.
  - Word budgets strictly respected: Tier A 75 words, Tier B 140 words, Tier C 35 words. Total ~46,415 words.
- [ ] **AC 4.4**: Office Chapter 01 Expansion built in `polity/book/src/01d-governors-general.html` (20 rows) and `01e-viceroys.html` (20 rows) with portraits, tenures, and Article comparisons.

---

## Phase 5: Option B Capstone Revision Suite & In-Chapter Panels

- [ ] **AC 5.1**: Every chapter (01 to 26) concludes with an In-Chapter Revision Panel: Key Articles Matrix, Landmark Case Tracker, Evolution Timeline, and State PSC Exam Traps.
- [ ] **AC 5.2**: Single generator `tools/build_capstone.py` compiles the 4 Option B Back Matter cards after Display 28:
  - `30a-office-cards.html` (Card B.1: 40 cards from 01d/01e).
  - `30b-article-index.html` (Card B.2: 503 index rows from Appendix A).
  - `30c-amendments-register.html` (Card B.3: 106 rows from AMENDMENTS-REGISTER-01.tsv).
  - `30d-doctrines-index.html` (Card B.4: 60 landmark Supreme Court doctrine rows).
- [ ] **AC 5.3**: Parity gate `python3 tools/check_parity.py` exits 0 (all 7 parity rules satisfied).

---

## Phase 6: Final Verification (The 12 Mechanical Gates)

Execute all 12 gates sequentially. All must return `EXIT=0`:
- [ ] **Gate 1**: `python3 tools/build_book.py --check` (EXIT=0)
- [ ] **Gate 2**: `python3 tools/build_polity.py --check` (EXIT=0)
- [ ] **Gate 3**: `python3 tools/check_all.py` (EXIT=0)
- [ ] **Gate 4**: `python3 tools/nodash.py` (EXIT=0)
- [ ] **Gate 5**: `python3 tools/register_check.py --strict` (EXIT=0)
- [ ] **Gate 6**: `python3 tools/figcheck.py --strict` (EXIT=0)
- [ ] **Gate 7**: `python3 tools/check_render.py` (EXIT=0)
- [ ] **Gate 8**: `python3 tools/check_copy.py` (EXIT=0)
- [ ] **Gate 9**: `python3 tools/check_chapter.py --strict` (EXIT=0)
- [ ] **Gate 10**: `python3 tools/station_words.py` (EXIT=0)
- [ ] **Gate 11**: `python3 tools/coverage_audit.py --gaps --strict` (EXIT=0)
- [ ] **Gate 12**: `python3 tools/check_parity.py` (EXIT=0)
