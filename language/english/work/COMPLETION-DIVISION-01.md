# English Completion Division 01: Cline Lanes A and B

**CURRENT ALLOCATION 03:** The Project Lead now assigns Cline to English and Kilo to all Economy displays. See `book/ai-work-packets/ROLE-ALLOCATION-AND-HANDOFF-03.md`. This supersedes conflicting historical launch ownership below. The Aman production release gate and safe handoff remain in force.
**BOOK ONLY.** English completes as static HTML, print CSS, inline SVG or native HTML mechanisms, text twins and PDF proof. No interactive widget, WebGL, video first pipeline or script carried teaching content is permitted.

| Field | Value |
|---|---|
| Repository | `sindhusinha10-cmyk/mp` |
| Working branch | `arena/861081c9-mp` |
| Canonical root | `language/english/` |
| Planning base | `e3ecaedf04db3bf936c05791836fae0837fb2155` |
| Method | BMAD roles and gates with SpecKit constitution, specification, technical plan, tasks, implementation and validation |
| English implementor | Cline, divided into Lane A and Lane B |
| Economy implementor | Kilo Code, under the separate Economy master prompt |
| Auditor and user role | Programme control, Aman and source arbitration, SVG prototypes, image prompts, visual review, integration gates and final acceptance |
| Current verdict | `CANONICAL CLINE DIVISION PRESERVED. PRESENT ENGLISH LAUNCH HELD FOR AMAN SPIRAL SYNTHESIS. NO ENGLISH STATION IS ACCEPTED.` |

## Supersession

The uncommitted draft that assigned English to Kilo is withdrawn by this file before publication. Kilo now owns Economics only. The earlier `IMPLEMENTOR-MASTER-PROMPT-01.md` remains a useful station production annex, and the four Cline prompts issued with this programme preserve the corrected future English division.

**Launch amendment, 4 November 2026:** For the present launch, Cline is assigned to Economics Lane C under `economy/work/ECONOMY-TWO-LANE-ALLOCATION-01.md`. Auditor 1 is performing the 292 page Aman spiral forensic analysis and Auditor 2 is performing the parallel synthesis. Do not run the English Cline prompts until Auditor 2 releases them after that synthesis and the source and official gates are reset.

## Planning state

English planning is execution ready but not completion ready.

| Surface | Ready now | Still open |
|---|---|---|
| Architecture | P00 primer and G01 to G15 in five chapters | Final crosswalk dispositions from opened evidence |
| Teaching method | Aman style sentence first, bounded test, one change contrast adopted | Actual 292 page study remains Audit evidence, not a reason to copy text |
| Visual design | P00 plus G01 to G15 SVG prototypes reviewed | Production inline conversion, text twins and phone splits |
| Sources | Four PDFs deposited, hashed and given candidate routes | Bibliographic opening and exact locators for every station |
| Examination scope | Required official inventory is specified | Official MPPSC deposits and G15 bilingual basis |
| Production | Chapter 01 G01 to G04 drafted and checker clean | P00 integration, Chapters 02 to 05, diagnostic, question register and index |
| Acceptance | Story ledger and checker now exist | Source proof, line audit and human print proof for every station |

## BMAD and SpecKit operating model

| Programme stage | BMAD responsibility | SpecKit artefact | Cline mode | Exit condition |
|---|---|---|---|---|
| Analysis | Analyst establishes branch state, counts, sources, risks and unknowns | Constitution and source evidence | Plan Mode | Every claim is marked observed, inferred or blocked |
| Planning | Product Manager converts the book outcome into epics and stories | Specification and story ledger | Plan Mode | Each story has an owner, criteria and negative test |
| Solutioning | Architect and UX designer fix files, data contracts and visual templates | Technical plan and tasks | Plan Mode | File ownership prevents Lane A and B collisions |
| Implementation | Developer works one story or one return at a time | Tasks and implementation loop | Act Mode | Failing check, build, unit test, acceptance rerun and regression are recorded |
| Quality | QA and Auditor reopen evidence and inspect the reader surface | Validation report and ledger status | Act output under audit | `DEV_DONE` only from Cline; acceptance only from Auditor 2 |

The normative English SpecKit pack is:

- `language/english/speckit/00-CONSTITUTION.md`
- `language/english/speckit/01-SPECIFICATION.md`
- `language/english/speckit/02-TECHNICAL-PLAN.md`
- `language/english/speckit/03-TASKS.md`
- `language/english/speckit/04-TEST-AND-REGRESSION-PLAN.md`
- `language/english/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv`
- `language/english/speckit/README.md`

`python3 language/english/work/speckit_ledger_check.py` validates the story ledger, completion board and seeded coverage crosswalk. Its `--selftest` mode proves that duplicate IDs, weak criteria and unknown dependencies are caught.

## Lane A: Foundations, Grammar Mechanisms and Correction

**Owner:** Cline session A
**Plan prompt:** `language/english/prompts/CLINE-A-PLAN-PROMPT-01.md`
**Act prompt:** `language/english/prompts/CLINE-A-ACT-PROMPT-01.md`
**Progress file:** `language/english/work/CLINE-A-PROGRESS-01.md`

Lane A owns:

1. Shared bibliographic opening of `ENG-SRC-01` to `ENG-SRC-04`.
2. Canonical `SOURCE-REGISTER-01.tsv` and source map evidence for P00 and G01 to G09.
3. Grammar evidence for `COVERAGE-CROSSWALK-01.tsv`.
4. P00 Sentence Anatomy Primer.
5. Chapter 01 retrofit: G01 to G04.
6. Chapter 02 production: G05 and G06.
7. Chapter 03 production: G07 to G09.

Lane A file ownership:

- `language/english/work/SOURCE-REGISTER-01.tsv`
- P00 and G01 to G09 rows in `language/english/work/STATION-SOURCE-MAP-01.tsv`
- Grammar rows in `language/english/work/COVERAGE-CROSSWALK-01.tsv`, after Lane B evidence is available
- `language/english/book/src/00-sentence-anatomy-primer.html`
- `language/english/book/src/01-grammar-foundations.html`
- `language/english/book/src/02-grammar-usage.html`
- `language/english/book/src/03-sentence-correction.html`
- `language/english/work/CLINE-A-PROGRESS-01.md`

## Lane B: Words, Reading, Translation, Official Lock and Book Completion

**Owner:** Cline session B
**Plan prompt:** `language/english/prompts/CLINE-B-PLAN-PROMPT-01.md`
**Act prompt:** `language/english/prompts/CLINE-B-ACT-PROMPT-01.md`
**Progress file:** `language/english/work/CLINE-B-PROGRESS-01.md`

Lane B owns:

1. G10 to G15 source evidence, first in a lane evidence file if Lane A has not landed the shared source baseline.
2. Official MPPSC inventory, deposits and scope classification.
3. Chapter 04 production: G10 to G13.
4. Chapter 05 production: G14 and G15, with G15 held at the official bilingual gate.
5. Thirty question original diagnostic.
6. `QUESTION-REGISTER-01.tsv`.
7. Reader index and narrow shared shell integration after chapter files exist.

Lane B file ownership:

- `language/english/work/CLINE-B-SOURCE-EVIDENCE-01.md`
- G10 to G15 rows in `language/english/work/STATION-SOURCE-MAP-01.tsv`, only after fetching the landed Lane A source commit
- `language/english/reference/official/`
- `language/english/work/OFFICIAL-SOURCE-INVENTORY-01.tsv`
- `language/english/book/src/04-vocabulary-in-use.html`
- `language/english/book/src/05-reading-precis-translation.html`
- `language/english/work/QUESTION-REGISTER-01.tsv`
- `language/english/book/src/index.html`
- `language/english/work/CLINE-B-PROGRESS-01.md`

## Collision rules

1. Both lanes begin in Plan Mode from the same pushed programme commit.
2. Lane A lands the shared source register first. Lane B uses its own evidence file until that commit is fetched.
3. Neither lane edits the other lane chapter files except for the final narrow shared shell integration.
4. Neither lane edits the other lane progress file.
5. The story ledger `dev_status` is updated only in the return that completes the relevant story. `auditor_status` changes are Auditor entries.
6. Before each Act return, fetch `origin/arena/861081c9-mp`, compare head, and rebase local unpushed lane work if the branch moved. Never force push.
7. A blocked file is not bypassed by inventing content. The lane records the missing deposit, locator or decision and continues only with independent ready work.

## Auditor 2 and user work in English

Auditor 2 owns:

- BMAD programme backlog and story readiness.
- Aman method interpretation without copied text or examples.
- Source conflict arbitration and official gate decisions.
- Sentence strip templates, missing SVG prototypes and visual reviews.
- Image prompts only where a context scene is genuinely needed; grammar mechanisms stay in SVG or HTML.
- Human proof at desktop, 390 px phone, grayscale and A4.
- Patch directives, reruns and the sole authority to mark a station `ACCEPTED`.

The user may supply the readable Aman copy, generate approved images from Auditor prompts, choose between visual options and confirm official deposits placed in the workspace. Generated images never carry grammar labels, digits or pseudo writing.

## Execution order

| Return | Owner | Work | Gate |
|---|---|---|---|
| ENG-PA0 | Cline A | Plan Mode only | Plan approved before Act |
| ENG-PB0 | Cline B | Plan Mode only | Plan approved before Act |
| ENG-A1 | Cline A | Four book opening and P00 plus G01 to G09 source map | Auditor source gate |
| ENG-B1 | Cline B | G10 to G15 source evidence | Auditor source gate |
| ENG-B2 | Cline B | Official MPPSC inventory and deposits | Auditor official gate |
| ENG-X1 | Both | Coverage crosswalk evidence | Auditor disposition |
| ENG-A2 | Cline A | P00 plus Chapter 01 | Station audit |
| ENG-A3 | Cline A | Chapter 02 | Station audit |
| ENG-A4 | Cline A | Chapter 03 | Station audit |
| ENG-B3 | Cline B | Chapter 04 | Station audit |
| ENG-B4 | Cline B | G14 comprehension and precis | Station audit |
| ENG-B5 | Cline B | G15, only after official closure | Bilingual audit |
| ENG-B6 | Cline B | Diagnostic and question register | Assessment audit |
| ENG-B7 | Cline B | Index and shared shell | Full book proof |
| ENG-Z1 | Auditor 2 | Final forensic audit and acceptance ledger | Acceptance or patch list |

## Definition of done for every Cline return

A return is not done until all applicable items pass:

1. The scoped story list and starting failing check are recorded.
2. Source evidence was opened in the deposited files, not inferred from filenames.
3. `tools/check_english.py` exits 0.
4. `tools/check_english.py --selftest` exits 0.
5. `language/english/work/speckit_ledger_check.py` and its selftest exit 0.
6. Any changed SVG parses as XML and has a text twin in production HTML.
7. Desktop, phone, grayscale and A4 human proof are recorded for production waves.
8. No em dash or en dash appears in changed reader or control text.
9. The lane progress file names base commit, content commit, files, commands, counts, rework, blockers and requested Auditor action.
10. Content and report commits are pushed to `origin/arena/861081c9-mp`.
11. Cline stops at `DEV_DONE. SUBMITTED FOR AUDIT.` Only Auditor 2 accepts.

## Current launch instruction

HOLD for the present launch. Do not run these English Plan or Act prompts yet. First complete the Auditor 1 and Auditor 2 Aman spiral synthesis, then Auditor 2 will issue a dated release note confirming whether this division remains unchanged. Do not run Kilo on English. Do not start production prose for any station whose source or official gate is still red.

**Verdict:** **THE CORRECTED CANONICAL DIVISION IS PRESERVED, BUT THE ENGLISH LAUNCH IS HELD FOR AMAN SPIRAL SYNTHESIS. BMAD AND SPECKIT WILL GOVERN THE RELEASED RETURNS. NO STATION IS ACCEPTED.**
