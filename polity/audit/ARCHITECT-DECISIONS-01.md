# Chief Architect decisions 01: six rulings that stop the volume at the door

**From** Auditor 1. **To** the Chief Architect. **Date** 3 November 2026.
**Why this exists** the build queue is self serve now, so nothing waits on a prompt. Six things do wait, and none of them is a build task. Each is written as a decision with a default, so silence has a defined consequence rather than a stall.

**Measured position at `arena/fee670f7-mp` `0511aed`** 862 stories, 829 open, 2 accepted, 31 blocked. Twelve of twelve gates green. Blueprint parity 28 of 28. Zero official previous year questions on the built surface. Zero licences recorded for 76 assets.

---

## D-1. The 31 blocked rasters: licence, declaration, or withdrawal

**Fact.** 76 image files in `polity/assets/img`. Seven are served. **Not one has a licence line anywhere in the tree.** Twenty one are stock JPEGs whose origin is unknown. The other 48 are generated WebP. Under the standing rule no licence, no serve, so 31 stories cannot start.

**Options.**
- **(a) Obtain licences** for the 7 served plus whatever is needed. Slow, and it is a publisher task, not a build task.
- **(b) Declaration route.** The publisher signs a provenance line per asset: source, date obtained, licence. One page, 76 rows.
- **(c) Withdraw the raster requirement.** FR-09 becomes "the seven rasters already served, each with alt text and a caption", and the 31 blocked stories are deleted by the generator rather than left standing.

**Default if no ruling:** (c) on the day the certificate is written, with the withdrawal printed in the certificate, because an unlicensed picture may not be served and a blocked queue must not be reported as progress.

**Recommendation:** (b), then (a) for the seven that show a named place.

---

## D-2. Official previous year questions: access, or an honest MODEL

**Fact.** The book serves 30 authored items, every one now labelled `MODEL`, and **zero** official ones. A `PYQ_OFFICIAL` row needs the paper, the year, the question number and a key provenance line, opened. The sandbox reaches github, npm and pypi only, so legislative.gov.in, the Supreme Court reports, ECI and PIB are unreachable, and this office will not certify constitutional text from a third party repository.

**Options.**
- **(a) Open the network** to the official sources for one round.
- **(b) Paste the papers** in. Two UPSC prelims papers and the MPPSC papers would cover most of chapter 27.
- **(c) Author everything and withdraw the claim.** Chapter 27 becomes a bank of authored items with reasoned keys, and the phrase "official key against reasoned key" is struck from the promise.

**Default if no ruling:** (c). The ledger already says MODEL on every row and PYQ nowhere, so the book is honest; what is lost is a feature the promise still claims.

**Recommendation:** (b), because one paste unblocks the chapter that the publisher has ranked last twice.

---

## D-3. D-16 and 400 plates: who signs

**Fact.** The rule is that a figure is accepted only when a person has seen it at its rendered measure, 739.0 px and 390 px, and signed off by slug. **No plate has a signature.** There are 400 figures served and about 121 to come.

**Options.**
- **(a) Keep D-16 whole.** A named reader signs chapter by chapter. Seven rasters and one chapter is a realistic first sitting.
- **(b) Widen it.** A batch lint counts as acceptance for figures that pass the label, article and number tests. This is what the rule was written to forbid.
- **(c) Split the rule.** Machinery figures (flows, matrices, ladders, timelines) pass on the instrument; scene plates and photographs need the human signature.

**Default if no ruling:** (a), and the certificate carries "no plate signed" as an open defect in its own section.

**Recommendation:** (c). It is the only one that is honest about what a machine can see, and it puts the scarce human attention on the pictures where being wrong matters.

---

## D-4. Did I break the instrument rule, and what is the rule from now

**Fact.** In round 52 I added a check, RP11, to `tools/representation_audit.py`, the round after publishing it, in its own commit with its own negative fixture, and I declared it. It is the check that caught the regression the implementor's counts could not see.

**Options.**
- **(a) Accept.** The prohibition is on gates, and this is an auditor's advisory census whose change made the surface harder to pass.
- **(b) Reject.** The rule says an instrument may not be edited in or after the round that turns it green, and the rule is worth more than the finding.
- **(c) Accept, and write the boundary.** Instruments may be amended by their owner, in their own commit, with a fixture, declared in the next document, and never in a commit that touches a page.

**Default if no ruling:** (a) with this office's declaration standing in `ATTEST-52-AUDITOR-1.md` section 6.

**Recommendation:** (c).

---

## D-5. What the word "certified" is allowed to mean

**Fact.** Certificate 05 was issued at 100 of 100 on the twelve gates while advisory findings stood at about 250. Today the gates are green and **829 stories are open**. Both statements are true and they are not the same statement.

**Options.**
- **(a) Two words.** `READY FOR AUDIT` means the gates are green; `CERTIFIED` means the gates are green and the ledger is empty. Only the second may appear on a cover.
- **(b) One word with a schedule.** Certified, carrying the open story count in the same sentence.
- **(c) Leave it.** Say 100 of 100 and let the reader assume it means the book.

**Default if no ruling:** (a), applied in every document this office signs from now.

**Recommendation:** (a).

---

## D-6. Where the next block of implementor effort goes

**Fact.** Two large blocks compete. **W2, 121 station visuals**, is the largest single comprehension loss, and one station is one commit. **W8, 604 units**, is prose, arithmetic, figures and traps, the largest volume, and it is what the last three rounds have actually moved.

**Options.**
- **(a) W2 first.** Fix the sections a reader walks through with nothing to look at.
- **(b) W8 first.** Keep the momentum of the last three rounds and take the arithmetic and traps.
- **(c) Interleave.** Every round: two W2 stations and the rest W8.

**Default if no ruling:** the queue's own priority order, which is W1 correctness, then W2, then W8.

**Recommendation:** (c), with the W2 stations the ones that carry arithmetic, so one commit serves two waves.

---

## What one round of the architect's time buys

Six answers. With them, the certificate can be written with a defined meaning, the blocked queue either clears or is formally withdrawn, and the next three rounds have an order that nobody has to re-litigate in chat.

**Without them, the build continues and the certification does not.** That is the honest sentence, and it is the reason this document exists rather than a seventh prompt.

---

# Binding response recorded by Auditor 1

**Date received and recorded:** 3 November 2026.
**Authority:** Chief Architect. These decisions supersede the proposed defaults above.

| Decision | Binding verdict | Decision status | Remaining work is not a pending decision |
|---|---|---|---|
| D-1 | Publisher signs the 76 row provenance page. Keep FR-09. Standardize statutory provenance lines in the appendix. | **RESOLVED UNDER ARCHITECT RULING** | The intake sheet exists at `polity/reference/PROVENANCE-PAGE-01.tsv`; its provenance and signature fields are blank. The 31 blocked raster stories remain blocked until completed and reviewed. |
| D-2 | Ingest two UPSC papers and verified MPPSC Mains papers, 2020 to 2023, as static files. Do not strike the PYQ claim or use live network calls. | **RESOLVED UNDER ARCHITECT RULING** | `polity/reference/pyq/README.md` defines the file and evidence contract. No official paper has been supplied; the folder contains no papers. |
| D-3 | Split mechanical syntax from pedagogical aesthetic and scene fidelity. Mechanical instruments check syntax only; editorial audit checks quality. | **RESOLVED UNDER ARCHITECT RULING** | D-16 must be implemented and its revised gate tested. No plate is represented as having a human sign-off. |
| D-4 | Ratify RP11. Auditors may refine instrument definitions and measurement fixtures to remove ambiguity, but may not alter syllabus scope or prose without a logged event. | **RESOLVED UNDER ARCHITECT RULING** | This is now the binding instrument boundary. |
| D-5 | `READY FOR AUDIT` when the required gate scripts pass. `PUBLICATION CERTIFIED` only for a chapter with zero open blocker stories. | **RESOLVED UNDER LATEST ARCHITECT RULING** | The fresh implementor tree passed all 12 gate scripts and the print probe. Volume status is READY FOR AUDIT. No publication certification is issued while 31 blocker stories remain. See `READY-FOR-AUDIT-STATUS-01.md`. |
| D-6 | Interleave W2 station visuals and same-station content work. Put W2 stations with open structural mechanics first. All visual stations are static, high contrast, print ready, 16:9 or 4:3, with no interactive or runtime elements. | **RESOLVED UNDER ARCHITECT RULING** | 121 SVG blueprint records and image prompts are in `polity/blueprints/STATIC-VISUAL-BLUEPRINTS-121-01.md`. Twenty two W2 stations pair with an open mechanical duty. Implementor assignment order comes from the ledger via `order_for.py --milestone NN`, which now places same-station W2 and W8 rows together, with open math pairs first. Rendered-size review and slug sign-off remain required before any figure is ACCEPTED. |

**D-5 supersession recorded 3 November 2026.** The latest ruling replaces the earlier `READY FOR AUDIT` condition in this file and in the prior status report. A passing required gate suite is sufficient for READY FOR AUDIT. `PUBLICATION CERTIFIED` is reserved for chapters with zero open blocker stories. The fresh 12-script gate suite and print probe pass; the separate SV01 inventory still records 121 stations needing visual implementation.

**All six decision questions are closed.** The operational items in the final column are implementation, evidence or publisher work, not blockers awaiting another architectural choice. No decision status changes an uncompleted story to ACCEPTED, clears a missing licence, or converts an authored question into an official paper.
