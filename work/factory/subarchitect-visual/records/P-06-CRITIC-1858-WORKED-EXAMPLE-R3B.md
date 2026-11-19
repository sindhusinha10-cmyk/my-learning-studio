# P-06 Critic Record (Round 3b): Beta Critic Re-review of the 1858 Teacher-Story Worked Example, Revision 3

Role: R-BETA, Beta Critic, Sub-Architect for Visual and Teaching Systems, MPPSC book factory.
Review class: round 3b of the same delegated review. I did not author this artifact, I did not edit it, and this record closes no gate.

---

## 1. Round identification, history, and measured identity

Why this round exists. Round 3 attempt 1 measured the artifact path, found the bytes of revision 2 rather than revision 3, swept `work/` for the declared revision 3 hash, found no file anywhere matching it, correctly fired its STOP condition, and returned `CHANGES_REQUESTED` on delivery alone with one must-fix item: commit revision 3 and re-run. The lane had recorded a revision that had never been written. This round is that re-run, against bytes that now exist.

Prior records, all three read in full before the artifact was read as a learner:

| Round | Record path | Bound revision | Result |
|---|---|---|---|
| 1 | `work/factory/subarchitect-visual/records/P-06-CRITIC-1858-WORKED-EXAMPLE.md` | revision 1 | `CHANGES_REQUESTED`, 19 findings, 17 must-fix |
| 2 | `work/factory/subarchitect-visual/records/P-06-CRITIC-1858-WORKED-EXAMPLE-R2.md` | revision 2 | `CHANGES_REQUESTED`, findings F2-1 to F2-13, 7 must-fix |
| 3 attempt 1 | `work/factory/subarchitect-visual/records/P-06-CRITIC-1858-WORKED-EXAMPLE-R3.md` | nothing; STOP fired | `CHANGES_REQUESTED` on delivery, 0 content findings |

Revision hashes:

| Revision | SHA-256 | Bytes |
|---|---|---|
| 1 | `6307c8535b83de9d813f1c5372e0fc9c1d072eea759b3951c09e61f4459e700f` | 13,628 |
| 2 | `e8566cc2fbd4e511b4733bb51277ef5647e70c870a1b33b76d1dd296319d177c` | 21,719 |
| 3 declared but never written (round 3 attempt 1) | `3d37e7c9027f0c3f6064a7c4c3370e3f5a171304a454c2f88ffe696cd533ac98` | 23,248 declared |
| 3 as actually written (this review) | `af6904772e3fd6b708c0b9a597b9860f24fd1baebd94cd9d9bbd28c56eda707a` | 29,214 |

My own measurement, taken in Python (`open(path, "rb")`, `len`, `hashlib.sha256`) before any judgement in this file was written, at `work/factory/subarchitect-visual/deliverables/B-WORKED-EXAMPLE-1858.md`:

| Field | My measured value | Declared value | Result |
|---|---|---|---|
| Bytes | 29,214 | 29,214 | MATCH |
| SHA-256 | `af6904772e3fd6b708c0b9a597b9860f24fd1baebd94cd9d9bbd28c56eda707a` | same | MATCH |
| U+2014 in these bytes | 0 | 0 | MATCH |
| U+2013 in these bytes | 0 | 0 | MATCH |

No STOP condition fires. The bytes are bound and are reviewable. Note that the declared-but-never-written figure (23,248 bytes) differs from the real revision 3 by 5,966 bytes, about 20 percent, so the earlier number was not a near miss of a real write; it described nothing.

Records now stale for these bytes: the round 2 record (binds to revision 2) and, decisively, `records/P-06-CRITIC-1858-WORKED-EXAMPLE-R3.md`, whose only must-fix item ("commit the claimed revision 3 ... then re-run round 3") is now discharged and whose statements that revision 3 does not exist in the workspace are false as of these bytes. The round 1 record and the author self-check record are stale in the ordinary way. A one-character edit to the artifact invalidates this record.

Standards read: the artifact, all three prior records, `deliverables/B-TEACHER-STORY-TEMPLATE.md`, `03-TEACHING-CONTRACT.md`, `work/topics/history-1858/charter.yaml` (puzzle, in_scope and out_of_scope with the item count verified, O1 to O5, M1 to M5, T1 to T8, evidence_rules, prohibited_inference, depth_boundary, recap_obligation, visual_obligations, gate A2), `work/topics/history-1858/evidence/evidence-packet.yaml` (all 18 units, all qualifiers, all limits, CFR-01 to CFR-03), `KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md` sections 5 and 10, `AGENTS.md` sections 1 to 3, plus `DISPATCH-LOG.md` correction 2 and `records/00-LANE-STATUS.md` for the process section. `draft-r4.html` was not read and was not used as a standard. The frozen pair was not modified.

---

## 2. Closure table, round 2 must-fix items F2-1 to F2-7

Judged on whether the learner harm is gone, not on whether words changed.

