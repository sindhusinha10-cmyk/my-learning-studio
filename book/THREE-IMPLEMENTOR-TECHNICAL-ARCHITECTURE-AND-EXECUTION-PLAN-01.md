# Three-implementor technical architecture and execution plan

Repository: `sindhusinha10-cmyk/mp`
Shared branch: `arena/861081c9-mp`
Planning baseline: `22447d5`
Prepared by: Auditor 2
Date: 2026-11-08
Status: **PROPOSED COORDINATION PLAN. Not evidence of implementation or acceptance.**

## 1. Purpose and programme boundaries

Run one coordinated completion campaign, not a promise that one unreviewed edit will finish both books. The first execution scope is Economy and General English, with a common architecture reusable for the six-volume programme. The wider programme includes Polity, History, Geography, Economy, Science and Ethics. Do not silently discard General English because it is separately commissioned. Maintain the existing priority to complete Polity first by filling its gaps; the English and Economy lanes may proceed in parallel without taking over Polity ownership.

Deliverables are accurate, fully evidenced, exam-aligned, accessible static books and separately verified A4 PDFs. Full fact-by-fact Economy resource and Mrunal-notes coverage, all 292 Aman physical pages, official syllabus and exam evidence, current affairs, original practice, visual teaching, accessible twins and human proofs remain work items. A percentage or a passing checker is not a definition of done.

This plan coordinates existing artefacts instead of creating a competing set of ledgers or a new application. Existing Chief decisions remain authoritative. In particular, a Chief decision is needed to resolve the relationship between `english/` and `language/english/`, and iCline's reported separate assignment. Do not overwrite or migrate either tree by assumption. The former English production hold was lifted by the later Chief ruling; incomplete Aman study, PYQs, source identity and bilingual verification remain real acceptance gates.

## 2. Current observed baseline and critical blockers

| Area | Observed at 22447d5 | Required first response |
| --- | --- | --- |
| Economy D01 | The specified gross/net example and basic-price bridge were repaired, but the changed table lost rows, has a four-column header with three-cell body rows, and its national-income description and source locator need review. | Kilo restores coverage and validates formulas, table semantics and exact authoritative locator. |
| Economy D06/D07 | Finance Commission recommendation wording and M0 prose are improved. D07 label CSS is dark. | Preserve improvements; check actual figures and complete accessible twins. |
| Economy D08 | Crop-season and equity wording were added, but scope and overdue threshold need authoritative current verification. The first SVG has raw ampersands and four h2 source closures remain malformed. | Kilo repairs headings, SVG XML and sourced NPA scope. |
| Economy coverage | D01 to D12 and D24 to D26 exist as draft HTML. D13 to D23 are absent. Audit reports seven failed ledger gates. | Draft missing displays and close traceable evidence gaps. Do not replace pending evidence with invented values. |
| English | Four HTML files in `language/english/book/src/`; the checker finds nine station IDs and passes, but G06 to G09 contain incorrect answers, duplicate correct options, placeholders, topic mismatches and lost G06 SVG. | Cline corrects content and restores teaching visual coverage; iCline supports via explicit bounded handoff. |
| English source | Local Aman PDF is 292 pages; Auditor 2 has independently opened pages 1 to 88 in recorded batches, not 89 to 292. Candidate Drive identity remains unresolved. | Continue page-by-page source, claim and concept mapping. Assembly authorisation does not prove completeness. |
| Testing | Economy unittest 37/37 and English mechanical gate pass at 399a52a, but Economy audit exits 1 with seven failures. | Keep these facts distinct. Add negative tests for actual new defects. No lowering thresholds or hiding content. |
| Examination evidence | Evidence inventories and some legacy exam rows exist. Their existence does not establish that all applicable official papers, keys, pattern claims or questions are verified. | Inspect exact inventory paths, hashes, years, paper and key locators. Open gaps per exam track. |

Detailed evidence: `book/AUDITOR2-RETEST-399A52A-01.md` and `book/AUDITOR2-FINAL-COMPLIANCE-RETURN-F57BCF6-01.md`. Both are snapshots; fetch and inspect the new branch head before assigning work.

## 3. Architecture decisions: technology and frameworks

### 3.1 Required production stack

| Layer | Technology | Reason and constraint |
| --- | --- | --- |
| Content | Semantic static HTML5 | Durable accessible book source. No runtime JavaScript or interactive learning engine. |
| Layout | CSS, including print rules | Screen and A4 output; responsive text and tables; no external fonts or CDN. |
| Pedagogical illustrations | Static inline SVG with accessible names and adjacent complete HTML text or data twins | Teaches a mechanism and survives printing. No animation, canvas, WebGL or JavaScript. |
| Records | Markdown and UTF-8 TSV in existing directories | Human-readable requirements, claims, source locators, tasks, review and evidence. Use existing schemas and keys. |
| Automation | Existing Python 3 and standard-library scripts and tests | Portable checks and reproducible evidence. Improve negative fixtures instead of replacing existing gates. |
| Collaboration | Git and GitHub on the assigned shared branch | Small scoped commits, fetch, reconcile and no force push. Never place credentials in files or chat. |
| Final artifact | Browser or print engine to PDF, with A4 proof | Output must be inspected, not inferred from source. Human print and accessibility evidence is a genuine separate gate. |

No React, database, server, message queue, interactive app, OCR platform or new frontend framework is required for the book itself. Optional research OCR, PDF extraction, image authoring and browser automation are tools, not evidence of source interpretation or release. Preserve original PDFs and follow rights and repository size rules. Raster imagery, if commissioned, is optional in the served book, must not contain typography and does not replace the inline SVG and text twin. The existing image-prompt programme remains in scope; do not delete prior prompts or assets.

### 3.2 Workflow frameworks

- **SpecKit:** the existing Economy and English constitutions, specifications, unit/story ledgers and tests are the requirements source. Add a bounded story with syllabus anchor, source rows, owner, acceptance criteria and positive/negative tests. Do not invent duplicate ledgers for the same fact.
- **BMAD:** responsibility and design reviews: analyst researches, architect specifies, implementor builds, QA/auditor verifies. These are roles and handoffs, not a substitute for actual source evidence or human review.
- **GSD:** bounded milestones, dependency order, owner and first-failure recovery. Track work continuously and continue independent tasks while external evidence is unavailable.
- These are three process methods, not three packages to install. Use the repository's existing documents and commands; do not claim a framework or tool is configured without verification.

### 3.3 Optional tooling decisions, not presumed installed

- Use the existing Python test and builder tools first. `python3 --version` was 3.11.2 and `node --version` was 22.22.3 in Auditor 2's Linux sandbox. These versions do not establish what is installed on a Windows implementor machine.
- For visual proof, an existing browser with print-to-PDF or a pinned, approved browser automation setup may be used. If Playwright or equivalent is chosen, document installation, version, browser and exact commands; do not assume it is present. Do not add it as a required dependency until the owner can run it reproducibly.
- An HTML validator and SVG XML parser are desirable. A successful HTML parse alone does not verify SVG rendering or semantic correctness. A screen reader or equivalent human accessibility review is a separate proof.
- For PDF inspection, use an available page renderer and manually inspect outputs; retain compact proof records, not large generated output in Git by default. Optional text extraction or OCR must be checked against opened page images.

## 4. Operating model and decision rights

| Role | Primary responsibility | Safe ownership boundary | Authority |
| --- | --- | --- | --- |
| Chief Architect | Programme priorities, canonical roots, integration decisions, conflict arbitration, official deposits and cross-volume scope | Shared architecture and ownership decisions; coordinates Polity authority | Resolves consequential design and path conflicts, not an automatic source or audit clearance. |
| Kilo | Economy lead implementor | `economy/book/src/` and Economy production assets, with scoped shared-file coordination | Reports `DEV_DONE`; never self-accepts. |
| Cline | General English lead implementor | `language/english/book/src/` and English production assets, subject to Chief's root decision | Reports `DEV_DONE`; never self-accepts. |
| iCline | Proposed English implementation partner and independent research/QA support | Initially owned proposal, blueprint, research and tests under a unique path; may implement an English file only after an explicit Cline/Chief file-level handoff | Provides independently checked work and commit evidence; no acceptance authority. This proposal does not erase iCline's reported existing assignment or ST02 local work. |
| Auditor 1 | Independent source and Polity review | Existing assigned review and evidence records | Independent findings; preserve Polity and Aman study boundaries. |
| Auditor 2 | Independent research, prototype, review and final Economy/English unit acceptance | Audit, research, tests, nonproduction prototypes and reports; no direct production chapter HTML edits | Returns first-failure repair contract or accepts a unit only after independent retest. |
| External researcher | Self-contained, bounded research response | No assumed repository or PDF access | Advisory evidence, not official provenance or acceptance. |

### 4.1 File collision protocol

1. Fetch the shared branch and report `git status`, head and base before touching files. Do not reset or clean somebody else's work.
2. Each active lane claims **exact paths**, owner, base commit and expected handoff in its own uniquely named return. A planning document alone is not a lock. Chief mediates if two claims conflict.
3. Never edit the same HTML, shared stylesheet, canonical ledger or builder concurrently. Use separate proposal files or a patch with stable row IDs. The named file owner merges and validates each proposal.
4. Changes to common rules, generated reader builders, source inventories or accepted units require explicit coordination and impact review. Do not hand-edit generated output as though it were source.
5. Stage only owned files, run checks, fetch again, reconcile without force, then push only to `arena/861081c9-mp`. On a non-fast-forward, preserve local work and resolve intentionally. If authentication fails, request Arena reconnection rather than credentials.
6. iCline must first report the exact local commit and paths of the claimed ST02 work; absence from this branch is not proof it does not exist. Preserve and compare before any integration.

## 5. Work packages and parallel schedule

The sequence is dependency-based, not a calendar estimate. Work packages overlap where there is no file collision or evidence dependency. No one needs to wait for every official deposit to research, draft bounded concepts or prepare visual designs. A factual claim or final gate cannot be cleared without its evidence.

### Wave 0: bootstrap and first-failure recovery

- Chief: resolve the English root and iCline's task ownership; name a single owner for each overlapping file and source ledger. Confirm where external dossier parts are actually deposited and how provenance is recorded.
- Kilo: repair all Economy issues listed in `book/AUDITOR2-RETEST-399A52A-01.md`, including E01 table, D08 heading and SVG escaping, effective RBI scope and remaining malformed question headers. Preserve prior facts while fixing.
- Cline: correct the current wrong-answer keys, duplicate-answer options, impossible fill-in, placeholders, incorrect between/among universal and Hindi analogy; remove leaked instructions; restore G06 visual and map G07 to G09 to their real topics.
- iCline: verify and report local ST01/ST02 commit and paths; prepare independent answer-by-answer and source verification proposals for the files Cline owns. Do not overwrite them.
- Auditor 2: create negative fixtures for each observed failure where practical; review the owner's actual commit and rendered output. Fix first failure and repeat affected checks.

### Wave 1: source and syllabus truth

**Economy, Kilo with Auditor 2 independent source study**

- Catalogue all required Economy books and Mrunal notes with file identity, edition, page, topic and claims. Count notes PDFs separately from solved-paper books. Open page images where extraction is corrupted or incomplete.
- Map F00 and D01 to D26 to exact MPPSC syllabus paper and unit, all subtopics, source pages, formulas, data, cases and time-sensitive claims. Economy source inventories and existing story/coverage ledgers are authoritative records; preserve separate banking current and MP current.
- Source official current figures and method changes from actual issuing authorities, including release dates and scope. Keep GDP 2022-23, CPI 2024 and other requested base changes subject to opened evidence and applicable dates. Record numerical provenance, units, denominators and vintage.
- Maintain separate UPSC and MPPSC, Prelims and Mains source maps, including the requested 15-year horizon where records exist. Record missing years, papers and keys explicitly.

**English, Cline and Auditor 1 with Auditor 2 independent review; iCline supports scoped research**

- Verify source identity and locally open every Aman physical page, preserving the page number, actual content, introduction, detour, return and deepening. The 292-page target is a source-coverage task, not 292 forced five-stage stories.
- Map each concept and source page to P00 and G01 to G15, reconcile independently with Auditor 1, and verify disputed grammar against opened reputable references. Do not copy source prose or repeat errors.
- Open the official MPPSC Paper V syllabus, available official papers and keys; separate evidence-backed pattern practice, original practice and genuine PYQs. Translation needs explicit bilingual review and its own evidence gate.
- iCline can deliver independently sourced ST02, voice, narration or answer-check research to Cline's proposal queue, with exact editions, page/section and examples. Transfer verified local work only after path and ownership agreement.

### Wave 2: full implementation, not count filling

- **Kilo:** complete F00 and D01 to D26 in existing order and ownership. For each display preserve full fact coverage, maths and derivations, diagrams, exceptions, real verified incidents and MP context. Aim for 3 to 4 substantive static SVGs per display and 100+ overall; if a count conflicts with educational usefulness, report the gap for design review, not dummy art.
- **Cline:** assemble P00 and G01 to G15 across the five-chapter English structure using the authorised Seed, Detour, Return, Deepen, Bind teaching spine. Aim for 60+ substantive SVGs across English Chapters 01 to 05, each with a complete adjacent text twin. Record genuine gaps rather than manufacturing source coverage.
- **iCline:** implement only uniquely assigned English units or assets after a file-level handoff, or supply tested blueprint and patch proposals. Cline integrates the results. Preserve the English project/root decision and the separate ST01/ST02 work until Chief resolves it.
- **Both:** use categories, concise paragraphs, tables, examples and representations chosen for the concept. Keep all facts. Do not impose universal story frames, fictional narratives or forced algebra. For verified incidents distinguish catalyst, mechanism, response and exam lens.
- **Assessment:** produce independently solved original questions and reasoned keys. Label `Original model practice` when no pattern evidence exists; `Model Exam Practice (MPPSC Pattern)` only when the pattern is supported by opened evidence; historical PYQs only with official paper, year, question and key locators. No practice label implies official provenance.
- **Mains:** retain distinct UPSC and MPPSC tracks and place Answer Lab last. Genuine handwriting, diagrams, transcripts and examiner detail require real evidence and cannot be generated or silently waived.

### Wave 3: integration, release candidate and independent review

- File owners integrate accepted proposals and rebuild the actual reader using existing build tools after inspecting their CLI and configuration. Record source-to-output path and hash. No claims of served or print readiness from source-only review.
- Run automated scoped checks, all affected regression tests and negative fixtures; review source, coverage, answers, tables, figures, twins, mobile and desktop layout and A4 PDF output.
- Auditor 2 opens content and sources independently, verifies actual commit and built surface, records gaps and returns the first failed gate. Owners repair and rerun affected regression. An item may move to `ACCEPTED` only under independent Auditor 2 decision.
- Finish all book-level gates, authentic human accessibility and print checks, current-affairs date review, official examination evidence and final PDF proofs. Chief controls release, but cannot substitute authorisation for verified evidence.

## 6. State machine and evidence contracts

Each existing unit or story records one owner, base/commit, inputs, claims, source and evidence paths, tests, status and next dependency. Do not invent a second canonical status ledger. Map these stages into the existing ledger schema:

`NOT_STARTED` -> `RESEARCHING` -> `SPEC_READY` -> `BUILDING` -> `DEV_DONE` -> `AUDIT_IN_REVIEW` -> `ACCEPTED`.

`BLOCKED` records the exact missing dependency, owner and next action. `CHANGES_REQUESTED` returns to the relevant earlier stage. If source, answer, layout or requirement changes after acceptance, reopen affected units and downstream proofs. Never use a temporary status to fabricate a passed gate.

A per-unit implementation return must name:

1. Unit, chapter/display/station, exact path, owner, baseline and pushed commit.
2. Requirement and syllabus locators, complete source-page/claim rows, official dates and unresolved evidence.
3. What changed, why the representation was chosen, original examples and independently checked answers.
4. Every SVG ID, actual placement, complete adjacent twin and screen/print proof path.
5. Commands and exact output/exit status, including a targeted negative fixture and regression result.
6. Review limitations, pending human or source dependency, next owner and `DEV_DONE` or `BLOCKED`.

An auditor return cites specific version, location, observed finding, expected behaviour, source, impact, targeted repair and regression. Only the auditor marks `ACCEPTED`; a passing gate does not grant it automatically.

## 7. Test pyramid and quality gates

| Gate | Minimum verification | Must catch |
| --- | --- | --- |
| G0 Identity | Fetch, branch, base commit, owned files, clean scoped diff | Wrong branch, stale file, overwritten colleague, absent source. |
| G1 SpecKit | `python3 economy/work/speckit_unit_check.py --mode design`; inspect existing English SpecKit ledger checker usage | Missing stories, weak criteria and bad dependencies. Design pass is not production acceptance. |
| G2 Mechanical | `python3 -m unittest discover -s economy/work/tests`; `python3 tools/check_english.py`; each checker selftest where available; dash, sentence, station, SVG ID and heading scans | Em/en dashes, invalid tags, broken station structure, duplicate IDs and regressions. |
| G3 Negative fixtures | Independent isolated fixtures and actual-page targeted checks, not tests which merely assert a string exists | Double depreciation; exactly 90 vs more than 90; all-agricultural overgeneralisation; h2 mismatch; raw SVG ampersand; an European key; duplicate correct answers; missing real drills; between/among overclaim; missing text twin. |
| G4 Content | Open sources and locators; verify each formula, example, date, unit, answer and subtopic | Correct-looking but false material, incomplete coverage, stale facts and unsupported authority claims. |
| G5 Rendering and accessibility | Inspect actual reader on desktop and narrow screens; A4 PDF, grayscale, clipping, reading order, keyboard and human screen-reader checks where applicable | White-on-white labels, clipped SVG, lost information, misleading arrows, inaccessible tables and broken print layout. |
| G6 Programme | Economy strict audit; English coverage and official-exam mapping; source and image registers; evidence for separate exam tracks and Mains | Empty gates, missing pages or displays, unsupported PYQs, no real handwriting and unproofed units. |
| G7 Acceptance | Independent Auditor 2 review and human proofs | Premature `ACCEPTED`, inflated percentage or unverified final PDF. |

Record exact commands, versions and exit codes per commit. Run `python tools/...` or `py -3 ...` only if the implementor's environment uses those commands and record the actual invocation. A test pass must state what was and was not tested. Never weaken a gate to make it green. Repeat from first failure and then affected regressions.

## 8. Non-negotiable content and visual requirements

