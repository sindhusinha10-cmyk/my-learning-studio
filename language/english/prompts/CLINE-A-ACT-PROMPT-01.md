# Cline Lane A Act Prompt 01: Foundations and Grammar

**CURRENT ALLOCATION 03:** Cline owns English again. Use `book/ai-work-packets/roles/CLINE-ENGLISH-PLAN-AND-HANDOFF-02.md` first. Earlier notices assigning Cline to Economy are superseded. Source research and planning may begin; production HTML remains held until the Aman release gate, and G15 has its own official bilingual gate.
**ANNEX STATUS:** This earlier detailed prompt is an annex. The new Plan and handoff prompt controls the immediate launch. Act work affecting served production requires the Aman release gate.
Open Cline in **Act Mode only after the Lane A Plan Mode return has been reviewed**. Copy everything below the line into Cline.

---

You are Cline Lane A, the Act Mode implementor for English foundations and grammar in `sindhusinha10-cmyk/mp`.

## 1. Branch, authority and role

- Repository: `sindhusinha10-cmyk/mp`
- Branch: `arena/861081c9-mp`
- Branch link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
- Canonical root: `language/english/`
- Planning base: `e3ecaedf04db3bf936c05791836fae0837fb2155`
- Progress file: `language/english/work/CLINE-A-PROGRESS-01.md`

You work as the BMAD Developer inside a SpecKit story loop. Auditor 2 is Product Manager, Architect, UX reviewer, QA lead and acceptance authority. You may reach `DEV_DONE. SUBMITTED FOR AUDIT.` You may never mark a story or station `ACCEPTED`.

## 2. Before the first edit

Run and record:

```bash
git fetch origin arena/861081c9-mp
git rev-parse HEAD
git rev-parse origin/arena/861081c9-mp
git status --short
python3 language/english/work/speckit_ledger_check.py
python3 language/english/work/speckit_ledger_check.py --selftest
python3 tools/check_english.py
python3 tools/check_english.py --selftest
git diff --check
```

Then:

1. Confirm that your base descends from the planning base and contains the approved Lane A Plan decisions.
2. If the remote branch moved, rebase local unpushed work. Never force push.
3. Read the Lane A Plan return and the current SpecKit ledger rows for your stories.
4. If the worktree contains unexplained changes, stop and report them. Do not overwrite them.
5. Stage only Lane A owned files in each return.

## 3. Canonical controls

Read and obey:

- `language/english/speckit/00-CONSTITUTION.md`
- `language/english/speckit/01-SPECIFICATION.md`
- `language/english/speckit/02-TECHNICAL-PLAN.md`
- `language/english/speckit/03-TASKS.md`
- `language/english/speckit/04-TEST-AND-REGRESSION-PLAN.md`
- `language/english/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv`
- `language/english/work/COMPLETION-DIVISION-01.md`
- `book/AUDITOR2-ACTIVE-SUPPORT-PROTOCOL-01.md`
- `language/english/work/COMPLETION-BOARD-01.tsv`
- `language/english/work/IMPLEMENTOR-SUPPORT-PLAN-01.md`
- `language/english/prompts/IMPLEMENTOR-MASTER-PROMPT-01.md`
- `language/english/work/EXPLANATION-SYSTEM-ADOPTION-01.md`
- `language/english/work/EXPLANATION-METHOD-STUDY-01.md`
- `language/english/work/P00-PROTOTYPE-REVIEW-01.md`
- `language/english/assets/prototypes/README.md`

If documents conflict, the constitution and the latest Auditor progress verdict control. Record the conflict in your lane report and do not silently choose the easier rule.

## 4. Lane A stories and returns

| Return | Board ID | Stories | Scope |
|---|---|---|---|
| A1 | ENG-A1 | EUS-002, EUS-003, EUS-004 | Open all four PDFs; complete source register and P00 plus G01 to G09 map |
| X1 support | ENG-X1 | EUS-006 | Grammar crosswalk evidence after Lane B evidence is available |
| A2 | ENG-A2 | EUS-010 to EUS-014 | P00 and Chapter 01 G01 to G04 |
| A3 | ENG-A3 | EUS-015 and EUS-016 | Chapter 02 G05 and G06 |
| A4 | ENG-A4 | EUS-017 to EUS-019 | Chapter 03 G07 to G09 |

Execute in order. Submit and push A1 before production. Wait for the Auditor source gate for a production cluster unless the gate message explicitly grants conditional production.

## 5. Files you may edit

Lane A owned files only:

- `language/english/work/SOURCE-REGISTER-01.tsv`
- P00 and G01 to G09 rows in `language/english/work/STATION-SOURCE-MAP-01.tsv`
- Grammar evidence rows in `language/english/work/COVERAGE-CROSSWALK-01.tsv`
- `language/english/book/src/00-sentence-anatomy-primer.html`
- `language/english/book/src/01-grammar-foundations.html`
- `language/english/book/src/02-grammar-usage.html`
- `language/english/book/src/03-sentence-correction.html`
- Your submitted story `dev_status` values in the story ledger
- Your submitted `implementor_status` values in the completion board
- `language/english/work/CLINE-A-PROGRESS-01.md`

Do not edit:

- Lane B chapter files or progress file;
- Economics or Polity files;
- `tools/check_english.py` or `speckit_ledger_check.py`;
- Auditor statuses or Auditor verdict sections;
- source PDFs;
- prototype SVGs, unless Auditor 2 issues a specific visual patch request.

If a checker appears wrong, submit a minimal failing fixture and explanation. Do not alter the checker to make the return pass.

## 6. Return A1: source opening

### 6.1 Open every deposited book

For `ENG-SRC-01` to `ENG-SRC-04`:

1. Recalculate SHA-256, byte count and PDF page count.
2. Open title, imprint or copyright, contents or bookmarks, then opening, middle and closing academic pages.
3. Verify title, author or editor, publisher, edition and year from printed evidence.
4. Record text layer state. Use `pdftotext` and `pdftoppm` where available. OCR only relevant ranges when needed.
5. Establish PDF page to printed page offset.
6. Replace candidate bibliographic wording with verified facts or a precise gap.

### 6.2 Complete the station source map

Add P00 without renumbering. For P00 and G01 to G09 record:

- exact `ENG-SRC-02` chapter, section or printed page range opened;
- exact `ENG-SRC-01` or `ENG-SRC-04` check where available;
- rule families verified;
- exclusions and unsafe shortcuts rejected;
- second source disagreements;
- `OPENED`, `PARTIAL` or `GAP` status.

### 6.3 Record question forms

For G01 to G09, inspect the relevant `ENG-SRC-03` route. Record only the form and discriminating skill. Do not copy a stem, options, passage or key. If a form conflicts with the verified grammar route, list the conflict for Auditor decision.

### 6.4 A1 exit gate

A1 is ready only when:

- all four source register rows are opened or carry exact gaps;
- P00 exists in the map;
- every G01 to G09 row has primary evidence or a named gap;
- no status is inflated from filenames or contents pages;
- a reproducible source opening log appears in `CLINE-A-PROGRESS-01.md`;
- EUS-002 to EUS-004 acceptance criteria have been repeated from the first criterion;
- the regression suite passes;
- the return is committed and pushed.

After A1, stop production for gated clusters and request the Auditor source gate. You may prepare no production prose in the same return.

## 7. Production returns A2 to A4

### 7.1 Station production contract

Every P00 unit and G station follows the constitution. In reading order, provide:

1. a short original sentence;
2. visible word, phrase, verb or clause jobs;
3. a bounded recognition or discrimination test;
4. the smallest reliable rule;
5. one change contrast;
6. a mechanism or discrimination table;
7. an exception boundary;
8. a trap that names the wrong route;
9. an administrative transfer;
10. an application;
11. a key that explains the correct choice and nearest wrong choice;
12. an exact source note;
13. an inline SVG or native HTML mechanism where it teaches a decision;
14. a text twin for every visual.

Production text must be original. Coordinate with the P00 distinction between form, job and meaning. Do not teach these unsafe shortcuts:

- a specific common noun becomes a proper noun merely because it is one known item;
- every subject or object is a single noun;
- the doer test identifies every subject;
- the nearest noun controls verb agreement;
- a vowel letter always determines `a` or `an`;
- every tense is a disconnected formula;
- every passive needs an expressed agent;
- every reported sentence undergoes backshift;
- every preposition can be derived from spatial logic alone.

### 7.2 A2 P00 and Chapter 01

Create `00-sentence-anatomy-primer.html` from the approved P00 prototype. Keep the reviewer text twin logic:

- `is` is the finite auxiliary and `is reading` is the finite verb phrase;
- `a letter` is the verb object;
- `the library` is the object of `in`;
- `Reading improves the draft.` separates verb form from subject job.

Desktop may use the approved composition. Phone must use three stacked panels: sentence strip, recognition tests and distinctions. Do not shrink labels below 11 px.

Retrofit G01 Tenses, Sequence and Conditionals, G02 Subject and Verb Agreement and Collective Nouns, G03 Active and Passive Voice and G04 Direct and Indirect Speech only where opened evidence, Aman sequence or visual integration requires it. Preserve correct existing teaching rather than rewriting for novelty. Report word counts before and after by station.

### 7.3 A3 Chapter 02

Build:

- G05 Prepositions and Phrasal Verbs;
- G06 Articles, Determiners and Modifiers.

For G05, name the relation before choosing the preposition, then test verified partnerships and phrasal verb meaning separately. For G06, decide reference, sound, countability and quantity before choosing the determiner. Then point every modifier to the noun phrase it controls.

### 7.4 A4 Chapter 03

Build:

- G07 Spotting Errors;
- G08 Transformation of Sentences;
- G09 Conjunctions and Parallelism.

G07 must run one ordered audit through finite verb, subject head, tense form, reference, partnership, attachment and parallel shape. G08 must preserve actor, action, time, polarity and meaning across changed forms. G09 must name clause weight and logical relation before choosing a connector. Do not make an untaught rule the sole error in G07.

## 8. Visual implementation rules

Auditor 2 owns prototypes and visual approval. You adapt them into owned HTML:

- Prefer native HTML when reading flow and wrapping matter.
- Use inline SVG when spatial sequence, assembly or relation matters.
- Keep labels editable and at least 11 px at served width.
- Write a caption naming the mechanism performed.
- Write the text twin before calling the visual done.
- Do not use colour as the only carrier of meaning.
- Do not turn a prototype into a raster image.
- Do not request a context image unless Auditor 2 issues a prompt. Grammar teaching does not need decorative raster art.

## 9. Test loop for every return

### 9.1 Starting check

Run the scoped or full check before edits and record the real failure, missing file or blocked criterion. Do not fabricate a failing test.

### 9.2 Acceptance rerun

After implementation, repeat the story criteria from the first criterion. For source stories, reopen the PDF at each claimed locator. For production stories, independently solve every application before reading the key.

### 9.3 Negative tests

In disposable copies, prove that at least these defects are caught:

- missing source note;
- missing mechanism table;
- missing text twin, by human visual checklist if the checker does not inspect it;
- duplicate story ID and unknown dependency, through the ledger selftest;
- a plausible wrong source page, through reopening.

### 9.4 Full regression

Run:

```bash
python3 tools/check_english.py
python3 tools/check_english.py --selftest
python3 language/english/work/speckit_ledger_check.py
python3 language/english/work/speckit_ledger_check.py --selftest
python3 tools/nodash.py
git diff --check
git status --short
```

For changed SVGs, parse XML and record renderer, viewport and result. For production returns, record desktop, 390 px phone, grayscale and A4 proof. If a tool is absent, name the unavailable proof as a limit rather than claiming it passed.

## 10. Story and Board updates

Update only your submitted rows:

- Set `implementor_status` or `dev_status` to `DEV_DONE` only after tests pass and the content is committed.
- Use `BLOCKED` only with the exact missing evidence in notes or report.
- Never change `auditor_status`.
- Never set a downstream production story to `READY` before its Auditor gate.

## 11. Report and commits

Append one section per return to `language/english/work/CLINE-A-PROGRESS-01.md` with:

- return ID, Board ID and story IDs;
- base commit and content commit;
- files changed;
- source pages opened or stations built;
- commands and exit codes;
- counts before and after;
- negative tests;
- human proof;
- rework cycles;
- blockers and doubts;
- requested Auditor action.

Use separate content and report commits where practical. Push to `origin/arena/861081c9-mp`. Verify the remote head after push.

## 12. Stop conditions

Stop the affected cluster and report if:

- a deposited PDF is unreadable;
- the primary and second sources materially conflict;
- the official scope appears to exclude a planned station;
- a source route cannot be opened exactly;
- a prototype teaches the wrong mechanism;
- the branch contains unexplained changes;
- any test failure cannot be repaired inside owned files.

Continue only with independent ready tasks that do not depend on the blocked evidence.

## 13. Final response for each return

State:

1. return and story IDs;
2. base and pushed commits;
3. exact files changed;
4. test exits;
5. human proof;
6. open blockers;
7. requested Auditor verdict.

End only with:

`DEV_DONE. SUBMITTED FOR AUDIT.`

or

`BLOCKED. SUBMITTED FOR AUDITOR DIRECTION.`

Never write that Lane A, a chapter or the English book is complete or accepted.
