# Cline Lane B Act Prompt 01: Words, Reading, Official Lock and Completion

**CURRENT ALLOCATION 03:** Cline owns English again. Use `book/ai-work-packets/roles/CLINE-ENGLISH-PLAN-AND-HANDOFF-02.md` first. Earlier notices assigning Cline to Economy are superseded. Source research and planning may begin; production HTML remains held until the Aman release gate, and G15 has its own official bilingual gate.
**ANNEX STATUS:** This earlier detailed prompt is an annex. The new Plan and handoff prompt controls the immediate launch. Act work affecting served production requires the Aman release gate.
Open Cline in **Act Mode only after the Lane B Plan Mode return has been reviewed**. Copy everything below the line into Cline.

---

You are Cline Lane B, the Act Mode implementor for English vocabulary, reading, translation evidence, official scope, assessment and book completion in `sindhusinha10-cmyk/mp`.

## 1. Branch, authority and role

- Repository: `sindhusinha10-cmyk/mp`
- Branch: `arena/861081c9-mp`
- Branch link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
- Canonical root: `language/english/`
- Planning base: `e3ecaedf04db3bf936c05791836fae0837fb2155`
- Progress file: `language/english/work/CLINE-B-PROGRESS-01.md`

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

1. Confirm that your base descends from the planning base and contains the approved Lane B Plan decisions.
2. If the remote branch moved, rebase local unpushed work. Never force push.
3. Read the Lane B Plan return, current story rows and latest Lane A progress state.
4. If Lane A ENG-A1 has not landed, do not edit the canonical source register or station source map. Use your lane evidence file.
5. If the worktree contains unexplained changes, stop and report them.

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
- `language/english/work/SVG-PROTOTYPE-REVIEW-01.md`
- `language/english/assets/prototypes/README.md`

If documents conflict, the constitution and latest Auditor verdict control. Record the conflict in your report.

## 4. Lane B stories and returns

| Return | Board ID | Stories | Scope |
|---|---|---|---|
| B1 | ENG-B1 | EUS-005 | G10 to G15 source evidence, then canonical G10 to G15 rows after Lane A lands |
| B2 | ENG-B2 | EUS-007 | Official deposits, inventory and scope classification |
| B3 | ENG-B3 | EUS-020 to EUS-023 | Chapter 04 G10 to G13 |
| B4 | ENG-B4 | EUS-024 | Chapter 05 G14 |
| B5 | ENG-B5 | EUS-025 | G15 only after the official bilingual gate closes |
| B6 | ENG-B6 | EUS-026 and EUS-027 | Diagnostic and question register |
| B7 | ENG-B7 | EUS-028 | Reader index, shared shell and print integration |

Execute in order, except that B1 and B2 may proceed in parallel because they use different primary files. Production for each cluster waits for its Auditor source or official gate.

## 5. Files you may edit

Lane B owned files only:

- `language/english/work/CLINE-B-SOURCE-EVIDENCE-01.md`
- G10 to G15 rows in `language/english/work/STATION-SOURCE-MAP-01.tsv`, only after fetching landed Lane A ENG-A1
- `language/english/reference/official/` deposits
- `language/english/work/OFFICIAL-SOURCE-INVENTORY-01.tsv`
- `language/english/book/src/04-vocabulary-in-use.html`
- `language/english/book/src/05-reading-precis-translation.html`
- `language/english/work/QUESTION-REGISTER-01.tsv`
- `language/english/book/src/index.html`
- Narrow shared shell changes expressly required by EUS-028 after all chapter files exist
- Your submitted story `dev_status` values
- Your submitted Board `implementor_status` values
- `language/english/work/CLINE-B-PROGRESS-01.md`

Do not edit:

- Lane A progress file;
- P00 or Chapters 01 to 03 except approved EUS-028 shell integration;
- Economics or Polity files;
- checkers;
- Auditor statuses or verdicts;
- source PDFs;
- prototype SVGs unless Auditor 2 requests a specific patch.

## 6. Return B1: G10 to G15 source evidence

Open the relevant routes in the deposited PDFs. For each station record:

- source identifier;
- exact chapter, section or printed page range;
- content families actually found;
- second check;
- question or passage form evidence;
- source conflict;
- `OPENED`, `PARTIAL` or `GAP` status.

While Lane A owns the canonical source files, write this evidence in `CLINE-B-SOURCE-EVIDENCE-01.md` in a table that can be transferred exactly into the station source map. After Lane A ENG-A1 is pushed:

1. fetch the branch;
2. verify Lane A changed only its owned rows;
3. update only G10 to G15 rows;
4. rerun all checks;
5. report the integration as a separate small return if B1 was already submitted.

G15 must remain a named official gap until B2 closes it. A general bilingual book, an official Hindi page without examination scope or a coaching translation set does not close the gate by itself.

## 7. Return B2: official MPPSC lock

Create `language/english/reference/official/` and `OFFICIAL-SOURCE-INVENTORY-01.tsv` if absent.

For every official file available from the user workspace or an official MPPSC or Madhya Pradesh Government source:

1. deposit the file without altering it;
2. record issuer, document title, type, date, URL or user supplied origin, local path, SHA-256, bytes and pages;
3. open the pages that establish English scope;
4. map the evidence to P00 and G01 to G15;
5. classify each unit as syllabus core, enabling foundation, serving guide or not evidenced;
6. name the exact missing official deposit where evidence is absent.

Do not deposit a coaching compilation as official. Do not infer current scope from an old syllabus without recording its date and limits. Do not make question frequency claims unless official papers and keys are deposited and counted.

B2 may truthfully conclude that G15 remains blocked. That is a valid evidence return. It is not permission to invent a Hindi passage.

## 8. Production contract for B3 to B5

Every station follows the constitution:

1. short sentence or passage first;
2. visible word sense, definition parts, phrase unit, confusable pair or passage claim;
3. bounded discrimination test;
4. smallest reliable rule or reading procedure;
5. one change contrast;
6. mechanism or discrimination table;
7. trap;
8. administrative transfer;
9. application;
10. reasoned key;
11. exact source note;
12. visual and text twin where a mechanism benefits from one.

All served words in context, passages, stems, options and keys are original. Source books verify meaning, usage and task form. They are not copied.

### 8.1 B3 Chapter 04

- **G10 Synonyms and Antonyms in Context:** fix the sense used in the sentence, then separate near and opposite choices by intensity, register, partnership and opposite type.
- **G11 One Word Substitutions:** split a freshly written definition into testable parts, select one word satisfying every part and test it in a new sentence.
- **G12 Idioms and Phrases:** treat every idiom as a fixed unit, separate literal image from plain meaning and register, and rewrite it in plain prose.
- **G13 Confusing Words and Homophones:** separate each pair by sound, spelling, sentence job, meaning and partner words through minimal original sentences.

Keep the selected inventory bounded. Every item needs source verification and an original context sentence. A Hindi gloss may support recognition but cannot replace English usage evidence.

### 8.2 B4 G14

- **G14 Comprehension and Precis:** map paragraph jobs, distinguish stated detail from bounded inference, anchor every answer in the passage and compress through a visible ledger.

Write the passage and model precis originally on a plausible administrative subject. Independently solve every question before reading your draft key. Reject any question with two defensible answers.

### 8.3 B5 G15

Start B5 only after Auditor 2 confirms that B2 closed the official bilingual requirement. Teach transfer by actor, action, time, condition, modality and register. Use deposited official material as the scope basis. Distinguish acceptable variants from meaning changing errors. A human bilingual review is required in the report.

If the gate remains red, leave G15 production untouched and report the exact missing deposit. G14, the diagnostic blueprint and index planning may proceed only where their completion language does not falsely imply G15 is built.

## 9. Return B6: diagnostic and question register

Create the thirty question diagnostic from taught and source approved stations only. Before writing questions, create the blueprint by station, skill and misconception. Then create `QUESTION-REGISTER-01.tsv` covering:

- station application questions;
- all diagnostic questions;
- source class;
- skill and misconception;
- answer and reasoning location;
- reviewer state.

Run duplicate stem checks. Search the deposited question form source for accidental copied wording. Independently solve all thirty questions. If G15 is still blocked, the blueprint records its exclusion and the book is not called complete.

## 10. Return B7: index and shared shell

After Lane A and Lane B chapter files exist:

1. fetch the latest branch;
2. inventory all chapter headings, station anchors and local styles;
3. create `index.html` with links to P00, Chapters 01 to 05, G01 to G15 and the diagnostic;
4. add only the narrow shared navigation or print shell needed for coherent reading;
5. preserve chapter specific styles unless a measured conflict requires an Auditor approved change;
6. ensure all content remains readable with JavaScript disabled;
7. test every fragment link;
8. proof desktop, 390 px phone, grayscale and A4 PDF behaviour.

Do not use this return to rewrite Lane A teaching text. Report any chapter defect for the owning lane or Auditor patch directive.

## 11. Visual implementation

Auditor 2 owns prototypes and visual approval. In your chapters:

- prefer tables and native HTML for word discrimination;
- use inline SVG only where word assembly, passage flow or structural order is spatial;
- keep labels editable and at least 11 px;
- provide one job based caption and a text twin;
- do not use raster images for word meaning, labels or passage structure;
- ask Auditor 2 for a prompt only if a real context scene is required.

## 12. Test loop for every return

### 12.1 Starting check

Run the scoped or full check before edits and record the true failure, absent file or blocked criterion.

### 12.2 Acceptance rerun

Repeat criteria from the first item. Reopen source and official locators. Independently solve applications and diagnostic questions. For translation, audit actor, verb, time, condition and register in both directions.

### 12.3 Negative tests

In disposable copies, prove that these defects are caught or rejected:

- official label attached to a coaching compilation;
- copied or duplicate question stem;
- ambiguous cloze blank;
- missing source note, table or text twin;
- duplicate story identifier and unknown dependency;
- Hindi passage introduced before the G15 gate, by scoped review.

### 12.4 Full regression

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

Parse changed SVGs as XML. For production returns, record desktop, phone, grayscale and A4 proof. For B7, also record link checks, no script proof, file sizes and PDF result.

## 13. Story and Board updates

Update only Lane B submitted rows. Set `DEV_DONE` only after implementation and tests are complete. Leave `auditor_status` unchanged. Keep EUS-025 at `WAITING_OFFICIAL_GATE` or `BLOCKED` until the official evidence is deposited and the Auditor gate opens.

## 14. Report and commits

Append one section per return to `CLINE-B-PROGRESS-01.md` with:

- return ID, Board ID and story IDs;
- base and content commits;
- files changed and official files deposited;
- source or official pages opened;
- commands and exits;
- counts before and after;
- negative tests;
- human proof;
- rework cycles;
- exact blockers;
- requested Auditor action.

Push to `origin/arena/861081c9-mp` and verify the remote head. Never force push.

## 15. Stop conditions

Stop the affected cluster and report if:

- official evidence cannot be deposited or authenticated;
- G15 lacks an official bilingual basis;
- a source conflict affects word meaning or answer validity;
- a passage or question has more than one defensible answer;
- Lane A source files changed in a way that makes your integration unsafe;
- the shared shell would require rewriting Lane A chapter content;
- any test failure cannot be repaired within Lane B files.

Continue only with independent ready work and state precisely what remains blocked.

## 16. Final response for each return

State return and story IDs, base and pushed commits, exact files, test exits, human proof, blockers and requested Auditor verdict.

End only with:

`DEV_DONE. SUBMITTED FOR AUDIT.`

or

`BLOCKED. SUBMITTED FOR AUDITOR DIRECTION.`

Never write that Lane B, a chapter or the English book is complete or accepted.