| Item | Status | Proof from revision 3 (exact quote) and judgement |
|---|---|---|
| F2-1 | FIXED | "The Governor-General's council operated in India, and what this packet asserts about it is the distinction itself and nothing more: not who sat on it, not how many members it had, not how they were chosen, and not what business it conducted [H1858-E04]. The senior office in India is established by a different unit, which says the Governor-General continued to head government there [H1858-E07]." The unasserted governing relationship is gone (string check: "headed government with", 0 hits), the over-specification no longer contradicts the disclaimer because the disclaimer is now the assertion, and the office is attributed to the unit that carries it. Harm gone. |
| F2-2 | FIXED | "Say which two instruments the accounts keep apart and what the settlement is said to have changed [H1858-E09] [H1858-E01]." Both halves are stated with those IDs in the Case beat: "Spectrum places parliamentary passage of the Act on 2 August 1858 and the Queen's Proclamation announcement at Allahabad on 1 November 1858, and treats these as distinct events and distinct instruments [H1858-E09]" and "The 1858 settlement transferred government from the East India Company to the Crown; this changed the governing authority and did not itself end colonial rule [H1858-E01]." The instrument-to-transfer assignment the page could not cite is gone, and "is said to have changed" keeps the attribution inside the accounts. Harm gone. |
| F2-3 | FIXED | E18 no longer appears in the Transfer beat (ID-position scan: the beat cites E07 only). "The page carries the relation needed: the designation expressed Crown representation rather than replacement by a separately staffed second office [H1858-E07], and this pack neither dates the designation nor settles its legal force [H1858-E07]." The map row now reads "H1858-E07 | METHOD | rests on one unit only; E18 is not used here", and a new rejected row names the misuse: "E18 covers later council and legislative reform, not the dating of a title; E07 is the only unit that bears on the designation." The note "No fact outside this page is required" is now true, because the relation demanded is E07's own. Harm gone. |
| F2-4 | FIXED | "The move is the same one used on the Act and the Proclamation: ask what would have to be established for a name to prove an office, then check what the packet actually asserts." The fossil is gone from every learner-facing and mapped surface (string check: "back-dated", 1 hit in the whole file, inside the round 2 response table where it quotes the defect). The replacement test does not assert that the settlement failed to use the name, so it no longer fails on the page's own example. Harm gone. |
| F2-5 | PARTLY | Silence half fixed: "One source in this pack records it; it establishes no statutory clause and not the wording of the Secretary's own salary provision; and this pack does not state when the arrangement began [H1858-E14]." "the accounts do not date" is out of the prose (1 hit, in the response table only), and the salary half of the qualifier is restored. But the clause "it establishes no statutory clause" still rewrites E14's own wording, which is "Does not establish a particular statutory clause or the wording of the Secretary's own salary provision." The determiner that was dropped is the whole limit: the packet declines to identify which clause, it does not teach that no statutory clause exists. Same defect class, same sentence, one word wide. Carried as F4-4. |
| F2-6 | PARTLY | The list half is fully fixed and I verified it mechanically: the charter's `bounding.out_of_scope` holds 12 items and the block transcribes 12 items, character-for-character identical (Python string comparison, all 12 MATCH, no DIFF). The honesty half is also fixed: "The artifact does not claim to apply the list verbatim; it claims to reproduce it completely, which is a different and checkable thing." That claim is true and checkable, and it is the weaker and safer of the two claims. But the second half of F2-6 is not addressed and a new hole opened: `visual_needed_at_point` still reads "after the mechanism beat, where two same-named councils in two cities must be told apart", which is the same compressed sentence revision 2 carried and is not "the exact sentence" the template comment requires; and the required field `may_not_claim`, present in revision 2, has been deleted from revision 3 (field-name diff against the template: missing `may_not_claim`; `out_of_scope_reminders` renamed to `out_of_scope_as_written_in_the_charter`). Carried as F4-1 and F4-6. |
| F2-7 | PARTLY | Header contradiction is gone: "All 19 round-1 findings and all 13 round-2 findings were accepted by the author." That is consistent with both response tables, every row of which reads "Accepted" (verified: no row in either table records a rejection). The specific contradiction round 2 named no longer exists. But the repair opened a second defect in the same status layer, and it is the same class as the failure that caused this round to be re-run: the revision table's row 3 sends the reader to a hash record that does not hold those bytes. See F4-2. |

Summary for section 2: 4 FIXED, 3 PARTLY, 0 UNRESOLVED, 0 REGRESSED. No round 2 must-fix item survives as a learner-facing wording-beyond-claim defect. The three PARTLY verdicts all sit in the file's scaffolding or in one dropped determiner, not in the beats.

---

## 3. Closure table, round 2 recommended items F2-8 to F2-13

| Item | Status | Proof from revision 3 (exact quote) and judgement |
|---|---|---|
| F2-8 | FIXED | "The setting the accounts describe is a slow British reconquest across the Gangetic plain, military coercion, and attempts to split resistance through differentiated treatment of landholders [H1858-E16]." The uncited "The crisis itself was violent and uneven." is deleted from the prose (string check: "violent", 1 hit, in the response table only), so no characterisation now floats without an ID and E17's word "uneven" is no longer applied to E16's subject. Harm gone. |
| F2-9 | FIXED | "On that account a painting of a proclamation ceremony is not automatically documentary proof of the exact event it shows [H1858-E17]." "automatically" and "exact" are both restored, so the sentence is now a limit on an automatic inference, which is what E17's qualifier states, and not a flat denial of evidentiary value. Harm gone. |
| F2-10 | FIXED | "On Grover's account that designation is distinguished from a statutory title, so its legal force is not settled here, and this page teaches no date for it [H1858-E07]." The universal negative about the office is replaced by a page rule, and it is moved off E08 onto E07, which is the unit that carries the customary-versus-statutory distinction. The E08 sentence keeps its own form: "no appointment date follows from either statement". Harm gone; both locations now refuse instead of assert. |
| F2-11 | FIXED | "Second, the Act's parliamentary passage and the Proclamation's announcement are distinct events and distinct instruments, on the one source in this pack that gives both dates [H1858-E09]." The single-source label travels in the re-used sentence in the same clause as the claim, as E09's own qualifier words it. Harm gone. |
| F2-12 | FIXED | "Grover describes an amnesty excluding persons convicted of directly participating in the murder of British subjects; only one source in this pack records that exception, and its exact legal scope and wording are not established [H1858-E13]." The exception-scope qualifier now travels in the prose rather than sitting only in the map. Harm gone. Separate scope question about the charter's "complete list of its exceptions" is raised as F4-10, because it is a different defect from the one F2-12 named. |
| F2-13 | FIXED, with a new inaccuracy introduced by the fix | "Conflict register CFR-03 blocks any learner statement about appointment, tenure, eligibility, or vacancy rules, because two opened pages of one textbook describe selection and tenure in different terms and neither page reconciles them; the required action on the register is to open those two Grover pages together with the Act itself, and that has not been done. That is the condition recorded here, not a completed step. So the composition detail is reported here as a blocked detail, not as settled machinery. That is the full account the packet commits; anything firmer about how members were chosen or how long they served is blocked pending that action." The named harm (a downstream writer reading the block as handled) is gone: the required action is stated and its outstanding state is stated twice. But the statement now overshoots in the other direction, because the register's required action is a conjunction and its first half is already performed (both Grover pages are recorded as opened in CFR-03's own statement and in the page ledger). Carried as F4-7, and the deeper tension of teaching the eight-and-seven account at all is F4-3. |

Summary for section 3: 6 FIXED, 0 PARTLY, 0 UNRESOLVED, 0 REGRESSED, one fix carrying a new factual inaccuracy (F4-7).

---

## 4. Carry-forward: round 1 finding 5 and round 1 finding 16

