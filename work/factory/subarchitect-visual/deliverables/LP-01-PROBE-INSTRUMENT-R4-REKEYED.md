# LP-01: Learner Probe Instrument, R4 Re-keyed (R2 repair)

Status: PROPOSED, NOT FROZEN, NOT ADMINISTERED, NO LEARNER TESTED, HUMAN INDEPENDENCE NOT_RUN

Lane: Sub-Architect for Visual and Teaching, learner-probe design (R-PROBE).
Topic: `history-1858`. Charter: `G1-1858`. Gate: `G1-1858-A2`.
Evidence revision: `POST_AUDIT_AUD1-H1858-R1`, 18 committed units, authority ceiling TEXTBOOK.
Frozen page under test: `work/topics/history-1858/content/draft-r4.html`, 53,257 bytes, SHA-256 `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`.
Evidence packet bound by bytes: `work/topics/history-1858/evidence/evidence-packet.yaml`, 42,871 bytes, SHA-256 `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183`.
Claim map bound by bytes: `work/topics/history-1858/content/draft-r4-claims.yaml`, 25,399 bytes, SHA-256 `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`.
Charter bound by bytes: `work/topics/history-1858/charter.yaml`, 16,934 bytes, SHA-256 `85ed86bb885f27c08fbf1e97fdc6e50e8e67f80eea4f2f14a9754e8c164df713`.
Basis: `PILOT-GATE-REVIEW-2026-11-18.md` section "A2 probe key defects"; `03-TEACHING-CONTRACT.md` sections 5 and 6; `B-TEACHER-STORY-TEMPLATE.md` sections 4 to 6; `decisions/DR-1858-001-AUTHORITY-AND-DEVIATIONS.md` D8 and D9; and the repair specification in `records/P-07-PROBE-ANSWERABILITY-R2.md` item 10.

This document designs an instrument. It administers nothing, records no learner response, and closes no gate. Every learner-result cell reads NOT_RUN. No learner exists in this file and none was invented. The author of this instrument and the reviewer who audited round 1 belong to the same model family, so review independence is nominal only; human independence is NOT_RUN. This file is a design artifact, not evidence of learning.

## 1. What this instrument is allowed to require

An item may require only what a learner who read the 1858 page once can answer: the 18 committed claim units, the page's own statements and limits, and the charter depth boundary. The instrument may not require any of the following, in a prompt, in a scoring band, or in a reason:

| Forbidden demand | Reason | Reference |
|---|---|---|
| A financial-concurrence or veto rule, in either direction | The clause is not established; a general advisory description cannot settle it | H1858-G03, charter `out_of_scope`, `prohibited_inference` |
| Exact Act or Proclamation wording, section numbers, or commencement provision | No primary Act or Proclamation is opened | H1858-G01, H1858-G02 |
| Council tenure, eligibility, or vacancy rules | One secondary selection account, unreconciled with another page | H1858-G04, CFR-03 |
| Any date for the imperial title, including the later royal-title statute or its later proclamation year as required content | The page does not date the title and no later date may be required | DR-1858-001 D9, charter `out_of_scope` |
| A Company dissolution date, a winding-up statute, or a corporate afterlife | The page does not assert legal dissolution or continued trading | charter `out_of_scope`, section 3 prohibitions in DR-1858-001 |
| The 1861 council reform as 1858 content, or its provisions | Kept as a later pointer only | H1858-E18, charter `out_of_scope` |
| A competitive examination route, its location, or a court outcome | Not in the page or the committed packet | H1858-G02, charter `out_of_scope` |
| A documentary Allahabad scene or an authenticated ceremony image | No documented setting exists | charter `scene_decision`, H1858-E17 |

One boundary form is settled and used everywhere in this instrument, in prompts, bands, reasons and notes: "neither the page nor the committed packet asserts" for a positive silence, and "neither the page nor the committed packet establishes" for an unestablished detail. No other silence form is used. The form scopes the absence to the page and the packet, never to the sources as a whole, and it never turns an unasserted comparison into a claim that no change occurred. The deictic form "not established here" is not used, because a captured transcript has no "here".

Forbidden content is named in this file only by its category, never by its token. The financial clause is called the financial-concurrence clause, the later royal statute is called the later royal-title statute, and no enactment year is printed. This keeps the per-item blocks free of the tokens a learner must never see, so a sealing failure cannot leak them.

Items that would need a forbidden fact are not administered; no item in this key needs one after re-basing.

## 2. Items T1 to T8

Common fields for every item: disposition LEARNER_PROBE unless stated; `administrable_at_r4` yes or no; status NOT_RUN. An item is scored in three bands.

### 2.1 Page-defect code `PD`, restricted

`PD` is a page-defect finding, not a band, and it is restricted to one shape. `PD` is recorded only when the learner's whole answer to the item is that neither the page nor the committed packet asserts the thing asked for, with no mechanism, no relation and no boundary-plus-mechanism combination attempted. In that single case the item has failed to ask an answerable question, so the finding is a page defect and not a learner result.

`PD` is never recorded for:

