# P-06 Critic Record (Round 2): Beta Critic Re-review of the 1858 Teacher-Story Worked Example

Role: R-BETA, Beta Critic, Sub-Architect for Visual and Teaching Systems.
Review class: round 2 of the same delegated review of an artifact authored by a different task.
I did not author this artifact, I did not edit it, and I close no gate.

---

## 1. Round identification and measured identity

This is round 2 of the same review. The round 1 record is:
`work/factory/subarchitect-visual/records/P-06-CRITIC-1858-WORKED-EXAMPLE.md`
Round 1 bound to revision 1, SHA-256 `6307c8535b83de9d813f1c5372e0fc9c1d072eea759b3951c09e61f4459e700f`, 13628 bytes, and returned `CHANGES_REQUESTED` with 19 findings and 17 must-fix defects. That record is stale for revision 2. It proves nothing about the bytes reviewed here.

| Field | Value |
|---|---|
| Path reviewed | `work/factory/subarchitect-visual/deliverables/B-WORKED-EXAMPLE-1858.md` |
| Revision | revision 2, marked `REVISED_AFTER_P06_R1` |
| Byte count, measured by me | 21719 |
| SHA-256, measured by me | `e8566cc2fbd4e511b4733bb51277ef5647e70c870a1b33b76d1dd296319d177c` |
| Match against briefed expectations | MATCH, both bytes and hash |
| Lines | 152 |
| Dash scan run by me on these bytes | 0 U+2014, 0 U+2013; the artifact's own dash claim is true at this hash |

Measurement method: Python `open(path, "rb")`, `len(bytes)`, `hashlib.sha256(bytes).hexdigest()`. The hash proves local byte identity only, not publisher authenticity and not truth.

Standards read in full before the artifact was read as a learner: the round 1 record, `deliverables/B-TEACHER-STORY-TEMPLATE.md`, `03-TEACHING-CONTRACT.md`, `work/topics/history-1858/charter.yaml`, `work/topics/history-1858/evidence/evidence-packet.yaml` (all 18 units, all qualifiers, all limits, CFR-01 to CFR-03), `KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md` sections 5 and 10, `AGENTS.md` sections 1 to 3, and `04-TEST-MATRIX.md` section 4. `draft-r4.html` was not used as a standard and was not read for this review.

Strictness rule applied throughout: a repair counts only if the underlying learner harm is gone, not because the words changed.

---

## 2. Per-finding closure table, round 1 findings 1 to 19

| # | Status | Proof from revision 2 (exact quote) and reason |
|---|---|---|
| 1 | RESOLVED | "In 1858 the East India Company stopped governing India [H1858-E01]. It stopped governing, and nothing here says the Company ceased to exist as a body." The ID is present and the M3 surface limit now travels in the very next clause, not four sections later. |
| 2 | RESOLVED | "The harder question is which decisions actually moved and what machinery was built around the move, and that question is the charter's own, not a finding of this page." The promise clause is gone from the citation and the question is attributed to the charter, which is what round 1 prescribed. Note kept: the prose paraphrase of the charter question drops the "how much of the famous Proclamation was new machinery versus a promise" half; that half reappears in the Turn and in the pre-write block, where the puzzle is quoted verbatim (verified character-for-character against `charter.yaml`), so the harm is closed. |
| 3 | RESOLVED | "These accounts connect the administrative settlement to the crisis exposed by the revolt of 1857, rather than treating 1858 as an isolated institutional redesign [H1858-E02]." Now E02's own wording; "dropped into a quiet system" is absent from the prose and survives only inside the author-response table quoting round 1, where it is correctly labelled as a deleted phrase. |
| 4 | RESOLVED | "The textbooks call the old arrangement dual control, a description rather than a statutory term, and the change did not abolish every council or tier of administration [H1858-E06]." Both halves rest on E06's own qualifier and limit and now carry the ID. |
| 5 | PARTLY RESOLVED | "One textbook states this, its qualifier records that no particular statutory clause or salary provision is established, and the accounts do not date when this financing began [H1858-E14]." The missing citation (the named harm) is fixed, but two new-ish harms sit inside the fix: the boundary clause uses the source-silence form "the accounts do not date", which is exactly the pattern finding 11 forbade; and the qualifier is misquoted, since E04-level wording "the wording of the Secretary's own salary provision" became a blanket "no ... salary provision is established". See F2-5. |
| 6 | RESOLVED (with caveat) | "No second source in this packet repeats that account, and the conflict register CFR-03 blocks any learner statement about appointment, tenure, eligibility, or vacancy rules, because two opened pages of one textbook describe selection and tenure in different terms and neither page reconciles them. So the composition detail is reported here as a blocked detail, not as settled machinery." Round 1 prescribed either dropping the eight/seven detail or marking it as blocked under CFR-03; the author took the second prescribed option, and the block wording tracks CFR-03's own "blocks" line and statement. Caveat: CFR-03's `required_action` ("the primary Act before any composition or tenure detail is taught") is still not met at this revision because the Act is unopened and A1 is `BLOCKED`, and the page does not record that condition. See F2-13. |
| 7 | RESOLVED | "On Grover's account that designation is presented as customary rather than as a statutory title, so its legal status is not settled here [H1858-E07]." and "and this London body must not be confused with the Governor-General's council operating in India [H1858-E04]." Both parked qualifiers now travel in the prose, in the E07 block and the E04 sentence respectively. |
| 8 | RESOLVED | "The Secretary of State was assisted by a Council of India of fifteen, described as a London body assisting him, and this London body must not be confused with the Governor-General's council operating in India [H1858-E04]." plus the dedicated paragraph "Two bodies therefore share the word council and do different work in two different cities." The Indian council is introduced from E04's own wording before it is used, and nothing on the page counts "four bodies" anymore (verified string search: 0 hits). The paragraph introduces a new excess inside the fix; see F2-1. |
| 9 | RESOLVED | The placeholder is gone (string search: "INSERT THE INSTITUTIONAL MATRIX" 0 hits). The confusion point now carries the distinction in prose, and the figure need is quarantined in a labelled note: "PRODUCTION NOTE, NOT LEARNER COPY: the charter requires one static seven-row matrix at this point (`fig-1858-matrix`). No artifact exists at that form at any revision, so the prose above carries the distinction the figure was meant to carry." |
| 10 | RESOLVED | "The 1858 settlement transferred government from the Company to the Crown, which is what the accounts describe as the transfer of governing authority [H1858-E01]. The Act's parliamentary passage and the Proclamation's announcement are distinct events and distinct instruments [H1858-E09]." The split round 1 asked for is in place and E09 is no longer asked to carry a job assignment. The removal of the Act-to-transfer link created a new downstream hole; see F2-2. |
| 11 | RESOLVED (for the Turn sentence) | "The committed packet does not assert that the announcement created the Secretary of State or the Council of India." Correct packet-scoped form. A sibling source-silence form survives elsewhere, at the E14 sentence; that is carried as F2-5 rather than treated as a re-opening of this row. |
| 12 | RESOLVED | "What carried over is named rather than generalised: continuity of the Governor-General and of the civil and military services, on Grover's emphasis, while Banerjee-Dube locates the new authority in Crown and India Office institutions [H1858-E15]." and "Colonial rule did not end at the transfer [H1858-E01]." The uncited universal generalisation is gone, the continuities are the ones E15 names, the ID travels, and the M4-mirror guard is present: "it is not an assertion that the change was meaningless". |
| 13 | RESOLVED | "How far the London council's advice bound the Secretary of State is not settled by the committed packet, and this page therefore teaches no rule on it in either direction; a general advisory description cannot settle such a question [H1858-E04]." The spending-rule substance and the Section 41 label are out of the learner-flow prose (verified: "Section 41" appears only in the pre-write reminders, the map, and the method-only rejected-phrasing table, none of them learner copy at this file's own declaration). |
| 14 | RESOLVED | "the figure draws no such link" is gone from the prose (string search: 0 hits). The only figure references now sit in the labelled production note and the pre-write block, phrased as requirements: "so this demonstration supplies a prose substitute instead of a figure reference." |
| 15 | RESOLVED | "Then say one thing this page refuses to settle, and why the evidence cannot settle it." The boundary part exists and is answerable from the Boundary beat. One other retrieval part is defective in a new way; see F2-2. |
| 16 | PARTLY RESOLVED | "A learner is handed a later line that calls the Governor-General a Viceroy and is asked whether that proves a new office was created in India." The re-basing is exactly what round 1 prescribed, but the repair's two supporting moves fail: "a later label belongs to a later development outside this slice [H1858-E18]" cites E18 for content E18 does not carry and contradicts the page's own E07 sentence, and "ask whether a name can be back-dated to a settlement that did not use it" misdescribes the re-based item, since on this page the 1858 settlement did use the name. See F2-3 and F2-4. |
| 17 | RESOLVED (with residual) | The pre-write block is present with all fifteen template fields, "misconception_targets: M1 ... M5", and "probe_items_bound: T1 (targets M1 and M2), T6 (targets M3), T4 (targets M4), T5 (targets M5). Mapping status: MAPPED_NOT_ADMINISTERED." The M-ids and T-ids bind correctly against the charter, and the Turn names them: "That is misconception M1 and M2 in one sentence." Residual, non-blocking: the block compresses the misconception statements and drops "legally" from M3 ("M3 (the Company was dissolved in 1858)"), which is the word the misconception actually turns on. |
| 18 | RESOLVED (for prose) | "That sentence is E15, an inference drawn across two textbooks, recorded `UNVERIFIED` at this revision and not promoted here" and the map row "INFERENCE, status UNVERIFIED". The old header that implied a uniform evidence base is gone. Residual, non-blocking: the pre-write block still says "claim_ids_available: H1858-E01 to H1858-E18 (18 committed units)" with no flag that E15 is inference-only; the prose carries the status, which is where round 1's harm was. |
| 19 | RESOLVED | "Grover identifies Lord Canning as first Viceroy, and Spectrum associates the Allahabad announcement with Canning [H1858-E08]" E08's own first clause, with both source names attached. |

Summary: 15 RESOLVED, 2 PARTLY RESOLVED (5 and 16), of which two carry residuals recorded as new findings (6 and 17).

---

## 3. New findings against revision 2, numbered from F2-1

Types follow round 1, plus "new defect introduced by the repair".

### F2-1 (new defect introduced by the repair; wording beyond the cited claim)
**Quote:** "The Governor-General's council sits in India and is the body the Governor-General headed government with [H1858-E04]."
E04's claim_text asserts only that the London body "must not be confused with the Governor-General's council operating in India". It does not say that council is "the body the Governor-General headed government with". E07 says the Governor-General continued to head government in India and never mentions a council. The charter itself confirms the gap: its `uncovered_required_rows` entry for "Governor-General in Council" says "H1858-E07 supports continuity of the Governor-General. Council composition is not in any committed packet." The page's own next sentence contradicts the excess: "What the committed packet asserts about the second is the existence of the distinction; it does not assert who sat on it, how many members it had, or how they were appointed." The governing-relationship claim is precisely content the packet does not assert, yet it travels with a FACT citation, so a learner will state it as cited fact.
**Smallest correction:** "The Governor-General's council operated in India, and this is the body E04 warns must not be confused with the London council [H1858-E04]. The packet asserts its existence only."

### F2-2 (new defect introduced by the repair; retrieval part asks for an assignment the page never cites)
**Quote:** "Say which instrument transferred governing authority and which reported assurances [H1858-E09] [H1858-E10]."
Revision 2 nowhere states, with any citation, that an instrument performed the transfer. E01 attributes the transfer to "the 1858 settlement"; E09 only distinguishes events and instruments. The sentence that used to carry the assignment ("the settlement of government belongs to the Act") was correctly deleted under finding 10, but no replacement was added, so the literal answer to this retrieval part from the page is "the settlement", which is not an instrument, or "cannot tell from the page", which the contract scores as a page defect, not a learner failure. The map row doubles down: "Retrieval | four answerable parts, one of them the boundary | E03, E04, E09, E10, E07".
**Smallest correction:** either add one Turn sentence that keeps the assignment inside the packet, for example "The accounts attach the transfer to the settlement [H1858-E01] and keep the Act's passage and the Proclamation's announcement distinct [H1858-E09]; the committed packet does not cite an Act clause that names the instrument", and re-word the part accordingly; or re-word the part to "Say which two events and instruments Spectrum keeps distinct, and which of them the accounts report as carrying assurances".

### F2-3 (new defect introduced by the repair; wording beyond the cited claim, plus a wrong map note)
**Quote:** "and a later label belongs to a later development outside this slice [H1858-E18]"
E18's claim_text is about "subsequent council/legislative reforms", specifically "the separate Councils Act of 1861". It says nothing about labels or names, and its limit is "1861 is a pointer outside the bounded topic". The transfer item's label is "Viceroy", and the page has just taught, twice, that this designation belongs to 1858: "the new Viceroy designation expressed Crown representation" and "Grover identifies Lord Canning as first Viceroy". Citing E18 to push a later use of that label outside the slice therefore exceeds E18 and contradicts E07's own sentence. The map note on the same row, "no outside fact required", is wrong: after F2-4 the item's stated test depends on a later-label general rule that is neither in E18 nor in the charter's in-scope list, and the master's out_of_scope covers "The imperial title as an 1858 event", which is the framing the re-based item was supposed to abandon.
**Smallest correction:** answer the item with E07 alone ("a later line using the name 'Viceroy' does not prove a new office, because the page's E07 account says the designation expressed Crown representation rather than a separately staffed second office"), drop the E18 clause from the transfer answer, and correct the map row's claim ID to E07 only.

### F2-4 (new defect introduced by the repair; residual of the rejected old item)
**Quote:** "ask whether a name can be back-dated to a settlement that did not use it"
On this page the settlement did use the name: the Viceroy designation is taught as a 1858 designation. The clause reads as a fossil of the old imperial-title item that finding 16 required removing, and it teaches a discriminating test that fails on the page's own example. A learner applying it to the re-based item would conclude "the settlement did not use the name Viceroy", contradicting E07 and E08.
**Smallest correction:** replace with the test the page actually carries: "ask whether the later line names a new office, an instrument, or only a designation, and ask what the 1858 account says that designation did".

### F2-5 (boundary wording reverted to source silence, plus qualifier misquote; carried from PARTLY RESOLVED finding 5)
**Quote:** "the accounts do not date when this financing began [H1858-E14]"
This is the "the sources are silent" form the contract's Boundary class forbids; the correct form is packet-scoped. It also attributes to "the accounts" at large what the packet can only say about itself, under a coverage rule of `PARTIAL_TOPIC_SELECTION` and `page_census: NONE`. In the same sentence: "its qualifier records that no particular statutory clause or salary provision is established" misstates E14's qualifier, which reads "Does not establish a particular statutory clause or the wording of the Secretary's own salary provision."
**Smallest correction:** "One textbook states this; its qualifier records that no particular statutory clause or the wording of the Secretary's own salary provision is established; and the committed packet does not date when this financing began [H1858-E14]."

### F2-6 (pre-write block fidelity: reminders paraphrased while the block claims verbatim application)
**Quotes:** `out_of_scope_reminders: "Section 41 financial concurrence or veto; exact Act or Proclamation wording; council tenure; imperial title as an 1858 event; Company legal dissolution; self-government or enforceable rights; the 1861 Councils Act as 1858 content; a documentary Allahabad scene"` and `may_not_claim: "charter out_of_scope list, applied verbatim"`
The template's field comment requires "copied from the charter, not paraphrased". These eight reminders compress the charter's twelve `out_of_scope` items and silently drop: "The Proclamation's exact text or a complete list of its exceptions" (only the wording half survives), "Whole-book coverage or an exhaustive source census", "Third-party coaching channels, exam compilations or model memory as authority", and "Council appointment ... and eligibility as settled statutory fact" (only "council tenure" survives). Meanwhile `may_not_claim` asserts the list was "applied verbatim", which is false on the block's own face. The dropped items are guards, not decoration: the coaching-channel rule is AGENTS.md section 1, and the exceptions-list item interacts with F2-12. Also, `visual_needed_at_point: "after the mechanism beat, where two same-named councils in two cities must be told apart"` is not "the exact sentence" as the template comment requires.
**Smallest correction:** copy the twelve charter items verbatim into `out_of_scope_reminders`, or change `may_not_claim` to say "compressed list; the charter text governs", and quote the exact prose sentence in `visual_needed_at_point`.

### F2-7 (artifact self-description contradicts its own response table)
**Quote:** "Findings 1, 3, and 7 were accepted and corrected; the corrections are visible in the prose."
Two sentences earlier the same header says "Revision 2 addresses findings 1 to 19", and the response table at the foot records "Accepted" for all 19. A downstream writer choosing what to re-verify from the header alone would believe twelve findings were contested. This is a new defect introduced by the repair pass, in the status layer that the factory relies on.
**Smallest correction:** change the sentence to "All 19 findings were accepted; the corrections are visible in the prose and in the response table."

### F2-8 (uncited load-bearing characterization; carried forward in new form)
**Quote:** "The crisis itself was violent and uneven."
This sentence carries two factual characterizations with no claim ID. "Violent" is fair to E16's reconquest and coercion. "Uneven" is not in E16; it echoes E17's claim_text, where "uneven" describes the surviving records and pictures, not the crisis. As written, the sentence applies an E17 word to the E16 subject and cites neither.
**Smallest correction:** delete "and uneven", or write "The accounts describe a violent and slow reconquest [H1858-E16]" and leave "uneven" to the Boundary beat where it belongs.

### F2-9 (qualifier hardened by dropping one word)
**Quote:** "A painting of a proclamation ceremony is not documentary proof of the event it shows."
E17's qualifier reads: "A visual of a proclamation ceremony is not automatically documentary evidence of the exact event." Dropping "automatically" converts a limit on automatic inference into a flat denial; the packet supports the first, not the second. Round 1 praised this closing line; the hardening predates revision 2 in substance, but it is now the page's only unqualified version of it.
**Smallest correction:** restore "automatically", or scope it: "the committed packet does not treat a painting of a proclamation ceremony as documentary proof of the event it shows".

### F2-10 (assertion hardened where a prohibition was required)
**Quote:** "the office is not dated to November 1858"
E08's qualifier is a prohibition on inference ("No inference that Canning first became Governor-General in November 1858"). The sentence states a negative as fact about the office rather than as a page rule. It is borderline method because the preceding clause says "no appointment date is inferred from either statement", but the standalone reading teaches a universal the packet does not carry.
**Smallest correction:** "and nothing here dates the office to November 1858".

### F2-11 (single-source label absent where the claim is re-used)
**Quote:** "The Act's parliamentary passage and the Proclamation's announcement are distinct events and distinct instruments [H1858-E09]."
E09 is `single_source: true`, with the qualifier "Only one source in this pack supplies both dates." The Case beat carries the attribution ("Spectrum places ...", "Both dates are one textbook's attribution"), but the Turn block re-cites E09 without Spectrum and without the single-source label, and template rule 3 keeps qualifiers in the same sentence or block.
**Smallest correction:** "Spectrum's two dates, and the distinctness they carry, remain one textbook's account [H1858-E09]."

### F2-12 (E13 exception-scope qualifier does not travel in prose)
**Quote:** "Grover describes an amnesty excluding persons convicted of directly participating in the murder of British subjects [H1858-E13]."
Within E13's claim_text, but E13's limit "The exact legal scope and wording of the exception are not established" and the charter's out_of_scope "a complete list of its exceptions" leave room for a learner to read one reported exception as the whole list. The qualifier sits only in the map row "complete exception list not established".
**Smallest correction:** add "; the packet does not establish the complete list of exceptions" to the sentence.

### F2-13 (CFR-03's required action recorded as satisfied in effect but not in fact)
**Quote:** "So the composition detail is reported here as a blocked detail, not as settled machinery."
CFR-03's `required_action` is "Auditor 1 opens GROVER PDF 230 and 233 together and the primary Act before any composition or tenure detail is taught." The two pages are opened; the primary Act is not, and A1 is `BLOCKED`. The prose never states that the second half of the required action is outstanding, so a downstream writer can read "reported as a blocked detail" as the register's condition being fully handled. Non-blocking for this method file, must be carried before any chapter rendering.
**Smallest correction:** one clause: "the register's required opening of the primary Act is not yet done, so even the marked detail may not be taught in chapter copy until A1 advances."

Count: 13 new findings. Seven are must-fix (F2-1 to F2-7); six are recommended in the same pass (F2-8 to F2-13).

---

## 4. Sentence-by-sentence wording-beyond-claim re-check of the map

Method: every map row located in the prose, compared against the cited unit's `claim_text`, qualifiers, and `limits` in `evidence-packet.yaml` at `POST_AUDIT_AUD1-H1858-R1`.

| Map row | Result | Note |
|---|---|---|
| Puzzle, E01 | WITHIN VIA QUALIFIER | "stopped governing" supported by "transferred government"; the "not ceased to exist" limit is charter-sourced and page-scoped ("nothing here says"), correctly labelled. |
| Puzzle, charter learner_puzzle, METHOD | WITHIN | Puzzle quoted verbatim (character-verified); prose paraphrase subset noted under finding 2. |
| Stakes, E02 | WITHIN | Now claim_text verbatim. |
| Stakes, E16 | WITHIN, plus adjacent uncited sentence | "across" for "in" the plain is synonym-level; the preceding "The crisis itself was violent and uneven." cites nothing (F2-8). |
| Case, E01 | WITHIN | Claim_text verbatim; the old "Parliament's Act" excess is gone. |
| Case, E09 | WITHIN | "and treats these as" attributes the distinctness to Spectrum, conservative; single-source limit travels in the next sentence. |
| Case, E03 | WITHIN | "with responsibility to Parliament described by Spectrum" retained. |
| Mechanism, E06 first | WITHIN | |
| Mechanism, E06 second | WITHIN VIA QUALIFIER | Negation half is E06's qualifier; "description rather than a statutory term" is E06's limit. |
| Mechanism, E04 first | WITHIN | Second sentence of E04's claim_text now in prose. |
| Mechanism, E05 | WITHIN VIA QUALIFIER | Claim_text verbatim; single-source line and CFR-03 block wording track the packet and register; caveats F2-13 and finding 6 note. |
| Mechanism, E07 first | WITHIN | Claim_text near-verbatim. |
| Mechanism, E07 second | WITHIN VIA QUALIFIER | "On Grover's account" matches the qualifier's own attribution. |
| Mechanism, E08 | WITHIN VIA QUALIFIER | Claim_text verbatim; note F2-10 on "the office is not dated to November 1858". |
| Mechanism, E04 two-councils row | BEYOND | See quote pair below (F2-1). |
| Mechanism, E14 first | WITHIN | |
| Mechanism, E14 second | BEYOND | Two clauses: source-silence and qualifier misquote (F2-5); quoted below. |
| Turn, E01 | WITHIN | |
| Turn, E09 | WITHIN | Label stale on the row: "assignment of jobs rests on E01 and E10 to E13" describes the deleted revision-1 sentence, not any current prose sentence; harmless but confusing. F2-11 applies to the prose. |
| Turn, packet-scoped boundary row | WITHIN | Correct BOUNDARY form. |
| Turn, METHOD assurance row | WITHIN | Restates charter prohibited_inference, attributed as method, no ID asked for. |
| Turn, E10 | WITHIN | Claim_text near-verbatim. |
| Turn, E11 | WITHIN | "Spectrum reports" retained. |
| Turn, E12 | WITHIN VIA QUALIFIER | First half verbatim; Grover's later-restriction half omitted, and the map declares it ("later restrictions are a later period"); promise-vs-practice limit is covered by the method sentence. |
| Turn, E13 | WITHIN VIA QUALIFIER (thin) | Claim_text verbatim; exception-scope limit does not travel in prose (F2-12). |
| Consequence, E03 | WITHIN VIA QUALIFIER | Qualifier quoted nearly verbatim. |
| Consequence, E15 | WITHIN | Inference sentence plus explicit UNVERIFIED status; label form matches template rule 9. |
| Consequence, E01 | WITHIN | |
| Consequence, E18 | WITHIN | "retrospective bundle" tracks E18's own title "Avoid retrospective reform bundles". |
| Boundary, E04 plus charter row | WITHIN VIA QUALIFIER | E04's qualifier and limits cover it; charter attribution declared. |
| Boundary, exact wording row | WITHIN | Charter-sourced, labelled. |
| Boundary, E01 plus E03 charter-limits row | WITHIN VIA QUALIFIER | Self-labelled "charter limits", so the E01/E03 citations read as nearest accounts; E01's limit does say the legal form cannot be established. |
| Boundary, E17 | WITHIN VIA QUALIFIER (hardening note) | Main clause verbatim; the closing painting line drops "automatically" (F2-9). |
| Retrieval, METHOD row | BEYOND | The row asserts four answerable parts; part two's first half is not answerable with citation from the page (F2-2); quoted below. |
| Transfer, METHOD row | MAP NOTE WRONG, plus BEYOND prose | Note "no outside fact required" is wrong given F2-3 and F2-4; the E18 clause quoted below. |

### BEYOND and wrong-note rows, both wordings quoted

**Mechanism, E04 two-councils.**
Packet E04: "The Secretary of State was assisted by a Council of India of fifteen. This London body must not be confused with the Governor-General's council operating in India."
Artifact: "The Governor-General's council sits in India and is the body the Governor-General headed government with [H1858-E04]."
Excess: "is the body the Governor-General headed government with" appears in no claim; E07 heads the Governor-General's office only.

**Mechanism, E14 second sentence.**
Packet E14 qualifier: "Does not establish a particular statutory clause or the wording of the Secretary's own salary provision."
Artifact: "One textbook states this, its qualifier records that no particular statutory clause or salary provision is established, and the accounts do not date when this financing began [H1858-E14]."
Excess: the qualifier is rewritten broader than the packet's own words, and "the accounts do not date" is a silence claim about the accounts, not a packet-scoped boundary.

**Retrieval part two.**
Packet: E01 attributes the transfer to "the 1858 settlement"; E09 states "These are distinct events and instruments" and dates them.
Artifact: "Say which instrument transferred governing authority and which reported assurances [H1858-E09] [H1858-E10]."
Excess: the retrieval demands an instrument-to-transfer assignment that neither cited claim makes and that revision 2 never states anywhere.

**Transfer row.**
Packet E18: "The settlement of 1858 must be distinguished from subsequent council/legislative reforms: Banerjee-Dube's discussion moves from the new London structure into the separate Councils Act of 1861."
Artifact: "the page carries the relation needed to answer: the designation expressed Crown representation rather than a separately staffed second office [H1858-E07], and a later label belongs to a later development outside this slice [H1858-E18]." Map note: "no outside fact required".
Excess and wrong note: E18 carries no rule about labels, and the item's second stated test ("ask whether a name can be back-dated to a settlement that did not use it") is a fact-pattern the page never establishes, since the page teaches the designation as 1858's.

**Round 1's map-note defect (E14 salary limit "comes from the charter, not from E14") is fixed:** the current row reads "no statutory clause established; start not dated", which is E14's own qualifier territory.

---

## 5. Forbidden-implication scan, revision 2

| # | Question | Answer | Quoted evidence |
|---|---|---|---|
| 1 | Implies a Section 41 financial rule in learner-flow prose | **No.** | "this page therefore teaches no rule on it in either direction". "Section 41" occurs only in the pre-write reminders (charter copy), the map, and the method-only rejected-phrasing table. Residual note: the rejected table still quotes the rule's wording ("Section 41 required the council's concurrence on financial matters") while its own cell asserts "the rule's substance is not put in front of the learner"; safe while the file stays method-only, unsafe if the table is ever rendered. |
| 2 | Merges the London council with the Indian council | **No.** | "Two bodies therefore share the word council and do different work in two different cities." No sentence treats them as one. Proximity note: the F2-1 sentence grants the Indian council a relationship the packet does not assert, which is over-specification, not merging. |
| 3 | Dates the Viceroy designation | **No**, with surviving proximity defect. | "no appointment date is inferred from either statement"; the defect is the hardening "the office is not dated to November 1858" (F2-10), which asserts rather than refuses. |
| 4 | Presents an imperial title as an 1858 event | **No.** | The transfer item is re-based off titles: "No fact outside this page is required, and the title question stays where the evidence leaves it." But see F2-3 and F2-4: the repair re-imports a "later label" generalization that belongs to the excluded framing. |
| 5 | Says the Company was legally dissolved in 1858 | **No.** | "It stopped governing, and nothing here says the Company ceased to exist as a body." Round 1's opening-line proximity risk is closed. |
| 6 | Claims self-government, representative control, or enforceable rights | **No.** | "responsibility to British institutions did not mean representative control by Indians [H1858-E03]" and "a reported assurance is not a mechanism and not an implementation". |
| 7 | Treats the Councils Act 1861 as 1858 content | **No.** | "The council reforms of 1861 come later and belong to a separate development, not to this settlement [H1858-E18]". |
| 8 | Quotes the Act or the Proclamation | **No.** | "The exact words of the Act and of the Proclamation are outside this evidence, which is why nothing here is quoted." The only quoted strings in the file are rejected phrasings and the charter puzzle. |
| 9 | Presents an unexecuted learner test as passed | **No.** | "Producer note: the author of this revision cannot accept it. A round-two critic review is required, and gate `G1-1858-A2` stays `NOT_RUN` until a non-author administers a real probe." All eight self-check rows remain `NOT_RUN`, `PROPOSED`, or `BLOCKED`. |
| 10 | Places a later-period fact inside the slice | **No.** | Later material is labelled in every instance: 1861 as "outside this slice", E12's recruitment half omitted and declared, the transfer case set in "a later line". |

Scan result: no forbidden implication on any of the ten items. Surviving proximity defects recorded: the rejected-table rule quote (item 1), the F2-10 dating assertion wording (item 3), and the F2-3/F2-4 label generalization (item 4).

---

## 6. Eight-beat judgement, revision 2, with deltas

| Beat | State | Evidence and delta vs round 1 |
|---|---|---|
| 1 Puzzle | **present** | "In 1858 the East India Company stopped governing India [H1858-E01]. It stopped governing, and nothing here says the Company ceased to exist as a body." Improved: cited, self-limiting, the charter question named as the charter's. |
| 2 Stakes | **present** (was weak) | "The connection matters downstream: read 1858 as a tidy plan and the machinery looks like the whole story, whereas the accounts present it as a response." The missing "if this is wrong, then ..." work is now done, and the contradiction with the E16 sentence is gone. |
| 3 Concrete case | **present** (unchanged verdict, cleaner) | "Take one document and one office." plus the E03 office sentence and both attributed dates; the "Parliament's" excess is gone. |
| 4 Mechanism | **present** (was present but destabilized; now carries the distinction) | "Two bodies therefore share the word council and do different work in two different cities." Improved by finding 7, 8 fixes. New internal blemish: the F2-1 excess sentence and F2-5. |
| 5 Turn | **present** (was weak) | "That is misconception M1 and M2 in one sentence, and it fails on two separate grounds." M-ids bound in prose, correction clauses correctly split and cited. Residual: the reusable test is now half-missing because of the F2-2 hole, and E09's single-source label is absent (F2-11). |
| 6 Consequence | **present** (was weak) | "What carried over is named rather than generalised: continuity of the Governor-General and of the civil and military services, on Grover's emphasis ... [H1858-E15]" plus the UNVERIFIED self-label and the M4 guard. Clear improvement. |
| 7 Boundary | **present** (was present but defective; now clean) | "this page therefore teaches no rule on it in either direction"; "the open item is a source gap, not a mystery." The figure reference is out of the flow. |
| 8 Retrieval | **present, with one defective part** (was weak) | "Then say one thing this page refuses to settle, and why the evidence cannot settle it." Improved by the boundary part; worsened in one respect: part two asks for an uncarried assignment (F2-2), which round 1's prompt did not. |

Transfer, outside the eight beats: **present in form, still defective in content** (was defective in content under finding 16; the re-base is right, but F2-3 and F2-4 mean the answer the item promises is not fully carried).

---

## 7. My reading experience as a first-time learner

What now reads cleanly, sentence by sentence: the opening pair ("stopped governing ... nothing here says the Company ceased to exist") needed no re-reading; the E02 sentence carried me through the Stakes beat without the round 1 contradiction; the two-councils paragraph is the place where I could finally count the bodies, and I no longer had to; "Grover identifies Lord Canning as first Viceroy, and Spectrum associates the Allahabad announcement with Canning" told me exactly who says what; the Consequence beat's self-labeling ("That sentence is E15, an inference drawn across two textbooks, recorded UNVERIFIED at this revision") read as a teacher thinking aloud; and "A painting of a proclamation ceremony is not documentary proof of the event it shows" still worked, though see F2-9.

Where I stalled:
1. **"and is the body the Governor-General headed government with"**: I accepted it, then hit the next sentence's disclaimer that the packet "does not assert who sat on it, how many members it had, or how they were appointed", and had to re-read to decide which was the fact. A learner will not arbitrate that; they will keep the first sentence.
2. **"Say which instrument transferred governing authority"**: I looked back through the page for the sentence that says the Act transferred the government, and found none. I could guess "the Act", but guessing from juxtaposition is not retrieval, and the page never tells me the guess is cited.
3. **"a later label belongs to a later development outside this slice [H1858-E18]"**: I re-read the Mechanism beat because I thought I had missed where the page said the Viceroy label was later, but the page had said twice that the designation is 1858's. The transfer item then told me to ask whether the name was "back-dated to a settlement that did not use it", which the page's own story says used it. This is where I stopped reading as a learner.
4. **"The crisis itself was violent and uneven."**: two words, no source visible, then the NCERT sentence justified "violent" but not "uneven".
5. **"the accounts do not date when this financing began"**: I did not know which accounts I was being told about, which is the round 1 stall rebuilt in a smaller place.
6. **The header line "Findings 1, 3, and 7 were accepted and corrected"**: as a reader of the file's status layer I re-read the response table twice to check whether twelve findings had been rejected.

---

## 8. Verdict

**CHANGES_REQUESTED**

Must-fix for a round-three review of this artifact only:

1. F2-1: the E04-cited sentence asserts a governing relationship for the Governor-General's council that no committed claim carries, contradicting the page's own packet-scope disclaimer.
2. F2-2: retrieval part two demands an instrument-to-transfer assignment that revision 2 no longer states or cites anywhere on the page.
3. F2-3: the transfer answer cites E18 for a "later label" rule E18 does not carry, contradicts the page's own E07 sentence, and the map note "no outside fact required" is wrong as written.
4. F2-4: the transfer test "back-dated to a settlement that did not use it" fails on the re-based item and is a residual of the rejected old framing.
5. F2-5: the E14 sentence reverts to the source-silence boundary form and misquotes its own claim's qualifier.
6. F2-6: the pre-write block's out_of_scope reminders are paraphrased and truncated while `may_not_claim` declares the list "applied verbatim"; `visual_needed_at_point` is not the exact sentence.
7. F2-7: the header contradicts the response table on which findings were accepted.

Recommended in the same pass, not blocking on their own: F2-8 through F2-13.

This verdict is a teaching-review verdict on the worked example only. It is not a technical check, not a source verdict, and not a release decision.

---

## 9. Mandatory closing block

(a) This reading is expert judgement and is NOT learner evidence. No learner read this revision, no probe was administered, and no response was recorded. Every learner-facing test in `04-TEST-MATRIX.md` section 4 remains `NOT_RUN` (T-LP4, T-LP6, T-LP7, T-LP8 and the rest, verified against that file), and gate `G1-1858-A2` remains `NOT_RUN`.

(b) This record binds only to revision 2, `work/factory/subarchitect-visual/deliverables/B-WORKED-EXAMPLE-1858.md`, SHA-256 `e8566cc2fbd4e511b4733bb51277ef5647e70c870a1b33b76d1dd296319d177c`, 21719 bytes, as measured by me before any judgement above was written. It is stale for any later byte, and it is not evidence about revision 1 beyond what the round 1 record already stated; that round 1 record is itself stale for revision 2. A one-character edit invalidates this record.

(c) This is not a release approval. The reviewer did not author the artifact and did not edit it. Any acceptance language in this record, had it been issued, would be a teaching-review disposition only, and none is issued. `PROPOSED`, `NOT_RUN`, and `BLOCKED` statuses remain exactly as found. This record closes no gate.

SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN.