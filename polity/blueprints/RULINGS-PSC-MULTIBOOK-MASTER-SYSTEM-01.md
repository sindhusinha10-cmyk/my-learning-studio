# Rulings, PSC multibook master system 01

**Planner. Read against the auditor packet at `5630847` (branch `arena/861081c9-mp`), all ten files of `polity/audit/PSC-MULTIBOOK-MASTER-SYSTEM-01/`, and File 14 of `HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/`. Production measured at the implementor tip `3af7782`. Planner branch was at `1b56acc` when this file was written. No production file is touched by this ruling.**

## 0. What I measured before ruling, and the four places the packet is stale or wrong

Every number below came from a command in this session, unpiped.

| Claim in the packet | What I measured | Where it lands |
|---|---|---|
| "Never shrink SVG text below 11 rendered px at 980 px width" (File 14, section 10) | **980 is not the book's measure.** The content column is **739.0 px**, and **697.2 px** inside a byhand block. The floor is **11.00 px at the page's own column**. Every one of the 32 pages is read from its own CSS rules, 0 assumed at 980. | **REJECT, C-37** |
| "Production base `b6328a9`" (File 14 section 4 and section 10) and "auditor verdict on fee R3 `b6328a9`" (File 08 section 5) | `b6328a9` is **R3's first return**. It is superseded four times: `ca7a6f2`, `7cae724`, `3e25bbb`, then `ed371fa`. R3 was closed on eleven measured gates at `3e25bbb`, and item 1 landed at `3af7782`. | **MODIFY, C-32, C-38** |
| "No teaching station remains over 900 words" (File 02 section 5) | **98 stations are over 650 and 51 are over 900.** A 900 word gate would ship 47 stations that break the standing rule. | **MODIFY, C-12** |
| "40 drills retained" (File 02, row 01) | Chapter 01 carries **46** drill, byhand and practice blocks, counted by class across the three files. The number 40 is not in the tree. | **MODIFY, C-09** |

**One more, and it is a mistake of mine that this ruling has to correct.** My own master plan said "R12 takes display 04, because 04 is the only vacant number". **That is false.** `05-preamble.html` carries `data-num="4.0"` and the book's file prefixes run one ahead of its display numbers from chapter 05 onward: file `05` is display **04**, file `25-regulatory-quasi-judicial` is display **24**, file `27-administration-governance` is display **26**. **Display 04 is the Preamble and always was.** The 26 built chapters are numbered 1 to 26 with **no vacant number among them.** The auditor's File 02 board has this right and I had it wrong. **The correction is C-09 and it changes where 503 Article rows live, not how many there are.**

## 1. The verdict in one screen

| | Clauses |
|---|---:|
| **ACCEPT** | **13** |
| **MODIFY** | **26** |
| **REJECT** | **3** |
| Total ruled | **42** (C-01 to C-42) |

**The packet is approved as the system. Three clauses are refused, and only one of them in full: C-13 refuses the folder move as an action while accepting the target shape, C-31 refuses the second ledger in full, and C-40 refuses the 980 px floor in full. Two of the three carry a wrong fact rather than a risky design.** Everything else is approved as written or amended in place.

## 2. Files 00 and 01, the case and the options

**C-01. ACCEPT.** File 00 section 2, one production system for every PSC subject, Polity first as the reference implementation, shared system extracted while Polity is completed, no book in production without a locked spine and a source base.

**C-02. ACCEPT.** File 00 section 5, the seven non negotiable rules, all seven, as written.

**C-03. MODIFY.** File 00 section 5, add two non negotiables.

> **Replacement text, to be added as rules 8 and 9.** "No rendered label may fall below 11.00 px at the page's own measure, which is 739.0 px of content and 697.2 px inside a byhand block. A book that quotes its floor against any other width is measuring nothing." / "No requirement may live in two ledgers. One book has one ledger, one row per requirement, one status column, and one count."

**Risk controlled:** the first rule stops a book being certified against a width it never renders at, which is the exact failure that produced the wrong 71 figure count earlier in this project. **The second stops the denominator problem that File 01 itself names as the most serious cost, being recreated by the cure.**

**C-04. ACCEPT.** File 01 section 1, approval is administrative and not constitutional: the planner keeps blueprints and rulings, the auditor keeps findings and acceptance, the implementor keeps production files.

**C-05. MODIFY.** File 01 section 1, add one sentence.

> **Replacement text.** "No lane may accept its own return. The implementor cannot set `AUDITED` on a row, the auditor cannot commit to a production file, and the planner cannot mark a packet `done`. A role may hold two lanes only when the transmittal names both and neither is the acceptance of the same return."

**Risk controlled:** self acceptance, which is the one failure a checkpoint system cannot detect from inside itself.

**C-06. ACCEPT.** File 01 section 3, Option B, one master prompt with checkpoints. Option A is retained only for disputes and Option C is refused, as the packet recommends. **I adopt B.**

**C-07. ACCEPT.** File 01 sections 4, 5 and 6, the gains claimed for planner, implementor and auditor. They are accurate, and the implementor's gain is the one that matters: a chapter is opened once.

**C-08. MODIFY.** File 01 section 8, the decision standard of four controls, to five.

> **Replacement text, fifth control.** "**Row level evidence.** Every closed row carries the command that closed it and its exit code, unpiped, in the report named after the row. A checkpoint that closes rows without them is returned in full, not in part."

**Risk controlled:** a checkpoint that closes on assertion, which File 01 names as objection 4 and answers only with intent.

## 3. File 02, the Polity board, approved with five amendments

**C-09. MODIFY.** File 02 section 2, the board. Three amendments inside the board and one row added.

> **Replacement text, row 01.** "Display 01, Historical Background. Split the archive stations inside the three source files. **Output: event and struggle plates. The 46 drill, byhand and practice blocks measured at `3af7782` are none of them deleted; the count is re-measured after the split and printed in the report, and no blueprint fixes it in advance.**"
>
> **Replacement text, row 04.** "Display 04, Preamble, `05-preamble.html`, `data-num` 4.0. Complete the Berubari to the 2024 ruling chain. Output: value map and the Hindi shaping input. **The 503 row Article apparatus is not this chapter. It is Appendix A, files `04a` to `04g`, display numbers `A.1` to `A.7`. Planner ruling 5 of `MASTER-PLAN-COMPLETION-01.md` is void.**"
>
> **Replacement text, new last row.** "**Display A, Appendix A, the Article apparatus.** Seven pages, `04a` to `04g`, station ids `sA-0` to `sA-30`, 503 Article rows, the dot map of plain numbered Articles with the 108 lettered ones as chips, three ledgers. **Checkpoint CP9. Packet P19, extended.** No new numbered chapter is created, because the 26 built chapters keep their numbers and display 04 is taken."

**Risk controlled:** a chapter that does not exist being built over a chapter that does, and 503 rows landing in a place a reader cannot find. **It also preserves the page arithmetic: 7 new pages either way, so the book stays at 49 served pages.**

**C-10. MODIFY.** File 02 section 3, the chapter unit rule, on one word: which rule wins when the unit rule and the round order disagree.

> **Replacement text.** "Every chapter receives one integrated pass, and the pass covers static text, current affairs, visuals, older context, links, drills and exam mapping together. **Where a page wide operation is also required, the operation is not made into a second pass over the same station: the viewBox re-base and the image deletion remain page wide sweeps at the end, and they are the only two.** The chapter unit rule governs the order of work. The ledger rows keep their ids and their counts whatever order they are worked in."

**Risk controlled:** the triple rewrite the packet exists to prevent, without giving up the two operations that are cheaper done once across the whole book.

**C-11. MODIFY.** File 02 section 4, the checkpoint sequence. CP1 is not ahead of us, it is behind us.

> **Replacement text.** "**CP0** ledger reconciliation, open. **CP1 closed** at `3af7782`: the truth repair is delivered and measured, Manipur appears six times across `s17-6`, `s17-7` and the digest, and the two new checkers are proved on broken fixtures, seven rules and eight. **CP2** open, Hindi half owed, English half delivered at `ed371fa`. **CP3** open, nothing built. **CP4 to CP7** not started. **CP8 and CP9** not started."

**Risk controlled:** a checkpoint sequence that asks for work already delivered, which is how a system loses the implementor's trust in its own gates.

**C-12. MODIFY.** File 02 section 5, the completion conditions, from five to seven.

> **Replacement text, condition 3.** "No teaching station remains **over 650 words**, or carries a printed decision for exceeding it. **98 stations are over 650 today and 51 are over 900, so a 900 word condition would ship 47 breaks.**"
>
> **Replacement text, new conditions 6 and 7.** "**6.** No rendered label falls below **11.00 px at the page's own column**, measured by `check_render.py --report` with 0 figures unmeasured. **7.** Every current row carries a review date that has not passed on the day of the claim, and **no `to verify` row is undated**."

**Risk controlled:** a completion claim that is true against a weaker number than the book's own rule.

## 4. File 03, the factory stages, approved with three amendments

**C-13. REJECT as an action, ACCEPT as a target.** File 03 section 2, the `system/` and `books/` repository shape.

> **Replacement text.** "The shape is approved as the target for the platform, and **no file moves while Polity is in production.** The freeze is not a preference: `polity/book/`, `polity/book/src/`, `polity/assets/`, `polity/work/` and `tools/` keep their paths until CP9 returns green. **No path is frozen for a second book either, because there is no second book in production yet.** The migration, if it happens, is one commit after release and is tested by `tools/check_all.py` exiting 0 before and after."

**Risk controlled:** a folder move in the middle of a book, which breaks every tool path, every baseline manifest and every report that names a file. **File 03 already says this; the amendment makes it a ruling and names who tests it.**

**C-14. MODIFY.** File 03 section 3, the nine stages, at two gates.

> **Replacement text, S5 gate.** "Production. Output: served chapter files. **Gate: the station gate at 650 words, the figure gate at 11.00 px at the page's own column, the current affairs gate with a printed id and a review date, and the link gate.** A page that passes three of four is not served."
>
> **Replacement text, S9.** "Update. Output: the current review and correction cycle. **Gate: an expired review date fails visibly, and the register stops at the press cutoff, which is 31 March 2027 unless the publisher moves it.**"

**Risk controlled:** a stage gate that is true of one instrument and silent about three, and an update cycle with no end date.

**C-15. ACCEPT.** File 03 section 4, the seven desks, and section 5, the twelve step chapter unit. The unit matches the one I ruled for the implementor, step for step, including "split every station over 650 words before adding facts".

**C-16. ACCEPT.** File 03 section 6, the common visual grammar, all eight shapes, with the standing constant unchanged: "subject colour and symbols may vary, information fields and type floor may not". **The five information fields are those already ruled, and the type floor is 11.00 at the column.**

**C-17. ACCEPT.** File 03 section 7, the common exam grammar, all eight rules, including that a practice question never receives a previous year label.

**C-18. MODIFY.** File 03 section 8, the cross book graph, on where the canonical record lives.

> **Replacement text.** "One event receives one canonical research record, and **the canonical record is `polity/current-affairs/CA-REGISTER-01.tsv`, one row per event, with the columns already ruled for a current affairs block. No second event registry is created.** A later book reads that file at the locked commit and writes only its own subject consequence. When the register moves to a shared platform path after CP9, it moves as one file with its history, not as a new schema."

**Risk controlled:** five books writing one event five ways, which is the failure the section exists to stop, and which a second registry would guarantee.

## 5. File 04, the work limits, approved with two changes

**C-19. MODIFY.** File 04 section 3, the work in progress limits.

> **Replacement text, the whole limit table.** "Books in S0 to S2: no fixed limit. **Books in full production: 1 until Polity CP6, then 2 only if the auditor has closed at least 60 per cent of the rows returned in the previous two checkpoints.** Chapters in production per implementor stream: 1. **Ledger packets in progress per implementor return: 3.** **Packets `ready` but not started at any moment: 6.** Visual pilots awaiting audit: 2. Handwritten proofs awaiting audit: 1 per language pair. Release candidates: 1 per book. **Open `to verify` rows created in a return and not dated: 0.**"

**Risk controlled:** a queue that grows faster than it closes. **Two books in full production against one auditor stream is arithmetic, not caution: the rows arrive faster than they can be read, and the second book gets a weaker audit than the first.**

**C-20. MODIFY.** File 04 section 4, the roles table, on one boundary that is missing.

> **Replacement text, added under the table.** "The Hindi desk may not approve a Hindi proof that it wrote, and the visual desk may not accept a plate it drew. **Where one AI holds a desk and the acceptance lane, the acceptance is recorded by a named different reader or it does not happen.** The planner and the implementor may not exchange branches: a ruling travels as a file and a commit hash, never as a push."

**Risk controlled:** a desk marking its own work, and the branch discipline File 04 section 8 already forbids but does not test.

**C-21. MODIFY.** File 04 section 6, the starting order, to the work that is actually ready today.

> **Replacement text, "Now".** "**Finish Polity CP2's Hindi half, packet P02. Then CP3's two pilots, packets P14 and P15. Then the three book wide rows that gate the batches, P03, P04 and P07.** Start S0 shelf intake for Madhya Pradesh GK, Geography and History **as research only, capped at one researcher stream**. The shared current affairs registry is **not built**, because `CA-REGISTER-01.tsv` is it."

**Risk controlled:** parallel work starting on six subjects while the reference book has not passed its second checkpoint, which is how a factory is tested on nothing.

**C-22. ACCEPT.** File 04 section 7, the seven queues, including that a queue item needs an owner and a review date.

**C-23. ACCEPT.** File 04 section 8, branch discipline, all five rules, including that a platform change enters a book only at a checkpoint boundary.

## 6. File 05, the subject adapters, approved with one amendment

**C-24. MODIFY.** File 05, the twelve row matrix. The rows are approved. Three columns are added and one cell is corrected.

> **Replacement text, three new required columns for every row.** "`type_floor`: **11.00 px at the page's own measure**, not less, not negotiable. `ca_window`: **1 January 2020 to the press cutoff**, with window A to 31 December 2023 and window B from 1 January 2024. `review_cycle`: the number of days after which a row of this subject must be read again, and for Polity **365 for a statute or an institution, 180 for a person in office, 90 for a running case**."
>
> **Replacement text, SUB-01, `mppsc_adapter` cell.** "**State application of the Constitution**, State bodies, local government and State data. **Madhya Pradesh has no separate constitution, and no book may say it does.**"

**Risk controlled:** a second book being written with no floor, no window and no expiry because the matrix did not ask for them, and a false claim about a State constitution entering a Polity chapter. **Madhya Pradesh is the State case in every chapter; a wrong State premise would be wrong in 26 chapters at once.**

## 7. File 06, the schemas and the checker duties, approved with four amendments

**C-25. MODIFY.** File 06 section 5, the research block.

> **Replacement text, required fields.** "Every post 2020 block carries `STATUS`, `AS_OF`, `REVIEW_BY`, and **three more: `SOURCE_OPENED` naming the file and page that was read, `LOCATOR` giving the section or paragraph inside it, and `READ_BY` naming whether a human or a machine read it.** Statutes carry `COMMENCED`. Judgments carry `LATER_STATUS`. Bills carry `STAGE`. **A block whose `READ_BY` is machine and whose text came from OCR is marked `to verify` and may not be cited as print.**"

**Risk controlled:** an OCR passage entering the served text as a citation, which is the one source rule this project has held since the beginning.

**C-26. MODIFY.** File 06 section 6, the current event registry field list.

> **Replacement text.** "The registry row carries the nine fields listed **plus `window` and `printed_id`**. **The block on the served page carries the seventeen fields already ruled in `RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` section 8.1, and a link block carries the twelve fields in section 8.2.** The registry row is the source of the block, not a substitute for it, and **a block with no registry row is a break, and a registry row with no block is a blocked row.**"

**Risk controlled:** two field lists drifting apart until the checker and the page disagree about what a block is.

**C-27. ACCEPT.** File 06 sections 2, 3, 4 and 7, the book charter, the shelf manifest, the chapter blueprint and the representation map, all as written.

**C-28. MODIFY.** File 06 section 8, the exam ledgers.

> **Replacement text, prelims.** "Every item needs service, year, paper and question number, **all four options with their own wording**, an opened official key, and one deciding sentence for each wrong option. **An item with fewer than four options is not printed as a question; it is printed as a statement of what is known about the question, or it waits.**"
>
> **Replacement text, mains.** "Every question carries a source status of `previous year` or `practice`, and the two labels never merge. Every model carries marks, word band and diagram count. **Every model over 200 words carries a measured word count against its own band, and the measurement is printed on the page.**"

**Risk controlled:** a question printed with three options from memory, and a model whose word band is a label rather than a measurement.

**C-29. MODIFY.** File 06 section 9, the ten checker duties.

> **Replacement text.** "The ten duties stand. **Each duty names the tool that discharges it, the fixture that proves the tool, and the last measured value.** Today: station, `check_selfcontained.py`; figure, `check_render.py`; representation, `check_plates.py` and `check_plate_context.py`; current, `check_current_affairs.py`; link, `check_links.py`; source, `check_annot.py` and the register's `source` column; exam, `check_keys.py`; font, `check_fonts.py`; facsimile, `check_facsimile.py`; status, `tools/check_all.py`. **Two duties have no tool and are added: a denominator checker that reprints the ledger count from the ledger and fails when it does not equal the row count, and a date checker that fails when any `to verify` row carries no date.** A duty with no tool is a wish, and a tool with no failing fixture is not proved."

**Risk controlled:** a checklist that reads as complete while six of its ten duties have no instrument behind them.

**C-30. MODIFY.** File 06 section 10, the release report.

> **Replacement text, add one line.** "The release report states the measured commit, the chapters, stations and figures, the current rows by status, the blocked rows by severity, and the public claim allowed. **It also states what was not checked, by gate name, in the same type size as what was checked.** It must not blend counts from different tools."

**Risk controlled:** a release report that is a claim rather than a measurement, with its gaps in a smaller font or absent.

## 8. File 08, the implementor engagement, approved with four amendments and one refusal

**C-31. REJECT.** File 08 section 2, the row that builds a draft execution ledger at `polity/work/MASTER-EXECUTION-LEDGER.csv`.

> **Replacement text.** "**No second ledger is created.** The implementor **extends** `polity/blueprints/WORK-UNITS-01.tsv`, which is the planner's 35 packet ledger, with the auditor's columns: `source_packet`, `source_file`, `source_id`, `checkpoint`, `auditor_verdict`, `checker_output`, `evidence_commit`. **Every existing packet id survives. New rows take the next free id, P35 onward, and a new row is added only for a requirement that no existing row carries.** The count of rows is the denominator of the book, and there is exactly one such count."

**Risk controlled:** the denominator problem the packet names as its most serious cost, being reintroduced on day one in a second file with a different status vocabulary. **Two ledgers cannot both be reconciled; one can.**

**C-32. MODIFY.** File 08 section 5, the active unlock.

> **Replacement text.** "Active production is unlocked **by this ruling and by the measurements of R3**, and it is not waiting on anything else. The planner ruling is **this file, in the commit that carries it**. R3 was closed on eleven gates at `3e25bbb`, the floor re-based at the page's own column, and item 1 returned at `3af7782` with the truth repair and two proved checkers. **The auditor's R3 verdict on `ed371fa` or later remains owed, and its absence blocks the status `AUDITED` on those rows. It does not block `DONE`, and it does not block the next packet.**"

**Risk controlled:** the book standing still for a verdict that only changes a column. **A gate that blocks work instead of a claim is a gate in the wrong place.**

**C-33. MODIFY.** File 08 section 3, the holds.

> **Replacement text, first two holds replaced.** "Do not rewrite a served chapter station **except inside a packet whose row names that station.** Do not transfer planner fonts: **that hold is void, because the four Kalam files are byte identical on the planner branch at `339741e` and the implementor branch at `ed371fa`, measured by hash, so the transfer already happened.**" The remaining four holds stand without change.

**Risk controlled:** a hold that protects nothing, kept alive until someone wastes a session proving it again.

**C-34. MODIFY.** File 08 section 4, the first return.

> **Replacement text.** "The first active return is **CP2's Hindi half, packet P02**, and it carries one new page, two fixtures and one measured conjunct width. **The reconciliation return is CP0 and it is a column extension of the existing ledger, not a new artefact.** It lists duplicate rows with the master row chosen, blocked sources, branch assets not crossed, and exact commands with exit codes."

**Risk controlled:** a first return that produces paperwork instead of a page, while the one page holding up the mains lab is one commit away.

## 9. File 09, the scaling order, approved with three amendments

**C-35. MODIFY.** File 09 sections 1 and 2, the phases and the parallel work.

> **Replacement text, Phase 4.** "Platform extraction. Shared schemas and checkers move from Polity practice into the system design. **Nothing moves. Tools are copied into the platform tree and the originals stay where they are until Polity is released, and the copy is proved by `check_all.py` exiting 0 on both trees.**"
>
> **Replacement text, Phase 5.** "Madhya Pradesh GK production pilot. **Enters production only after Polity CP6 returns green, with 0 blocked P0 rows, and with one auditor stream free.**"
>
> **Replacement text, the parallel list.** "Start MP GK shelf intake, Geography and History intake, the official paper archive design, and candidate tool extraction. **Do not start a shared event registry build: `CA-REGISTER-01.tsv` is the registry, and it is in use.**"

**Risk controlled:** two definition of a tool, and a second book entering production on a factory that has not yet passed its own second checkpoint.

**C-36. MODIFY.** File 09 section 3, the risk register, from ten risks to twelve.

> **Replacement text, two rows added.** "**Two ledgers, two answers.** Early signal: a row marked done in one file and open in the other. **Control: one ledger, `WORK-UNITS-01.tsv`, extended never duplicated, checked by `tools/check_all.py --work`.**" / "**A vacancy that is not vacant.** Early signal: a blueprint assigns a display number that a built page already carries. **Control: the display number is read from the page's own `data-num`, never from a file name prefix, and one gate reprints the mapping.**"

**Risk controlled:** the two failures this packet and my own plan each made once, in writing, in the last week.

**C-37. MODIFY.** File 09 section 4, the metrics.

> **Replacement text, add two and one rule.** "**Rows by checkpoint**, not only rows by book. **Denominator drift**, the difference between the ledger row count and the sum of its status cells, which must be 0. **No metric may be quoted from two tools in one sentence, and no book is ranked by page count.**"

**Risk controlled:** a dashboard that looks full because two tools counted the same thing twice.

**C-38. ACCEPT with one amendment.** File 09 section 5, the release rule.

> **Replacement text, the waiver clause.** "A complete edition requires zero blocked P0 rows, and zero blocked P1 rows unless the publisher waives them. **The waiver names the missing source, the gate that failed, the count of rows affected, and the claim limit. A waiver without those four is not a waiver, it is a caption.**"

**Risk controlled:** a limited release described in language a reader reads as complete.

## 10. File 14, the one prompt handover, approved with two refusals

**C-39. ACCEPT.** File 14 sections 1, 2 and 3, the five layers, the source lock, the coverage compiler, the checkpoint engine, the chapter unit and the final compiler. **The design is right and it is the same design I ruled in `MASTER-PROMPT-SYSTEM-01.md`.**

**C-40. REJECT.** File 14 section 10, the sentence "Never shrink SVG text below 11 rendered px at 980 px width".

> **Replacement text.** "**No rendered label falls below 11.00 px at the page's own measure. The content column is 739.0 px and a byhand block is 697.2 px. The number 980 does not appear in this book's CSS and no gate reads it. A figure is measured at the width the page prints at, by `tools/check_render.py`, and the gate names the column it used.**"

**Risk controlled:** certifying 392 figures against a width that never occurs, which is how a book ships with unreadable plates and a green gate.

**C-41. MODIFY.** File 14 section 4 and section 10, the production base, and section 10's second prompt.

> **Replacement text, the base.** "Production base: **the implementor tip named in the transmittal at the moment of issue, never a fixed sha in a blueprint.** A sha written into a planning file is stale in the same week it is written: `b6328a9` was the first R3 return and four commits followed it."
>
> **Replacement text, the prompt.** "**There is one paste block, and it is section 6 of `MASTER-PROMPT-SYSTEM-01.md`.** The checkpoint evidence list in File 14 section 10 is folded into it as the per packet return format. **No second master prompt is issued.** Two prompts for one assignment is the drift this whole packet exists to end."

**Risk controlled:** prompt drift, which File 01 lists as a present cost and which a second prompt reproduces at the moment of fixing it.

**C-42. MODIFY.** File 14 section 7, the twelve step chapter unit, one step.

> **Replacement text, steps 4 to 6.** "4. Choose the representation using the plate context standard. 5. **Split every station over 650 words before adding a fact, and record the split decision in the ledger row.** 6. Build the visual explanation with the five information fields, **at 11.00 px at the page's own column**."

**Risk controlled:** a split decided in prose and never recorded, so the next session cannot tell whether it happened.

## 11. One ledger, one denominator, and how the two systems join

**The packet's CP0 to CP9 and my P00 to P34 are the same book.** They join without a second file:

| | |
|---|---|
| **Rows** | `polity/blueprints/WORK-UNITS-01.tsv`, **35 packets today, 2 done, 11 ready, 22 blocked** |
| **New columns** | `checkpoint`, `source_packet`, `source_id`, `auditor_verdict`, `checker_output`, `evidence_commit` |
| **Checkpoint map** | CP0: P00 to P06. CP1: P00, P01 done. CP2: P02. CP3: P14, P15. CP4 to CP7: P07 to P13, P19, P24 to P31, by chapter batch. CP8: P16, P17. CP9: P18, P19, P32, P33, P34. **R8F, P20 to P23, sits between CP7 and CP8 and is page wide by ruling.** |
| **New rows owed** | **P35** the display 02 plate gate the packet carries and my ledger does not. **P36** the CP0 reconciliation itself. **P37** the cross book topic graph. Three, not more. |
| **Status vocabulary** | the packet's seven words plus my two: `done` is `DONE`, and `AUDITED` is added and set only by the auditor |
| **The count** | `python3 tools/check_all.py --work` prints it. **If any other command prints a different count, that command is wrong.** |

**This is the clause I care most about.** The packet's own case says the most serious cost is an unknown denominator. **A draft ledger written beside the planner's ledger is a second denominator on day one.** Extending one file is the whole fix, and it costs one commit.

## 12. The four corrections this ruling makes to my own planner files

| File | What is wrong in it | Correction |
|---|---|---|
| `MASTER-PLAN-COMPLETION-01.md` | ruling 5 says "R12 takes display 04, because 04 is the only vacant number" | **void. Display 04 is the Preamble, `data-num` 4.0. The Article apparatus is Appendix A, `A.1` to `A.7`, files `04a` to `04g`** |
| `MASTER-PLAN-COMPLETION-01.md` | the nine round order passes over every chapter nine times | **amended: chapter major inside the checkpoint, with two page wide sweeps only, the re-base and the deletion** |
| `WORK-UNITS-01.tsv` | no checkpoint column, and three requirements the packet carries are absent | **extended at CP0 to 38 rows and 14 columns, ids preserved** |
| `GAP-ANALYSIS-04-IMPLEMENTOR.md` | names 35 packets as covering everything | **still true, and now true in writing: P35 to P37 are named here before anyone finds them missing** |

## 13. Every question, in one table, each with a default

**Eleven questions. Not one of them stops the next packet, because every one carries the default that was applied to finish this ruling.**