1. A response that states the boundary and also gives the mechanism. That response is banded normally at Band 3, 2 or 1 on its mechanism content, and the boundary sentence is read as one of the required Band 3 elements.
2. A response that contains any band-eligible mechanism statement, however partial.
3. A response that names a targeted misconception. That response always takes a band and always writes an M-row under 2.2, never `PD`.

Consequence for the bands that require a boundary half: Band 3 of T1, T2, T3, T5, T6 and T7 asks for a mechanism plus a boundary. Those two halves are one answer, so such an answer is banded and is never diverted to `PD`. The `PD` restriction here supersedes any reading in which "the page does not say" could swallow a correct Band 3 response.

### 2.2 Band roll-up and the misconception record

Bands are ordinal and analytic, not additive and not a score.

1. Band 3 requires every element listed for that item, including the boundary element, in the learner's own words.
2. Band 2 requires the item's stated partial set: at least two of the item's corrections, or one direction of a two-direction item. Band 2 is not a fraction of Band 3 and it is not credit toward misconception correction.
3. Band 1 covers a repeated misconception, a listed error, or an answer that supplies no correct correction.
4. An item result is one band per scorer, with any disagreement recorded. There is no averaged band and no numeric total.
5. Across items, an outcome is treated as evidenced only when its designated item reaches Band 3. Band 2 on that item evidences no outcome. This is a design rule for future scoring; it is not a result now.
6. A misconception M is treated as corrected only when the bound item reaches Band 3 and the same response writes no M-row for that M.

The misconception record is separate from the band, and it is written whatever band the answer earns. Any response that repeats a targeted misconception writes an M-row for gate A2, even when the answer also earns Band 2. The M-row carries the misconception ID, the item ID, the band earned, and the learner's verbatim phrase that repeats the misconception. Gate A2 needs these rows, because Band 2 credit that silently absorbs a misconception leaves the misconception uncounted.

Items where Band 2 can carry a repeated misconception, and the M-rows they must write:

| Item | Band 2 shape | M-row required |
|---|---|---|
| T1 | names the settlement as the source of the offices but leaves the councils merged, or separates the councils but credits the Proclamation with the offices | M1 and M2 respectively, written even at Band 2 |
| T4 | separates promise from practice but implies an enforceable right, or treats a reported assurance as delivered machinery | M4, written even at Band 2 |
| T5 | rejects the 1858 origin but merges the imperial title with the Viceroy designation, or places the 1861 reform inside 1858 | M5 family, written even at Band 2 |
| T6 | gets the transfer right but infers a legal dissolution or a surviving commercial role | M3, written even at Band 2 |

Each item repeats its own M-row obligation in its `Misconception row` field, so a scorer cannot score an item without meeting the rule.

### T1. Missing statute

| Field | Content |
|---|---|
| Prompt | A study chart says: "In 1858 the Queen's Proclamation created the Secretary of State for India and the Council of India in London, and that Council was the Governor-General's council in India." Using only the 1858 page, correct the chart. Say which instrument the page associates with the new London offices, say what the page says the Proclamation did, and say which council is which. |
| Serves | O1, O2 |
| Targets | M1, M2 |
| Allowed claim IDs | H1858-E01, H1858-E03, H1858-E04, H1858-E06, H1858-E09 |
| Band 3 (secure) | Attributes the London offices to the parliamentary settlement described on the page, describes the Proclamation as an announcement of assurances, and separates the London Council of India from the Governor-General's council in India. Adds that neither the page nor the committed packet asserts that the announcement created the offices. |
| Band 2 (partial) | Gets two of the three corrections, for example names the settlement as the source of the offices but leaves the two councils merged, or separates the councils but still credits the Proclamation with the offices. |
| Band 1 (not yet) | Repeats the chart, says the Proclamation created the London offices, or treats the London Council and the Indian council as one body. |
| Misconception row | The Band 2 shapes repeat M1 and M2, so each writes its M-row under 2.2 even at Band 2. Band 1 writes the same rows. |
| Boundary clause | The learner may not be asked for an Act section, the Act's words, the Proclamation's words, or Council tenure. Reason: H1858-G01, H1858-G02, H1858-G04, and charter `out_of_scope` on clause-level wording. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. Every required element is stated on the page in the sections "What changed in London" and "Two instruments, two jobs". |
| Status | NOT_RUN |

### T2. Reversed order

