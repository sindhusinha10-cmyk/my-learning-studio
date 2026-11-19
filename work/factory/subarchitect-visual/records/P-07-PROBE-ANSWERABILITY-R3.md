# P-07: Probe Answerability and Misconception Check, R3

Record: `P-07-PROBE-ANSWERABILITY-R3`
Date: 2026-11-18 (IST)
Role: R-MISCON, misconception and answerability checker, Sub-Architect for Visual and Teaching, learner-probe lane.
Position: second independent reviewer of this instrument. The reviewer did not author it, administers nothing, and closes no gate.
Topic: `history-1858`. Charter: `G1-1858`. Gate: `G1-1858-A2` (stays `NOT_RUN`; this record does not close it).
Round: 2 of this review family. Round 1 record: `work/factory/subarchitect-visual/records/P-07-PROBE-ANSWERABILITY-R2.md`.
Write scope: this file only. No instrument, charter, packet, gap register, page, claim map or other review record was edited. No git. No SVG. No image. No prompt.
Page handling: `content/draft-r4.html` was not read as an answer key and its prose was not used to derive any expected answer. Only structural facts were checked: its byte length and hash, the presence of the three section headings the instrument cites, and whether the page names the four sources it attributes claims to. Every answerability judgement below rests on the 18 committed units, the charter depth boundary, and those structural facts.

## 1. Round identification and artifact binding

This is round 2 of the same delegated review, run against bytes the author wrote after round 1. Round 1 bound to:

| Round 1 artifact | Round 1 bytes | Round 1 SHA-256 |
|---|---:|---|
| instrument .md | 29,771 | `7f95cf7295b3ac5d7c27b2aaffd1d591db47b1cbcdff531aa131f2479ecd34d3` |
| instrument .yaml | 28,828 | `3ac52baa576399f27c7ca3b7d85233e0dedee8e306e71bb1be40018bbf125c1a` |

Measured now, in Python with `hashlib.sha256` on the saved bytes read in binary:

| Current artifact | Measured bytes | Measured SHA-256 | Author claim | Match |
|---|---:|---|---|---|
| `work/factory/subarchitect-visual/deliverables/LP-01-PROBE-INSTRUMENT-R4-REKEYED.md` | 46,203 | `c8bff27cf9a436a946da23fc8a9e0eeff39630e6c4191edcf22cdbea2035fa18` | 46,203 / `c8bff27c...` | MATCH |
| `work/factory/subarchitect-visual/deliverables/LP-01-PROBE-INSTRUMENT-R4-REKEYED.yaml` | 44,038 | `bfd2f0c2e9c4cae132a6b0eeb58004f32281f66e4805f87bb400bc8575fcbb2d` | 44,038 / `bfd2f0c2...` | MATCH |

Both match. Nothing in this record is bound to the round 1 bytes, and the round 1 record is STALE for these bytes: every one of its twelve must-fix items was written against 29,771 and 28,828 bytes that no longer exist. It remains valid only as the specification of what round 2 had to repair.

Supporting bytes were recomputed and all match what the instrument now declares:

| File | Measured bytes | Measured SHA-256 | Instrument's stated value |
|---|---:|---|---|
| `work/topics/history-1858/content/draft-r4.html` | 53,257 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` | same |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | 25,399 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` | same |
| `work/topics/history-1858/evidence/evidence-packet.yaml` | 42,871 | `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183` | same |
| `work/topics/history-1858/charter.yaml` | 16,934 | `85ed86bb885f27c08fbf1e97fdc6e50e8e67f80eea4f2f14a9754e8c164df713` | same |

Round 1 item 8 (bind the instrument to bytes it does not name) is therefore satisfied not only in wording but in fact: the four hashes the instrument prints are the four hashes on disk. The packet hash is the current one from `PILOT-GATE-REVIEW-2026-11-18.md`, not the superseded `640972e7...` revision.

Consistency of the pair: the .md and .yaml agree on the status line, all eight prompts, all twenty-four bands, allowed claim lists, boundary clauses, coverage rows, the F1 to F8 rows, the eight repair records and the declared status vocabulary. No divergence between the two files was found in this round.

## 2. Closure table for the twelve round 1 must-fix items

| # | Round 1 must-fix | Verdict | Proving text on the current bytes |
|---|---|---|---|
| 1 | PD collision diverting Band 3 boundary answers | FIXED | .md 2.1: "`PD` is recorded only when the learner's whole answer to the item is that neither the page nor the committed packet asserts the thing asked for, with no mechanism, no relation and no boundary-plus-mechanism combination attempted." .md 2.1: "Those two halves are one answer, so such an answer is banded and is never diverted to `PD`." .yaml `page_defect_never_for` repeats the three exclusions. |
| 2 | Negation mirror missing in Band 1 | FIXED | T3 Band 1: "states that the Council had no financial power or that the Secretary of State could act alone in every matter". T4 Band 1: "calls the promise false because delivery is not shown". T6 Band 1: "asserts that the Company had already ceased trading as a commercial body". T5 and T7 keep theirs, see item 5. |
| 3 | Band roll-up undefined and no misconception record | FIXED | .md 2.2 rule 2: "Band 2 is not a fraction of Band 3 and it is not credit toward misconception correction." .md 2.2: "Any response that repeats a targeted misconception writes an M-row for gate A2, even when the answer also earns Band 2." Table covers T1 (M1, M2), T4 (M4), T5 (M5), T6 (M3), and .yaml `misconception_record.required_rows` carries the same four rows with `row_fields`. |
| 4 | O3 had no item testing its actual skill | FIXED | T4 prompt: "take two of the reported statements on the page and say for each whether it is an assurance or machinery that delivers it, and why." Allowed IDs now H1858-E10, E11, E12, E13, E18. .md 9: "T4 now requires an assurance-or-mechanism classification with the secondary source and its limit named, using E10 to E13". |
| 5 | The 1861 half of O5 had no item | FIXED | T5 prompt: "say where the 1861 reform belongs without describing what it contained." T5 Band 3: "places the 1861 council reform as a later development outside the 1858 settlement without giving its provisions." .md 9 correction 3 states the claim is now tested. |
| 6 | T6 over-claimed O4 and O5; T8 Band 3 lacked attribution | FIXED | .md 9 correction 1: "T6 no longer claims O4 or O5. Round 1 credited T6 to both, but no T6 band required a named continuity or a separated later label." Both files now map T6 to O1 only. T8 Band 3: "attributes that continuity to a source the page names rather than to the summary". |
| 7 | F1 administered inside T8 with no binding and a wrong outcome reference | FIXED | T8 field: "Falsification binding | F1, learner probe, proposed at r4, owner decision OPEN." .md 7 F1 note: "Bound to T8, which is the item that scores this error at Band 1. T8 serves O4, and the earlier note that cited O1 was wrong." .yaml `falsification_dispositions.rows[F1].binding: T8`. |
| 8 | Packet and claim-map hashes not bound | FIXED | .md header: "Evidence packet bound by bytes ... 42,871 bytes, SHA-256 `3b424cfa...`"; "Claim map bound by bytes ... 25,399 bytes, SHA-256 `fa0f6569...`". .yaml `page_under_test` carries path, bytes and SHA for page, claim map, packet and charter. All four recomputed and matched, item 1. |
| 9 | Forbidden-content tokens in learner-visible blocks | FIXED | Measured, see the token table below. .md 1: "Forbidden content is named in this file only by its category, never by its token." .md 3 rule 5: "The learner-visible card carries only the Prompt row of the item." .md 3 rule 8: "Sealing covers boundary clauses and repair quotations as well as bands and claim IDs". |
| 10 | Two boundary-negation forms and the deictic "not established here" | PARTLY | The deictic is gone from every band. T3 Band 3 now reads "neither the page nor the committed packet establishes tenure and vacancy detail"; T6 and T7 use the same form; 10 hits in .md and 6 in .yaml. But .md 1 still claims "One boundary form is settled and used everywhere in this instrument, in prompts, bands, reasons and notes ... No other silence form is used", and that is not true of the bytes: T6's prompt says "what the page does not establish about the Company as a commercial corporation", T5 Band 2 "a later year the page does not carry", T7 Band 2 "a date the page does not carry", T8 Band 1 "continuities the page does not carry", 6 such lines in .md and 9 in .yaml. .yaml `boundary_rule.wording_note` repeats the same inaccurate "One form only". |
| 11 | Falsification column read as settled and F3/F6 double binding unrecorded | FIXED | .md 7 heading: "Proposed disposition at r4, owner decision OPEN". Every row carries "owner decision OPEN". Shared-binding note: "F3 and F6 share one binding on T3, and T3 is scored once, so one captured T3 response cannot evidence two separate dispositions." .yaml `column_heading` and `shared_binding_note` are identical in intent. |
| 12 | "Accepts" as a reserved token; `CLOSED` and `PENDING_FREEZE` outside vocabulary | FIXED | T2 and T3 Band 3 now begin "Treats". Measured: "Accepts" 0 in both files, `CLOSED` 0, `PENDING_FREEZE` 0. .md 4.1: "Two non-result tokens from round 1 are gone." .yaml `status_vocabulary.declared_tokens` lists 13 tokens with a source for each. `instrument_sha256` is now `NOT_RUN`, not a made-up freeze token. |

Score: 11 FIXED, 1 PARTLY (item 10), 0 UNRESOLVED, 0 REGRESSED. The author's claim of "all 12 FIXED, none declined" is accurate for 11 and overstated for item 10.

### 2.1 Forbidden-token measurement, learner-visible against sealed

Counted in Python on the saved bytes, each token separately, case-sensitive.

| Token | .md total | .md learner-visible | .md sealed | .yaml total | .yaml learner-visible | .yaml sealed |
|---|---:|---:|---:|---:|---:|---:|
| `Section 41` | 0 | 0 | 0 | 0 | 0 | 0 |
| `Section` (capitalised, any number) | 0 | 0 | 0 | 0 | 0 | 0 |
| `Royal Titles Act` | 0 | 0 | 0 | 0 | 0 | 0 |
| `Royal` | 0 | 0 | 0 | 0 | 0 | 0 |
| `1873` | 0 | 0 | 0 | 0 | 0 | 0 |
| `1874` | 0 | 0 | 0 | 0 | 0 | 0 |
| `1876` | 0 | 0 | 0 | 0 | 0 | 0 |
| `1877` | 0 | 0 | 0 | 0 | 0 | 0 |
| any other `187x` year | 0 | 0 | 0 | 0 | 0 | 0 |
| `Councils Act` | 0 | 0 | 0 | 0 | 0 | 0 |
| `1861` (permitted later-event pointer) | 17 | 1 | 16 | 14 | 2 | 12 |
| `commencement` | 4 | 0 | 4 | 6 | 0 | 6 |
| `concurrence` | 8 | 0 | 8 | 7 | 0 | 7 |
| `veto` | 4 | 0 | 4 | 4 | 0 | 4 |
| `winding` | 3 | 0 | 3 | 5 | 0 | 5 |
| `not established here` | 1 | 0 | 1 | 2 | 0 | 2 |

Classification rule used: learner-visible means inside a `Prompt` row, which is the only row that reaches the card under .md 3 rule 5 and .yaml `administration_protocol.learner_visible_card`. Sealed means a band, boundary clause, reason line, repair record, falsification row, coverage row, status table or body prose that is not read to a learner.

Findings on the measurement:

1. Every charter `out_of_scope` label of the defect class is at zero in both files, not merely absent from learner-visible rows. The strings "Section 41", "Royal Titles Act", 1873, 1874, 1876 and 1877 are printed nowhere, so no sealing failure can leak them. That is what closes item 9.
2. The one out_of_scope label that does appear is `1861`, which the charter `depth_boundary` expressly permits as a later-event pointer. Its learner-visible occurrences are 1 in .md and 2 in .yaml, both the T5 prompt ("the council reform of 1861"), with no content drawn. The remaining 16 and 12 are sealed.
3. The residual category words `commencement`, `concurrence`, `veto` and `winding` are printed only in sealed blocks, and each is a category name rather than the charter's label. A learner who saw T3's boundary clause would learn that a financial-concurrence concept exists and is forbidden, not what the rule says.
4. "not established here" survives only inside the sentences that forbid it, in .md 1 and in .yaml `wording_note` and `wording_forbidden`. There is no deictic in any band.

Judgement asked for by round 1 item 9: is the learner-visible count zero by construction or only by the author's care? It is zero by construction for every forbidden label, because the label is not present anywhere in the artifact, so there is nothing to seal. It remains procedure-dependent, not construction-dependent, for the category words and for `1861`: those are printed in sealed blocks and are kept from the learner by rule 5 (card is the prompt row only) and rule 8 (sealing covers boundary clauses and repair quotes). A sealing failure would expose a category name and a permitted later-event pointer, not a forbidden fact.

## 3. Item-by-item answerability on the current bytes

Question set per item, as in round 1: (a) ANSWERABLE, PARTLY or NOT ANSWERABLE; (b) dependency on a fact outside the 18 committed units or outside the depth boundary, quoted or "none found"; (c) forbidden content, yes or no; (d) any band that could score a learner correct while repeating a misconception, or wrong while stating the boundary.

### T1. Missing statute
a. ANSWERABLE. b. None outside the units. Allowed IDs H1858-E01, E03, E04, E06, E09 are committed, and the page carries all required elements. c. No. The boundary clause bars "an Act section, the Act's words, the Proclamation's words, or Council tenure", and the prompt asks none of these. d. Band 2 pays the M1 and M2 shapes but now writes the M-row, so the misconception is counted rather than absorbed. No learner-wrong-while-boundary case. One evidence-span defect: Band 3 requires "describes the Proclamation as an announcement of assurances", but "assurances" is carried by H1858-E10 to E13, and none of those IDs is in T1's allowed list. The element is answerable from the page (the page uses "assurance" 11 times) but not auditable against T1's own claim list. See must-fix 2.

### T2. Reversed order
a. ANSWERABLE. b. None found. E01 and E09 are committed; the one-secondary-textbook element is E09's own `single_source: true` plus its limit "Both dates remain secondary and unconfirmed against an official record". c. No. d. Band 3's boundary half is now banded, not diverted to `PD`. No targeted misconception is bound, so a fusion answer writes no M-row; that is a coverage question, not a scoring fault. See item 11, recommendation B.

### T3. Council limits
a. ANSWERABLE. b. None found. E04 gives the fifteen and the powers limit, E05 the eight and seven account with `single_source: true` and "No second source in this pack corroborates the eight and seven account", E14 the India Office financing. c. No. d. Band 1 now catches both financial directions, so a learner can no longer assert the negation and still bank credit. Band 2's "says the details are unknown without naming what the page does assert" is a partial, not a pass. Band 3 awardable, see item 4.

### T4. 1860 petition, with assurance against mechanism
a. PARTLY. b. The facts are inside the units: E10 to E13 support the classification, E11 and E12 their limits, E12 the later recruitment restriction. The conflict is with the charter's own boundary, not with the units. Charter `depth_boundary`: the learner explanation "must not supply ... implementation outcomes". T4 Band 3 requires the learner to keep "the later recruitment restriction in its later period rather than redating it to 1858", which is an implementation outcome after 1858, and the depth boundary's permitted later-event list is "1861, the Royal Titles Act and the later imperial proclamation", which does not include the recruitment restriction. c. No forbidden token. d. Yes, one real case: a learner who obeys the depth boundary and declines to supply the later recruitment restriction cannot reach Band 3, and will be scored Band 2 or Band 1 for doing what the charter boundary asks. This is the "wrong while stating the boundary" shape. See must-fix 1.

### T5. Later imperial title claim and later council reform
a. ANSWERABLE. b. None found. E07 supplies the customary-versus-statutory distinction and the limit "Does not establish whether the Viceroy designation had statutory force at any later date", E08 the office, E18 the 1861 separation. c. No. No year and no statute name is printed. d. Band 2 pays the M5 merge and the invented later year, and now writes the M5 row. Band 1 catches both over-denial and 1858-origin acceptance. Minor scoring hole: Band 2's three listed shapes do not include simple omission of the 1861 half, so a learner who rejects the 1858 origin and states the non-date but omits 1861 falls between the rows unless the scorer applies .md 2.2 rule 2 ("at least two of the item's corrections"). The general rule rescues it; the item row should say so. See must-fix 3.

### T6. Company in 1862
a. ANSWERABLE. b. None found. E01 gives the transfer and the legal-form limit, E06 the end of dual control, E18 the later-reform separation; the charter `out_of_scope` line "A claim that the Company was legally dissolved in 1858" grounds the boundary. c. No. d. Band 2's "infers either a legal dissolution or a surviving commercial role" is M3 and now writes the M3 row. Band 1 catches both the "still governed" and the "already ceased trading" directions. E18 is in the allowed list but no band element uses it; that is an unused allowance, not a defect.

### T7. Governor-General title
a. ANSWERABLE. b. None found. E07 gives the continued office, the representation wording and the later-force limit; E08 gives Canning and the appointment-date limit. c. No. d. Band 1 catches the over-denial "no Viceroy existed" and the invented second office; Band 2 catches treating the designation as statutory and inventing a date. Neither direction can pass. Band 3 boundary form is the settled packet-scoped one.

### T8. Continuity audit
a. ANSWERABLE. b. None outside the units. E01 and E06 give the authority change, E07 the documented continuity, and E15 is excluded by name ("the service continuity is the H1858-E15 inference, which the recap excludes"). The source-attribution element depends on the page naming a source; checked structurally, the page names Grover, Spectrum, Banerjee-Dube and NCERT, so the element is groundable. c. No. d. Band 3 now requires the attribution O4's evidence wording asks for. Band 1 scores the F1 error under an explicit binding. Band 2's "a continuity with no source attribution" is a partial, not a pass.

Summary: T1 to T3 and T5 to T8 ANSWERABLE (7 items); T4 PARTLY; 0 NOT ANSWERABLE. Dependency outside the 18 units: none found in any item. Dependency outside the depth boundary: one, in T4 Band 3. Forbidden content demanded: none in any item, by token measurement and by reading.

## 4. The PD collision: worked example through the bands

This is an authored illustration, not a learner response. No learner exists in this record.

Take a T3 answer: "Fifteen is what the textbook says. The eight and seven account is one textbook only, with no second source in the packet. Neither the page nor the committed packet establishes tenure or vacancy rules. Neither establishes any concurrence or veto rule either way, though India Office salaries and pensions came from Indian revenues as one textbook states."

Walk it through the current rules:

1. .md 2.1 first sentence asks whether the whole answer is a bare "neither the page nor the committed packet asserts the thing asked for". It is not. The answer states size, selection, the single-source limit, the absence of tenure detail, the financial boundary and the financing fact.
2. Exclusion 2 applies: "A response that contains any band-eligible mechanism statement, however partial." The first and last sentences are mechanism statements. `PD` is unavailable.
3. Exclusion 1 applies: the boundary sentence is one half of a mechanism-plus-boundary answer, so "the boundary sentence is read as one of the required Band 3 elements."
4. All four Band 3 elements are present, in the learner's own words: size as textbook description, eight and seven as one textbook with no second source, tenure and vacancy not established in the settled form, financial rule refused with the India Office financing fact.

Result: Band 3. Under the round 1 rule the same answer could have been recorded as `PD` because it contains the phrase "does not establish". That diversion is now barred.

The same structure holds for the other five Band 3 rows that require a boundary half. T1: mechanism plus "neither the page nor the committed packet asserts that the announcement created the offices" is banded, not `PD`. T2: mechanism plus "not confirmed against an official record" is banded. T5: title rejection plus "neither the page nor the committed packet dates the title" is banded. T6: transfer plus "neither ... asserts a legal dissolution" is banded. T7: continuity plus "neither ... establishes later statutory force" is banded. Conclusion: the new definition does make Band 3 of T1, T2, T3, T5, T6 and T7 awardable, and the collision is closed.

One residual reading risk, not a collision: a learner whose entire T3 answer is "neither the page nor the packet establishes any of that" is still recorded `PD` under 2.1, because the whole answer is the bare form. That is the intended case, since the item then failed to ask an answerable question. It is not the Band 3 answer above.

## 5. Negation mirrors

| Item | Both-directions shape required? | Current Band 1 text | Verdict |
|---|---|---|---|
| T3 | Yes, H1858-G03 `blocks` both "required concurrence" and "could act alone in every matter" | "States a concurrence or veto rule, states that the Council had no financial power or that the Secretary of State could act alone in every matter" | PRESENT |
| T4 | Yes, M4's positive assertion and the over-denial of the promise | "Says the Proclamation gave him a legal right ... calls the promise false because delivery is not shown" | PRESENT |
| T6 | Yes, dissolution, surviving commercial role and continued governing role | "Says the Company still governed after 1858, says the settlement legally dissolved the Company, or asserts that the Company had already ceased trading as a commercial body" | PRESENT |
| T5 | Yes, over-denial and acceptance of the 1858 origin | "Treats the 1858 origin as correct, claims that no title of any kind existed" | STILL CARRIES |
| T7 | Yes, over-denial and the invented second office | "Concludes that no Viceroy existed, or invents a separately staffed second office" | STILL CARRIES |

All three items named in round 1 now carry the mirror, and the two that already carried it were not damaged by the repair.

## 6. Coverage of outcomes and misconceptions

Every row below is a design mapping. Nothing here is a result.

### 6.1 Outcomes

| Outcome | Charter evidence_of_success | Instrument items | Allowed IDs across those items | Assessment |
|---|---|---|---|---|
| O1 | "Correct before-and-after structure, with a visible limit where a fact is secondary-only." | T1, T3, T6, T7, T8 | E01, E03, E04, E05, E06, E07, E08, E09, E14, E18 | SERVED. T1 and T3 carry the structure and the qualifier; T6 the transfer with the legal-form limit; T7 the office continuity; T8 the change-and-continuity form. |
| O2 | "Assigns statements to the correct instrument and explains why." | T1, T2 | E01, E03, E04, E06, E09 | SERVED. E02 and E10 are unused for O2, which does not weaken it because the instrument distinction is carried by E09 and E01. |
| O3 | "Classification gives a verified paraphrase, not a quotation, and separates promise from implementation." | T4 | E10, E11, E12, E13, E18 | SERVED. The classification part and the reason requirement are now in Band 3. This was the round 1 material gap and it is closed. |
| O4 | "Names a documented continuity and attributes it to an opened source." | T8 only | E01, E06, E07 | SERVED, with a single point of failure. Band 3 now requires the attribution. Because O4 has one item, any future change to T8 removes O4 coverage. |
| O5 | "Flags the imperial title as undated here and the 1861 reform as later, without inventing a date for either." | T5, T7 | E07, E08, E18 | SERVED. T5 carries both halves; T7 carries the customary-versus-statutory half. |

Outcomes with no administrable item: none. The round 1 gap at O3 and the round 1 half-gap at O5 are both closed.

### 6.2 Misconceptions

| M | Charter statement | Charter probe_ids | Instrument mapping | Assessment |
|---|---|---|---|---|
| M1 | "The Act and the Proclamation are one instrument." | T1 | T1 | FIXED and fully tested. Band 1 "treats the London Council and the Indian council as one body"; Band 3 separates the instruments. |
| M2 | "The Proclamation created the new offices." | T1 | T1 | FIXED and fully tested. Band 1 "says the Proclamation created the London offices". |
| M3 | "The Company was legally dissolved in 1858." | T6 | T6 | FIXED and fully tested. Band 1 "says the settlement legally dissolved the Company". |
| M4 | "1858 brought self-government or enforceable individual rights." | T4 | T4 | HALF TESTED. The enforceable-rights half is tested by T4 Band 1 and Band 2. The self-government half has no band in any item, so gate A2's M4 condition is not met as the charter states it. |
| M5 | "The imperial title dates from 1858. The Royal Titles Act is later, and the title was proclaimed later still." | T5 | T5 | PARTLY TESTED. The 1858-origin clause is tested. The later-date clauses cannot be administered, because `DR-1858-001` D9 forbids requiring any later date. That is correct discipline, but it means the statement as written is only one third administrable. |

Against the charter's own mapping line: "Auditor 2 R1 recommended M1 to T1, M2 to T1, M3 to T6, M4 to T4 and M5 to T5." The instrument's mapping is now identical to that line, item for item. Zero mapping deviation. The round 1 proposal to bind M1 to T2 was not adopted, so no PROPOSED mapping change is needed to reconcile the instrument with the charter. The remaining mismatches are inside the charter statements, not in the mapping:

- PROPOSED charter wording change R3-A: split M4 into "1858 brought enforceable individual rights" (administrable at T4) and "1858 brought self-government or representative control" (no probe at r4). Until it is split, the M4 row should read PARTLY_PROBED rather than a bare `MAPPED_NOT_ADMINISTERED`.
- PROPOSED charter wording change R3-B: split M5 so the administrable clause ("the imperial title dates from 1858") is separate from its later-period context. The current single statement cannot be fully administered under D9.
- PROPOSED charter wording change R3-C: reword `04-TEST-MATRIX.md` T-LP2, see item 11.
- PROPOSED charter wording change R3-D: if the owner wants a second M1 observation, T2 is available, but recommendation B in item 11 advises against it.

The coverage rows themselves currently present M4 and M5 as unqualified mappings. That overstates what the instrument can evidence. See must-fix 4.

## 7. Falsification statements F1 to F8 on the current bytes

| F | Pilot table | Instrument disposition | Match | Reviewer check |
|---|---|---|---|---|
| F1 | `SUPERSEDED` | `LEARNER_PROBE`, proposed, binding T8, owner decision OPEN | DELIBERATE DEVIATION, recorded | The pilot retired F1. The instrument re-proposes it as a probe because T8 Band 1 scores it. That is a change to an inherited owner-level disposition, so it can only be a proposal, and it is labelled as one in both files. Requires no outside fact. The outcome reference is now corrected to O4. |
| F2 | applicable learner probe | `LEARNER_PROBE`, binding T1 | Match in substance | Label normalised to `03-TEACHING-CONTRACT.md` 6.5. Requires no outside fact. |
| F3 | re-based learner probe | `RE-BASED learner probe`, binding T3 | Match | Requires no outside fact; the learner states the page's limit, not a statute. |
| F4 | reassigned to source lane | `REASSIGNED_SOURCE_LANE`, `administrable_at_r4: "no"` | Match | Correct. E13's limit "The exact legal scope and wording of the exception are not established". |
| F5 | inspection only | `INSPECTION_ONLY`, `administrable_at_r4: "no"` | Match | Correct, and genuinely an inspection against E12 wording. |
| F6 | re-based learner probe | `RE-BASED learner probe`, binding T3 | Match | Requires no outside fact. The shared-binding note with F3 is recorded and the double count is explicitly barred. |
| F7 | review only | `REVIEW_ONLY`, `administrable_at_r4: "no"` | Match | Correct; CFR-02 and H1858-G06 keep edition identity in the source lane. |
| F8 | at test | `AT_TEST`, `administrable_at_r4: "no"` | Match | Correct; H1858-G10 records retrieval evaluation as `NOT_RUN`. |

Learner-administrable claims that need an outside fact: none. F1, F2, F3 and F6 are carried by the page and the committed units. Owner dispositions assumed rather than requested: none. The column heading is "Proposed disposition at r4, owner decision OPEN", every row carries `owner_decision: "OPEN"`, and `open_blockers.owner_decisions` lists "Disposition of F1, F4, F5, F7, and F8" as `OPEN`. `04-TEST-MATRIX.md` T-LP3 remains `BLOCKED_OWNER`, which is the correct posture.

## 8. Status hygiene

Python scans of both files, then a read of every hit.

| Token or pattern | .md | .yaml | Finding |
|---|---:|---:|---|
| `NOT_RUN` | 46 | 45 | Correct default. Every item status, coverage row, capture field and `gate_state.status` reads `NOT_RUN`, and `instrument_sha256` is `NOT_RUN` rather than a placeholder. |
| `PROPOSED` | 2 | 11 | Instrument status and falsification proposals only. Consistent. |
| `OPEN` | 14 | 16 | Owner decisions. Matches the gap-register convention. No gate or outcome cell claims it. |
| `BLOCKED` | 1 | 0 | Declaration row only; the instrument says it is not used as a result here. Accurate. |
| `UNVERIFIED` | 1 | 1 | H1858-E15 declaration only. Accurate to the packet. |
| `UNTESTED` | 1 | 0 | Declaration row, marked not used. Accurate. |
| `LEARNER_PROBE`, `INSPECTION_ONLY`, `REVIEW_ONLY`, `REASSIGNED_SOURCE_LANE`, `AT_TEST` | 13, 2, 3, 2, 2 | 11, 2, 3, 2, 2 | All from contract 6.5, used as dispositions only. |
| `SUPERSEDED` | 1 | 0 | Declared in the vocabulary table but no longer used as any disposition. A declared-but-unused token, not a fault. |
| `MAPPED_NOT_ADMINISTERED` | 6 | 6 | Charter `misconception_targets` vocabulary. Used on the five M rows plus the declaration. |
| `PD` | 13 | 6 | Defined and restricted at 2.1. No `PD` is recorded as a band. |
| `READ_ONCE_NO_NOTES` | 2 | 1 | Participant condition value, defined. |
| `NON_AUTHOR`, `DESIGN_ARTIFACT`, `SAME_MODEL_FAMILY`, `NOT_FROZEN`, `ANALYTIC_THREE_BAND`, `TEXTBOOK` | 0 or header | 1 to 2 each | Classification and field values, not result tokens. They are used correctly but three of them (`NON_AUTHOR`, `DESIGN_ARTIFACT`, `SAME_MODEL_FAMILY`) are not enumerated in the declared token table. See must-fix 5. |
| `PASS` as a status or verdict | 0 | 0 | None. `passed` occurs twice in each file inside a prompt as narrative ("a candidate is passed over"), which is not a status. |
| `APPROVED` / approval language | 0 | 0 | One `approved` in .md, inside "no owner has approved the instrument". Correctly negative. |
| `RELEASE` and any release form | 0 | 0 | None. |
| `ACCEPT` as a verdict | 0 | 0 | One `accepted` in each file, inside "the charter is not accepted" and "Charter not accepted". Correctly negative. |
| `CLOSED` / `PENDING_FREEZE` | 0 | 0 | Both gone, as claimed. |

`NOT_RUN` count: 46 in .md and 45 in .yaml. No cell overstates an executed result. No learner, administration, approval or gate movement is claimed. The only vocabulary findings are the three unenumerated classification values (must-fix 5) and one cross-file difference worth recording: `04-TEST-MATRIX.md` T-LP3 uses `BLOCKED_OWNER` while the instrument records the same state as `OPEN`. Both are honest; they are different vocabularies for one condition, and the instrument should say so once rather than leave a reader to reconcile them.

## 9. Boundary wording

1. Source-silence universal negatives: zero outside the sentences that forbid them. .md 1 and .yaml `wording_forbidden` name the class and bar it; no band, prompt or reason denies that the sources say something.
2. Deictic "not established here" without a named referent: zero in bands and prompts. The string survives once in .md and twice in .yaml, each time inside the rule that prohibits it. The round 1 defect is closed.
3. Page-scoped negations remain in six .md lines and nine .yaml lines, all of the form "the page does not carry" or "the page does not establish": T5 Band 2, T6 prompt, T7 Band 2, T8 Band 1, the A2-D4 and A2-D5 repair rows, and the transfer design rule. Each is page-scoped rather than source-scoped, so none denies source content and none breaches the pilot or `DR-1858-001` D4 class. But the file twice claims that only one form is used. That self-description is inaccurate. See must-fix 6.
4. Mirror risk: the settled form "neither the page nor the committed packet asserts" is a scoped absence and does not become a positive claim that a rule did not exist. T3's Band 3 pairs the financial refusal with the India Office financing fact, which keeps the refusal scoped. T6's Band 3 pairs the dissolution refusal with the transfer. The mirror risk from round 1 is not present in the current wording.

## 10. Freeze readiness

None of these is granted by this record. An instrument may be frozen and administered only when all of the following hold.

| # | Precondition | State | Evidence |
|---|---|---|---|
| 1 | Instrument SHA recorded and `freeze_status` moved off `NOT_FROZEN` | NOT_RUN | .yaml `instrument_sha256: "NOT_RUN"`, `freeze_status: "NOT_FROZEN"` |
| 2 | Owner approval of the re-keyed instrument | NOT_RUN | `owner_decisions`: "Approval of this re-keyed instrument and its settled boundary wording", `OPEN` |
| 3 | Owner approval of the boundary wording, including the page-only forms in item 9 | NOT_RUN | same `OPEN` row |
| 4 | Must-fix items in item 13 applied and the pair re-hashed | NOT_RUN | this record is the source of those items |
| 5 | Page bound by bytes | PRESENT | 53,257 bytes, `dfb01b45...`, recomputed and matched |
| 6 | Claim-map bound by bytes | PRESENT | 25,399 bytes, `fa0f6569...`, recomputed and matched |
| 7 | Packet bound by bytes, not only by revision label | PRESENT | 42,871 bytes, `3b424cfa...`, recomputed and matched |
| 8 | Charter bound by bytes | PRESENT | 16,934 bytes, `85ed86bb...`, recomputed and matched |
| 9 | Non-author administrator nominated | NOT_RUN | `owner_decisions`: "Nomination of a non-author administrator and the participant condition", `OPEN`; H1858-G08 and G12 open |
| 10 | Owner dispositions for F1, F4, F5, F7, F8 | NOT_RUN | `owner_decisions` row 1, `OPEN`; T-LP3 `BLOCKED_OWNER` |
| 11 | Sub-Architect ruling on the T4 depth-boundary conflict | NOT_RUN | must-fix 1; no ruling exists |
| 12 | Ruling on the M4 self-government half and the M5 later-date clauses, or a qualified coverage row | NOT_RUN | must-fix 4; no ruling exists |
| 13 | Recorded raw responses with two independent scorer bands | NOT_RUN | every capture field is `NOT_RUN` |
| 14 | Inter-rater disagreement record exercised | NOT_RUN | described in `scoring_rule.inter_rater`; no record exists |
| 15 | Charter acceptance | NOT_RUN | charter `charter_status: "DESIGN_CONTRACT_NOT_ACCEPTED"`; H1858-G12 `NOT_RUN` |

What specifically still blocks freeze: items 1 to 4 and 9 to 12. Items 5 to 8 are now closed. Items 13 to 15 are gate A2 closure conditions outside this instrument's control. The instrument is materially closer to freezable than in round 1: the byte binding is complete, the forbidden tokens are gone, and the PD and misconception-record machinery is sound.

## 11. The two escalated questions: recommendations only

I do not decide either question. Both belong to the Sub-Architect.

### A. The `04-TEST-MATRIX.md` T-LP2 literal-reading conflict

The row reads: "Each item maps to exactly one outcome O1 to O5 or one misconception M1 to M5". On the current bytes T1 maps to two outcomes and two misconceptions, T7 maps to two outcomes, and T2, T3, T4, T5, T6 and T8 each map to one outcome, with T4 and T5 also carrying one misconception. A literal reading therefore fails T1 and T7 outright and fails the "exactly one" half for T4 and T5.

Recommendation: reword T-LP2 to "Each item maps to at least one outcome O1 to O5, and every misconception target is one of M1 to M5". Reasoning: (i) the row is a coverage test, not a scoring constraint, and the charter's own model has several items per outcome and `probe_ids` lists per misconception; (ii) pruning instead of rewording would delete T1 as an O2 item and leave O2 with T2 alone, and would strip M1 and M2 from their only tested item, which lowers coverage to satisfy a wording artefact; (iii) the instrument already records the conflict openly in .md 9 note 1 and .yaml `open_design_notes`, so the honest minimum is a matrix edit, not an instrument edit. If the Sub-Architect prefers pruning, the cheapest compliant version is to designate one primary outcome per item in the capture table and keep the secondary mapping as a note; that satisfies "exactly one" without losing coverage. Do not change the matrix and the instrument in the same round without re-hashing both, because T-LP2 is a test row that binds future runs.

### B. The M1 to T2 mapping

The charter binds M1 to T1 only. T2 Band 1 reads "Fuses the two events, dates the transfer to the reading, or presents either date as officially confirmed". That is a sequence and attribution error. M1 is an instrument-identity error: "The Act and the Proclamation are one instrument." Fusing two events in time is not the same failure as treating two instruments as one, and teaching contract 5.3 requires the failure type to be named correctly.

Recommendation: keep the charter mapping unchanged, M1 to T1 only, and do not add M1 to T2. Reasoning: (i) binding M1 to T2 would make a T2 fusion answer write an M1 row that the item does not evidence, inflating the misconception count that gate A2 depends on; (ii) the instrument already records the T2 fusion as an observation in .md 9 and in the T2 `misconception_row`, which preserves the information without over-claiming; (iii) if a second M1 observation is ever wanted, the clean route is a new item that asks directly whether the Act and the Proclamation are one instrument or two, not a re-label of T2. If the owner nevertheless binds M1 to T2, the T2 Band 1 text and the M1 statement should both be rewritten first so the failure types match.

## 12. Convergence across rounds 1 and 2

Did the repair close the class of defect or move it? It closed the dominant class and moved a smaller one.

Class 1, invented or out-of-boundary expected answers: CLOSED on the bytes. Round 1 found per-item demands that the packet does not support, and the pilot found five. The current key prints no forbidden label at all, all eight repair records state what was removed, and every Band 3 element I checked traces to a committed unit except the T1 allowed-list gap. The boundary form is settled for boundary clauses, and the PD and M-row machinery now makes the bands auditable.

Class 2, coverage claims wider than the evidence: MOSTLY CLOSED. O3, O4 and O5 were repaired with actual band elements rather than relabelling, and T6's over-claim was withdrawn. What remains is narrower: the M4 and M5 coverage rows still read as unqualified mappings while the charter statements are only partly administrable, and O4 now rests on a single item.

Class 3, the instrument's account of itself: MOVED, not closed. Round 1's version promised a boundary form it did not use everywhere; the current version promises one form and still uses page-only forms in six and nine places, and declares a token table that omits three classification values. This is a self-description defect, not a content defect, but it is the same family.

Residual class that same-family review cannot settle: whether each page section actually carries each element the "Administrable at r4" reasons assert. I verified only the three headings, the source names and the presence of a table. Element-level page confirmation needs a reader who is not the author and not this reviewer, and it is `NOT_RUN` here. Second residual: whether the T4 depth-boundary conflict is real to the Sub-Architect's intent, which is a ruling, not a review finding. Third: the charter statements for M4 and M5 need an owner edit that no instrument can supply.

Is a third author round worth running? Yes, but a narrow one. Two instrument-internal items (T1 allowed-list span, T5 Band 2 wording) and two self-description items (the one-form claim, the token table) are cheap to fix and do not require re-keying. The T4 depth-boundary item and the M4/M5 coverage qualifications need a ruling first; an author round cannot close them alone. A third round scoped to those four text fixes and the two rulings would be worth its cost. A third full re-key would not be.

## 13. Verdict

CHANGES_REQUESTED

Must-fix items, all in the two artifacts named in item 1, none requiring a new evidence revision:

1. T4 Band 3 versus the charter depth boundary. Band 3 requires the learner to keep "the later recruitment restriction in its later period rather than redating it to 1858", which is an implementation outcome, while `charter.yaml` `depth_boundary` says the learner explanation "must not supply ... implementation outcomes" and permits naming only "1861, the Royal Titles Act and the later imperial proclamation" as later events. Obtain a Sub-Architect ruling that E12's later recruitment restriction may be named as a later event; if the ruling is no, remove that element from T4 Band 3 so a boundary-compliant learner can reach Band 3. Do not resolve this by widening the depth boundary in the instrument.
2. T1 allowed claim IDs do not cover T1 Band 3. Band 3 requires "describes the Proclamation as an announcement of assurances", but the assurances are H1858-E10 to E13 and T1 allows only E01, E03, E04, E06, E09. Add E10 or E12 to T1's allowed list, or narrow Band 3 to "describes the Proclamation as an announcement", so the band and the allowed list cannot contradict each other.
3. T5 Band 2 does not cover simple omission. Add "or omits one of the required elements" so the item row matches .md 2.2 rule 2 ("at least two of the item's corrections") and a scorer has no gap between Band 3 and the three listed Band 2 shapes.
4. Qualify the M4 and M5 coverage rows. Both files currently present them as unqualified `MAPPED_NOT_ADMINISTERED` mappings. Mark M4 as half tested, because the self-government half has no band in any item, and M5 as partly administrable, because the later-date clauses cannot be required under `DR-1858-001` D9. Until the charter statements are split, the coverage table overstates what gate A2 can count.
5. Finish the declared-token table. `NON_AUTHOR`, `DESIGN_ARTIFACT` and `SAME_MODEL_FAMILY` are used as values but are not in `status_vocabulary.declared_tokens`, while the table's own claim is that no token is used silently. Either enumerate them as classification values or state that the table covers result tokens only. Add one line reconciling `OPEN` with the matrix's `BLOCKED_OWNER` for the same owner condition.
6. Correct the one-form claim. .md 1 says "One boundary form is settled and used everywhere in this instrument, in prompts, bands, reasons and notes ... No other silence form is used", and .yaml `boundary_rule.wording_note` says "One form only". Six .md lines and nine .yaml lines use page-only forms ("the page does not carry", "the page does not establish"). Either normalise those lines to the settled form or amend the claim to say the settled form governs boundary clauses and Band 3 elements, with page-scoped wording allowed for invented detail. Both forms are safe; the self-description is not accurate.

No item in this list touches the page, the packet, the charter, the gap register or the claim map. Items 1 and 4 require a Sub-Architect ruling before they can be closed; items 2, 3, 5 and 6 are within the author's authority.

## 14. Closing block

(a) This is design review of an instrument, not learner evidence. No probe was administered, no response was captured, and no learner exists in this record. Every row of `04-TEST-MATRIX.md` section 4, T-LP1 to T-LP10, stays `NOT_RUN` on the strength of this record (T-LP1 remains `PROPOSED` and T-LP3 remains `BLOCKED_OWNER`), and gate `G1-1858-A2` stays `NOT_RUN`. This reviewer closes no gate, grants no freeze, and is not a learner.

(b) This record binds only to the two hashes measured in item 1: instrument .md `c8bff27cf9a436a946da23fc8a9e0eeff39630e6c4191edcf22cdbea2035fa18` at 46,203 bytes, and instrument .yaml `bfd2f0c2e9c4cae132a6b0eeb58004f32281f66e4805f87bb400bc8575fcbb2d` at 44,038 bytes. Any change to either file voids every finding here. Supporting bindings measured in the same run: page `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`, claim map `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`, packet `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183`, charter `85ed86bb885f27c08fbf1e97fdc6e50e8e67f80eea4f2f14a9754e8c164df713`.

(c) The reviewer did not author the instrument and edited nothing outside this record. The instrument, the round 1 record, the charter, the packet, the gap register, the page and the claim map are unmodified by this run. No git operation was run, no SVG or image was produced, and no prompt was authored.

(d) Independence is family-level only, as `DR-1858-001` D11 records and as the instrument's own status note concedes. Human independence was not performed. The same-family limit is why item 12 names the page-element check as unsettled: this reviewer cannot certify what a same-family author asserts about page content.

SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN
