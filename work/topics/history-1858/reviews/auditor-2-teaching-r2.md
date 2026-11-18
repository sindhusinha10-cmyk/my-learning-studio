# Auditor 2 Teaching and Transfer Review R2

Review ID: `AUD2-H1858-R2`

Reviewer: Auditor 2, independent teaching and transfer lane

Date: 2026-11-18

Branch observed: `arena/deepai-master-factory`

## Frozen target verification

| File | Expected SHA-256 | Observed SHA-256 | Result |
|---|---|---|---|
| `work/topics/history-1858/content/draft-r2.html` | `d5aa9ff0049a8fdd534120d4f80b9b45f4f6ae4aa9b23edba9f8e1836846917d` | `d5aa9ff0049a8fdd534120d4f80b9b45f4f6ae4aa9b23edba9f8e1836846917d` | MATCH |
| `work/topics/history-1858/content/draft-r2-claims.yaml` | `6e2b9cf03df6cb21b43df0d851f356f63ed1190aaacdf1ebb633b82559cb2a23` | `6e2b9cf03df6cb21b43df0d851f356f63ed1190aaacdf1ebb633b82559cb2a23` | MATCH |

The reviewer edited only this file. No other file was changed. Nothing was committed, pushed, switched or reset.

## Verdict

`CHANGES_REQUESTED`

The page itself is a strong repair. Nine of the ten R1 patches are fully applied in the learner copy, and the tenth is applied in the page but not in the claim map. Two defects remain, both minimal to fix: the claim map still describes triangles on matrix rows 2 and 3 that the page no longer draws, and the page's closing note asserts a marking convention that two of its own table rows do not meet. Neither defect is a fabrication; both are internal-consistency repairs at the same weight as the R1 count fixes.

## Per-check findings on the R1 patches

### Patch 1. E05 co-option clause

APPLIED. Zero occurrences of "co-opt" in the HTML. The E05 paragraph (line 474) now teaches only the initial-selection split and ends with the correct hold: "Appointment, tenure and later vacancy detail would need the Act itself, and that reading is not available here." No vacancy mechanism is taught anywhere. Note for the record: the packet's E05 claim_text still contains the co-option tail; the map's qualifier ("the quarantined co-option account is not repeated on the page") states the partial use honestly, so the page is compliant, but E05 is now used as a subset of its packet text and should stay that way until the Act is read.

### Patch 2 and 3. Matrix rows 2 and 3 novelty claims

APPLIED IN THE PAGE, NOT IN THE MAP. The SVG contains exactly two triangle paths: the row 1 change marker (viewBox x=889 to 907) and the legend glyph (x=18 to 34). Rows 2 and 3 carry direct text labels "after state" and "before unknown" with light before-cells reading "Not established in this packet". The svg `desc` states rows two and three "carry direct labels and no triangle". The legend reads "Triangle: authority changed", and the matrix introduction reads "A triangle marks the one row where a before-state is compared". All consistent.

Defect (essential): the claim map contradicts the frozen page in three places:
- `figure_and_twin.rows` row 2 marker: "new body, before-state not established (triangle), hatched box";
- `figure_and_twin.rows` row 3 marker: "new channel, before-state not established (triangle), hatched box";
- `figure_and_twin.encoding`: "Triangle marks a change, a new body or a new channel".

The page draws no such triangles and its legend no longer says so. The map is the authoring trace and must not describe a marker the artifact forbids.

### Patch 4. Financing start date

APPLIED. The SVG financing row carries "start not dated"; the figcaption says "its start date is not established"; the twin qualifier says "The accounts do not date when this financing began" (line 808); the recap item 7 attributes the fact to one textbook without dating its onset.

### Patch 5. Table 1 issuer

APPLIED. The column is renamed "Issuer, and where announced". Act row: "Parliament, by passage of the Act." Proclamation row: "A Queen's Proclamation, announced at Allahabad and associated with Canning." The issuer element of O2 is now present. Observation (optional): the Proclamation's issuer is known through the reported title, not through the Proclamation text; a "reported as" framing would make the basis visible, consistent with how every other instrument fact is hedged.

### Patch 6. Standfirst negative scope

APPLIED. The standfirst now reads "which promises this evidence never shows as machinery at all". The negative is scoped to this evidence rather than stated as a universal historical fact.

### Patch 7. Financial-powers limit as evidential silence

APPLIED. The limits bullet (data-claim E04 E14) reads "Nothing in the accounts settles the financial powers of the London council. A general advisory description cannot be turned into a financial concurrence rule, so this page teaches none, and the figure below draws no such link." This matches the reworded T3 key wording ("the accounts do not settle").

### Patch 8. Viceroy distinction applied

APPLIED. "What continued in India" paragraph 2: "On Grover's account the designation is presented as customary rather than a statutory title for this office; whether it later acquired statutory force is not established here." The negative PA-1 wording is absent, the E07 packet limits are respected in both directions, and T7 is now answerable from the page without inventing statutory force either way.

### Patch 9. Claim map counts and E05 qualifier

COUNTS APPLIED. Verified against the frozen HTML: `data_claim_attributes_total: 118` matches a regex count of exactly 118 `data-claim` attributes. The non-claim items sum 1 + 6 + 4 + 5 + 6 + 13 + 1 = 36 and `total: 36` matches. 18 distinct claim IDs appear on the page; the map's counts block (18 used, 17 verified facts, 3 interpretation uses, 1 interpretation-only) is consistent with the packet types. The E05 qualifier matches the page wording ("eight initial members nominated by the Crown and seven initially selected by the Court of Directors").

Remaining inconsistency: the triangle text in `figure_and_twin` described under patch 2 above, which is exactly this check's "qualifier matches the page" obligation for the figure section.

### Patch 10. Test plan rewording and mapping record

APPLIED. `04-TEST-PLAN.md`: T3 now forbids requiring the label Section 41; T5 forbids requiring a later date; T6 forbids crediting a continued-trading claim; T8 names E01 and E07 and states E15 is not required; M5's expected answer is rejection plus the evidence limit. The mapping sentence records "Auditor 2 R1 recommended ... administered none ... a review recommendation, not a result", and every probe row remains `NOT_RUN`. No administration is claimed anywhere.

### Patch 11. No Section 41 in learner copy or recap

APPLIED. Zero occurrences of "Section 41" in the HTML, including the recap. The only concurrence-rule sentences are negations ("No financial concurrence rule is stated or drawn", "not the same thing as a financial concurrence rule"), which teach the absence without naming a section. The recap has eight items; none mentions Section 41. DR-D7 is satisfied.

## Teaching and transfer review

### 1. Learner puzzle and three layers

The puzzle frame survives the repairs. The three-layer stack (authority, machinery, promises) is intact, each layer carries its claim IDs, and the page names the two collapse errors explicitly ("collapsing the second and third layers, or ... the third as if it were the first"). Sequence is sound for a learner without parliamentary background. Observation (optional): "Most confusion about 1858 comes from collapsing..." is a claim about learners, not about 1858, and no packet claim supports the word "most"; softening to "Two exam errors come from collapsing..." would remove an unfalsifiable framing sentence.

### 2. Act versus Proclamation for O2

Now sufficient on the paraphrase basis recorded in DR-D8: instrument, issuer, function and date each appear in Table 1; the order paragraph states what no account claims ("none of the accounts used here says the announcement created the Secretary of State or the Council of India"); the boundary box carries the official-record limit; Table 3 row 1 and row 2 target M1 and M2 directly.

### 3. Promises as assurances, never implementation

Held. Table 2 classifies each statement (assurance, assurance plus paramountcy, conditional assurance) and each row's fourth column states what the account does not show. The delivery test ("a rule, an office, a budget, a procedure, a record") is the strongest transfer device on the page. "Promised" and "provided" are separated by name. Paramountcy is kept inside the princes row rather than promoted to a rule.

### 4. Holds

All seven holds are carried honestly: primary Act text (boundary box, sources section), Proclamation text ("it does not quote them", "no exact wording appears anywhere"), Section 41 (absent), Council tenure (E05 paragraph and map), rights (assurance rows plus a scoped limits bullet), Company dissolution ("Nothing in the accounts used here says the Company was legally dissolved"), imperial title date ("Nothing in the accounts used here dates an imperial title to 1858"). The limits list uses the epistemic form throughout; the one residual universal-flavoured sentence, "It did not create enforceable individual rights", is immediately scoped by its second clause and matches the plan-approved wording, so it is acceptable as-is (optional tightening available).

### 5. Matrix after marker changes

Accurate and non-misleading. One triangle, one comparison row. Rows 2 and 3 label the after state directly and mark the before state unknown; the light-panel legend ("no verified before-state in this packet") is packet-scoped, not a historical silence claim. The financing row draws no body, no marker shape, and states "after only", "no before state", "start not dated". Greyscale safety of the new "after state / before unknown" labels rests on text, not colour; the actual print and greyscale proof remains a technical-lane job.

### 6. Recap

Eight items, each traceable to a claim used above (E01, E03, E04, E05, E06, E07, E08, E09, E10 to E13, E14, E18). E15 is absent. The single-textbook qualifier for the eight and seven split survives in recap item 3, and the textbook attribution for both dates survives in item 5. No new fact appears. Optional: the technical plan's recap checklist mentions an "imperial title is not dated here" entry; the current recap omits it, which is within the six-to-eight range and adds nothing, so this is noted, not required.

### 7. Claim map trace and non-claim honesty

Every factual paragraph, list item, table row, SVG label and caption carries `data-claim`; the enumerated non-claim totals were recomputed and match (36). The map's per-section claim lists, per-claim location lists and qualifier lists are consistent with the page, with the single exception of the `figure_and_twin` triangle text. One inaccuracy is on the page rather than the map: the closing note asserts "Where a claim depends on a single textbook, the page says so", but of the five `single_source` claims (E05, E09, E11, E13, E14) only E05, E09 and E14 are so marked in learner copy; the Table 2 religion row (E11) and amnesty row (E13) carry no single-textbook marker. See essential repairs.

### 8. Risky specifics

Dates: attributed to Spectrum in Table 1, in the boundary box and in the recap; `as_of` is not asserted. Council of fifteen: qualified as textbook description in prose, SVG label, twin and map. Eight and seven: labelled single-secondary four times, with no vacancy or tenure extension. Canning: named as first Viceroy with the explicit refusal to date an appointment. Viceroy label: customary-versus-statutory applied and bidirectionally bounded. Dual control: described as a description, not a statutory term, consistent with E06.

### 9. New overreach introduced by the repairs

None found in the learner copy beyond the closing-note marking claim described above, which predates r2 but is newly exposed by the stricter single-source discipline. The new issuer column, the new "this evidence" standfirst, the new evidential-silence bullets and the new direct-label markers each stay inside their claim support.

### 10. Probe answerability, assessed only

Not administered; this is a text-level judgment.

- Answerable now from the page: T1, T2, T3 (as reworded), T4, T6 (as reworded), T7 (repaired by patch 8), T8 (as reworded; office continuity plus authority change are verified content; the civil and military services continuity appears only in the labelled E15 block and is not required).
- Answerable only against the reworded keys: T5 and M5, because the page deliberately supplies no later instrument or date; the original phrasings are not answerable and must not be scored.
- Misconceptions M1 to M4 are answerable from Table 3 and the limits list; M5 as reworded.
- Nothing on the page claims any probe was run; every status remains `NOT_RUN`.

## Minimal patch list

Essential repairs:

1. In `draft-r2-claims.yaml`, `figure_and_twin.rows` row 2 and row 3 `marker` fields: drop "(triangle)"; state direct after-state labels, matching the page text "No triangle is drawn; the after state is labelled directly."
2. In the same file, `figure_and_twin.encoding`: change "Triangle marks a change, a new body or a new channel" to "Triangle marks the one compared authority change; rows without a verified before-state carry direct after-state labels."
3. In `draft-r2.html` Table 2, mark the religion row (E11) and the amnesty row (E13) as single-textbook reports, for example "one textbook reports" phrasing, or otherwise make rows 2 and 4 of Table 2 consistent with the closing-note promise. Fix by marking the rows or by narrowing the closing-note sentence; the row marking is preferred for transfer value.

Optional improvements:

4. Table 1 Proclamation issuer: "Reported as the Queen's Proclamation" to expose the title as a textbook report.
5. Standfirst and promises intro: replace "never shows" with "shows ... nowhere in this evidence" to remove the residual absolutist flavour.
6. "Most confusion about 1858 comes from..." reword to name the two errors without the frequency claim.
7. Claim map `artifact_status` (`DRAFT_R2_NOT_RELEASE_APPROVED`) versus HTML meta `artifact-status` (`DRAFT_NOT_RELEASE_APPROVED`): align the strings for the technical lane's R1 revision match.
8. Matrix row 2 twin qualifier could add one cross-reference sentence noting that row 1's Board of Control is not being asserted as the earlier checking body, to pre-empt the obvious learner question.

## Claims to remove or requalify

- No claim needs removal.
- Requalify: the closing-note sentence "Where a claim depends on a single textbook, the page says so" until E11 and E13 are marked, or mark those rows instead.
- Correct in the map only: the two residual triangle descriptions.
- Do not add: Section 41, tenure or vacancy rules, the Royal Titles Act, any later title date, exact Act or Proclamation wording, Company post-1858 corporate fate, territories or troop figures as verified rows.

## Limits

This is an AI teaching and transfer review, not human learner evidence. No probe was administered and no answer key was reused as a result. No source PDF was re-opened; all source and locator facts were inherited from `AUD1-H1858-R1`. No print, greyscale, screen-reader, keyboard, contrast, browser or build test was performed by this reviewer; the two-count dash scan above was a text-file check of the draft only and is not the X1 technical result. The reviewer edited no file other than this record.

## Gate statement

This review is not release approval. It does not close A1, A2, A3, A4 or A5. A1 remains blocked on the primary Act and a provenance-bearing Proclamation. A2 remains `NOT_RUN` because no probe was administered. A3 remains blocked on the seven-row charter deviation and unexecuted visual proofs. A4 and A5 remain `NOT_RUN`. The r2 repairs must be re-frozen at a new SHA and re-reviewed before any technical lane reads the artifact.