| Field | Content |
|---|---|
| Prompt | A classmate writes: "The Proclamation was read at Allahabad on 1 November 1858, and that is the moment India passed to the Crown." Mark what is right and what is wrong. Then state what the page says about the two dates and about what each instrument did, and say how far those dates can be relied on. |
| Serves | O2 |
| Targets | None in the charter list. The item tests the instrument and sequence relation, not a listed misconception. |
| Allowed claim IDs | H1858-E01, H1858-E09 |
| Band 3 (secure) | Treats the two reported dates as distinct events, attributes the transfer to the parliamentary settlement rather than to the reading, and states that both dates come from one secondary textbook and are not confirmed against an official record. |
| Band 2 (partial) | Restores the order but omits the source limit, or gives the source limit but still treats the announcement as the transfer. |
| Band 1 (not yet) | Fuses the two events, dates the transfer to the reading, or presents either date as officially confirmed. |
| Misconception row | No targeted misconception is bound to this item, so no M-row is written. The Band 1 fusion shape is recorded as an observation for the M1 proposal in section 9. |
| Boundary clause | The learner may not be asked for an Act commencement provision, the legal date the transfer took effect, or official confirmation of either date. Reason: H1858-G01 and H1858-G02; the page states only textbook-attributed dates. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. The page carries both dates, the instrument distinction, and the source limit in "Two instruments, two jobs". |
| Status | NOT_RUN |

### T3. Council limits (re-based from "Overruled council")

| Field | Content |
|---|---|
| Prompt | A revision note says: "The Council of India in London had fifteen members, so we know exactly how members were chosen and how long they served, and we know it could block the Secretary of State's spending of Indian revenue." Using only the page, say which part of that note is supported, which parts are not, and what the page does say about the Council's size, its selection, and money connected with the India Office. |
| Serves | O1 |
| Targets | None in the charter list. The item tests the council boundary and the composition qualifier. |
| Allowed claim IDs | H1858-E04, H1858-E05, H1858-E14 |
| Band 3 (secure) | Treats the size as a textbook description, marks the eight and seven selection account as one textbook's statement with no second source in the packet, says that neither the page nor the committed packet establishes tenure and vacancy detail, and refuses a financial rule while noting that India Office salaries, pensions and establishment charges came from Indian revenues as one textbook states. |
| Band 2 (partial) | Gets two of the three corrections, or says the details are unknown without naming what the page does assert. |
| Band 1 (not yet) | States a concurrence or veto rule, states that the Council had no financial power or that the Secretary of State could act alone in every matter, states a tenure or eligibility rule, or presents fifteen as a statutory figure. |
| Misconception row | No targeted misconception is bound to this item, so no M-row is written. The two financial directions in Band 1 are the H1858-G03 `blocks` pair and are recorded as a boundary observation, not as an M-row. |
| Boundary clause | The learner may not be asked for the financial-concurrence clause, a concurrence or veto rule in either direction, Council tenure, eligibility, vacancy rules, or a full composition. Reason: H1858-G03 `blocks`, H1858-G04, CFR-03, charter `out_of_scope`, and DR-1858-001 section 3. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. The page states the textbook description of fifteen, the single-secondary selection account, the absence of tenure detail, and the financial limit. |
| Status | NOT_RUN |

### T4. 1860 petition, with assurance against mechanism

| Field | Content |
|---|---|
| Prompt | In 1860 a candidate is passed over for a post. He writes that the Proclamation promised service without racial or religious exclusion, and he asks a court to order his appointment. Using only the page, separate four things: what was announced, what kind of statement it was, what the page says about whether it was delivered, and whether the page gives him an enforcement route. For the kind of statement, take two of the reported statements on the page and say for each whether it is an assurance or machinery that delivers it, and why. |
| Serves | O3 |
| Targets | M4 |
| Allowed claim IDs | H1858-E10, H1858-E11, H1858-E12, H1858-E13, H1858-E18 |
| Band 3 (secure) | Treats the service statement as a reported assurance, classifies two of the reported statements as assurances rather than machinery and gives the reason, naming the textbook and its limit, states that neither the page nor the committed packet records implementation or an enforceable right, states that neither supplies an enforcement route, and keeps the later recruitment restriction in its later period rather than redating it to 1858. |
| Band 2 (partial) | Separates promise from practice but implies an enforceable right, or implies that the page supplies some route he could use, or classifies a statement without naming the secondary source or its limit. |
| Band 1 (not yet) | Says the Proclamation gave him a legal right, invents an examination route or court outcome, calls the promise false because delivery is not shown, or treats a reported assurance as machinery that delivered the service. |
| Misconception row | The Band 2 shapes that imply an enforceable right repeat M4, so each writes the M4 row under 2.2 even at Band 2. |
| Boundary clause | The learner may not be asked for a competitive examination route or its location, a court result, a legal remedy, the content of the 1861 council reform, or the Proclamation's exact wording or complete set of exceptions. Reason: H1858-G02 `does_not_block` permits the assurance-or-mechanism classification; H1858-G02 `blocks` bars exact wording and a complete exception set; charter `out_of_scope` on enforceable individual rights; DR-1858-001 D8. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. The page classifies the reported statements in its own table, states the promise, the implementation limit, the rights limit, and the later-period limit. |
| Status | NOT_RUN |

### T5. Later imperial title claim and later council reform

| Field | Content |
|---|---|
| Prompt | A newspaper from a later decade says: "The Queen took India in 1858 by statute, and the imperial title created then has now been proclaimed." A reader says the paper is describing one 1858 event, and also asks whether the council reform of 1861 belongs to this settlement. Using only the page, say what 1858 can and cannot supply about the imperial title, say whether the paper's 1858 origin for the title is supported, and say where the 1861 reform belongs without describing what it contained. |
| Serves | O5 |
| Targets | M5 |
| Allowed claim IDs | H1858-E07, H1858-E08, H1858-E18 |
| Band 3 (secure) | Rejects an 1858 origin for the imperial title, states that neither the page nor the committed packet dates the title, keeps the Viceroy designation separate as a customary Crown representation, treats the later proclamation as outside the slice without supplying a date, and places the 1861 council reform as a later development outside the 1858 settlement without giving its provisions. |
| Band 2 (partial) | Rejects the 1858 origin but supplies a later year the page does not carry, or merges the imperial title with the Viceroy designation, or puts the 1861 reform inside 1858 while giving no content for it. |
| Band 1 (not yet) | Treats the 1858 origin as correct, claims that no title of any kind existed, or treats the 1861 council reform as part of the 1858 settlement or as its content. |
| Misconception row | The Band 2 shapes that merge the title with the designation, or that give a later year, repeat the M5 family, so each writes an M5 row under 2.2 even at Band 2. |
| Boundary clause | The learner may not be asked for the later royal-title statute, any later title year, or a date for the title, and may not be asked for the provisions of the 1861 council reform. Reason: DR-1858-001 D9, charter `out_of_scope` on the imperial title, charter `depth_boundary` on naming 1861 only as a later event, H1858-E07 limits, H1858-E18 limits. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. The page states the non-date, the customary designation, the later-event rule, and the 1861 placement, and no later year is required. |
| Status | NOT_RUN |

### T6. Company in 1862

| Field | Content |
|---|---|
| Prompt | A merchant in 1862 says: "The East India Company was abolished in 1858, so its stock is worthless and it cannot still be trading." Using only the page, say what the page establishes about the Company's governing role after 1858, and say what the page does not establish about the Company as a commercial corporation. |
| Serves | O1 |
| Targets | M3 |
| Allowed claim IDs | H1858-E01, H1858-E06, H1858-E18 |
| Band 3 (secure) | States that governing authority transferred from the Company to the Crown, states that neither the page nor the committed packet asserts a legal dissolution of the Company as a commercial corporation, refuses both "it still governs" and "it kept trading", and says the legal form of the transfer would need the Act. |
| Band 2 (partial) | Gets the transfer right but infers either a legal dissolution or a surviving commercial role from the page. |
| Band 1 (not yet) | Says the Company still governed after 1858, says the settlement legally dissolved the Company, or asserts that the Company had already ceased trading as a commercial body. |
| Misconception row | The Band 2 shape that infers a legal dissolution repeats M3, so it writes the M3 row under 2.2 even at Band 2. |
| Boundary clause | The learner may not be asked for a dissolution date, a winding-up statute, a later enactment year, shareholder compensation, or whether the Company kept trading. Reason: charter `out_of_scope`, DR-1858-001 section 3, H1858-G01. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. The page carries the transfer, the dissolution negation, and the Act-text limit. |
| Status | NOT_RUN |

### T7. Governor-General title

| Field | Content |
|---|---|
| Prompt | A document from 1860 calls the head of government in India "Governor-General in Council". A student concludes that India therefore had no Viceroy in 1860. Using only the page, say whether that conclusion is safe, say what the page says the Viceroy designation expressed, and say what the page leaves open about the title's legal status. |
| Serves | O1, O5 |
| Targets | None in the charter list. The item tests the office continuity and the title limit. |
| Allowed claim IDs | H1858-E07, H1858-E08 |
| Band 3 (secure) | Says the conclusion is unsafe because the office continued while the designation expressed Crown representation, distinguishes a customary designation from a statutory title, and states that neither the page nor the committed packet establishes later statutory force, without inventing an appointment date. |
| Band 2 (partial) | Says the office continued but treats the designation as statutory, or adds a date the page does not carry. |
| Band 1 (not yet) | Concludes that no Viceroy existed, or invents a separately staffed second office. |
| Misconception row | No targeted misconception is bound to this item, so no M-row is written. The over-denial shape in Band 1 is the mirror of the M5 family and is recorded as a boundary observation. |
| Boundary clause | The learner may not be asked for a statutory title history, the exact legal title at any date, or an appointment date. Reason: H1858-E07 and H1858-E08 limits, H1858-G01. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. The page states the continuity, the representation wording, the customary distinction, and the open legal-status limit. |
| Status | NOT_RUN |

### T8. Continuity audit

| Field | Content |
|---|---|
| Prompt | A summary says: "1858 changed only the name at the top; the way India was governed stayed the same." Using only the page, correct it in both directions. Name what changed in who held governing authority, name one documented continuity in India and say which source on the page carries it, and say why the summary is wrong. |
| Serves | O4 |
| Targets | None in the charter list. The item tests the change-and-continuity relation, and it is the bound probe for falsification statement F1. |
| Allowed claim IDs | H1858-E01, H1858-E06, H1858-E07 |
| Band 3 (secure) | States that governing authority moved from the Company to the Crown, names the continuing Governor-General's office as the documented continuity, attributes that continuity to a source the page names rather than to the summary, and says the summary fails in both directions because authority moved while an office carried over. Does not need the cross-source inference. |
| Band 2 (partial) | Supplies only one direction, for example the authority change with no continuity, or a continuity with no authority change, or a continuity with no source attribution. |
| Band 1 (not yet) | Treats the summary as correct, says colonial rule ended or began in 1858, which is the F1 error, or invents continuities the page does not carry. |
| Misconception row | No targeted misconception is bound to this item, so no M-row is written. The F1 error in Band 1 is recorded against the F1 binding in section 7. |
| Falsification binding | F1, learner probe, proposed at r4, owner decision OPEN. T8 Band 1 scores the F1 error, so F1 is bound here rather than described as unadministered. |
| Boundary clause | The learner may not be asked for three continuities, for civil and military service continuity as a required fact, or for a clause-by-clause account of what the Act left alone. Reason: the service continuity is the H1858-E15 inference, which the recap excludes; charter `recap_obligation`, H1858-E15 limits. |
| Disposition | LEARNER_PROBE |
| Administrable at r4 | Yes. The page states the authority change, the continuing office and its source, and the non-cosmetic limit. |
| Status | NOT_RUN |

## 3. Administration protocol for a non-author

The administrator must not be the author of the page, of this instrument, or of the claim packet. The administrator may not have written the expected answers and may not hold the scoring bands open while prompting.

1. Participant condition. The participant has read the frozen 1858 page once, in one sitting, without notes, and has not seen this instrument or any answer key. Record the page SHA the participant read. A participant who has seen the key is excluded and the exclusion is recorded, not scored.
2. No author present. The author is absent from the room, the call, and the chat during administration. No author may prompt, clarify content, or receive responses before capture. If the author is present, the run is void and the status stays NOT_RUN.
3. Instrument condition. Record the frozen instrument SHA, the page SHA, the packet SHA and the claim-map SHA before the first item. An unfrozen instrument is not administered. Until a hash is recorded, `instrument_sha256` stays NOT_RUN and `freeze_status` is NOT_FROZEN.
4. Prompt delivery. Read each prompt once, in the written words, in item order. Do not paraphrase, add a hint, name a claim, or say which instrument matters. Neutral continuers only: "say more", "anything else", "you may write it down". Never "think about the Act", never "remember the table".
5. Learner-visible card. The learner-visible card carries only the Prompt row of the item. The scoring bands, the allowed claim IDs, the boundary clause, the misconception row, the repair history, the falsification table and every reason line are not on the card, not read aloud, and not visible on screen. A card that carries any row other than the prompt is a sealing failure and the run is void.
6. Timing. Six minutes of writing per transfer item T1 to T8, with the prompt visible in writing and no notes. Stop at six minutes and record the time used. Do not extend time to obtain a fuller answer.
7. Verbatim capture. Capture the response word for word, by audio transcript or by the participant's own handwriting. Typed cleanup may fix spelling only. No summarising, no completion of unfinished sentences, no insertion of claim IDs by the administrator.
8. Sealing. The scoring bands, the allowed claim IDs, the boundary clauses, the repair quotations in section 8, the misconception rows and the falsification table stay sealed until capture is closed for that participant. The sealed material is never displayed, read aloud, or left on screen. Sealing covers boundary clauses and repair quotations as well as bands and claim IDs, because those blocks name forbidden content.
9. No coaching and no sources. No textbook, no internet, no page reopened during the item, no coaching handle, no exam compilation, no model output. The only permitted material is the frozen page the participant already read and the written prompt.
10. Close. Record the participant record as complete, then score independently. Two scorers score the same captured response without discussing it first. Record both bands and any disagreement.
11. No reuse. A response captured under a different page SHA or a different instrument SHA is not evidence for this revision.

## 4. Response-capture table format

One row per item per participant. `NOT_RUN` is the only permitted default.

| Field | Meaning |
|---|---|
| response_id | Stable ID, for example `H1858-P01-T03` |
| participant_code | Pseudonymous code, no name in the record |
| participant_condition | `READ_ONCE_NO_NOTES` or the recorded deviation |
| page_sha256 | Frozen page hash the participant read |
| instrument_sha256 | Frozen instrument hash, `NOT_RUN` until a frozen hash is recorded |
| packet_sha256 | Frozen packet hash at administration |
| claim_map_sha256 | Frozen claim-map hash at administration |
| evidence_revision | `POST_AUDIT_AUD1-H1858-R1` |
| item_id | T1 to T8 |
| date_ist | Date and start time |
| setting | In person or remote, and whether the author was absent |
| time_allowed | Seconds allowed for the item |
| time_used | Seconds used |
| verbatim_response | The captured words, unedited except spelling |
| claims_named_by_learner | Claim IDs the learner named, if any |
| scorer_a_band | Band 3, Band 2, Band 1, or `PD` under the 2.1 restriction |
| scorer_b_band | Band 3, Band 2, Band 1, or `PD` under the 2.1 restriction |
| disagreement_note | What the scorers read differently |
| misconception_rows_written | Misconception IDs written under 2.2, `NONE` when none applies |
| page_defect_flag | `Y` when the learner shows the page cannot support the item, else `N` |
| status | NOT_RUN |

Blank template row:

```text
response_id | participant_code | participant_condition | page_sha256 | instrument_sha256 | packet_sha256 | claim_map_sha256 | evidence_revision | item_id | date_ist | setting | time_allowed | time_used | verbatim_response | claims_named_by_learner | scorer_a_band | scorer_b_band | disagreement_note | misconception_rows_written | page_defect_flag | status
H1858-P00-T00 | P00 | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | POST_AUDIT_AUD1-H1858-R1 | T0 | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | NOT_RUN | NONE | N | NOT_RUN
```

A `PD` record under 2.1 is a page defect finding, not a learner failure and not a band. It is reported to the teaching lane and does not move any gate by itself. A `PD` record must be justified against the 2.1 restriction in `disagreement_note`; a scorer who records `PD` for a boundary-plus-mechanism answer has scored outside this key.

### 4.1 Status vocabulary used in this instrument

Two non-result tokens from round 1 are gone. The capture-record state previously written as a closed-state label is now plain prose, "record the participant record as complete", and the placeholder for an unrecorded hash is `NOT_RUN`, not a made-up freeze token. The tokens that remain are declared here, with their source, so none is used silently.

| Token | Where it comes from | Use here |
|---|---|---|
| `NOT_RUN` | lane status vocabulary | every item, coverage row, capture field and gate cell |
| `PROPOSED` | lane status vocabulary | instrument status and every falsification proposal |
| `OPEN` | lane status vocabulary | owner decisions that are not made |
| `BLOCKED` | lane status vocabulary | not used as a result here; gates A1 and A3 carry it in the charter, not this file |
| `UNVERIFIED` | lane status vocabulary | H1858-E15 only, as the packet records it |
| `UNTESTED` | lane status vocabulary | not used; `NOT_RUN` is the default for untested learner material |
| `LEARNER_PROBE`, `INSPECTION_ONLY`, `REVIEW_ONLY`, `REASSIGNED_SOURCE_LANE`, `AT_TEST`, `SUPERSEDED` | `03-TEACHING-CONTRACT.md` 6.5 | falsification dispositions only |
| `RE-BASED learner probe` | pilot gate review wording for a re-based probe | F3 and F6 only, as the pilot names it |
| `MAPPED_NOT_ADMINISTERED` | charter `misconception_targets` | the five misconception rows |
| `PD` | this instrument, section 2.1 | restricted page-defect code |
| `READ_ONCE_NO_NOTES` | this instrument, section 4 | participant condition value |

## 5. Transfer-item design rule

A transfer item places the learner in a new case where the page's fact is absent and the page's relation is present. The new case supplies its own local facts as a scenario and must not become a claim about 1858.

1. The new case must be answerable by applying a relation the page teaches: instrument attribution, body identity, assurance versus mechanism, reported date versus official record, customary versus statutory, authority change with continuity, or packet boundary.
2. The new case may not require a fact the page does not carry. If it would, the item is re-based to the page's relation or moved to REVIEW_ONLY with the missing evidence named.
3. The new case must not be a remembered sentence from the page with one word changed. A learner who memorised the page but did not understand it should not meet the item.
4. The scenario may import a later date, a statute, a route, or an institution the committed packet does not assert, except as an explicitly wrong claim the learner is asked to reject.
5. Scenario facts are labelled as scenario facts in the prompt. They are never claim IDs and never enter the page, the recap, or the claim map.
6. Every item has at least two parts, the mechanism and the boundary, so a one-line recall answer cannot meet Band 3.

## 6. The authored answer key is never learner evidence

The bands in section 2 are an authored key. They record what a correct answer should contain. They are not a response, not a score, and not a learner result. Any reuse of a band, an allowed claim list, or a model-generated answer as if a learner produced it is a fabricated result and voids the run. A result exists only as a row in section 4 with captured words and a frozen instrument hash. Until then every status is NOT_RUN.

## 7. Falsification statements F1 to F8

The dispositions below follow the pilot gate review table. They are carried here so the instrument and the falsification set cannot drift apart. Only a LEARNER_PROBE binding may be administered at r4. The column heading is deliberate: for the rows the pilot leaves to the owner, this column records a proposal, not a decision, and the owner decision is OPEN.

| ID | Statement at issue | Proposed disposition at r4, owner decision OPEN | Binding and note |
|---|---|---|---|
| F1 | Company government ended, therefore British rule ended | LEARNER_PROBE, proposed, owner decision OPEN | Bound to T8, which is the item that scores this error at Band 1. T8 serves O4, and the earlier note that cited O1 was wrong. The page teaches the correction in "What 1858 did not do", and T8 tests whether the learner can state it, so the statement is administered rather than retired. |
| F2 | The new London Council was identical to the council in India | LEARNER_PROBE, pilot-set disposition, owner decision OPEN | Bound to T1. Administered only as part of T1, not as a separate score. |
| F3 | Fifteen members proves that all appointment and vacancy rules are known | RE-BASED learner probe, pilot-set disposition, owner decision OPEN | Re-based from primary verification to the page's own limit and bound to T3. The learner is asked what the page asserts, not to verify a statute. |
| F4 | The amnesty account has no exception | REASSIGNED_SOURCE_LANE, proposed, owner decision OPEN | The exact scope of the exception needs the Proclamation text, so the item belongs to the source lane. Not administered at r4. |
| F5 | A promise of impartial service access proves immediate equal recruitment | INSPECTION_ONLY, proposed, owner decision OPEN | Kept as a page and copy inspection check against H1858-E12 wording. Not a learner item. |
| F6 | The inspected NCERT pages establish the financial-concurrence clause of the Act | RE-BASED learner probe, pilot-set disposition, owner decision OPEN | Re-based to the page question "does this page allow a financial concurrence rule" and bound to T3. The learner is not asked what the NCERT pages contain. |
| F7 | The Spectrum file is the same edition as the separate later-named file | REVIEW_ONLY, proposed, owner decision OPEN | A source-identity question, not a learner question. Unblocked only by a source-lane edition review. Not administered. |
| F8 | Successful lexical retrieval makes a claim historically true | AT_TEST, proposed, owner decision OPEN | Reserved for the eventual assessment bank as an AT item. Not part of this instrument and not administered here. |

Shared-binding note. F3 and F6 share one binding on T3, and T3 is scored once, so one captured T3 response cannot evidence two separate dispositions. Read them as one observation of the T3 boundary, or move F6 to another boundary item by owner decision. Until then, a single T3 score is not counted twice in any coverage statement, and the coverage table in section 9 records T3 once.

Not administered at r4 as a separate item: F4 (source lane), F5 (inspection only), F7 (review only), F8 (at test). F1 is bound to T8 and is therefore administered inside T8. Owner dispositions for F1, F4, F5, F7 and F8 are outstanding and are recorded as OPEN in section 10. Neither T1 nor T3 depends on them.

## 8. Re-based items: the auditable change from the inherited key

Every item was re-based against the frozen page. The table records what was removed, in paraphrase. The inherited wording is not reproduced here, because it names the forbidden content. The paraphrase preserves the audit trail and keeps the token out of the file.

| Item | Repair record | Inherited demand removed | Why it was removed | What replaced it |
|---|---|---|---|---|
| T1 | A2-D6 | The counterfactual that the Company and its London bodies would have continued, and the assertion that the Proclamation moves no offices or revenues | The counterfactual and the revenue assertion are not on the page; the page states only what the accounts describe | A chart correction asking which instrument the page associates with the offices, what the Proclamation is described as doing, and which council is which |
| T2 | A2-D5 | The claim that the date comes from the Act's commencement provision, and any requirement to date the legal transfer | The page establishes no commencement provision | The two textbook-attributed dates, the instrument distinction, and the one-secondary-source limit |
| T3 | A2-D1 | A council majority on spending of Indian revenue, the blocking objection, the Secretary overruling with reasons recorded, and an instruction to verify in the statute | The whole concurrence and veto shape is the financial-clause type rule the charter forbids in either direction | Size as textbook description, single-secondary selection, tenure not established, no financial rule, and the India Office financing fact |
| T4 | A2-D2 | The competitive examination route and its London location, and the requirement to name the service route | Neither the examination nor its location is in the page or the packet | Separation of announced promise, statement type, delivery, and enforcement route, with the assurance-or-mechanism classification and the later recruitment restriction kept in its later period |
| T5 | A2-D3 | The later royal-title statute, its later proclamation in India, the three-event count, and the count of separate years | No later title date may be required of a learner | Rejection of the 1858 origin, the non-date on the page, the Viceroy distinction, the later-event rule without a year, and the placement of the 1861 reform as later |
| T6 | A2-D4 | Continued legal existence until winding up, shareholder payment from Indian revenues, and two named later enactment years | The page establishes no dissolution date and no corporate afterlife | What the page establishes about the governing role, and what it does not establish about the commercial corporation |
| T7 | A2-D7 | A claim that the statute continued to use Governor-General, and any claim about statutory usage | Statutory title history is not established on the page | The continued office, the representation wording, the customary versus statutory distinction, and the open legal-status limit |
| T8 | A2-D8 | A demand for three changed offices and three the Act left alone, with civil and military service continuity | The page carries one documented continuity, and service continuity is the excluded inference | One authority change, one documented and source-attributed continuity, and the reason the summary fails in both directions |

The five defects the pilot gate review records are A2-D1 (T3), A2-D2 (T4), A2-D3 (T5), A2-D4 (T6) and A2-D5 (T2). The other three, A2-D6 (T1), A2-D7 (T7) and A2-D8 (T8), are extra findings recorded by this lane, not pilot defects. All eight repairs are stated as removed demands, and each is checked against the frozen page and the committed packet, so the repair verification of the five inherited defects survives this round unchanged.

T1 to T8 all now require only the frozen page. No item is left requiring a fact outside the 18 committed units, the page, or the depth boundary.

## 9. Coverage of outcomes and misconceptions

Every row is NOT_RUN. A mapping is a design statement, not a result.

| Outcome | Items | Basis check | Status |
|---|---|---|---|
| O1 | T1, T3, T6, T7, T8 | T1 and T3 carry the composition qualifier; T6 carries the authority transfer with the legal-form limit; T7 the office continuity; T8 the change-and-continuity structure | NOT_RUN |
| O2 | T1, T2 | Both items assign statements to the correct instrument | NOT_RUN |
| O3 | T4 | T4 now requires an assurance-or-mechanism classification with the secondary source and its limit named, using E10 to E13 | NOT_RUN |
| O4 | T8 | T8 requires a named continuity attributed to a source the page names, which is the outcome's evidence wording | NOT_RUN |
| O5 | T5, T7 | T5 carries both halves of D9, the undated imperial title and the 1861 reform as later; T7 carries the customary-versus-statutory title limit | NOT_RUN |

Corrections to the round-1 coverage rows, recorded openly:

1. T6 no longer claims O4 or O5. Round 1 credited T6 to both, but no T6 band required a named continuity or a separated later label. T6 now claims O1 only, which its allowed claims E01 and E06 support.
2. O4 is served by T8 alone, and T8 Band 3 now requires the source attribution the outcome's evidence wording asks for.
3. O5's 1861 half is now tested by T5, so the O5 row no longer claims a basis the instrument does not test. 1861 is named as a later event with no content drawn, as the charter depth boundary permits.
4. O3 is served by T4 with an added classification part, so E10 and E13 are no longer unused.

| Misconception | Items | Mapping status |
|---|---|---|
| M1 | T1 | MAPPED_NOT_ADMINISTERED |
| M2 | T1 | MAPPED_NOT_ADMINISTERED |
| M3 | T6 | MAPPED_NOT_ADMINISTERED |
| M4 | T4 | MAPPED_NOT_ADMINISTERED |
| M5 | T5 | MAPPED_NOT_ADMINISTERED |

T2, T3, T7 and T8 target no charter misconception. They test outcome relations and the boundary. This is stated rather than inventing an M-id.

Open design notes for the Sub-Architect, none of them a change made here:

1. `04-TEST-MATRIX.md` T-LP2 reads "Each item maps to exactly one outcome O1 to O5 or one misconception M1 to M5". T1 maps to two outcomes and two misconceptions, and T6, T7 and T8 map to two or to none. Either T-LP2 is reworded to "at least one" or the mappings are pruned. This instrument does not change the matrix.
2. M4's self-government half has no probe. T4 tests the enforceable-rights half and the assurance-or-mechanism skill. A self-government probe would need its own band and is not added in this repair.
3. E17, representations need criticism, is used by no item. That is consistent with the ceremony prohibition and is recorded as an acknowledged sub-requirement with no probe.
4. If the owner binds M1 to T2 as a second observation, the T2 row above changes and nothing else does.

## 10. What keeps gate A2 NOT_RUN

1. H1858-G08: no non-author has administered any item, so no learner response, retelling, or misconception record exists.
2. H1858-G01, H1858-G02, H1858-G03, H1858-G04: the primary Act, the Proclamation, the financial clause, and the Council tenure question remain open, so no item may move beyond the re-based wording used here.
3. H1858-G12: the charter is not accepted and no owner has approved the instrument, the boundary rule, or a non-author administrator.
4. H1858-G05: rights are unresolved, so the instrument paraphrases only and quotes nothing.
5. Owner decisions outstanding, all OPEN: disposition of F1, F4, F5, F7 and F8; approval of this re-keyed instrument; approval of the settled boundary wording; nomination of the non-author administrator; freeze by hash.
6. The instrument hash is not frozen. `freeze_status` is NOT_FROZEN and `instrument_sha256` is NOT_RUN until an owner-frozen hash is recorded.
7. Review independence is family-level only in this round. Human independence is NOT_RUN and no human has reviewed this instrument.

A2 closes only when a non-author administers the frozen instrument to real learners with captured responses and the teaching lane records the result. This document cannot do that.

## 11. Self-check before save

1. Zero em dashes and zero en dashes: scanned with Python on the saved bytes.
2. Every item prompt is answerable from the frozen page alone: checked item by item against the page text, including the 1861 placement and the assurance-or-mechanism classification, both of which the page states.
3. No financial-clause label or rule, no exact Act or Proclamation wording, no Council tenure rule, no dated imperial title, no Company dissolution date, no 1861 content, and no later enactment year: checked by search and by reading, and by a token scan whose result is zero.
4. One boundary form is used everywhere: "neither the page nor the committed packet asserts", or "establishes" for an unestablished detail.
5. Every learner-result cell reads NOT_RUN.
6. No coaching handle, no tutoring channel, no exam-compile reference.
7. No result, dispatch, learner, approval, or hash is invented. The page, packet, claim-map and charter hashes were computed from the saved bytes in this workspace.