| Id | Question | Decision it blocks | Who answers | Source needed | Default applied now |
|---|---|---|---|---|---|
| Q-PL-01 | Is the press cutoff **31 March 2027**? | the current affairs window close, and every `REVIEW_BY` after it | **Publisher** | a decision, no source | **31 March 2027 stands** as a provisional cutoff and the register stops there |
| Q-PL-02 | Does Appendix A print as **`A.1` to `A.7`**, outside the numbered spine? | the display number of 7 pages and 503 rows | **Publisher**, on my recommendation | the book's own `data-num` spine, measured | **yes, `A.1` to `A.7`**, because display 04 is the Preamble |
| Q-PL-03 | May **two books** run in full production at once after CP6? | the work in progress limit and the audit queue | **Publisher** | measured auditor closure rate, 60 per cent over two checkpoints | **no until CP6**, then 2 on the measured rate |
| Q-PL-04 | Is **MP GK** the second production book, or Geography? | Phase 5 and the second adapter | **Publisher** | a priority decision | **MP GK**, because its shelf is partly on hand and its sources are the most reachable |
| Q-PL-05 | Who is the **second auditor** stream? | two books in production, and Hindi and visual acceptance | **Publisher** | a named role or a named AI lane | **one stream**, and every limit is set for one |
| Q-PL-06 | Does **Section 6A** stand as upheld, and does the **Immigration and Foreigners Act, 2025** exist as named? | display 05, citizenship, one row and one plate | **Researcher**, verified by the auditor | the Supreme Court judgment in the 6A matter, and the Gazette for the Act | **`to verify`** with the date tried. **No citizenship round may print either as settled** |
| Q-PL-07 | What is **Jammu and Kashmir's statehood status** on the cutoff date? | display 06, one dated sentence and one plate | **Researcher** | a Gazette notification or an MHA statement dated | **`to verify`**, and the page keeps the status it had at the last source read, dated |
| Q-PL-08 | Does the **Immigration and Foreigners Act** repeal the Foreigners Act, 1946, and from when? | the commencement field on a statute row | **Researcher** | the Act as published, with its commencement notification | **`COMMENCED` blank**, and the block does not print a date |
| Q-PL-09 | Do the **55 P0 and P1 rows** the packet implies exist, and where is their list? | the completion claim and the limited claim | **Auditor**, who owns severity | the packet's own severity column, which none of the ten files carries | **severity is not used until the column exists**, and the ledger uses only `blocked` with a reason |
| Q-PL-10 | Should the **`system/` migration** happen at all, and when? | platform paths and every tool path | **Publisher**, on my recommendation | `check_all.py` green before and after | **not before release**, and not at all if it buys nothing |
| Q-PL-11 | Are **Urdu** models wanted for the State set? | the mains lab's model count | **Publisher** | a decision | **no**, Hindi at half the priority set, as already ruled |

## 14. The exact planner files approved for transfer to fee

**These 64 files, at the commit that carries this ruling, and every hash below was printed on that commit.** **Three of these hashes were reprinted at `86d747b`, when the ledger gained its `book` and `checkpoint` columns and the runner learned to count per book, and five were reprinted again on 1 November 2026 in the round that added the copy gate and the Governor-General chapter (items 2, 3, 4, 8 and the items 28 to 31). Item 3 and items 31 and 33 were reprinted at `4d9c427`, the Audit 04 corrigendum round, when the ledger gained P41 to P47, the map gained section 10A and the prompt went to version 2, and item 34 was added in that round; item 33 was reprinted again at `c346340` after one acceptance figure was corrected from 85 to 83, and again in the round that answered the twenty doubts, with items 3, 31 and 33 reprinted and item 35 added, and again in the wave plan round, with items 1a, 3, 16 and 33 reprinted, and item 36 added in the chapter plan round.** **If a hash differs from the file you are holding, the planner has changed that file since this ruling and the change is the newer instruction: reprint the list with `sha256sum` before the transfer.** Sha 256 is given to 12 characters here and each file's full hash is printed by `sha256sum` on the same list; the implementor verifies the hash before committing a row as `DONE`.** No other planner file is approved, and the implementor may not read anything else by `git show` for its content.

| # | File | Sha 256, first 12 | Bytes | Why it crosses |
|---:|---|---|---:|---|
| 1 | `polity/blueprints/RULINGS-PSC-MULTIBOOK-MASTER-SYSTEM-01.md` | its own hash and size are printed by the commit that carries it, since a file cannot hold its own | printed by the commit | the system and this ruling |
| 1a | `polity/blueprints/MASTER-PLAN-COMPLETION-01.md` | 84ceed53a194 | 14797 | the plan, version 4: eleven waves with wave 2 closed at `df6f15e` and wave 3 named row by row |
| 2 | `polity/blueprints/MASTER-PROMPT-SYSTEM-01.md` | dbfe616e4d38 | 21890 | the one paste prompt, reprinted on 1 November with the sixteenth gate and the copy rules |
| 3 | `polity/blueprints/WORK-UNITS-01.tsv` | bce51e01ee4e | 17361 | the ledger, the only denominator, 91 rows and 77 of them polity, P72 the scene overlay contract |
| 4 | `tools/check_all.py` | 2c566e06a81b | 6937 | the runner, sixteen gates, one verdict, and `--json` now exits 2 when a gate file is absent |
| 5 | `polity/blueprints/RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` | 4e56993dfcf2 | 24125 | the 17 block fields, the 12 link fields |
| 6 | `polity/blueprints/RULINGS-R4-01.md` | e07be0e52d93 | 8956 | R3 and R4 accepted, R8F added |
| 7 | `polity/blueprints/MASTER-PLAN-COMPLETION-01.md` | 444a4e0d0b06 | 13793 | the plan, with section 12 corrections applied on the fee side |
| 8 | `polity/blueprints/IMAGE-AND-SVG-POLICY-01.md` | 084bf3443c33 | 8465 | the five fields and the column floor, and from 1 November the person rule and the publisher's five lines |
| 9 | `polity/blueprints/PLATE-CONTEXT-STANDARD-01.md` | 841ccd9eeb0f | 8856 | what a plate owes a reader |
| 10 | `polity/blueprints/QUESTION-PROTOCOL-01.md` | 89f37aa4a13a | 5081 | three questions, a default each |
| 11 | `polity/blueprints/SELF-CONTAINMENT-STANDARD-01.md` | a500bc5ea3e4 | 8970 | the 650 word station rule |
| 12 | `polity/blueprints/R3-WORK-ORDER.md` | a19ec98b72c0 | 14613 | the eleven gates, as ruled |
| 13 | `polity/blueprints/R9-R11-WORK-ORDER.md` | a2784e7ac517 | 10081 | the current affairs and links order |
| 14 | `polity/blueprints/BLUEPRINT-CH27-28-TAIL.md` | 6c31d1457910 | 14300 | the two tail chapters |
| 15 | `polity/blueprints/chapters/28-handwritten-rule.md` | b3c147c19cbf | 3350 | the handwritten rule |
| 16 | `polity/blueprints/LIVE-INDEX.md` | 6d69fd3cfcc1 | 6909 | which document instructs |
| 17 | `polity/blueprints/rounds/00-INDEX.md` | 615ad1b18c03 | 12480 | the round index |
| 18 | `polity/research/FONT-DECISION-01.md` | 907428321f70 | 11001 | the four Kalam files and their hashes |
| 19 | `polity/research/ARTICLE-LEDGER-01.tsv` | bb6df1846a35 | 79898 | the 503 Article rows |
| 20 | `polity/research/MISSING-FACTS-REGISTER-01.md` | 43a950589c35 | 31997 | the 374 register rows |
| 21 | `polity/current-affairs/CA-REGISTER-01.tsv` | 927f68892491 | 44410 | the 163 events, and the only registry |
| 22 | `polity/current-affairs/CA-CHAPTER-GRID.md` | e15f468d24ff | 5073 | the chapter routing |
| 23 | `polity/current-affairs/CA-MP-SECTION-PLAN.md` | 2b485fb17237 | 7326 | the 30 MP rows |
| 24 | `polity/current-affairs/CA-PLATES-AND-IMAGES-PLAN.md` | 50fd4ad49dec | 5256 | the current affairs plates |
| 25 | `polity/current-affairs/CA-FACSIMILE-PLAN.md` | af21910db03d | 5594 | the facsimile pages planned |
| 26 | `polity/audit/GAP-ANALYSIS-04-IMPLEMENTOR.md` | a3631eaf7962 | 11223 | the measured state and the two answered questions |
| 27 | `polity/assets/fonts/` four files | see item 18 | | already byte identical on both branches, no re transfer |
| 28 | `polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` | 4c3f37efb333 | 31176 | the copy rule, the picture rule, the Governor-General chapter, the twenty rows |
| 29 | `polity/blueprints/PORTRAIT-REGISTER-01.tsv` | d595d1b184a5 | 12434 | the only picture list, 21 tenures and 14 columns |
| 30 | `tools/check_copy.py` | 743b0cf10bd0 | 5660 | the copy gate, the sixteenth gate in the runner |
| 31 | `polity/blueprints/ARCHITECTURE-MAP-01.html` | 8e9283f2e0d4 | 304240 | the architecture, the gaps, the office chapter and section 10A, Option B recorded, rendered for a reader |
| 32 | `polity/blueprints/AUDIT-VERDICT-ANTIGRAVITY-SUBMISSION-01.md` | c4ed3ca65595 | 30876 | the verdict on the submission, the five rulings, the scorecard |
| 33 | `polity/blueprints/FINAL-IMPLEMENTOR-MASTER-PROMPT.md` | dfc5f5fcb828 | 46185 | the turnkey prompt, version 5: the cold start, one wave a round, the computed plate floor, and the figure contract at 26 nodes with the grid test |
| 34 | `polity/work/GAPS.md` | 56f3a3c87273 | 15502 | the 36 gap rows with the four state legend, G-02 re-homed to 17 and G-10 to 24, and the state column marked as the stale snapshot it is |
| 35 | `polity/blueprints/RULING-ROUND-02-DOUBTS-01.md` | 26547a75f670 | 14596 |
| 36 | `polity/blueprints/CHAPTER-PLAN-ALL-01.md` | aa1e9fb5a59f | 13677 | the page by page work order: 32 built pages measured, 17 pages that do not exist, the five check percentage rule, and the wave that finishes each one | the twenty pre-flight doubts answered, the 326 retraction, the retirement of the elite document page, the 739 native figure rule, and the home page aware gap gate |

**What is not on this list is not transferred.** The auditor packet is read at its own commit, named in the transmittal, and is not copied. **No production file crosses in either direction.**

## 15. The first active checkpoint after this ruling

**CP2, the Hindi half, packet P02.** One page, `facsimile-hindi.html`, the Devanagari face already on the branch at `ed371fa`, one measured conjunct, and the same 200 word band the English proof measured at 206.

**It is first because it is the only packet that blocks two others**, P16 and P17, and because the mains lab cannot take a single model until a Hindi page is proved. **It is not first because it is easy: it is the last unproved assumption in the book's design.**

**In parallel, and needing nothing from P02: P14 and P15, the two visual pilots**, so that CP3 is worked while CP2 is measured. **Two packets in parallel is inside the limit of three.**

## 16. What is refused, in one list

1. **A second ledger**, in any path, under any name.
2. **A second paste prompt**, for any round, including a "final" one.
3. **980 px** as a measure, in any file, ever.
4. **A fixed sha written into a blueprint** as a production base.
5. **A folder move** while the book is in production.
6. **A 900 word station gate** in place of 650.
7. **Two books in full production** before CP6.
8. **A waiver without a failure, a count and a claim limit.**
9. **A checker marked done without a fixture that fails.**

## 17. The one sentence

