# P-07: Probe Answerability and Misconception Check, R2

Record: `P-07-PROBE-ANSWERABILITY-R2`
Date: 2026-11-18 (IST)
Role: R-MISCON, misconception and answerability checker, Sub-Architect for Visual and Teaching, learner-probe lane.
Position: first independent reviewer of this instrument. The reviewer did not author it.
Topic: `history-1858`. Charter: `G1-1858`. Gate: `G1-1858-A2` (stays `NOT_RUN`; this record does not close it).
Task ID: `factory-subarch-visual-answerability-P07-20261118-d1`
Write scope: this file only. No instrument, charter, packet, gap register, page, claim map or other review record was edited. No git. No SVG. No image. No prompt.
Evidence basis used as authority: the committed packet at `POST_AUDIT_AUD1-H1858-R1`, the charter, the gap register, the pilot gate review, the teaching contract, the test matrix, the prior Auditor 2 r4 record, and decision record `DR-1858-001` D7 to D9 and section 3.
Page handling: `content/draft-r4.html` was not read as an answer key. Only two structural facts about it were checked: its byte length and hash, and the existence of the three section headings the instrument cites ("What changed in London", "Two instruments, two jobs", "What 1858 did not do"). Every answerability judgement below is made against the 18 committed units plus the charter depth boundary. Page-side confirmation of each cited section remains `NOT_RUN` by design for this reviewer and is named in item 9.

## 1. Artifact binding (computed before any judgement)

Computed with Python `hashlib.sha256` on the saved bytes, read in binary.

| # | Artifact under review | Bytes | SHA-256 |
|---|---|---:|---|
| 1 | `work/factory/subarchitect-visual/deliverables/LP-01-PROBE-INSTRUMENT-R4-REKEYED.md` | 29,771 | `7f95cf7295b3ac5d7c27b2aaffd1d591db47b1cbcdff531aa131f2479ecd34d3` |
| 2 | `work/factory/subarchitect-visual/deliverables/LP-01-PROBE-INSTRUMENT-R4-REKEYED.yaml` | 28,828 | `3ac52baa576399f27c7ca3b7d85233e0dedee8e306e71bb1be40018bbf125c1a` |

Supporting files read for the audit, hashes computed the same way:

| File | Bytes | SHA-256 |
|---|---:|---|
| `work/topics/history-1858/evidence/evidence-packet.yaml` | 42,871 | `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183` |
| `work/topics/history-1858/charter.yaml` | 16,934 | `85ed86bb885f27c08fbf1e97fdc6e50e8e67f80eea4f2f14a9754e8c164df713` |

The packet hash above equals the current packet recorded in `PILOT-GATE-REVIEW-2026-11-18.md` (`3b424cfa...`), not the superseded `640972e7...` that Auditor 1 is bound to. So this audit ran on the current packet, and the A1 revision defect does not contaminate it.

Cross-check of the instrument's own stated binding: the instrument names page `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`; on disk `draft-r4.html` measures 53,257 bytes with exactly that hash, matching the pilot record and `AUD2-H1858-R4`. The instrument does not record the packet hash or the claim-map hash (`fa0f6569...`); see item 9.

Consistency between the two artifacts: the .md and .yaml agree item by item on prompts, bands, allowed claim IDs, boundary clauses, dispositions, coverage rows and the F1 to F8 table. The .yaml carries eight repair records (`A2-D1` to `A2-D8`) against the five defects in the pilot record; the extra three (`A2-D6` T1, `A2-D7` T7, `A2-D8` T8) match the .md section 8 table. No divergence found between the two files.

## 2. Item-by-item verdict, T1 to T8

Reference shorthand: a "PD collision" means the shared rule in .md section 2, quoted here: "A learner answer of \"the page does not say\" is recorded as a page-defect code `PD`, not as a band, and is audited separately." Six Band 3 definitions require statements of exactly that shape, so as written the rule can divert a charter-correct boundary answer out of banding. Named per item below.

### T1. Missing statute

a. ANSWERABLE. Instrument: "Say which instrument the page associates with the new London offices, say what the page says the Proclamation did, and say which council is which." Packet support: H1858-E03 "The Secretary of State for India was a British cabinet minister through whom Crown government of India was conducted, with responsibility to Parliament described by Spectrum"; H1858-E04 "The Secretary of State was assisted by a Council of India of fifteen. This London body must not be confused with the Governor-General's council operating in India"; H1858-E09 "Spectrum places parliamentary passage of the Act on 2 August 1858 and the Queen's Proclamation announcement at Allahabad"; H1858-E10 to E13 supply the assurances. The instrument's phrase "the parliamentary settlement described on the page" is carried by E09 plus E03.
b. None found. All five allowed IDs (E01, E03, E04, E06, E09) are committed units; E09 sits outside O1's `primary_claim_ids` but is a committed unit, so no outside dependency.
c. No. The boundary clause bars the forbidden content: "The learner may not be asked for an Act section, the Act's words, the Proclamation's words, or Council tenure." The prompt asks no Section 41, date-origin, dissolution, 1861 or ceremony content.
d. Two bands fail. Band 2 pays for repeating charter misconceptions: "separates the councils but still credits the Proclamation with the offices" is M2 verbatim, and "names the settlement as the source of the offices but leaves the two councils merged" is M1 verbatim, yet both earn partial credit, and no rule writes an M-row to the misconception record that gate A2 requires. Band 3 also carries the PD collision: "Adds that no account on the page says the announcement created the offices."

### T2. Reversed order

a. ANSWERABLE. Packet support: E09 for both dates plus "These are distinct events and instruments", E01 for the transfer, and E09's limit "Both dates remain secondary and unconfirmed against an official record" plus qualifier "Only one source in this pack supplies both dates", which is exactly Band 3's "both dates come from one secondary textbook and are not confirmed against an official record".
b. None found. Allowed IDs E01 and E09 are committed. The one-secondary-textbook element is packet-internal (E09 `single_source: true`), so it is answerable from the packet whether or not the page repeats it.
c. No. The Allahabad reading appears only inside the wrong claim the learner must mark, and the item asks nothing about a ceremony's documentary status. Band 3's "not confirmed against an official record" is E09's own limit, not a scene claim; `scene_decision` and H1858-E17 are untouched.
d. Band 3 fails on the PD collision: the source-limit clause is delivered in the form "the page does not confirm it". No band lets a targeted misconception through, because T1 is the M1 and M2 binding; note separately that T2 in substance tests the M1 failure type (instrument fusion) while the instrument declares it targets none.

### T3. Council limits (re-based)

a. ANSWERABLE. Packet support: E04 for the size ("The size of the Council is a secondary statement. Its powers, especially financial concurrence, are not established"), E05 for the eight-and-seven account with `single_source: true` and "No second source in this pack corroborates the eight and seven account", E05 and H1858-G04 for "Tenure, eligibility and vacancy rules are not established", H1858-G03 `does_not_block` and E14 for "salaries, pensions and establishment charges of the India Office were paid from Indian government revenues". Band 3's "no second source in the packet" is verifiable from the packet itself, which is inside the allowed material.
b. None found. Allowed IDs E04, E05, E14 are committed. CFR-03 blocks "Any learner statement on appointment, tenure, eligibility or vacancy rules", and Band 3 asks only that those details "are not established here", which is the boundary, not the rule.
c. No, with one hygiene flag. Band 1 punishes the forbidden content: "States a concurrence or veto rule, states a tenure or eligibility rule, or presents fifteen as a statutory figure." But the string "Section 41" is printed in T3's own boundary clause, in the .md section 1 table, in F6's statement, and in .md section 8, while .md section 3 rule 4 requires the written prompt to stay visible. Those mentions are administrator-facing, yet they sit in the same per-item block a learner could see.
d. Band 1 fails in one direction and Band 3 fails on the PD collision. Charter `prohibited_inference` reads "A general advisory description of the Council cannot prove the Section 41 financial rule in either direction" and `DR-1858-001` section 3 forbids "That Section 41 concurrence existed or did not exist". Band 1 catches a learner asserting the rule; it does not catch a learner asserting the negation ("the Council had no financial power at all", "the Secretary could act alone"), and Band 3's "refuses a financial rule" does not clearly exclude it either. PD collision: Band 3 requires "says tenure and vacancy detail are not established here", and "here" is deictic for a scorer reading a transcript.

### T4. 1860 petition

a. ANSWERABLE. Packet support: E12 for the service promise, E12 limits "Promise and later practice are separate facts and must stay separate in learner copy", E11 and E12 limits "Does not establish implementation or an enforceable right", H1858-G02 `does_not_block` "Classifying the reported statements as assurance or mechanism, when the classification names the secondary source and its limit", and E12's qualifier "The cited discussion of 1861 must not be redated to 1858" for the later-period clause of Band 3.
b. None found for the item. Allowed IDs E11, E12, E18 are committed. The scenario's 1860 date and the court request are labelled scenario facts and no band rewards or punishes knowledge of an outcome, so they create no dependency. Flag for disposition, not a dependency: the later recruitment restriction that Band 3 rewards is E12's committed Grover clause, while the charter `depth_boundary` says the learner explanation "must not supply ... implementation outcomes". A committed claim and the depth boundary reading pull in opposite directions here; the owner or Sub-Architect must state which governs.
c. No. Band 1 punishes the forbidden content: "invents an examination route or court outcome". The boundary clause bars "a competitive examination route or its location, a court result, a legal remedy, or the content of the 1861 Act".
d. Band 2 fails: "Separates promise from practice but implies an enforceable right" is M4 repeated ("1858 brought self-government or enforceable individual rights") and still banks partial credit with no M-row written. Band 1 correctly catches the mirror error, "calls the promise false because delivery is not shown", which satisfies teaching-contract 5.7.

### T5. Later imperial title claim

a. ANSWERABLE. Packet support: E07 ("Does not establish whether the Viceroy designation had statutory force at any later date"; "Grover explicitly distinguishes customary designation from statutory title"), E08 (Canning as first Viceroy, no title date), and the charter `out_of_scope` line "The imperial title as an 1858 event. The Royal Titles Act and the later proclamation are outside 1858" plus `DR-1858-001` D9, "The page does not supply a later title date, and no later date may be required of a learner." Band 3's "states that the page does not date the title" is the packet-scoped form of E07 and E08 limits.
b. None found. Allowed IDs E07, E08, E18 are committed. The newspaper scenario's "created then" is the wrong claim the learner must reject, permitted by .md section 5 rule 4.
c. No. The boundary clause bars exactly the forbidden dates: "The learner may not be asked for 1876, 1877, the Royal Titles Act, or any other later date, and may not be asked to date the title." Those tokens still appear in the boundary clause and in .md section 8, which is the same visibility hygiene flag as T3.
d. Band 2 fails: "merges the imperial title with the Viceroy designation" is an M5-family error paid at partial credit with no M-row written. Band 1 correctly catches the over-denial mirror, "claims that no title of any kind existed", which is why T3 and T4 need the same clause. PD collision: Band 3 requires "states that the page does not date the title".

### T6. Company in 1862

a. ANSWERABLE. Packet support: E01 ("The 1858 settlement transferred government from the East India Company to the Crown. This changed the governing authority; it did not itself end colonial rule"; limit "Cannot establish the Act's exact words or the legal form of the transfer"), E06 (dual control ended), E18 (later-reform separation), charter `out_of_scope` "A claim that the Company was legally dissolved in 1858", and `DR-1858-001` section 3 "That the Company was legally dissolved or continued trading after 1858". Band 3's demand that the learner "refuses both \"it still governs\" and \"it kept trading\"" matches that line exactly.
b. None found. The merchant's stock claim and trading claim are scenario assertions the learner must decline to settle; no band requires a corporate-afterlife fact. Allowed IDs E01, E06, E18 are committed.
c. No. The boundary clause bars "a dissolution date, a winding-up statute, 1873 or 1874, shareholder compensation, or whether the Company kept trading". The dates 1873 and 1874 appear in that clause and in .md section 8 and .yaml `A2-D4` `removed_text`, again in the same per-item block that the visible-prompt rule touches.
d. Band 2 fails: "Gets the transfer right but infers either a legal dissolution or a surviving commercial role from the page" is M3 repeated ("The Company was legally dissolved in 1858") at partial credit, with no M-row written. PD collision: Band 3 requires "states that the page does not assert a legal dissolution of the Company as a commercial corporation". Separately, T6 claims O4 and O5 but no band requires naming a continuity or separating a later label, so a learner can satisfy T6 while never producing O4 or O5 evidence of success (item 4).

### T7. Governor-General title

a. ANSWERABLE. Packet support: E07 ("The Governor-General continued to head government in India; the new Viceroy designation expressed Crown representation rather than replacement by a separately staffed second office"), E08 (Canning, no appointment date), and E07's limit on later statutory force, which is Band 3's "later statutory force is not established here".
b. None found. Allowed IDs E07 and E08 are committed. The 1860 document is a labelled scenario fact; Band 1 punishes "invents a separately staffed second office", so no outside institutional fact is needed.
c. No. The boundary clause bars "a statutory title history, the exact legal title at any date, or an appointment date", and Band 2 punishes "adds a date the page does not carry".
d. Band 3 fails on the PD collision ("states that later statutory force is not established here"), and "here" is again deictic. Band 2 is sound in both directions: it catches treating the designation as statutory and catches date invention.

### T8. Continuity audit

a. ANSWERABLE. Packet support: E01 and E06 for the authority change, E07 for the one documented continuity, E15 excluded by name (".md" T8 boundary clause: "the service continuity is the H1858-E15 inference, which the recap excludes"; Band 3: "Does not need the cross-source inference"). E15 is `UNVERIFIED` in the packet, so excluding it is correct discipline.
b. None found. Allowed IDs E01, E06, E07 are committed. "Name one documented continuity in India" is satisfiable from E07 alone.
c. No. Nothing in T8 asks for a ceremony, a Section 41 rule, a title date, a dissolution date or 1861 content. T8 does score F1's error, see item 6.
d. Band 3 fails against the outcome it claims. Charter O4 evidence_of_success is "Names a documented continuity and attributes it to an opened source", but no T8 band requires attribution to a source, so a learner scores Band 3 with an unattributed continuity. Band 1 is otherwise well built: it catches both the summary ("1858 changed only the name at the top") and the over-correction ("says colonial rule ended or began in 1858").

## 3. Repair verification against the five inherited defects

| # | Pilot defect | Verdict | Proving instrument text |
|---|---|---|---|
| 1 | T3 expected a council spending rule (Section 41 type) | REPAIRED | Band 1: "States a concurrence or veto rule"; boundary clause: "may not be asked for Section 41, a concurrence or veto rule, whether concurrence existed or not"; .yaml `A2-D1` `removed_text`: "Spending of Indian revenue needs a council majority; the objection can block it; on most other policy questions he can overrule the council with reasons recorded; verify in the statute." |
| 2 | T4 expected a London competitive examination route | REPAIRED | Band 1: "invents an examination route or court outcome"; boundary clause: "may not be asked for a competitive examination route or its location"; .yaml `A2-D2` `removed_text`: "The practical route is the competitive examination, which was held in London" |
| 3 | T5 expected 1876 and 1877 dates | REPAIRED | Band 3: "treats the later proclamation as outside the slice without supplying a date"; boundary clause: "may not be asked for 1876, 1877, the Royal Titles Act, or any other later date"; .yaml `A2-D3` `removed_text`: "The Royal Titles Act of 1876 gave the title, proclaimed in India in 1877; at least three events; how many separate years are involved." |
| 4 | T6 expected a legal end date of 1874 | REPAIRED | Band 1: "says the settlement legally dissolved the Company"; boundary clause: "may not be asked for a dissolution date, a winding-up statute, 1873 or 1874"; .yaml `A2-D4` `removed_text`: "The Company's legal existence continued until it was wound up; shareholders were paid from Indian revenues; verify the 1873 and 1874 enactments." |
| 5 | T2 expected an Act commencement provision | REPAIRED | Band 3: "states that both dates come from one secondary textbook and are not confirmed against an official record"; boundary clause: "may not be asked for an Act commencement provision, the legal date the transfer took effect"; .yaml `A2-D5` `removed_text`: "The date comes from the Act's commencement provision." |

The three repairs beyond the pilot list (A2-D6 T1 counterfactual and "moves no offices or revenues", A2-D7 T7 statutory usage, A2-D8 T8 three-and-three list with service continuity) are also REPAIRED on the same evidence, and each is correctly recorded as an extra finding rather than as a pilot defect.

Did the repairs remove too much?

- T3: no. The item still tests O1 as the charter words it, "with composition qualified", and now additionally tests the G03 boundary. Residual weakness is the missing negation catch (item 2d), not an over-cut.
- T4: yes at the outcome level. The re-base is correct in itself, but O3's stated skill, "Classify Proclamation statements as assurance or mechanism", is not tested by any band of any item. T4 asks announced versus delivered versus enforceable, which is promise versus implementation. H1858-E10 and H1858-E13, both O3 `primary_claim_ids`, appear in no allowed list anywhere in the instrument, even though H1858-G02 `does_not_block` explicitly permits the classification. O3 is now served in name by a single item that does not exercise the outcome.
- T5: no over-cut on dates. Band 3 still demands the two things D9 makes O5's basis on the title half, and Band 1 keeps the over-denial mirror out.
- T6: yes. Removing the 1873 and 1874 content left the item testing only a boundary, while the coverage table still credits it to O4 and O5. No T6 band requires a named continuity (O4) or the separation of a later label (O5).
- T2: no. The instrument distinction that O2 exists to teach is still required.
- Whole-instrument consequence of the repairs: `DR-1858-001` D9 makes O5's assessment basis two things, "rejecting an 1858 origin for the imperial title and on treating the 1861 reform as later". The first half is tested by T5. The second half is not tested by any item. T4's boundary clause goes the other way and bars "the content of the 1861 Act", and the charter `depth_boundary` permits naming 1861 as a later event without content, so a compliant item is available but none was written.

## 4. Outcome coverage, O1 to O5 against T1 to T8

Instrument claims (verified identical in .md section 9 and .yaml `coverage.outcomes`): O1 T1, T3, T7, T8; O2 T1, T2; O3 T4; O4 T6, T8; O5 T5, T6, T7.

| Outcome | Items claiming it | Charter `primary_claim_ids` | Claimed items' allowed IDs | Reviewer assessment |
|---|---|---|---|---|
| O1 bodies replaced, office and council created, composition qualified | T1, T3, T7, T8 | E01, E03, E04, E05, E06, E07, E14, E15 | T1 E01 E03 E04 E06 E09; T3 E04 E05 E14; T7 E07 E08; T8 E01 E06 E07 | SERVED. T1 and T3 are strong; T7 is justified through E07 and the office-continuity half; T8 is justified through E01, E06 and E07. |
| O2 distinguish Act from Proclamation | T1, T2 | E02, E09, E10 | T1 E09 among others; T2 E01 E09 | SERVED. E10 is not needed for the instrument-function distinction and its absence is not a coverage hole for O2. |
| O3 classify assurance or mechanism | T4 | E10, E11, E12, E13 | T4 E11 E12 E18 | PARTLY SERVED, materially weak. No item requires an assurance-versus-mechanism classification; E10 and E13 are unused by the whole instrument. No administrable item meets O3 as the charter words it. |
| O4 state what continued | T6, T8 | E02, E07, E15, E16 | T6 E01 E06 E18; T8 E01 E06 E07 | SERVED BY T8 ONLY. T6 shares no `primary_claim_id` with O4 and no T6 band requires naming a continuity; the T6 to O4 row is an over-claim. T8 also omits the outcome's attribution requirement. |
| O5 separate later labels | T5, T6, T7 | E08, E12, E17, E18 | T5 E07 E08 E18; T6 E01 E06 E18; T7 E07 E08 | PARTLY SERVED. The imperial-title half is tested by T5 and T7. The 1861-as-later half of D9 has no item. E17 (representations need criticism) is used by no item, which is consistent with the ceremony prohibition but should be recorded as an acknowledged sub-requirement with no probe. |

Outcomes with no administrable item meeting their stated skill: O3 fully, O5 half (the 1861 separation). Items serving no outcome: none; all eight map to at least one. Items serving an outcome they cannot evidence: T6 to O4 and, on the 1861 half, T6 to O5.

Rule conflict to raise with the Sub-Architect (not fixable by the instrument author): `04-TEST-MATRIX.md` section 4 row T-LP2 reads "Each item maps to exactly one outcome O1 to O5 or one misconception M1 to M5". Taken literally, T1 (two outcomes, two misconceptions), T6 and T7 (two outcomes each) fail that row, and T2, T3, T7, T8 (no misconception) pass only on the outcome half. Either T-LP2 needs a wording revision to "at least one" or the instrument's multi-mapping needs pruning. This reviewer records the conflict and takes no action.

## 5. Misconception coverage, M1 to M5

Charter `misconception_mapping` line: "Auditor 2 R1 recommended M1 to T1, M2 to T1, M3 to T6, M4 to T4 and M5 to T5."

| M | Charter statement | Charter binding | Instrument binding | Instrument tests it? |
|---|---|---|---|---|
| M1 | "The Act and the Proclamation are one instrument." | T1 | T1 | Yes, Band 1: "treats the London Council and the Indian council as one body" and Band 3's three-part correction. |
| M2 | "The Proclamation created the new offices." | T1 | T1 | Yes, Band 1: "says the Proclamation created the London offices". |
| M3 | "The Company was legally dissolved in 1858." | T6 | T6 | Yes. The prompt uses "abolished in 1858" and Band 1 reads "says the settlement legally dissolved the Company". |
| M4 | "1858 brought self-government or enforceable individual rights." | T4 | T4 | Half. The enforceable-rights half is Band 1 ("Says the Proclamation gave him a legal right"). The self-government half is tested by no item. |
| M5 | "The imperial title dates from 1858. The Royal Titles Act is later, and the title was proclaimed later still." | T5 | T5 | Yes for the 1858-origin clause. The second and third clauses cannot be administered as facts, since `DR-1858-001` D9 and section 3 forbid requiring any later date. |

Misconceptions with no item: none. Misconceptions with a partially tested statement: M4 (self-government half untested) and M5 (its later-date clauses untestable by design).

Deviations from the charter mapping line, all recorded as proposals for owner decision, none approved:

1. Proposal P-07-A: bind M1 to T1 and T2. T2 tests the same fusion ("Fuses the two events, dates the transfer to the reading") but the instrument states for T2, "Targets | None in the charter list." Justified as a second observation of M1, not as a replacement for T1.
2. Proposal P-07-B: leave T3, T7 and T8 with no M binding, as the instrument does, and record them as boundary and relation items. Justified: .md section 9 says so explicitly, "This is stated rather than inventing an M-id", which satisfies teaching-contract 5.1 that every attacked misconception come from the charter list. No change requested.
3. Proposal P-07-C: M5's statement text itself names the Royal Titles Act and the later proclamation. The instrument cannot administer those clauses. Recommend the charter statement be split so the administrable clause ("The imperial title dates from 1858") is separate from the non-administrable context. This is a proposed charter wording change, not an approved change.
4. Proposal P-07-D: the instrument adds no M-id for the F1 error ("Company government ended, therefore British rule ended"), which T8 Band 1 scores. Either the charter gains a misconception target or F1 keeps a probe binding; see item 6.

## 6. Falsification items F1 to F8

Comparison of the instrument's section 7 table against the `PILOT-GATE-REVIEW-2026-11-18.md` disposition column.

| F | Pilot disposition | Instrument disposition | Match | Reviewer check |
|---|---|---|---|---|
| F1 | SUPERSEDED | SUPERSEDED, not administered | Yes | Flag. The instrument note reads "The page teaches the correction directly in \"What 1858 did not do\"; O1 is served without it. Not administered." T8 Band 1 nevertheless scores this exact error: "says colonial rule ended or began in 1858". F1 is therefore partly administered inside T8 with no binding, and the cited outcome is wrong: the change-versus-British-rule relation sits in T8, which the coverage table maps to O4, not O1. |
| F2 | APPLICABLE learner probe | LEARNER_PROBE, bound T1 | Equivalent label; note the pilot's vocabulary differs from teaching-contract 6.5, which enumerates `LEARNER_PROBE`. The instrument's label is the contract term. | Requires no outside fact. Both councils and both instruments are in E04, E03 and E09. |
| F3 | RE-BASED learner probe | RE-BASED learner probe, bound T3 | Yes | Requires no outside fact; the learner states what the packet asserts about size and selection (E04, E05). |
| F4 | REASSIGNED to source lane | REASSIGNED_SOURCE_LANE | Yes | Correct. E13's limit reads "The exact legal scope and wording of the exception are not established", so the exception scope cannot be a learner item. |
| F5 | INSPECTION ONLY | INSPECTION_ONLY | Yes | Correct, and it is genuinely an inspection: it is kept "against H1858-E12 wording". |
| F6 | RE-BASED learner probe | RE-BASED learner probe, bound T3 | Yes | Requires no outside fact: "does this page allow a financial concurrence rule" is a packet-boundary question. Flag: F3 and F6 share one binding on T3, and T3 is scored once, so one response cannot evidence two separate dispositions. Add a per-F note line to the capture table or bind one of them elsewhere. |
| F7 | REVIEW ONLY | REVIEW_ONLY | Yes | Correct; CFR-03 and H1858-G06 place edition identity in the source lane. |
| F8 | AT TEST | AT_TEST | Yes | Correctly excluded from this instrument; H1858-G10 records retrieval evaluation as NOT_RUN, so no retrieval claim is administered. |

Owner dispositions assumed rather than requested: none found. .md section 7 states "Their owner dispositions are still outstanding", .md section 10 item 5 lists them, and .yaml `open_blockers.owner_decisions` records four `OPEN` rows including "Disposition of F1, F4, F5, F7, and F8". `04-TEST-MATRIX.md` T-LP3 remains `BLOCKED_OWNER`. That is the correct posture. One wording tightening is requested: the column heading "Disposition at r4" reads as settled; make it "Proposed disposition at r4, owner decision OPEN" for the five rows the pilot says the owner must approve.

No item marked learner-administrable requires an outside fact. The F1 problem is the reverse: something marked not administered is in fact scored.

## 7. Status hygiene scan

Python scans of both artifacts, then a read of every hit.

| Pattern | .md hits | .yaml hits | Finding |
|---|---:|---:|---|
| `NOT_RUN` | 33 | 34 | Correct default everywhere; every item status, every coverage row, every `MAPPED_NOT_ADMINISTERED` row and `gate_state` read `NOT_RUN`. |
| `PASS` as a status | 0 | 0 | None. `passed` occurs only inside prompts as narrative ("India passed to the Crown", "a candidate is passed over"), which is not a status and needs no change. |
| `APPROVED` / `APPROVAL` | 5 | 3 | All in the negative or as a request: "no owner has approved the instrument", "until an owner-approved hash is recorded", "approval of this re-keyed instrument" with status `OPEN`. No approval is claimed. |
| `RELEASE` | 0 | 0 | None. |
| `ACCEPT` / `accepted` | 2 | 2 | Only "the charter is not accepted" and "Charter not accepted". No verdict word used by this instrument. |
| `Accepts` in bands | 3 | 3 | T2 and T3 Band 3 begin "Accepts the two reported dates" and "Accepts the size as a textbook description". Scorer instruction, not a gate verdict, but `ACCEPT` is the reserved verdict token in this lane. Recommend "Treats ... as" to keep the token clean. |
| `CLOSED` | 1 | 0 | .md section 3 rule 9: "Mark the participant record CLOSED". A capture-record state, not a gate or outcome state. It is not in this lane's allowed status set; request the Sub-Architect add it explicitly or use `CAPTURE_COMPLETE`. |
| `PENDING_FREEZE` | 3 | 3 | Placeholder for `instrument_sha256`, defined in the document. Acceptable, but it is a fourth non-listed token; record it as explicitly allowed or set `NOT_RUN` until frozen. |
| `READ_ONCE_NO_NOTES` | 1 | 0 | Participant-condition value, defined. Same class of note as above. |
| `OPEN` | 0 | 4 | `open_blockers.owner_decisions`. Matches the gap-register convention. Not a gate status; `gate_state.status` is correctly `NOT_RUN`. No overstatement. |
| Other tokens | `PROPOSED`, `NOT_FROZEN`, `MAPPED_NOT_ADMINISTERED`, `LEARNER_PROBE`, `REVIEW_ONLY`, `INSPECTION_ONLY`, `REASSIGNED_SOURCE_LANE`, `SUPERSEDED`, `AT_TEST`, `TEXTBOOK`, `ANALYTIC_THREE_BAND`, `NON_AUTHOR` | same | All are either charter/lane vocabulary or explicitly defined in the file. |

Cells that overstate: none. No learner-result cell, gate cell, coverage cell or disposition cell claims an executed result. Two vocabulary cells need owner allowance (`CLOSED`, `PENDING_FREEZE`) and one token is stylistically risky (`Accepts`). Status hygiene verdict on this axis: clean, with the three notes above.

## 8. Boundary wording scan

Python scan for source-silence and no-change forms: `sources are silent`, `sources do not`, `no source`, `nothing changed`, `did not change`, `never existed`, `does not exist`, `accounts do not`, `is silent`.

- Source-silence hits: 0 in both artifacts, apart from the rule sentences that forbid them (.md line 28; .yaml `boundary_rule.wording_forbidden`).
- "no change occurred" / "stayed the same": 2 hits, both inside quoted wrong claims that the learner must correct (T8's prompt "1858 changed only the name at the top; the way India was governed stayed the same", and .yaml line 24's prohibition). Permitted by .md section 5 rule 4 and by teaching-contract 4.13 read with the charter's negation allowance.

Finding the scan does not catch: the instrument's own promise is narrower than its practice. .md section 1 states "Boundary wording is packet-scoped only: \"the committed packet does not assert\"", but the bands use page-scoped negations: T1 "no account on the page says"; T3 "tenure and vacancy detail are not established here"; T4 "the page records no implementation and no enforceable right", "the page supplies no enforcement route"; T5 "the page does not date the title"; T6 "the page does not assert a legal dissolution"; T7 "later statutory force is not established here". None of these denies source content, so none breaches the pilot or `DR-1858-001` D4 class, and page-scoped wording is the weaker and safer form for a learner-facing key. But "the page" is not the promised form, and "not established here" has no stated referent in a transcript. One approved form is needed, for example "neither the page nor the committed packet asserts". Also note the mirror risk that item 2d raises for T3: packet-scoped refusal must not be written into a band as a positive claim that a rule did not exist.

## 9. Freeze readiness

An instrument may be frozen and administered only when all of the following exist. None is granted by this record.

| # | Precondition | State | Evidence |
|---|---|---|---|
| 1 | Instrument SHA-256 recorded, `freeze_status` set from `NOT_FROZEN` | NOT_RUN | .yaml `instrument_sha256: "PENDING_FREEZE"`, `freeze_status: "NOT_FROZEN"` |
| 2 | Owner approval of the re-keyed instrument | NOT_RUN (absent) | .yaml `owner_decisions`: "Approval of this re-keyed instrument and its packet-scoped boundary wording", status `OPEN` |
| 3 | Owner approval of the packet-scoped boundary wording, plus the page-versus-packet form in item 8 | NOT_RUN (absent) | same `OPEN` row |
| 4 | Must-fix items in item 10 applied and the artifacts re-hashed | NOT_RUN | this record is the source of those items |
| 5 | Page binding recorded | PRESENT | .md and .yaml name `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`; this reviewer recomputed 53,257 bytes and the same hash on disk |
| 6 | Claim-map hash recorded | NOT_RUN | the instrument names neither `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` nor the claim map path |
| 7 | Packet hash bound, not only the revision label | NOT_RUN | .yaml binds `evidence_revision: "POST_AUDIT_AUD1-H1858-R1"`; the pilot shows an evidence revision alone was already stale once, and the current packet is `3b424cfa...` |
| 8 | Non-author administrator nominated (not the author of the page, the instrument or the packet) | NOT_RUN (absent) | .yaml `owner_decisions`: "Nomination of a non-author administrator and the participant condition", status `OPEN`; H1858-G08 and G12 open |
| 9 | Owner dispositions for F1, F4, F5, F7, F8 | NOT_RUN (absent) | .yaml `owner_decisions` row 1, status `OPEN`; T-LP3 `BLOCKED_OWNER` |
| 10 | Recorded raw responses with two independent scorer bands | NOT_RUN | every capture field is `NOT_RUN`; .md section 6: "A result exists only as a row in section 4 with captured words and a frozen instrument hash." |
| 11 | Inter-rater disagreement record exercised | NOT_RUN | .yaml `scoring_rule.inter_rater` describes it; no record exists |
| 12 | Charter acceptance | NOT_RUN | charter `charter_status: "DESIGN_CONTRACT_NOT_ACCEPTED"`; H1858-G12 `NOT_RUN` |
| 13 | Page-side verification that each cited page section carries each required element, done by someone reading the page as the instrument's own self-check 2 claims | NOT_RUN for this reviewer | this reviewer deliberately did not use page prose as authority; the check that remains is a page-reader pass by the author or the administrator, item by item |

Minimum honest set before freeze: items 1 to 4 plus 7, 8 and 9. Items 10 to 12 are A2 closure conditions, not freeze conditions, and remain outside this instrument's control.

## 10. Verdict

CHANGES_REQUESTED

Must-fix items, all in the two artifacts named in item 1:

1. Fix the PD collision. In .md section 2 and .yaml `scoring_rule`, restrict `PD` to responses where "the page does not say" is the answer to the item rather than the boundary half of a real answer, and state that boundary clauses inside a mechanism answer are banded normally. Otherwise Band 3 of T1, T2, T3, T5, T6 and T7 cannot be awarded.
2. Add the negation mirror to Band 1 wherever the charter forbids a rule in either direction. In T3 add "states that the Council had no financial power, or that the Secretary could act alone in every matter", citing H1858-G03 `blocks` and `DR-1858-001` section 3. Check T4 and T6 for the same shape; T5 and T7 already carry theirs.
3. Define band roll-up and the misconception record. State that Band 2 is not credit toward misconception correction, and require that any response repeating a targeted M writes an M-row for gate A2 whatever band it earns, covering T1 Band 2 (M1 and M2), T4 Band 2 (M4), T5 Band 2 (M5 family) and T6 Band 2 (M3).
4. Give O3 an item that tests its actual skill. Add an assurance-versus-mechanism part (T4 or a new item) using E10, E11, E12 and E13 as allowed IDs, which H1858-G02 `does_not_block` explicitly permits, or record in section 9 that O3 has no administrable item at r4.
5. Give the 1861 half of O5 an item or drop the claim. `DR-1858-001` D9 makes "treating the 1861 reform as later" part of O5's basis; no band requires it. Either add that part, naming 1861 as outside the slice with no content, or correct the O5 row.
6. Correct the O4 and O5 rows for T6, and add source attribution to T8 Band 3 so it meets O4's evidence_of_success "attributes it to an opened source".
7. Resolve F1 honestly. Either bind F1 to T8 as a learner probe with an owner disposition, or remove "says colonial rule ended or began in 1858" from T8 Band 1. In both cases fix the note's outcome reference from O1 to the outcome T8 actually serves.
8. Bind the instrument to bytes it does not currently name: add `packet_sha256` and the claim-map path and hash to .md section header and .yaml `page_under_test`.
9. Move all forbidden-content tokens out of anything a learner can see. The strings "Section 41", "1873", "1874", "1876", "1877" and "Royal Titles Act" appear in per-item boundary clauses and in section 8 `removed_text`, while .md section 3 rule 4 keeps the written prompt visible. State that the learner-visible card carries only the Prompt row, and extend the sealing rule in section 3 rule 7 from "scoring bands and allowed claim IDs" to boundary clauses and repair quotes.
10. Settle one boundary-negation form for bands, per item 8 of this record, and replace the deictic "not established here" in T3 and T7 Band 3 with a named referent.
11. Retitle the falsification column "Proposed disposition at r4, owner decision OPEN" for F1, F4, F5, F7 and F8, and add the F3 and F6 shared-binding note described in item 6.
12. Replace "Accepts" in T2 and T3 Band 3 with "Treats", and get the Sub-Architect to list or replace `CLOSED` and `PENDING_FREEZE` as allowed status tokens.

Recorded as flags outside the author's control, for the Sub-Architect: the literal reading of `04-TEST-MATRIX.md` T-LP2 against multi-mapped items (item 4 above), the M4 self-government half with no probe (item 5), and the T4 versus `depth_boundary` reading on implementation outcomes (item 2b, T4).

## 11. Closing block

(a) This is design review of an instrument, not learner evidence. No probe was administered, no response was captured, no learner exists in this record. All of `04-TEST-MATRIX.md` section 4, rows T-LP1 to T-LP10, stays `NOT_RUN` on the strength of this record (T-LP1 and T-LP3 keep their existing non-result states `PROPOSED` and `BLOCKED_OWNER`), and gate `G1-1858-A2` stays `NOT_RUN`. This reviewer closes no gate and grants no freeze.
(b) This record binds only to the two SHA-256 values in item 1: instrument .md `7f95cf7295b3ac5d7c27b2aaffd1d591db47b1cbcdff531aa131f2479ecd34d3` at 29,771 bytes, and instrument .yaml `3ac52baa576399f27c7ca3b7d85233e0dedee8e306e71bb1be40018bbf125c1a` at 28,828 bytes. Any change to either file voids every finding here. Supporting bindings: packet `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183`, charter `85ed86bb885f27c08fbf1e97fdc6e50e8e67f80eea4f2f14a9754e8c164df713`, page under test `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`.
(c) The reviewer did not author the instrument and did not edit the instrument, the charter, the packet, the gap register, the page, the claim map or any other review record. Write scope: `work/factory/subarchitect-visual/records/P-07-PROBE-ANSWERABILITY-R2.md` and nothing else. No git operation was run. Independence is family-level and nominal only, per `DR-1858-001` D11; human independence was not performed.

SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN
