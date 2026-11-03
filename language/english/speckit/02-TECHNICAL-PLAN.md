# English Technical Plan

## 1. Architecture

The English book uses a document pipeline rather than an application runtime:

1. **Evidence layer:** deposited PDFs, official files, hashes, source register, station source map, crosswalk and official inventory.
2. **Specification layer:** constitution, specification, story ledger, tasks and test plan.
3. **Production layer:** five chapter HTML files, one primer HTML file, one reader index and print CSS.
4. **Visual layer:** inline SVG or native HTML mechanisms with captions and text twins.
5. **Validation layer:** `tools/check_english.py`, `speckit_ledger_check.py`, XML parsing, render proof, PDF proof and Auditor reading.

No database, server, build framework or script generated teaching content is introduced.

## 2. Branch and worktree plan

Both Cline lanes work toward `arena/861081c9-mp`. Separate local worktrees are preferred. At the start of each return:

1. run `git fetch origin arena/861081c9-mp`;
2. record `git rev-parse HEAD` and `git rev-parse origin/arena/861081c9-mp`;
3. rebase local unpushed work if the remote moved;
4. run `git status --short`;
5. stage only files owned by the current story;
6. push without force.

The stale `english/` tree on the implementor branch is not a source or destination. The canonical root is `language/english/`.

## 3. File ownership matrix

| Surface | Lane A | Lane B | Auditor 2 |
|---|---|---|---|
| Source register | Canonical owner | Evidence input only | Gate verdict |
| Station source map P00 and G01 to G09 | Owner | No edit | Gate verdict |
| Station source map G10 to G15 | No edit until source baseline lands | Owner after fetch | Gate verdict |
| Coverage crosswalk | Grammar evidence and integration | Lane B evidence input | Final disposition |
| Official inventory and deposits | Read only | Owner | Gate verdict |
| P00 and Chapters 01 to 03 | Owner | No edit except later shell integration | Audit and patch directives |
| Chapters 04 and 05 | No edit | Owner | Audit and patch directives |
| Diagnostic and question register | Station facts input | Owner | Assessment audit |
| Index and shared shell | Review chapter impact | Owner after chapter files exist | Full book proof |
| SVG prototypes | Production adaptation inside its chapters | Production adaptation inside its chapters | Prototype design and visual approval |
| Story ledger dev statuses | Own submitted stories | Own submitted stories | Auditor statuses and final acceptance |

## 4. Source intake implementation

### 4.1 Lane A sequence

1. Verify all four deposited PDFs against existing SHA-256 and byte counts.
2. Open title, copyright, contents, opening, middle and closing pages.
3. Complete bibliographic fields in `SOURCE-REGISTER-01.tsv`.
4. Record text layer, OCR need and page offset.
5. Open candidate routes for P00 and G01 to G09.
6. Replace candidate locators with exact opened locators or named gaps.
7. Record `ENG-SRC-03` question forms without copying text.
8. Submit source report and wait for the Auditor gate.

### 4.2 Lane B parallel sequence

1. Read the same four PDFs for G10 to G15 evidence.
2. While Lane A owns canonical TSV files, write `CLINE-B-SOURCE-EVIDENCE-01.md`.
3. Build the official inventory and deposit official files into `language/english/reference/official/`.
4. After Lane A source commit lands, fetch and integrate only G10 to G15 canonical rows.
5. Keep G15 blocked until the deposited official bilingual requirement closes.

### 4.3 OCR rule

If a PDF has no usable text layer, OCR only the contents and station relevant page ranges. Save no bulk OCR dump into the book. The report records tool, page range, language and spot checks against page images. A failed OCR line never becomes a quotation or rule without visual proof.

## 5. HTML production design

Retain the existing checker contract. Station markup uses the established section and part attributes in Chapter 01. New chapters copy the semantic pattern, not unchecked prose from an earlier draft.

Production rules:

- Use headings in reading order.
- Use tables for mechanism and discrimination, with header cells.
- Use lists only where sequence or membership is the point.
- Use inline SVG or native HTML for mechanisms.
- Place a caption and text twin adjacent to each visual.
- Keep source notes concise and exact.
- Keep print CSS from hiding teaching content.
- Do not use JavaScript to reveal answers, labels, tables or explanations.

## 6. Visual implementation

Prototype files under `language/english/assets/prototypes/` are discussion assets, not served images. Production adaptation proceeds as follows:

1. Select the smallest mechanism that teaches the station decision.
2. Prefer native HTML where text wrapping and print flow matter.
3. Use inline SVG where spatial relation, timeline or assembly matters.
4. Preserve editable labels at 11 px or larger.
5. Write the text twin before finalizing the visual.
6. Split P00 into three stacked panels on phone.
7. Render desktop, phone and grayscale proofs.
8. Record A4 behaviour with the chapter PDF proof.

Auditor 2 creates missing prototypes and prompt specifications. Cline adapts approved prototypes inside its owned chapters. Neither lane converts a prototype to a raster label image.

## 7. Official and question data design

Official inventory columns should identify issuer, document type, date, local path, SHA-256, byte count, page count, relevant page, station, scope effect and auditor status.

Question register columns should identify question ID, station, skill, misconception, source class, stem location, options count, answer, reasoning location, reviewer and status. Only a deposited official paper and key can support an official source class.

## 8. BMAD execution mapping

| BMAD function | Accountable role | Artefact |
|---|---|---|
| Analyst | Cline in Plan Mode, checked by Auditor 2 | Branch and evidence inventory |
| Product Manager | Auditor 2 | Story ledger and completion board |
| UX Designer | Auditor 2 | Sentence strip, prototype reviews and visual gates |
| Architect | Auditor 2 | Technical plan and file ownership matrix |
| Scrum Master | Auditor 2 | Wave sequence and story readiness |
| Developer | Cline in Act Mode | Source rows and static HTML |
| QA Engineer | Cline self test, then Auditor 2 | Test report, render proof and patch loop |

A story is ready for Act Mode only when its dependencies, owned files, source gate, acceptance criteria, negative test and report path are known.

## 9. Risks and controls

| Risk | Control |
|---|---|
| Parallel lanes overwrite shared TSV files | Lane evidence file first; row ownership; fetch before each return |
| Candidate source route is mistaken for opened evidence | Exact page proof and Auditor reopening |
| Aman method becomes copied content | Original examples; plagiarism check; source verified rules |
| Prototype is mistaken for production asset | Inline adaptation, text twin and render proof required |
| G15 is built without official evidence | Separate `WAITING_OFFICIAL_GATE` story and board status |
| Shared shell damages chapter styling | Introduce index after chapters; narrow changes; full regression and render proof |
| Checker pass hides wrong grammar | Line by line Auditor reading and key reason audit |
| Branch advances during a long Act session | Small returns, fetch before commit, no force push |

## 10. Decisions already made

1. Cline, not Kilo, implements English.
2. Plan Mode precedes Act Mode in both Cline lanes.
3. P00 is a primer and does not renumber stations.
4. Lane A owns the first shared source register return.
5. Lane B owns official scope evidence and book completion surfaces.
6. Auditor 2 owns visual prototypes, prompt specifications and acceptance.
7. Economy proceeds in parallel under Kilo, but no Economy file ownership is transferred to Cline.

**Technical verdict:** **ARCHITECTURE READY FOR TWO LANE EXECUTION. SOURCE INTAKE IS THE CRITICAL PATH. G15 REMAINS AN EXPLICIT OFFICIAL EVIDENCE RISK.**
