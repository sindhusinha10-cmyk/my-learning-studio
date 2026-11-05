# Auditor 2: Two Book Validation and Recovery Plan 01

**Repository:** `sindhusinha10-cmyk/mp`
**Execution branch:** `arena/861081c9-mp`
**Audited execution commit:** `1eb60efc20dd6e61820d55a173d4d5ed087c5e01`
**Chief C0 return:** `8fbb835` on `arena/fee-master`
**Auditor 1 head:** `b0813a1` on `arena/edcf8c4f-mp`
**Review scope:** English, Economy, their execution controls, and the Chief return.
**Verdict:** `REWORK REQUIRED. NO ENGLISH STATION OR ECONOMY DISPLAY ACCEPTED.`

This review checks selected records, changes and commands. It is not a line by line proof of both books. No production HTML was edited by Auditor 2. Counts printed by a checker are reported as ledger claims, not independent proof of the underlying content.

## 1. Evidence and independent command results

| Area | Evidence at reviewed commit | Result |
|---|---|---|
| Economy overall | `python3 economy/work/audit_economy.py` | Exit 1. Seven gate failures. Two of 26 draft files and 12 of 156 station anchors reported. Zero of 182 product stories accepted. |
| Economy tests | `python3 -m unittest discover -s economy/work/tests -v` | Exit 1. 37 tests, two failures. |
| Display checks | `python3 economy/work/speckit_unit_check.py --unit SKU-CH01 --mode implementation` and same for `SKU-CH02` | Both exit 0. This is a scoped mechanical result, not an evidence or acceptance verdict. |
| Economy design | `python3 economy/work/speckit_unit_check.py --mode design` | Exit 0. 44 units and 199 unit stories. |
| English controls | `python3 language/english/work/speckit_ledger_check.py` | Exit 0. 29 stories, 17 board rows and 15 crosswalk rows. Not content acceptance. |
| D1 routing sample | `python3 economy/work/research_result_check.py` on RR-17, RR-18, RR-25 and RR-26 | RR-17 and RR-18 have zero routing errors. RR-25 and RR-26 each have nine missing required section errors and one warning. A routing pass does not prove evidence. |
| Aman study | `language/english/work/AMAN-SPIRAL-TEACHING-ANALYSIS-01.md` and Auditor 1 branch inventory | Auditor 2 study remains provisional. No complete 292 page log or Auditor 1 Aman output was found in the fetched Auditor 1 tree. |
| Chief | `polity/work/CHIEF-ARCHITECT-REACTIVATION-RETURN-01.md` at `8fbb835` | C0 received, including Decisions 1 to 15. Further work packages and transfer packet are commitments, not completed deposits. |

The English checker was not run in this review. `language/english/tools/check_english.py` is absent at the reviewed commit. Do not treat a failed invocation of that nonexistent path as a content test.

## 2. Kilo Lane K: verdict and mandatory repairs

**Reviewed return:** `1eb60ef`, Displays 01 and 02, `economy/work/PROGRESS-REPORT.md`, RR-17 and RR-18, and changed shared ledgers.

**Verdict:** `REWORK REQUIRED`. The removal of 462 invalid S0 rows and reduction of prior structural noise are progress. The zero findings in two scoped checks do not establish K0 completion, D1 completion, built assets, source accuracy or publication readiness.

### K-01: Repair test assumptions without weakening coverage

The two failures are `test_researched_formula_without_formula_text_fails` and `test_amended_chapter_drafts_fail_for_the_right_reasons`. The first changes a row already populated by the new baseline and does not blank the required fields. The second hard codes the old failing chapter state. Kilo must prove these causes, construct isolated negative fixtures with the forbidden values deliberately removed, and retain assertions for each intended detection. Add a positive current baseline test separately. Do not disable, delete, bypass or weaken checkers. Run all 37 or more tests and include command, exit and full summary.

### K-02: Undo or substantiate unsupported completion states

The asset ledger marks `AST-E01-S1-MASTER`, `AST-E01-S1-HAND` and component rows `BUILT`, while their own notes say prototype only, not built or served, and D1 remains unstarted. The audit reports 72 asset rows and 48 representation rows built. Those are status counts, not proof of 72 assets. Provide an ID by ID mapping to the actual served component and source, route, facts, alt text and human proof. Reset any unsupported `BUILT` or `D2_LOCKED` states to the appropriate prebuild state. A prototype, prompt, generic inline SVG or checker pass is not a built item for every requested component.

The same evidence review is needed for the 12 current rows marked `CLOSED`, 12 researched mathematics rows, 12 researched fact rows and 14 `DEV_DONE` stories. Revert or qualify statuses where the relevant acceptance conditions are not established. Preserve history and report each changed ID and reason. `DEV_DONE` is an implementor claim, not Auditor 2 acceptance.

### K-03: Correct the D1 source record and number provenance

RR-17 claims files `economy/resource/01-ramesh-singh.md`, `12-ncert-x.md` and `06-mrunal-pcb5.md` were opened. Those paths are absent at the reviewed commit. Actual PDFs exist under other names. Identify the actual files opened, hashes and exact PDF pages or sections, or correct the claim to not opened. A chapter label without a page is not an exact locator.

RR-17 attributes the current 2022-23 National Accounts base to NCERT and a 2020 Ramesh Singh edition. This attribution is not established by the cited editions. Obtain and open a relevant official primary release before asserting its provenance. Keep the source gap explicit until then.

The 13 number ledger rows are all marked `VERIFIED` with auditor status `PENDING`. Independently check every row, including whether the quoted textbook and locator support the precise teaching values. For invented illustrations, use the permitted original-example treatment rather than an unsupported quotation. Check field alignment, period, unit, geography, calculation inputs and HTML IDs. Do not manufacture official locators or dates.

### K-04: Finish K0 truthfully and continue unblocked conceptual work

The strict audit has seven remaining gates: included verified schemes, actual questions, genuine handwritten Mains, verified current evidence, human visual proof, research ingestion and accepted stories. Several need work by different owners and some depend on evidence or human participation. They are not all solved by running `--allow-incomplete`. Kilo must report scoped K0 technical status separately from programme completion, with no claim that all remaining work is external.

Keep Lane K ownership for source and exam locks, Displays 01 to 08 and 24 to 26, shared integration, build and freeze. Develop properly sourced conceptual work and explicit pending markers where permitted. Do not hold all conceptual drafting for secondary IIP or PPI deposits. Follow the Chief K0 production gate until the remaining test and status defects are resolved.

## 3. Cline Lane C: verdict and mandatory repairs

**Reviewed returns:** `0225589` and `c8f86a7`, workbench and RR-25 to RR-39, Displays 09 to 23.

**Verdict:** `BLOCKER RETURNS RECEIVED. D1 NOT COMPLETE`. Cline correctly did not invent missing official data and kept shared canonical ledgers outside its workbench. The Display 09 blocker identifies station level gaps. Displays 10 to 23 have short display level notes rather than complete station level evidence and do not constitute D1 research.

RR-25 and RR-26 fail the required result routing checks. Check RR-27 to RR-39 individually. Repair each return into the required sections with truthful explicit empty evidence and named gaps. Formatting compliance must never be presented as research completion.

For each display, open available deposited textbooks and lawful accessible primary sources, record real file, hash or URL, date, edition, page or table and station mapping. Work on conceptual D1 and proposals where possible. Identify official data that genuinely requires deposit. Do not assert all production or all conceptual research is blocked merely because a source directory contains only a README.

Retain proposal files under `economy/work/cline-lane-c/`. For each display report six station dispositions, four subtopics per station, evidence or explicit gap, D2 design, tests, actual commit and remaining blockers. No overlap with Lane K files or canonical shared ledgers. Use one display per return. The record inspected does not establish that a Plan return was approved before Cline Act. The Project Lead should confirm approval; until then require a short Plan reconciliation and approval before further production edits.

## 4. Auditor 2 and English: self review and recovery

The English ledger and P00 to G15 plan are design controls, not evidence of complete coverage. The 292 page Aman study remains incomplete. The supplied PDF needs lawful readable access and edition identity proof. Auditor 1 has not yet returned the commissioned page log on the fetched branch. The provisional spiral hypothesis must remain a hypothesis until tested against the pages.

The historical method study used an inconsistent G14 title. This review corrects it to `G14 Comprehension and Precis`. It does not change the canonical station sequence. The exact station map is in `language/english/work/COMPLETION-DIVISION-01.md` and the English SpecKit.

### English execution sequence

1. Auditor 1 on `arena/edcf8c4f-mp`: prove access and identity, then return page groups 1 to 30 with page specific topic, depth, detour and return evidence. Continue to all 292 pages. Report inaccessible groups, not invented readings.
2. Auditor 2: independently analyse the same document, record source and page identity, and compare conflicts with Auditor 1. Produce a dependency graph, spiral register, actual teaching order and full P00 to G15 crosswalk only from demonstrated pages.
3. Open SC Gupta, SP Bakshi, Kiran and DISHA and other allowed references at real locators. Map gaps, distinctions and original exercises without copying Aman examples. Deposit official syllabus, papers and keys with edition and provenance.
4. Chief and Auditor 2 review the reconciliation and issue the English release decision. Cline English production remains held until the agreed analysis gate is met. G15 also requires official bilingual evidence.
5. After release, build P00 and G01 to G15 in the preserved division, with per station source, syntax, visual, tests, questions and print proof. Reconcile later evidence rather than pretending a design ledger completes a chapter.
6. Separate Prelims and Mains, each with UPSC and MPPSC tracks. Genuine handwriting is required where the Mains Tier A standard applies. Auditor 2 accepts only after review at an exact pushed commit.

## 5. Revised Economy critical path

1. **Immediate:** Kilo repairs K-01 to K-04. Cline submits Plan reconciliation and revises the blocker returns without faking evidence. Both fetch before work and before push, preserve each other's reports, report each unit and never force push.
2. **Source and exam locks:** Kilo inventories actual accessible files and opens official syllabus, notices, papers, keys, statistical releases and relevant State sources. Register URL or deposit, hash, date, vintage and page or table. Ask Chief for authority-side material only where it is actually held there. The execution branch already reports 18 deposited resource rows; 14 authority PDFs are not automatically 14 additional unique resources.
3. **Display production:** Once technical gate conditions and Plan approval are met, Kilo continues its displays and Cline its Displays 09 to 23. D1, D2, source lock, data twin, visual route and implementation checks must correspond to real content. Maintain explicit current data gaps and separate banking and Madhya Pradesh streams.
4. **Integration:** Kilo integrates reviewed Lane C proposals one ID at a time. Resolve clashes without overwriting other roles. Build reader outputs and provenance from source. Archive legacy `01-macro-foundations.html` only after an evidenced migration decision and do not serve it as a duplicate canonical display.
5. **Examination and publication:** Build official and model question inventories, scheme rows, data and current evidence, verified figures, genuine handwritten Mains, human visual and print proofs. Run regression, performance and creative review, fix from the first failure, and request independent audit for each display and final freeze.

## 6. Chief Architect follow-up to send

Copy the following message to Antigravity on `arena/fee-master`. This does not author a return on that branch.

```text
Chief Architect, please read Auditor 2 review:
book/AUDITOR2-TWO-BOOK-VALIDATION-AND-RECOVERY-01.md
on arena/861081c9-mp. Fetch first and cite exact heads in your return.

Thank you for C0 at 8fbb835. Please issue a bounded C1 return on your
own branch. Do not call Economy K0 signed off yet.

1. Review the two failing unit tests, the seven strict audit gates,
   unsupported built and closed status claims, and the missing RR-17
   source paths. Confirm independent Auditor 2 acceptance remains required.
2. Issue TP-ECON-REF-01 as a hash based reconciliation of your 14 PDFs
   against the 18 resource rows already on execution. Transfer only missing
   material through a reviewed route. Do not assume all 14 are new.
3. Inventory any official Economy and MPPSC source files you actually hold.
   For missing files, identify owner, exact source and deposit route. Help
   with primary National Accounts, CPI, IIP, State data and exam evidence.
4. Confirm that English remains held until the independent Aman studies and
   reconciliation are complete. Help obtain a lawful readable copy of the
   exact 292 page notes and official bilingual G15 evidence.
5. Clarify Decision 11. English a and an follow the initial spoken sound,
   not simply a written vowel or consonant. Supply a corrected bilingual
   example and prevent the oversimplification entering served content.
6. Your C0 says check_dashes.ps1 and validate.ps1 exist on the execution
   branch. They were not found in the reviewed tree. Correct the record or
   give exact existing paths and commits.
7. Classify the 35 candidate illustrations individually for source,
   ownership, zero typography and use. Prototypes are not served assets.
8. Resolve whether Cline Plan was approved before Act. Support a rapid
   evidence led conceptual route without inventing missing official data.
9. Return the status of Polity reconciliation and the 15 decisions as a
   separate authority report. Cite evidence for Polity legal assertions.

State completed actions separately from planned actions, with paths, hashes,
commands and blockers. No production completion is implied by this request.
```

## 7. Acceptance and next return

Kilo and Cline must append their own reports. Auditor 2 reviews at the exact pushed content commit, reruns tests and checks evidence and human proof. Report `SUBMITTED FOR AUDIT` or `DEV_DONE` only when applicable. No English station, Economy display or full book is accepted by this review.
