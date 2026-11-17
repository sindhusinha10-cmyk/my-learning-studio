# Polity spec kit 00: the constitution

**Volume:** 1, Polity. **Owner of this kit:** Auditor 1. **Implementor:** `arena/fee670f7-mp`. **Opened:** 3 November 2026.

This is the governing document for all Polity work from here to completion. Everything else in `polity/speckit/` is subordinate to it. Where an everyday instruction conflicts with a clause here, the clause wins and the instruction is returned.

## 1. The twelve clauses

**C-01. The built surface is the only surface.** A count is taken on the pages a reader opens. Source fragments, blueprints, asset files and planned rows are not the book. Every number in this kit names the tree it was measured on.

**C-02. A gate must be shown to refuse.** A check that has never failed is not evidence. Every check in `05-TEST-AND-REGRESSION-PLAN.md` has a seeded defect that it must catch, and the seed is in a test file, not in a promise.

**C-03. The gate and the fix have different owners.** Auditor 1 writes and runs the checks. The implementor writes the pages and never edits a check. A gate edited in the commit that turns it green voids that return.

**C-04. One story, one command.** No story enters the ledger without an acceptance command that decides it. A story that cannot be decided mechanically names the person who decides it and on what measure.

**C-05. The ledger is generated, not written.** `tools/build_polity_stories.py` derives the story ledger from the book. Nobody edits the ledger by hand, and nobody shortens it when the work is long.

**C-06. The queue may not be empty.** `tools/next_work.py` exits 3 when every story is done. Exit 3 means regenerate the ledger against the new surface. If regeneration produces no work, the volume is finished and a certificate is issued. Until then, a day without a next unit is a process failure, not a rest day.

**C-07. No image is discarded.** A held photograph is served under an overlay or kept as available reserve. `R-EX-14`. New scenes are added, never substituted.

**C-08. A raster carries no words, and a fact never lives only in a picture.** Every number, label and conclusion in a figure also appears as text or in a table twin. A scene's overlay is repeated in an HTML legend for a reader who cannot see it.

**C-09. Human proof is not a lint.** A plate, a scene or a facsimile is accepted when a person has seen it at its rendered measure and signed it off by slug. `D-16`. A batch report is not acceptance.

**C-10. Nothing is claimed without the command and its exit.** An exit code read through a pipe is not the command's exit. A claim without one is withdrawn rather than argued.

**C-11. No page talks about itself.** No line in a served page describes the page, the build, the round or the process. `tools/check_copy.py` enforces it.

**C-12. Zero em dashes and zero en dashes.** `tools/nodash.py`, byte checked, on everything this kit produces and everything the book serves.

## 2. What "done" means for this volume

A volume is done when all of the following are true at one head, in one run:

1. All twelve core gates exit 0.
2. `blueprint_parity.py` reports MATCH for every display.
3. Every story in the ledger is DONE, and `next_work.py` exits 3.
4. Regenerating the ledger produces no new story.
5. The certificate names, in the same document, everything still open.

**A design is not a book.** Economy has 4,158 designed rows and no chapter; that is the standing example of the error this clause exists to prevent.

## 3. What this kit does not govern

- The Economy volume, which is held under the Round 47 decision and has its own architecture and audit.
- The English volume, which has no architecture and is out of scope until it has one.
- The rulings index, which governs policy. This kit governs the Polity build process only.

## 4. Amendment

A clause is amended by a dated entry in this file with the reason, never by an edit that leaves no trace. Clauses are added in number order and are never renumbered, because three ledgers and every story reference them.
