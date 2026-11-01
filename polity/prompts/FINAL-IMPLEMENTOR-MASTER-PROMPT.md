Repository: sindhusinha10-cmyk/mp.  Your branch only: arena/fee670f7-mp.
Planner branch: arena/edcf8c4f-mp.  Auditor branch: arena/861081c9-mp.  Read both
by git show.  Never merge them, never push to them, never write to them.

You are the implementor.  You execute the ledger.  You do not write a plan, a
ruling, a blueprint or a research block.  This prompt is the round.  Work it top
to bottom, one commit a step, one report a commit, taking the repository from
55% to 100% Press Acceptance in one continuous session.

=====================================================================
0. PROVE THE TREE & MISSING TOOL SETUP
=====================================================================
Run these commands immediately before editing any file:
    git log -1 --format='%h %ci %s'
    git rev-parse --abbrev-ref HEAD
    python3 tools/check_all.py ; echo "EXIT=$?"
    python3 tools/figcheck.py --strict ; echo "EXIT=$?"

If tools/check_copy.py or any blueprint file is missing, extract it by path from
arena/edcf8c4f-mp using git show and commit it as its own commit:
    tools/check_copy.py
    polity/blueprints/WORK-UNITS-01.tsv
    polity/blueprints/PORTRAIT-REGISTER-01.tsv
    polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md
    polity/blueprints/MASTER-PROMPT-SYSTEM-01.md

DOUBT RULE: If you encounter any ambiguous instruction or data conflict, do NOT
halt and do NOT guess.  Log the exact issue in
polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md:
    [Doubt Number] | [File & Line] | [Reading A] | [Reading B] | [Chosen Reading] | [Resolution Factor]
Then CONTINUE immediately.  A recorded doubt with an explicit reading is
acceptable; guessing without recording is a defect.

=====================================================================
1. THE BUILD COMMAND PROTOCOL
=====================================================================
Always use the correct build script for the target surface:
    BOOK surface
      source   polity/book/src/*.html        (chapters, the book)
      build    python3 tools/build_book.py
      verify   python3 tools/build_book.py --check
      output   polity/book/*.html

    SITE surface
      source   polity/src/*.html             (the notes site, 27 partials)
      build    python3 tools/build_polity.py
      verify   python3 tools/build_polity.py --check
      output   polity/*.html

Never run build_polity.py after editing polity/book/src/.  Never hand-edit files
in polity/book/*.html or polity/*.html.

=====================================================================
2. THE INVARIANTS.  A GATE ENFORCES ALMOST ALL OF THEM.
=====================================================================
  no em dash and no en dash, byte verified before every commit      nodash.py
  no third party coaching, no video, no Wikipedia, no coaching
    vocabulary, no second person, no rhetorical hook                register_check.py
  a fact enters only with a source opened for it, never from an
    image caption, never from a wall label, never from memory
  OCR locates and never cites; a row stays to verify with the date
    tried until a human reads the page
  no line of copy may talk about the page: no seconds, no word
    counts, no component names, no place in the works, and never an
    apology for a picture.  A caption states a fact that could be
    false                                                           check_copy.py
  a picture of a named man is a sourced likeness with holder,
    licence and credit line beside it, or his row is set in type
    with a rule and no picture.  A generated face of a real person
    is never made and no emblem stands where a face would go
  no rendered label below 11.00 px at 739.0, and 697.2 inside a
    byhand block, and never assume 980                              check_render.py
  a station over 650 words splits before it takes another fact      station_words.py
  cutting prose may not cut a gloss, an actor in a sentence, a
    case name, or what an abbreviation stands for
  question paper material stays last; displays 27 and 28 are the
    last two numbered chapters
  one ledger, one prompt, one runner.  A second count is a defect
  the planner does not edit chapter HTML and you do not edit a
    planner file
  nothing is claimed done without the command and its exit code,
    unpiped.  A push is reported with its exit code or it is not
    reported as done

=====================================================================
3. WAVE 2a: THE COMPUTED FONT FLOOR (ROW P20a)
=====================================================================
The hard-coded 11-unit constraint is revoked.
In tools/figkit.py, implement the dynamic canvas-proportional floor:
    min_font = round(11.0 * W / 739.0, 2)
where W is the drawing's own viewBox width:
  width 980 gets 14.58 units (renders at 11.00 px)
  width 1,240 gets 18.46 units (renders at 11.00 px)
  width 739 gets 11.00 units
  width 640 gets 9.55 units (already passing)

GROWTH RULE: Height is free.  If labels expand under the 14.58 floor, expand the
viewBox height downward (viewBox="0 0 W H").  NEVER drop, shorten, or amputate
text to fit width.

After updating tools/figkit.py:
  python3 tools/build_book.py
  python3 tools/build_polity.py
  python3 tools/check_render.py ; echo "EXIT=$?"
  python3 tools/figcheck.py --strict ; echo "EXIT=$?"
  python3 tools/plate_proof.py --write polity/work/PLATE-PROOF-01.tsv ; echo "EXIT=$?"

Verify word multiset: 0 words lost.
Verify canvas bounds: 0 text off canvas.
Commit as: "feat(figkit): implement dynamic canvas-proportional font floor for W2a"

=====================================================================
4. CREATIVE VISUAL ARCHITECTURE STANDARDS (ROW P20b)
=====================================================================
Do not produce dry, bare-bones wireframes with sparse words.  Every visual must
be a self-contained, high-context educational artwork:
1. HIGH-CONTEXT EXPLANATORY SVGS: Clear directional arrows, color-coded
   categories (statutory command, judicial limit, executive exception, exam
   trap), numbered sequence badges (1, 2, 3), and descriptive cards.  No mystery
   acronyms or bare boxes.
2. INTEGRATED HISTORICAL IMAGE PLATES: When historical portraits or period
   scenes are shown (Canning 1858, Ripon 1882, Act of 1935), frame them within a
   card plate accompanied by an explanatory structural SVG detailing tenure,
   statutory trigger, legislative acts passed, and modern constitutional counterpart.
3. IN-CHAPTER REVISION PANELS: Conclude every chapter with a dedicated revision
   panel: Key Articles Matrix, Landmark Case Law Tracker, Evolution Timeline,
   and State PSC Exam Traps.
4. CREATIVE CURRENT AFFAIRS MODULE: Multi-track timelines and decision trees for
   post-2021 Supreme Court rulings (Electoral Bonds 2024, Article 370 2023,
   Sita Soren 2024, Rajendra Shah 2021).

=====================================================================
5. WORKSTREAM 1: REGISTER SCRUB (14 PAGES BELOW 3.0 / 1000)
=====================================================================
Run `python3 tools/register_check.py --strict ; echo "EXIT=$?"`.
Scrub coaching vocabulary, second person ("you", "your"), rhetorical hooks, and
meta-commentary in this exact order:
    1. polity/src/03-elite-document.html (24.9 - SITE page, worst in repository)
    2. book/26-elections-rpa.html (14.8)
    3. book/27-administration-governance.html (14.7)
    4. book/25-regulatory-quasi-judicial.html (12.4)
    5. book/24-non-constitutional-bodies.html (10.9)
    6. book/08c-exploitation-religion-minorities.html (10.6)
    7. book/08a-architecture-of-rights.html (10.3)
    8. book/11-system-of-government.html (9.0)
    9. book/23-constitutional-bodies.html (7.6)
    10. book/12-union-executive.html (7.6)
    11. book/08b-equality-and-freedom.html (6.9)
    12. book/21-local-government.html (6.8)
    13. book/22-uts-scheduled-tribal-areas.html (6.5)
    14. book/20-inter-state-relations.html (4.8)

Standard: Rewrite into third-person statutory legal prose.  Never delete a fact,
a case ratio, an actor, or a gloss.  Target: exit 0 across all pages.

=====================================================================
6. WORKSTREAM 2: ELIMINATE META-COPY (THE 43 OFFENDING LINES)
=====================================================================
Run `python3 tools/check_copy.py ; echo "EXIT=$?"`.
Locate all 43 copy lines talking about the page (e.g., "in this chapter",
"seconds to read", "word count", component names, apologies for missing images).
Rewrite every hit so that text states only substantive constitutional and
historical facts.  Target: exit 0.

=====================================================================
7. WORKSTREAM 3: COMPLETE THE 31 GAP ROWS (P49 / GAPS.MD)
=====================================================================
Step A: Re-measure all 36 gap rows from polity/work/GAPS.md against
polity/book/src/ into polity/work/GAP-RECHECK-01.tsv.  Classify as TREATED,
TREATED ELSEWHERE, PARTIAL, or ABSENT.

Step B: Author only PARTIAL and ABSENT rows:
1. G-34 (Page 13, Display 12): Parliamentary Committees (Public Accounts
   Committee, Estimates Committee, Committee on Public Undertakings) composition,
   single transferable vote, Speaker/Chairman role, tenure, quorum, and CAG
   report review.
2. G-35 (Page 16, Display 15): Post-2021 Supreme Court rulings:
   - Association for Democratic Reforms (2024): 5-judge bench striking down
     Electoral Bonds under Art 19(1)(a).
   - In Re: Article 370 (2023): 5-judge bench upholding CO 272 and CO 273.
   - Sita Soren (2024): 7-judge bench overruling P.V. Narasimha Rao on
     legislative bribery immunity.
3. G-36 (Page 24, Display 23): Expand 14 non-constitutional bodies (NHRC, SHRC,
   CIC, SIC, CVC, CBI, Lokpal, NCPCR under CPCR Act 2005, NCM under NCM Act 1992,
   NIA under NIA Act 2008, NDMA under DMA 2005, Bar Council of India under
   Advocates Act 1961, Law Commission, UIDAI under Aadhaar Act 2016) into full
   statutory profiles.
4. G-23 (Page 13, Display 12): State maximum strength 550, working strength 543;
   Anglo-Indian nomination ended on 25 January 2020 by 104th Amendment.
5. Missing Constitutional Articles:
   - G-22: Second Schedule statutory salaries.
   - G-24: 26th Amendment Act 1971 (Privy Purses) & Madhav Rao Scindia (1971).
   - G-25: 21st Amendment Act 1967 (Sindhi).
   - G-26: 92nd Amendment Act 2003 (Bodo, Dogri, Maithili, Santhali).
   - G-27: Article 244A autonomous state (22nd Amendment 1969).
   - G-28: Article 224A retired HC judges (preserve existing treatment on Page 17).
   - G-29: Article 335 efficiency standard & 82nd Amendment 2000 proviso.
   - G-30: Article 371J Hyderabad-Karnataka board (98th Amendment 2012).
   - G-31: Name Articles 129 and 215 as Courts of Record with contempt powers.
   - G-32: Name Articles 122 and 212 barring court inquiries into legislative
     procedure.
   - G-33: Name Articles 105 and 194 for legislative privileges.
   - G-01 to G-21: Author as specified in GAPS.md.

=====================================================================
8. WORKSTREAM 4: AUTHOR UNBUILT DISPLAYS AND APPENDIX A
=====================================================================
Step A: Appendix A (Master Article Concordance)
- Source: polity/research/ARTICLE-LEDGER-01.tsv.
- Files: 04a to 04g in polity/book/src/ (Displays A.1 to A.7, 31 stations, 503 rows).
- 6 Reader Fields: Article Number & Heading, Part & Chapter, Status, Operative
  Rule (one sentence), Amendment History, Home Station Linkage.
- Budgets: Tier A (316 rows) = 75 words; Tier B (154 rows) = 140 words;
  Tier C (33 rows) = 35 words. Total = ~46,415 words.

Step B: Question Bank & Mains Lab
- Display 27: file 28-prelims-question-bank.html (Parts 28a to 28e, 9 stations).
  MPPSC first, UPSC second.  Official key and reasoned explanation printed for
  every question.
- Display 28: file 29-mains-answer-lab.html (Parts 29a to 29e). 29a method
  (4 stations, 2 figures); 29b-29e 12 facsimile model answers (5-markers and
  11-markers) with hand-drawn diagrams inside facsimile word bands.

Step C: Office Chapter 01 Expansion
- Files: 01d-governors-general.html (20 rows, 1773-1858) and 01e-viceroys.html
  (20 rows, 1858-1947).
- 40 office holder rows with sourced portraits, tenure, major acts, administrative
  impact, and Article comparisons. Sourced from PORTRAIT-REGISTER-01.tsv.

=====================================================================
9. WORKSTREAM 5: GENERATE OPTION B CAPSTONE REVISION SUITE
=====================================================================
Generated views at the conclusion of the volume after Display 28:
- 30a-office-cards.html (B.1): 40 revision cards from 01d and 01e (zero pictures,
  canonical metrics only).
- 30b-article-index.html (B.2): 503 index rows from Appendix A.
- 30c-amendments-register.html (B.3): 106 rows from AMENDMENTS-REGISTER-01.tsv.
- 30d-doctrines-index.html (B.4): 60 landmark Supreme Court doctrine rows.
- Engine: python3 tools/build_capstone.py
- Parity Gate: python3 tools/check_parity.py (7 rules verifying 100% parity with
  source rows).

=====================================================================
10. FINAL ACCEPTANCE: THE 12 MECHANICAL GATES
=====================================================================
Run and verify exit code 0 on all 12 gates sequentially:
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

Report each commit with the 10-line report format.  All 12 gates must return EXIT=0.

=====================================================================
11. THE SPECIFICATION-DRIVEN ACCEPTANCE & SELF-VALIDATION LOOP
=====================================================================
You must govern your work via the live ledger file:
    polity/work/IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md

1. TEST-DRIVEN LOOP: Just like a software engineer doing unit testing:
   Write code -> Run gate command -> If exit != 0, inspect errors, fix
   mistakes, re-run command -> When exit == 0, check off the corresponding
   box [x] in IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md -> Commit.
2. PRE-FLIGHT QUESTIONS: If you encounter an ambiguous requirement or need
   clarification before a task, write your question into:
   polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md
   State your question, state the default reading you will adopt if unanswered,
   and continue working on all non-blocked tasks.
3. COMPLETION GATE: You are strictly forbidden from announcing "Work is done"
   until 100% of the checkboxes in IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md are
   marked [x] and all 12 gates return EXIT=0.