- No em or en dashes in served material; static HTML, CSS and SVG only. Sentence maximum 45 words, station maximum 650 words, fewer than 3 informal words per 1,000; do not delete source facts to meet a limit.
- Every actual visual has a complete adjacent text or data twin. Check meaningful title/description, unique IDs, legible print, contrast and reading order. Text in a short figcaption alone is not automatically a complete twin.
- Separate mechanism from evidence, hypothetical worked example from real data, and historic fact from invented illustrative dialogue. No generic stock diagram that teaches nothing.
- Maintain chapter, topic and subtopic SVG/image records, source/asset/proof links and the existing image-generation prompt packs. Any new scene requires its own detailed image-generation prompt, approximately 1000-plus lines, a shareable link, factual locks and an appropriate aspect ratio. No typography embedded in raster images. Do not remove existing `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md` content.
- Explain terminology and difficult words. Provide original examples, practical applications, exam traps, calculations and keys. The Mains Answer Lab is last and requires genuine handwritten evidence.
- Preserve Polity's canonical authorities and existing Antigravity authority; no coaching or YouTube handles on served pages. Forty dropped W7 interactive elements stay dropped. Other volumes use the same evidence and static-output principles without assuming their content is already complete.

## 9. External researcher protocol

The researcher cannot access repository files, branches or PDFs. Each new consultation packet must contain the exact relevant source excerpts, formulas and syllabus requirements that can lawfully be shared, with clearly identified provenance and limits. Ask concrete questions, request exact opened authoritative URLs and section/page locators, demand independent solutions and uncertainty, and require output in 2 to 5 numbered parts. Require zero em/en dashes. Record separate numbered request and result files. A response or search snippet is not source clearance: an owner and auditor must open and reconcile the cited evidence. Never imply that prior outside validation or human proof occurred when it did not.

## 10. Three launch briefs

These are role dispatches, not evidence the agents have run. Each agent must fetch the latest head first and read this plan and the detailed return.

### Kilo launch

Own Economy production. Repair Wave 0 first, then execute F00 and all 26 displays through the source, teaching, visual and verification gates. Parallelise research and design where source gaps exist, mark affected factual claims pending, and provide small scoped commits and exact unit returns. Coordinate shared ledgers and assets; do not modify English production. Submit `DEV_DONE` only after scoped and regression checks.

### Cline launch

Own canonical English production subject to the Chief's integration decision. Repair the faulty exercises, labels, lost SVG and topic mismatches first. Independently study and map all Aman pages, assemble P00 and G01 to G15, source and validate answers and create substantive accessible visuals. Use iCline's reviewed proposal or assigned file only through an explicit handoff. Submit commits and evidence, never self-accept.

### iCline launch

Report local ST01/ST02 branch, exact commit and file paths without exposing credentials. Preserve that work while Chief decides the two-root boundary. In parallel, produce independent ST02 and G06 to G09 claim/answer verification, source locators, test fixtures and a file-level proposal in a distinct owned path. After Cline or Chief assigns a non-overlapping English production file, implement and test that unit. Do not modify Kilo's Economy production or Cline's active files without handoff.

## 11. Chief decisions, risks and immediate next actions

| Decision or risk | Owner | Interim nonblocking action |
| --- | --- | --- |
| `english/` versus `language/english/` and iCline's assigned scope | Chief | Preserve both; proceed with independent research, exact local work inventory and nonconflicting repairs in owned paths. |
| Official sources and current effective RBI NPA directions | Kilo / Chief | Research issuing authority, deposit or register only opened actual material with hash, title, release and exact locator. Keep affected claims pending. |
| External dossier identity, files and source rights | Chief / Cline | Inventory actual deposited material and verify every claim and answer; do not assume all four parts were integrated correctly. |
| Shared branch concurrent writes | All implementors | Unique file claims, small commits, fetch, handoff and no force. |
| Human proofs, handwritten answers and bilingual validation | Chief / human reviewers | Build proof-ready work and queue real review. Do not fabricate evidence or stall unrelated units. |
| Scope, total effort and timeline | Chief with all owners | Baseline actual units and measured throughput after a representative gold slice. No reliable duration or percentage can be promised before source access, staffing and review capacity are known. |

Immediate order: (1) confirm path ownership and the root decision, (2) execute Wave 0 in parallel without file overlap, (3) construct source and syllabus maps and launch Wave 1 while repairs are reviewed, (4) roll into Waves 2 and 3 continuously. This is one coordinated campaign with repeated verification inside it, not one unreviewed commit.