**The system is approved: one assignment, one ledger extended rather than rebuilt, one paste prompt, checkpoints that close on a gate, and a chapter opened once, with two clauses refused outright because one carried the 980 px floor that this book never renders at and the other would have created the second denominator the packet itself says is the most serious cost.**
| 37 | `polity/blueprints/RULING-WAVE-02-CANVAS-01.md` | 7ed610edbd0c | 8530 | wave 2 ruled: the block verified on the tree, the 739 native rule withdrawn for a computed floor, D-26 to D-30 answered |
| 38 | `polity/blueprints/RULING-WAVE-02-FLOOR-01.md` | e5495559fdf9 | 10314 | wave 2 accepted closed: the floor at 0 of 392 with 0 words lost, nine gates green, and D-38 to D-41 answered with the ceiling at 26 |
| 39 | `polity/blueprints/VERIFICATION-WAVE-2-01.md` | 175060863d45 | 9813 | the independent verification at `df6f15e`: 0 words and 0 entities lost, 51 per cent built, twelve own-width figures, three vacuum gates, and the fee-master divergence |
| 40 | `polity/blueprints/CERTIFICATE-VOLUME-1-01.md` | 1aead14db8b7 | 11641 | the twelve gate certificate at `df6f15e`: 53 of 100, NOT CERTIFIED, with the tautology in the gap gate and the four statutory rows measured |
| 41 | `polity/blueprints/PROMPT-OMNI-HANDWRITTEN-01.md` | d4940dee141e | 7461 | the publisher authorised image brief: 14 safe images, every label supplied, the answer body refused as an image |
| 42 | `polity/blueprints/VERIFICATION-WAVE-6-01.md` | 60e2387fc817 | 11349 | the verification at `c537437`: 87 of 100 CONDITIONAL, twelve green gates re-run, a gate loosened, G-35 still certified by one word, six wide figures |
| 43 | `polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md` | 32c5604c12e6 | 7622 | the story loop every round runs from here: a command and a threshold per acceptance criterion, a negative test per gate, and no gate edited in the commit that greens it |
| 44 | `polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md` | b4eb4d2c8b33 | 14612 | the one go order: seven stories, twenty nine subtasks, three corrections to the brief, and the paste block |
| 45 | `polity/blueprints/HANDOVER-A2-CA-01.md` | 5ae2faf07881 | 9839 | the handover to Auditor 2 and the Chief Architect: eight checks no gate runs, the acceptance criteria that need a human, and four decisions with defaults |
| 46 | `polity/blueprints/PROMPTS-RELAY-01.md` | 284430eb67c8 | 14421 | the three relay prompts, each self contained, each opening with the fetch that makes the planner branch visible |
| 47 | `polity/blueprints/DISPUTE-D54-01.md` | 90f39c92aefe | 9553 | the D-54 dispute reproduced from a clean clone: the files exist at blob 15579d6d, its scope claim was the error, and 76 of 114 blueprint documents have never been in the implementor tree |
| 48 | `polity/blueprints/RULING-ARCHITECT-01.md` | c699cc0f59d5 | 5084 | CA-1 to CA-4 registered: the illustrations accepted as reconstructions on landing, the photograph chapters withdrawn, three orphans deleted, the freeze definition still open |
| 49 | `polity/blueprints/CORRECTION-STATUS-02.md` | b2f48244282e | 3074 | four claims from the agent status report checked against the remote: the branch moved 13 commits, b4bcd8f does not exist, waves 3 and 4 were delivered |
| 50 | `polity/blueprints/CERTIFICATE-VOLUME-1-02.md` | 04ba3ea221ab | 7448 | the twelve gate certificate at `b3df8e5`: 92 of 100 ACCEPTED, thirty five negative tests re-run here, two gates red for content |
| 51 | `polity/blueprints/PROMPT-FINAL-SPRINT-01.md` | 05a5b08eb2c5 | 7950 | the final sprint directive: 92 not 87, Gates 11 and 12 already closed, b4bcd8f absent, and the two real gates measured |
| 52 | `polity/blueprints/CERTIFICATE-VOLUME-1-03.md` | 5fa71d730d02 | 8700 | the twelve gate certificate at `27bffc8`: 96 of 100 ACCEPTED, every gate re-run, one ruler counting line breaks as labels |
| 53 | `polity/blueprints/CERTIFICATE-VOLUME-1-04.md` | 0991c738eb1b | 6804 | the certificate at `f7a90ab`: 97 of 100, the ruler fixed and proved, the exemption one line too wide |
| 54 | `polity/blueprints/PROMPT-EXAM-REMEDIATION-01.md` | b8dcb6159ade | 13505 | the eight remediation stories, gold pilot first, with the four censuses that must be able to fail |
| 55 | `polity/blueprints/RULING-EX-14-OVERLAY.md` | 9515f537b15f | 6933 | R-EX-14: every image kept, all ten held scenes wrapped in an SVG overlay, zero retired, the 59 available files as the reserve |
| 56 | `polity/blueprints/SPECKIT-POLITY-REMEDIATION-01.md` | b0e2a41d6ae3 | 9912 | the spec kit for the Polity remediation: ten census checks, eighteen test cases, eight repair stories, four retest cycles |
| 57 | `polity/blueprints/PROMPT-IMPLEMENTOR-POLITY-REMEDIATION-02.md` | 65d15fe41b01 | 8919 | the implementor order: eight stories, one census code each, the gate owned by the auditor and never edited by the fixer |
| 58 | `polity/blueprints/PROMPT-OMNI-SCENE-PLATES-01.md` | 6d3139734efa | 7880 | the image generator order: eight scene plates, zero letters in the raster, no identifiable named face, sign off by slug |
| 60 | `polity/audit/RULING-RESPONSE-47-03.md` | 96c975285a26 | 16187 | the answer to the Chief Architect ruling: Omni corrected, 87 retired as stale, 506 rows not 503, the WPI and CPI base years corrected at source |
| 61 | `polity/blueprints/PATCH-PLATES-EXEMPTION-01.md` | 45eb47ce40e0 | 3500 | the one line and one test between 97 of 100 and 100 of 100, proven by a probe that makes the certifying gate accept a banned raster |
| 62 | `polity/blueprints/CERTIFICATE-VOLUME-1-05.md` | 91803fe12ad8 | 10798 | 100 of 100 final at d3d5d79: twelve of twelve green, Appendix A at 506 rows and seven pages, back matter B.1 to B.4 served, and the open defects carried in section 5 |
| 63 | `polity/blueprints/ORDER-TO-IMPLEMENTOR-50-01.md` | a23a386a2161 | 4351 | the work queue after certification: twenty counts with no base first, then the advisory census in order, and the one plate line as its own commit |
| 64 | `polity/blueprints/PROMPT-CHIEF-ARCHITECT-REVIEW-01.md` | 5664f3692e06 | 12382 | the architecture review prompt: three volumes measured, eight defects with proofs, ten questions each with a default |
| 65 | `polity/speckit/STORY-LEDGER-01.tsv` | 00034251fc62 | 281 stories, 2 DONE and 279 open, generated from the census and the parity run at `9ec1943`, fifteen frozen columns, every row carrying its own command and negative test |
| 66 | `polity/speckit/00-CONSTITUTION.md` | 6d936d24c5f5 | twelve clauses C-01 to C-12, the definition of done, the scope exclusions and the amendment rule |
| 67 | `polity/speckit/01-SPECIFICATION.md` | 22a53c37b163 | 17 requirements each with a command, 9 met and 8 open, and the six lines that reproduce every number in the kit |
| 68 | `polity/speckit/02-TECHNICAL-PLAN.md` | 3f2a5467d183 | the toolchain in run order, the ownership table, the exit convention, the five station id families and the three known fragility points |
| 69 | `polity/speckit/03-DATA-MODEL-AND-CONTRACTS.md` | 383bc0b8f215 | the fifteen column ledger schema, the three markup contracts, the display to page map, and the five things that may never be stored |
| 70 | `polity/speckit/04-TASKS.md` | dd8c35974a7e | seven waves, the unit loop, the refill rule and the blocker rule that keeps a stuck unit from stopping the pass |
| 71 | `polity/speckit/05-TEST-AND-REGRESSION-PLAN.md` | f04496713b8b | seven test layers with measured state, the negative fixture rule and the five return commands |
| 72 | `polity/speckit/06-QUALITY-AND-HUMAN-REVIEW.md` | 467327c1bf6c | the four human reviews, the 11.00 px floor at 739.0 px, the reading rules and the refusals |
| 73 | `polity/speckit/07-QUICKSTART.md` | cceaa7b65422 | the daily loop in six commands, three signals and what each one means, and where every file sits |
| 74 | `polity/speckit/README.md` | 91f53ca8963d | the entry point: read order, today's numbers, the one habit, and the four exit codes that run the project |
| 75 | `tools/build_polity_stories.py` | 58b125112404 | the generator: census findings and parity mismatches turned into 281 stories, with `--check` drift detection |
| 76 | `tools/next_work.py` | 5f12ceaf9640 | the queue: 0 work exists, 2 unreadable ledger, 3 every story DONE, dependencies respected so a child is withheld until its parent closes |
| 77 | `tools/blueprint_parity.py` | 916c2a6d86f9 | blueprint against served per display, 28 displays, 16 mismatches, and it refuses a missing index rather than reporting zero |
| 78 | `tools/tests/test_story_framework.py` | ce85ad7d9fb8 | eight cases on the framework itself: schema, determinism, exit 0 and 3 and 2, dependency withholding, board counts, header refusal |
| 79 | `polity/audit/AUDITOR-1-PROMPT-01-REPORT.md` | e37e14e84a6e | 28592 | the Auditor 1 return for prompt 01: 42 displays measured, 5 real defect classes with station names, 27,000 words replaced by nine bounded units |
| 80 | `polity/audit/MATH-DUTY-01.tsv` | 7da3bb996fc0 | 144419 | 436 station rows, 98 arithmetic duties open, 13 sum shaped sentences of which 7 survive reading, 325 stations recorded not applicable with the reason |
| 81 | `polity/audit/ASSET-REGISTER-01.tsv` | f5576160b7fb | 11338 | 76 source assets, 7 served, all 7 on displays 01a 01b 01c, 21 stock jpegs with no licence recorded and none served |
| 82 | `polity/audit/FACT-LEDGER-01.tsv` | e7f04a4dde72 | 7109 | 12 claim rows: 1 suspect and contradicted by its own page, 1 confirmed identifier defect, 2 arithmetic consistent, 8 unverified because no source of record could be opened |
| 83 | `tools/representation_audit.py` | 50a265ebc044 | 16010 | nine checks on the built surface, RP01 to RP09, plus a page filter so every story's acceptance criterion is one command |
| 84 | `tools/asset_register.py` | 4f23bc75b0c8 | 7941 | source assets against served assets, dimensions read from the file header, refuses a tree with no assets with exit 2 |
| 85 | `tools/build_math_duty.py` | fc4c69356958 | 9251 | the station level mathematics duty register, generated from the book, with the reason recorded where no countable rule exists |
| 86 | `tools/tests/test_representation_audit.py` | ab5b26ff7951 | 8941 | ten cases, 0 failures, including the 44 and 46 word ceiling edge, a copied figure, a rule with and without a sum, and three tools exiting 2 |
| 87 | `polity/work/stories/00-INDEX-AUDITOR-1.md` | 3f08c188d560 | 1238 | eight stories A1-S-01 to A1-S-08 with persona, need, benefit, command acceptance criteria and negative tests, DEV_DONE and ACCEPTED kept apart |
| 88 | `polity/blueprints/PROMPT-IMPLEMENTOR-52-01.md` | 078c4c2b572b | 12872 | the implementor order for the nine instruments: the nine assets by path, the code meanings, P84 to P92 in order, the unit loop, ten forbidden acts and the four commands the auditor checks first |
| 89 | `polity/audit/ATTEST-52-AUDITOR-1.md` | 78e7e4acec9b | 13115 | the attestation for R52: three units accepted, two accepted in part, P88 returned for losing 61 disclosures on paper, P91 returned for 24 unlabelled rows and a miscount of eight where the page prints six |
| 90 | `polity/audit/ATTEST-52-AUDITOR-1.md` section 5 | 0ba6ed7a4f47 | 9 | ruling on D-72: the collision does not exist, the order asked for a fact ledger of the implementor's own, and the file is `polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv` |
| 91 | `polity/audit/ATTEST-52-AUDITOR-1.md` section 3 | 6ab13bf12b89 | 9 | a disclosure that prints closed loses the answer on paper, so RP11 is added to the audit, it fires on 4 pages and 61 elements, and the baseline tree is clean |
| 92 | `polity/blueprints/PROMPT-IMPLEMENTOR-53-01.md` | 3b7eff200c45 | 14636 | the R53 order: the two returned units finished first, the print twin in three permitted forms with 28d exempt by name, the six and six correction on 28d, 01c worked station by station from 41 down to 16, 91 duties by page, the implementor fact ledger, and the corrected list of 15 trap pages |
| 93 | `polity/speckit/08-AMENDMENT-01-STORY-AS-UNIT.md` | c34fb5a8c3b6 | 7547 | the story is the unit of work: station level rows, four states, a blocked_by column and a generated order, after five measured failures of this office's own planning |
| 94 | `tools/order_for.py` | deed1cae61cb | 5027 | the order generator: a full implementor order printed from the ledger row with the live defect sample, so no P number is typed by hand again |
| 95 | `polity/audit/ATTEST-53-AUDITOR-1.md` | 1800f652ce2d | 4960 | R53 verified at 6827b5c: five units accepted, one in part, nothing returned, RP11 and QP01 both at zero, and the board now quotes 845 open and 31 blocked |
| 96 | `polity/audit/ATTEST-54-BLUEPRINTS.md` | e918c9e5f611 | 4789 | blueprint parity closed at 0511aed: the generator ruler was page furniture, display 23 plan checks had been failing the build, the parity check had no test and now has five |
| 97 | `polity/audit/ARCHITECT-DECISIONS-01.md` | 3157bb2b80fa | 6949 | six architect decisions with defaults: the 31 blocked rasters, official papers, the D-16 signature, whether my own instrument edit was a breach, what certified may mean, and where the next block goes |
| 98 | `polity/audit/ARCHITECT-DECISIONS-01.md` | 74d9fa69a205 | 9675 | binding D-1 through D-6 recorded: all six decisions resolved, operational work distinguished from decisions, and each implementation status disclosed |
| 99 | `polity/audit/READY-FOR-AUDIT-STATUS-01.md` | 71a4d946d2a5 | 2947 | D-5 applied to the measured tree: twelve official gates and print probe pass, but the overall built-surface census exits 1 on nine checks, so READY FOR AUDIT is withheld |
| 100 | `tools/order_for.py` | 0f119c581db7 | 10970 | W2 orders print binding D-6 plate requirements; chapter milestone mode bundles ledger rows by blueprint page map, keeps station rows as evidence, and isolates blocked assets |
| 101 | `polity/speckit/W7-INTERACTION-EXCLUSION-01.tsv` | d385c7c8d446 | 21851 | the 40 original W7 interaction rows preserved in full with the source ledger hash, commit and mediation basis; interaction work excluded from the authorised queue |
| 102 | `polity/speckit/STORY-LEDGER-01.tsv` | d5dae95ae7f0 | 377384 | the authorised queue regenerated at 822 rows; 40 W7 rows removed, no IDs added, one measured units evidence cell corrected from 20 to 21 |
| 103 | `polity/audit/ORDER-IMPLEMENTOR1-POLITY-MILESTONE-23.md` | f1c81fb9cbe7 | 8285 | order_for.py generated Display 23 as one chapter batch with station rows retained as evidence and the licence blocked row held separate |
| 104 | `polity/audit/CHAPTER-INVENTORY-PROPOSAL-01.tsv` | 71d3f063ee51 | 11743 | 29 proposed Auditor 2 inventory row updates; all display statuses stay IN_DRAFT and no display is FINAL |
| 105 | `polity/audit/ATTEST-55-BOOK-ONLY-POLITY.md` | ce2fcd58612f | 16753 | Attestation 53 stands at 0511aed, Book Only scan, 822 row authorised queue, W7 exclusion, fact claims still unverified, and no FINAL status |