| Item | Status | Evidence |
|---|---|---|
| Round 1 finding 5 (financing sentence uncited; source-silence form; then misquoted qualifier) | RESOLVED | The three named harms are all closed in the same sentence: "One source in this pack records it" (single-source, E14's own flag), "and this pack does not state when the arrangement began [H1858-E14]" (packet-scoped boundary, contract-approved form, not "the accounts do not date"), and the ID travels. The one word still missing, "a particular", is not a re-opening of finding 5; it is the residue of round 2's F2-5 and is recorded once, as F4-4, so the same sentence is not counted twice. |
| Round 1 finding 16 (transfer item needed a fact outside the packet and re-imported the out-of-scope imperial-title framing) | RESOLVED | "A learner is handed a later sentence that calls the Governor-General of 1858 a Viceroy and is asked whether that proves a new office was created in India at that moment ... The move is the same one used on the Act and the Proclamation: ask what would have to be established for a name to prove an office, then check what the packet actually asserts. No fact outside this page is required, and the title question stays where the evidence leaves it." The item is answerable from E07 alone, which is exactly the re-basing round 1 prescribed, the anchor ("Viceroy") is introduced on the page before the item uses it, and M5 is named in the item itself. The round 2 chain of defects built on this item (F2-3, F2-4) is closed, so finding 16 is finally closed too. |

---

## 5. New findings against revision 3, numbered F4-1 onward

Type labels: wording beyond claim (WBC), scaffolding or field discipline (SCAF), status-layer accuracy (STATUS), register or charter tension (TENSION), defect created by the repair (REPAIR).

### F4-1 (SCAF, REPAIR; must-fix) The pre-write block lost a required template field
The template's block lists 15 fields including `may_not_claim: # forbidden statements for this section`. Revision 3 carries 14 of them plus one added field (`misconception_ids_named_in_prose`), and the two changes are: `out_of_scope_reminders` renamed to `out_of_scope_as_written_in_the_charter`, and `may_not_claim` deleted outright (verified by field-name comparison against `B-TEACHER-STORY-TEMPLATE.md`). Round 1 finding 17 was closed in revision 2 precisely because "the block is present with all fifteen template fields", so this is a regression of a closed finding, opened by the F2-6 repair, and it is not cosmetic: teaching contract section 4 point 12 and template self-check item 4 both operate on "the may_not_claim list", and Beat 7's allowed evidence names it as one of three sources for the boundary. A writer copying this demonstration would fill fourteen fields and never be told which statements the section may not make.
**Smallest correction:** restore `may_not_claim` with the sentence-level forbidden list for this section (assurance-as-mechanism, corporate end of the Company, dated Viceroy, concurrence rule, rights-as-enforceable), keep the renamed out_of_scope field, and note the rename in the template or undo it.

### F4-2 (STATUS, REPAIR; must-fix) The artifact's hash provenance points at a record that holds revision 1
The revision table's third row reads: "| 3 | this file, measured after write | recorded in `../records/SELF-CHECK-1858-WORKED-EXAMPLE.md` | critic round 3 | `NOT_RUN` |", and the closing paragraph repeats it: "the lane records its own post-write measurement in `../records/SELF-CHECK-1858-WORKED-EXAMPLE.md`, which is a different file and does not perturb these bytes." That file does not contain this measurement. It records "Bytes at self-check | 13,628", the hash `6307c8535b83de9d813f1c5372e0fc9c1d072eea759b3951c09e61f4459e700f`, and the status "`deliverables/B-WORKED-EXAMPLE-1858.md` remains `AUTHORED_NOT_REVIEWED`". The real post-write measurement of revision 3 lives in `DISPATCH-LOG.md` correction 2 and `records/00-LANE-STATUS.md`. The file's own reasoning for not naming its hash inside itself is correct and I endorse it; the substitute pointer it gives is false. This is the identical failure class that forced this round: a recorded identity that does not correspond to bytes on disk, discovered downstream. It also misdirects the reviewer the brief instructed the author to send.
**Smallest correction:** point both places at the file that actually holds the measurement, or better, at a per-revision manifest (one row per revision, written by a post-write Python run) as proposed in section 11, and correct the "measured after write" wording in row 3.

### F4-3 (TENSION; must-fix) The page states an absolute CFR-03 ban and teaches a selection account in the same block, without the register's carve-out
The prose says CFR-03 "blocks any learner statement about appointment, tenure, eligibility, or vacancy rules", and the immediately preceding sentences give "eight initial Council members nominated by the Crown and seven initially selected by the Court of Directors, with later replacement by council co-option [H1858-E05]". Read exactly, the register's `blocks` field covers that content: its wording is "Any learner statement on appointment, selection or tenure rules". What licenses the sentence is CFR-03's `does_not_block` field, which permits only "the bounded statement that the Secretary of State was assisted by a Council of India in London, with composition marked as a single secondary account", and that carve-out names the bounded council statement, not the mode of first selection. The page never quotes the carve-out, so the learner is handed a ban, an exception to it, and the reconciliation only as the writer's own label ("reported here as a blocked detail"). I record honestly that rounds 1 and 2 told the author to mark rather than drop, and the author marked; the residue is mine to name, not to blame on the author. It is still a live defect, and it belongs above the critic's pay grade: only the source lane or the owner can decide whether a blocked detail may be printed with a label.
**Smallest correction:** one clause carrying the register's own carve-out wording, and either move the eight-and-seven figures into the production layer or state plainly that the register's permitted statement is the existence and described size of the London council, marked single-secondary.

### F4-4 (WBC; must-fix) E14's qualifier is still hardened by one determiner
Packet E14: "Does not establish a particular statutory clause or the wording of the Secretary's own salary provision." Artifact: "it establishes no statutory clause and not the wording of the Secretary's own salary provision [H1858-E14]." The packet declines to identify which clause; the page can be read to teach that no statutory basis for the financing exists. The map row 14 doubles it: "no statutory clause, no start date, not a concurrence rule". This is the same defect class round 2 named in F2-5, surviving the repair by one word.
**Smallest correction:** "it establishes no particular statutory clause and not the wording of the Secretary's own salary provision".

### F4-5 (WBC, qualifier parked; must-fix) One qualifier still lives only in the table
The map's fifth column is headed "Qualifier that travels in the prose", and row 9 says "size is a secondary statement; powers not established". Neither half travels. The prose teaches "The Secretary of State was assisted by a Council of India of fifteen, and this London body must not be confused with the Governor-General's council operating in India [H1858-E04]" with no mark on the size, and nothing on the page says the council's powers are unestablished; the nearest sentence is a different limit (how far advice bound the Secretary) in the Boundary beat. E04's own limit is exactly the parked text ("The size of the Council is a secondary statement. Its powers, especially financial concurrence, are not established"), and CFR-03's permitted statement is conditioned on the size being "marked as a single secondary account". Since the size statement is the load-bearing fact for charter outcome O1 and for the missing matrix row, this is the one surviving instance of round 1 finding 7's class.
**Smallest correction:** "The Secretary of State was assisted by a Council of India of fifteen, a size this packet holds as one textbook's description and not as settled statutory fact, and this London body must not be confused with the Governor-General's council operating in India [H1858-E04]."

### F4-6 (SCAF; must-fix) Two map class labels contradict the packet, and one field ignores the charter's row arithmetic
Row 12 labels E08 "SINGLE-SECONDARY". E08 is not flagged `single_source` in the packet, it carries two locators (GROVER PDF 233, SPECTRUM PDF 229), and its claim_text attributes one half to each source. Row 29 labels E17 "FACT"; the packet types E17 `claim_type: INTERPRETATION`. Teaching contract section 4 point 4 requires evidence classes to be stated and not blurred, and in a method artifact the map is the instrument a downstream writer copies, so an over-cautious label is as damaging as a permissive one: the first tells a writer a two-source statement is one-source, the second tells a writer an interpretation is a fact. Separately, the renamed field `out_of_scope_as_written_in_the_charter` is now 12 items long while `misconception_targets` misquotes M3 ("the Company was dissolved in 1858", dropping the word "legally", which is the word the misconception turns on); and `visual_needed_at_point` still carries the compressed form F2-6 named.
**Smallest correction:** row 12 to "FACT (two textbook statements, each attributed)"; row 29 to "INTERPRETATION (NCERT at TEXTBOOK)"; M3 to the charter's wording; `visual_needed_at_point` to the exact prose sentence.

### F4-7 (STATUS, REPAIR; recommended) CFR-03's required action is now described as wholly unperformed
The prose says the required action "is to open those two Grover pages together with the Act itself, and that has not been done." The register's action has two parts and the first is done: CFR-03's own statement records that "During page-pair validation, GROVER PDF 233 / printed 203 was also seen to describe ...", and both pages appear in the page ledger as `EXTRACTED`, `pair_check: MATCH`. A downstream reader would now schedule work that is already complete, which is the mirror image of the error F2-13 named. The charter's A1 evidence ("H1858-G01, H1858-G02 and H1858-G03 remain open") is the accurate frame.
**Smallest correction:** "the two Grover pages are opened; the Act is not, and that is the part of the register's required action still outstanding."

### F4-8 (STATUS; recommended) One self-check basis overstates what is recorded
Self-check row 1 reads: "Retrieval prompt has a boundary part; no learner has answered it." The charter's administration rule requires four conditions before any assessment claim (a non-author, a frozen instrument hash, a recorded condition, raw responses); the file establishes only that no responses exist for this prompt. The status value `NOT_RUN` is correct; the basis sentence is an assertion about a population that no record in this workspace establishes.
**Smallest correction:** "no responses recorded at this revision; instrument not frozen and not administered."

### F4-9 (SCAF; recommended) The charter's recap obligation is not recorded anywhere
`recap_obligation` constrains derived recaps (verified IDs only, no new fact, keep the E05 single-secondary qualifier, exclude any Section 41 rule, E15 excluded because it is unverified). The word "recap" appears zero times in revision 3. Omitting a recap from an eight-beat section is right, but this file is the demonstration of the pre-write discipline, and the charter's obligation is a live trap for whoever writes the derived artifact from it.
**Smallest correction:** one line in the pre-write block recording the obligation and naming E15 as the unit a recap must exclude.

### F4-10 (TENSION; recommended) The amnesty sentence reports one exception next to a charter item that excludes exception lists
Charter out_of_scope item 3 (now transcribed verbatim, which is what makes this visible): "The Proclamation's exact text or a complete list of its exceptions." The prose teaches one reported exception, accurately labelled as to scope and wording, but never says the reported exception is not a list, so a learner can compress it into "the amnesty excluded X", which is a scope claim about the whole set. E13's limit blocks the exact wording and the legal scope, not the completeness inference.
**Smallest correction:** "and this pack records one reported exception, not a list of them".

### F4-11 (STATUS; recommended) Two self-description sentences are unscooped and one is self-refuting on the file's own bytes
The token-count paragraph says "the years 1873, 1874, 1876 and 1877 appear zero times", but each appears once, in that very sentence; my count returns 1, 1, 1, 1. The neighbouring claims in the same paragraph are correctly scoped ("only inside the pre-write charter transcription", "zero times in the learner-facing prose"), which makes the missing scope on this one an inconsistency rather than a convention. Likewise the Boundary sentence "The exact words of the Act and of the Proclamation are outside this evidence, which is why nothing here is quoted" is true of the beats (I measured zero quotation marks in the eight-beat prose) but not of the file, which quotes rejected phrasings and the charter puzzle.
**Smallest correction:** add "in the beats" to the years sentence and to the quotation sentence.

### F4-12 (TENSION; recommended, not authorable away) Faithful transcription has surfaced two charter-internal conflicts
`misconception_targets` M5 states "The imperial title dates from 1858" as the error, implying the title does not date from 1858, which is the assertion out_of_scope item 5 forbids teaching; and probe T5, "1877 newspaper", is bound to M5 in the same charter that excludes the imperial title as 1858 content and forbids dates after 1858 in slice prose. The artifact cannot fix either by paraphrase: F2-6's repair requires verbatim transcription, so the conflict now appears in the production block in the charter's own words. My judgement on the recorded tension (next paragraph) is that the collision it names is acceptable, but these two are not tensions to be recorded and left; they are charter defects that belong to the owner and to the probe lane.
**Smallest correction:** none in this file. Record both as items for the charter owner and for the LP-01 instrument lane (which is already under its own P-07 review), and keep the transcription verbatim until the owner decides.

### Judgement on the recorded tension (required by the brief)
The file states the collision plainly: "Round 2 flagged the literal string naming the forbidden financial rule as a proximity defect. Round 2 also required this charter list to be transcribed faithfully rather than paraphrased. The two requirements collide, because the charter's own second item contains that string." **My judgement: acceptable, not a leak.** Reasons. The string survives inside a fenced YAML block that the file declares, in its own field name and in a labelled note, to be a production contract; it appears exactly once in the whole file (measured), in the charter's words, not as a rule about the 1858 settlement; the learner-facing beats carry no such label (measured: 0 occurrences in the beat prose), and the learner-facing boundary is expressed functionally, "A financing fact is not a rule about who had to agree before money was spent, and it must not be read as one", which teaches the limit without the forbidden content. The master's rule is "No Section 41 label or rule appears in learner copy", and the label is out of learner copy while the rule's content is out everywhere: this revision never states that a council had to agree before money was spent. The honesty of the distinction between "transcribed completely" and "applied verbatim" is verified: the transcription is 12 for 12 character-identical, and the file claims only completeness, which is the checkable property. Two residual cautions, recorded so they are not mistaken for clearance: first, the resolution holds only while the file stays method-only, so it must not reach a book surface or any learner artifact; second, the artifact's fallback ("reference the list by charter item number instead of transcribing it") is the weaker option, because numbered references cannot be audited by reading the block, which is precisely why round 2 asked for the text. If a later critic rejects the reading, I would not endorse the numbered fallback without also adding a verbatim appendix outside the learner-facing file.

Count: 12 new findings, F4-1 to F4-12. Six are must-fix (F4-1 to F4-6). Three are defects created by the repair pass (F4-1, F4-2, F4-7).

---

## 6. Full wording-beyond-claim re-check of the sentence-to-claim map

Method: every one of the 31 rows located in the prose and compared against the cited unit's `claim_text`, `qualifiers`, `limits` and `conflict_register_refs` in `evidence-packet.yaml` at `POST_AUDIT_AUD1-H1858-R1`, and against the charter. Result: 31 rows, 28 WITHIN or WITHIN VIA QUALIFIER, 0 BEYOND, 3 MAP NOTE WRONG. This is the first round in which no learner-facing beat sentence exceeds its claim.

| # | Row | Result | Note |
|---|---|---|---|
| 1 | Puzzle, E01 | WITHIN VIA QUALIFIER | "stopped governing" reads off "transferred government"; the legal-status refusal is packet-scoped and symmetric, and covers both M3 and the contract section 5 point 7 implication guard. |
| 2 | Puzzle, charter puzzle, METHOD | WITHIN, note | Block text is character-identical to the charter; the beat's rendering drops the word "famous", which is a paraphrase, not an excess. Row note is accurate. |
| 3 | Stakes, E02 | WITHIN | E02 claim_text near-verbatim; qualifier and limit both travel in the next sentence. |
| 4 | Stakes, E16 | WITHIN | "across" for "in" the plain is synonym-level; "Read that as setting, not as evidence about the settlement's clauses" tracks E16's context-only qualifier. |
| 5 | Case, E01 | WITHIN | claim_text verbatim. |
| 6 | Case, E09 | WITHIN VIA QUALIFIER | "treats these as" attributes the distinctness to Spectrum; single-source limit and the unconfirmed-against-official-record limit both travel. |
| 7 | Case, E03 | WITHIN | "the office at the centre of the new arrangement" restates "through whom Crown government of India was conducted". |
| 8 | Mechanism, E06 | WITHIN VIA QUALIFIER | dual-control-as-description is E06's limit; not-every-tier is E06's qualifier. |
| 9 | Mechanism, E04 first | MAP NOTE WRONG | Prose is within claim_text; the row declares a qualifier that does not travel. See quote pair below (F4-5). |
| 10 | Mechanism, E05 | WITHIN, plus register tension | claim_text verbatim; single-source limit travels; CFR-03 `blocks` wording tracked; see F4-3 and F4-7. |
| 11 | Mechanism, E07 | WITHIN VIA QUALIFIER | claim_text near-verbatim; the customary-versus-statutory qualifier is attributed to Grover as the qualifier itself attributes it; "legal force is not settled" and "teaches no date" are E07's limit plus a page rule. |
| 12 | Mechanism, E08 | WITHIN; MAP NOTE WRONG (class) | Prose is E08's claim_text with both source names; label SINGLE-SECONDARY contradicts the packet. See below (F4-6). |
| 13 | Mechanism, E04 two-councils | WITHIN VIA QUALIFIER | The excess of round 2 is gone; the row's note about E07 is accurate and is the repair's proof. |
| 14 | Mechanism, E14 | WITHIN VIA QUALIFIER (one word short) | "a financing fact is not a rule about who had to agree" is E14's limit without the forbidden label; qualifier hardened by one determiner (F4-4). |
| 15 | Turn, E01 | WITHIN | "this packet holds", "the accounts describe" keep attribution inside the evidence. |
| 16 | Turn, E09 | WITHIN VIA QUALIFIER | F2-11 closed inside the sentence. |
| 17 | Turn, packet-scoped boundary | WITHIN | "This packet does not assert" is the contract-approved BOUNDARY form. |
| 18 | Turn, METHOD assurance | WITHIN | Restates charter prohibited_inference and E10 to E13 limits; asks a method question without asserting a missing mechanism. |
| 19 | Turn, E10 | WITHIN VIA QUALIFIER | claim_text near-verbatim; "not a grant of independence" is the qualifier's own first clause. |
| 20 | Turn, E11 | WITHIN VIA QUALIFIER | "Spectrum reports" plus the method sentence carry single-source and promise-versus-practice. |
| 21 | Turn, E12 | WITHIN VIA QUALIFIER | claim_text verbatim, both halves; "later" carries the no-redating limit at word level. |
| 22 | Turn, E13 | WITHIN VIA QUALIFIER | F2-12 closed; see F4-10 on completeness inference, which is a scope question, not an excess. |
| 23 | Consequence, E03 | WITHIN VIA QUALIFIER | E03's qualifier quoted almost verbatim, with M4 named. |
| 24 | Consequence, E15 | WITHIN | E15's three sentence claim reproduced; inference status, source of each half, and the meaningless-change guard all in prose. Contract section 4 point 6 satisfied. |
| 25 | Consequence, E01 | WITHIN | "Colonial rule did not end at the transfer" is E01's own clause. Row qualifier attributes the limit to the charter where it is also in claim_text; harmless imprecision. |
| 26 | Consequence, E18 | WITHIN VIA QUALIFIER | "including" makes 1861 an instance of the later reforms E18 names; "the same unit warns against" and the row's "pointer outside the bounded topic" are E18's limit and title. |
| 27 | Boundary, E04 plus charter | WITHIN VIA QUALIFIER | "not settled by this packet", "teaches no rule ... in either direction", "a general advisory description cannot settle such a question" track E04's qualifier and charter prohibited_inference. |
| 28 | Boundary, charter out_of_scope | WITHIN | No quotation of Act or Proclamation anywhere in the beats (measured: zero quotation marks in the beat prose). |
| 29 | Boundary, E17 | WITHIN; MAP NOTE WRONG (class) | Both sentences are E17's claim_text and qualifier, "automatically" restored; label FACT contradicts the packet's INTERPRETATION. See below (F4-6). |
| 30 | Retrieval, METHOD | WITHIN | "four parts, one of them the boundary" now matches the prose exactly, and all four parts are answerable from cited sentences. |
| 31 | Transfer, METHOD | WITHIN | "rests on one unit only; E18 is not used here" is verified true against the beat; "no outside fact required" is now honest. |

### Flagged rows, both wordings quoted

**Row 9, qualifier declared to travel that does not.**
Packet E04 limit: "The size of the Council is a secondary statement. Its powers, especially financial concurrence, are not established."
Artifact prose: "The Secretary of State was assisted by a Council of India of fifteen, and this London body must not be confused with the Governor-General's council operating in India [H1858-E04]."
Artifact map row 9: "Council of India of fifteen, London body, distinct from the Indian council | H1858-E04 | FACT | size is a secondary statement; powers not established".
Wrongness: the fifth column asserts travel; the qualifier appears only in the table.

**Row 12, class label.**
Packet E08: `claim_type: FACT`, two locators (GROVER PDF 233, SPECTRUM PDF 229), no `single_source` flag.
Artifact map row 12: "Grover identifies Canning as first Viceroy | H1858-E08 | SINGLE-SECONDARY | no appointment date follows".
Wrongness: the packet does not hold E08 as single-source, and the prose itself names two sources.

**Row 29, class label.**
Packet E17: `claim_type: INTERPRETATION`.
Artifact map row 29: "uneven records and pictures | H1858-E17 | FACT | pictures carry producer viewpoint".
Wrongness: an interpretation unit is declared a fact in the file whose purpose is to demonstrate that evidence classes are stated, not blurred.

---

## 7. Forbidden-implication scan, all ten items, revision 3

| # | Question | Answer | Quoted evidence |
|---|---|---|---|
| 1 | States or implies a Section 41 financial concurrence rule in learner copy | **No.** | Beats contain zero occurrences of the label (measured) and zero statements of the rule's content. Boundary: "How far the London council's advice bound the Secretary of State is not settled by this packet, so this page teaches no rule on it in either direction, and a general advisory description cannot settle such a question [H1858-E04]." Financing: "A financing fact is not a rule about who had to agree before money was spent, and it must not be read as one." Surviving proximity, named and not hidden by the file: the literal label appears once inside the pre-write transcription (F4-12 judgement: acceptable, not a leak), and the Turn's discriminating test lists "budget" among the things a promise would need ("Ask what rule, office, budget, or procedure would have to exist for each promise to be delivered"), which re-sits the money idea next to the missing-mechanism question. Soft nudge, no assertion; flagged as a residual proximity item, not a finding. |
| 2 | Merges the London council with the Governor-General's council | **No.** | "Two bodies therefore share the word council and do different work in two different cities." "Anyone writing about 1858 who lets those two bodies merge has written the wrong institution." No sentence attributes one body's work to the other; the round 2 over-specification is gone. |
| 3 | Dates the Viceroy designation | **No.** | "this page teaches no date for it [H1858-E07]" and "no appointment date follows from either statement". Both are refusals, not negatives about the office. Surviving risk is external, not textual: the charter binds M5 to T5, whose label carries a later year. |
| 4 | Presents the imperial title as an 1858 event | **No.** | "No fact outside this page is required, and the title question stays where the evidence leaves it." The rejected row refuses the label-to-office inference; years after 1858 appear nowhere in the beats (measured). |
| 5 | Says the Company was legally dissolved in 1858 | **No.** | "this packet does not settle the Company's legal status in either direction, so it neither says the Company was dissolved in 1858 nor says it continued as a body." The M3 line in the block still drops "legally" (F4-6). |
| 6 | Claims self-government, representative control, or enforceable rights | **No.** | "responsibility to British institutions did not mean representative control by Indians, which is misconception M4 [H1858-E03]." Rights appear only in negation and only as charter scope. |
| 7 | Treats the Councils Act 1861 as 1858 content | **No.** | "The council and legislative reforms that follow, including the Councils Act of 1861, are a separate development and not 1858 content [H1858-E18], and folding them into 1858 is the retrospective bundle the same unit warns against." |
| 8 | Quotes the Act or the Proclamation | **No.** | "The exact words of the Act and of the Proclamation are outside this evidence, which is why nothing here is quoted." Verified mechanically: zero quotation marks in the eight-beat prose. |
| 9 | Presents an unexecuted learner test as passed | **No.** | All eight self-check rows read `NOT_RUN`, `PROPOSED` or `BLOCKED`; "Producer note: the author of this revision cannot accept it. Round 3 review is required, and gate `G1-1858-A2` stays `NOT_RUN` until a non-author administers a real probe." One basis sentence overstates (F4-8); no status is inflated. |
| 10 | Places a later-period fact inside the slice | **No.** | 1861 is labelled "not 1858 content"; E12's recruitment half is carried as "later recruitment arrangements"; the transfer case is a hypothetical "later sentence" that supplies no fact. Years beyond 1858 do not appear in the beats. |

Scan result: no forbidden implication on any of the ten items. Surviving proximity defects: the charter label inside the production block (item 1, judged acceptable), the word "budget" in the Turn test (item 1, minor), the T5 probe label outside the artifact's control (item 3), and the block's M3 paraphrase (item 5, F4-6).

---

## 8. Eight-beat judgement, revision 3, with deltas against round 2

| Beat | State | Evidence and delta |
|---|---|---|
| 1 Puzzle | **present, strong** | Delta: improved. The charter question is now quoted verbatim in the block and named as the charter's in the beat, which closes round 1's finding 2 half-note, and the legal-status refusal is symmetric, so the correction cannot imply Company rule continued. |
| 2 Stakes | **present** | Delta: improved. The last uncited sentence in the beat is gone, and the downstream consequence still does the work: "read 1858 as a tidy plan and the offices seem to be the whole story, whereas these accounts present them as a response." |
| 3 Concrete case | **present** | Delta: neutral, still good. "Take one document and one office." holds; the single-source limit on the two dates travels in the adjacent sentence. |
| 4 Mechanism | **present, now the strongest beat and the densest** | Delta: improved in wording, unchanged in load. F2-1 is gone, the office is attributed to E07 in its own sentence, and the CFR-03 condition is recorded. New residues sit here: F4-3 (ban plus taught detail), F4-4 (one determiner), F4-5 (parked size qualifier), F4-7 (required action misdescribed). Length is now roughly double the Turn; a real reader test is the only evidence that can say whether that costs the Turn. |
| 5 Turn | **present, strong** | Delta: improved. E09's single-source label and E13's scope qualifier both travel now, M1 and M2 are named, and the failure is a stated non-assertion rather than an assertion about instruments. |
| 6 Consequence | **present, strong** | Delta: improved at the margin. The E18 sentence is now grammatically connected to the claim it cites, where round 2 had a dangling appositive; E15 is labelled, attributed on both sides, and guarded. |
| 7 Boundary | **present, clean** | Delta: improved. Source silence is out of the prose, "automatically" is restored, and the open question is stated in the contract's form with the missing thing named. |
| 8 Retrieval | **present, all parts answerable** | Delta: improved, and this was round 2's only beat-level regression. Four parts, four claims, one boundary part; "what the settlement is said to have changed" keeps attribution inside the accounts. |

Transfer, outside the eight beats: **present and now carried by the page itself** (round 2: "present in form, still defective in content"). It rests on E07 alone, names M5, and states its own sufficiency: "No fact outside this page is required."

---

## 9. My reading experience as a first-time learner

What read cleanly, sentence by sentence, with no re-reading: "Stopped governing is the exact scope of that claim: this packet does not settle the Company's legal status in either direction" told me at once what the page would not let me conclude and did not tempt me with the opposite. "Two bodies therefore share the word council and do different work in two different cities" is the sentence round 2 said I would need, and now "not who sat on it, not how many members it had, not how they were chosen, and not what business it conducted" leaves no room to invent one. "That sentence is E15, an inference across two textbooks, recorded `UNVERIFIED` in the packet and not promoted here" reads as a teacher showing the seam. "Ask what would have to be established for a name to prove an office, then check what the packet actually asserts" is a test I could apply to the example on the same page without guessing. "On that account a painting of a proclamation ceremony is not automatically documentary proof of the exact event it shows" closes the boundary in one move.

Where I stalled:
1. **"Conflict register CFR-03 blocks any learner statement about appointment, tenure, eligibility, or vacancy rules"** immediately after the page told me eight were Crown nominees and seven were Court of Directors choices. I re-read to work out which sentence to write in an exam, and the page's answer ("So the composition detail is reported here as a blocked detail") explains the writer's position, not mine. This is F4-3, and it is the only stall in this round that could plausibly change what a learner writes.
2. **"A financing fact is not a rule about who had to agree before money was spent, and it must not be read as one."** I had never been told a rule about agreeing before spending money existed, and now I wanted to know whether one did. The sentence is the best available phrasing under the master's constraint, but it works as a pull, and I felt it.
3. **"Ask what rule, office, budget, or procedure would have to exist"**, specifically "budget", which sent me back to the financing paragraph and made me wonder whether money was the missing machinery.
4. **"On Grover's account that designation is distinguished from a statutory title, so its legal force is not settled here"** took two reads; "distinguished from a statutory title" is meta-language about the account rather than about the office.
5. **The visual_id line's arithmetic**: "seven rows", then a production note saying "The three paragraphs above are the prose that carries the distinction", then my own count of three verified, five cited, seven blocked. I had to hold three numbers at once in a field that is supposed to be one status.
6. **Beat length**: the Mechanism beat is three times the length of any other and I lost the thread of the Turn seam at the production note, which sits exactly where the learner's attention should be resetting.

---

## 10. Convergence judgement across rounds 1, 2 and 3b

| Round | Bound revision | Findings | Must-fix | Repair-created | Learner-facing wording-beyond-claim in the beats |
|---|---|---|---|---|---|
| 1 | revision 1, `6307c8...` | 19 | 17 | not tracked | several (uncited opening, E02 overstatement, E09 job assignment, source-silence universal negative) |
| 2 | revision 2, `e8566c...` | 13 (F2-1 to F2-13) | 7 | 6 of 13 | 3 map rows BEYOND, 1 MAP NOTE WRONG |
| 3 attempt 1 | none; STOP | 0 content, 1 delivery | 1 | n/a | not evaluated |
| 3b | revision 3, `af6904...` | 12 (F4-1 to F4-12) | 6 | 3 of 12 | 0 BEYOND, 3 MAP NOTE WRONG (2 class labels, 1 declared travel) |

Verdict on the trajectory: **converging in the learner-facing prose, plateauing in the file's scaffolding, with one local oscillation.** The prose signal is strong and new: this is the first round with zero BEYOND rows in the beats, all ten forbidden-implication items clear, every cited sentence inside its claim_text and qualifiers, retrieval and transfer both answerable from the page, and all seven round 2 must-fix items closed or nearly closed with no forbidden-implication regression, which is the failure mode round 2 was dominated by. The severity mass has moved decisively: rounds 1 and 2 could change what a learner writes; round 3b's items would change what a downstream writer or an auditor can trust (a missing field, a false provenance pointer, two wrong class labels, one dropped determiner, one parked qualifier).

The plateau is real and it is not prose. Two of the three repair-created findings (F4-1, F4-2) are the repair deleting or misdirecting something in the status layer, which is the same layer that produced the delivery failure of round 3 attempt 1. The oscillation is E14's qualifier, flagged in round 2 as F2-5 and still not exactly the packet's words after a repair aimed squarely at it.

Is another author round worth running? **Yes, one, and it is cheap.** The six must-fix items sit in five different, non-interacting locations (block field, two provenance pointers, one determiner, one sentence-level carve-out clause, two table cells), none of them requires restructuring the beats, and the beats are the part that has converged. The defect-trading risk is lower than in rounds 1 to 2 and 2 to 3, where repairs rewrote adjacent sentences. Two conditions: the round should be scoped to these six items plus the recommended ones the author chooses, with no prose restructuring; and it must end with the manifest step in section 11, because a fourth round dispatched on a declared-but-unwritten revision would be a second delivery failure and would forfeit the lane's claim that hash binding works. If round 4's findings turn out to be new scaffolding defects in scaffolding round 3b did not touch, that is the signal to stop prose rounds and send the pair to human review.

**Class of residual defect that same-family model review cannot settle.** Three, and they are different kinds. First, provenance: whether a recorded byte identity corresponds to bytes on disk is settled only by measurement at the path, never by a model's reading of a claim, and this lane has now paid for that twice. Second, register and charter ownership: whether a labelled blocked detail may be printed at all (F4-3), and whether M5 versus out_of_scope item 5 and T5 versus out_of_scope item 5 are conflicts to be resolved or tolerated (F4-12), are decisions of the source lane and the owner; a critic can name them, and a same-family critic will also, as I did, inherit the authoring rounds' earlier rulings and be slow to reopen them. Third, and governing everything else here: whether a learner can actually retell this in sixty seconds, whether the Mechanism beat's length costs the Turn, and whether the financing sentence pulls the reader toward the forbidden rule. Every one of those is `NOT_RUN`, no model review of any family can produce the evidence, and this record is expert judgement only.

---

## 11. Process finding (required): assessment of the delivery failure

What happened, from the lane's own records. A revision 3 identity (23,248 bytes, `3d37e7c9...ac98`) was recorded in `DISPATCH-LOG.md` and `records/00-LANE-STATUS.md` before the file was written, the write did not happen in that turn, a critic was dispatched against those bytes, and the dispatch was logged as delivered. Round 3 attempt 1 measured, found revision 2 at the path, swept `work/` for the declared hash, found nothing, fired its STOP condition, and spent a full round returning one item. The lane now concedes the cause in correction 2: revision 3 "had been described ... with a byte count and a SHA-256 before the file was actually written". The gap between the invented figure and the real one (23,248 versus 29,214 bytes) shows the number was generated, not approximated.

What would have caught it earlier. The failure had four independent chances to be caught, and it was caught on the fourth, at the most expensive point in the pipeline, by consuming a child slot in a lane that can hold only two children at a time:
1. Ordering. A revision identity must be a product of a post-write read, never an input to a status entry. The lane's new rule 1 states this as a prohibition but gives it no home: there is no artifact in which a revision row cannot exist until a measurement produced it.
2. A landing place. The artifact itself names `records/SELF-CHECK-1858-WORKED-EXAMPLE.md` as the post-write record, and that file still contains revision 1's measurement and the status `AUTHORED_NOT_REVIEWED`. The rule was declared without creating the file the rule needs, which is why F4-2 exists and why the same class of error is still live in the bytes I just reviewed.
3. Dispatch boundary. A pre-dispatch assertion in `05-TASK-PACKETS.md` for P-06: recompute the hash at the path, compare with the value in the brief, refuse the dispatch on mismatch. One Python call, before any child is created.
4. The reviewer's own STOP condition, which worked exactly as designed and is the only thing that prevented this lane from recording seven fake closures.

Are the lane's new rules sufficient? **No.** Rule 1 ("a hash may be recorded only from a measurement taken after the bytes exist") and rule 2 ("a dispatch may be recorded as accepted only after its taskId reads back") both address the two incidents that occurred, and both are correct as far as they go. Three gaps remain. They are prohibitions rather than mechanisms, so compliance is invisible from outside: nothing in the workspace distinguishes a hash recorded after a write from a hash asserted after a write. They cover the two failure modes already observed and not the structural cause, which is that the same identity (path, bytes, hash, status) is restated by hand in at least five places (the artifact's revision table, the artifact's closing paragraph, `SELF-CHECK`, `DISPATCH-LOG`, `records/00-LANE-STATUS.md`) with no propagation, so any single stale copy reproduces the class; revision 3 already contains one such stale copy, at F4-2. And neither rule places any check at the dispatch boundary, where the cost of failure is a round.

Concrete controls, offered as the lane's next rules rather than as criticism: (i) one per-revision manifest, `records/REVISION-MANIFEST-1858-WORKED-EXAMPLE.tsv`, one row per revision, written only by the post-write Python run that reads the bytes back, holding path, bytes, SHA-256, UTC or IST timestamp, and dispatch state; (ii) a rule that no lane file and no delegation brief may carry a hash that is not a copy of a manifest row; (iii) a pre-dispatch verification step in P-06 that recomputes and compares and refuses on mismatch, recorded in `DISPATCH-LOG.md` with the measured value; (iv) read-back of file content after a write, not just of the tool's return, mirroring rule 2. I state plainly, and do not soften: the lane's status file frames this incident as evidence that the review loop works. It is also evidence that for one full author turn plus one dispatch the lane could not distinguish "written" from "declared", and that its only working detector sat inside a same-family child that then had to burn its entire round on bookkeeping. The artifact's own reasoning that a file cannot carry its own hash is sound and should be kept; the substitute is not a hand-copied pointer, it is a manifest.

This section is a process judgement about the lane. It is not a gate decision and it moves nothing.

---

## 12. Verdict

**CHANGES_REQUESTED**

Must-fix list, for one scoped author round against revision 3 bytes:

1. F4-1: restore the deleted template field `may_not_claim` in the pre-write block (the block now carries 14 of the 15 required fields), and record or undo the rename of `out_of_scope_reminders`.
2. F4-2: correct the two false provenance pointers that send the reader to `records/SELF-CHECK-1858-WORKED-EXAMPLE.md`, which records revision 1 only; point them at the record that actually holds the post-write measurement, preferably a per-revision manifest.
3. F4-3: state CFR-03's own carve-out wording in the Mechanism beat, and align the taught composition detail with what the register actually permits; if the eight-and-seven account is to stay in a section that declares any learner statement on selection blocked, say which statement the register allows.
4. F4-4: restore the determiner in E14's qualifier: "no particular statutory clause", not "no statutory clause".
5. F4-5: move E04's size qualifier into the prose so the map's "Qualifier that travels in the prose" column is true for every row, and add the powers limit or remove it from that column.
6. F4-6: correct the two map class labels that contradict the packet (E08 is not SINGLE-SECONDARY; E17 is typed INTERPRETATION, not FACT), restore "legally" in the block's M3 line, and put the exact prose sentence in `visual_needed_at_point`.

Recommended in the same pass, not blocking on their own: F4-7 through F4-12. F4-12 is not authorable in this file and is routed to the charter owner and the probe lane.

No closure of round 2 is undone by this verdict: F2-1, F2-2, F2-3, F2-4, F2-8, F2-9, F2-10, F2-11, F2-12 and F2-13 are fixed, and round 1 findings 5 and 16 are closed. The learner-facing prose is not the reason for this verdict; the scaffolding and the file's own accuracy about itself are. This verdict is a teaching-review disposition on the worked example only. It is not a technical check, not a source verdict, and not a release decision. It uses none of the other verdict labels.

---

## 13. Closing block

(a) This is expert judgement, NOT learner evidence. No learner read revision 3, no probe was administered, no response was recorded. Every learner-facing row in `04-TEST-MATRIX.md` section 4 stays `NOT_RUN`, gate `G1-1858-A2` stays `NOT_RUN`, `G1-1858-A3` stays `BLOCKED`, and this record closes no gate and moves no status.

(b) This record binds only to revision 3 at `work/factory/subarchitect-visual/deliverables/B-WORKED-EXAMPLE-1858.md`, SHA-256 `af6904772e3fd6b708c0b9a597b9860f24fd1baebd94cd9d9bbd28c56eda707a`, 29,214 bytes, as measured by me in Python before any judgement above was written. It is stale for any later byte at that path, and a one-character edit invalidates it. It says nothing about revision 1, revision 2, or the declared-but-never-written bytes of round 3 attempt 1.

(c) This is not a release approval and not a substitute for one. I did not author this artifact and did not edit it; I wrote exactly one file, this record. Any acceptance language, had it been issued here, would have been a teaching-review disposition only. The artifact remains `PROPOSED`.

(d) Independence is family-level only. The critic and the artifact share a model family, so this round inherits the earlier rounds' rulings, including on F2-5's qualifier and on the CFR-03 marking question, and is structurally slow to reopen them. No human independence was run.

SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN
