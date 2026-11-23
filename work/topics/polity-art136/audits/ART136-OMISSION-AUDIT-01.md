# ART136 OMISSION AND CONSISTENCY AUDIT 01

**Auditor role:** Omission and Consistency Auditor (independent review sub-agent, not the producer)
**Subject:** The Article 136 (Special Leave Petitions) production slice
**Repo:** `F:/Code by Akshat/mppsc` (Git Bash: `/f/Code by Akshat/mppsc`)
**Branch:** `arena/deepai-master-factory`
**Repo HEAD at audit time:** `aa28d1dd5b71da59a9df057fb2b2d806ba7070c0`
**Date:** 2026-11-18
**Files audited (read in full):**
1. `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md`
2. `work/topics/polity-art136/evidence/ART136-EVIDENCE-PACK.md`
3. `work/topics/polity-art136/evidence/ART136-CLAIMS.yaml`
4. `work/topics/polity-art136/evidence/gaps.yaml`
5. `speckit/polity/article-136-slp/SPEC.md`
6. `work/topics/polity-art136/content/quick-revision.md`
7. `work/topics/polity-art136/visuals/slp-decision-tree.svg`
8. `work/topics/polity-art136/visuals/slp-decision-tree.twin.html`

**Dash status of this report:** 0 em-dashes, 0 en-dashes. Hyphen-minus only.
**Files modified by this audit:** none existing. One new file created: this report.

---

## Check A: FACT OMISSION

Method: every grounded proposition in the bare text resource and the evidence pack (claims E01 to E12) was checked against SPEC.md, quick-revision.md and the SVG pair.

Coverage table:

| Grounded proposition | SPEC | Quick revision | SVG or twin |
|---|---|---|---|
| E01 clause 1 non obstante, override of the Chapter, no certificate route | S1 beats 1 to 3 | Section 1 table and Trigger | SVG header line |
| E02 discretionary grant, "may, in its discretion" | S1 beats 1 and 5, TR1 | Section 1, Section 7, Section 8 | SVG header line |
| E03 five subject matter words (judgment, decree, determination, sentence, order) | S1 beat 4 | Section 1 row, Section 6 items 3 and 5 | Twin entry row |
| E04 any court or tribunal in the territory of India | S1 beat 4, TR3 | Section 1 row, Section 7 | Twin entry row |
| E05 clause 2 Armed Forces bar, constituting formula | S3 in full, TR7, TR8 | Section 4 in full | Twin (by absence of an excluded branch) |
| E06 discretionary, not of right; final or interlocutory; any court, not only a High Court | S1 beats 4 and 5, TR3 | Section 2 rows 1 and 2, Section 7 interlocutory row | SVG Gate 1 box |
| E07 plenary jurisdiction, very wide scope | S1 beat 5 | Section 2 row 1, Section 8 | Not needed |
| E08 sparingly, with caution, special extraordinary situations | S1 beat 5, TR4 | Section 2 row 3, Section 5, Section 6 item 4 | Not needed |
| E09 page 433 item 9, except military tribunal and court martial | Section 8 locator | Section 2 verified locator | Not needed |
| E10 page 421 discretionary paraphrase | Section 8 locator | Section 2 verified locator | Not needed |
| E11 Kunhayammed, leave stage versus appellate stage, no merger in limine, conversion at grant | S2 in full, TR5, TR6 | Section 3 in full, Section 5 | SVG whole flow, twin rows |
| E12 Pritam Singh, sparing exercise, substantial and grave injustice | S1 beat 5, TR4 | Section 2, Section 5 | Not needed |

Additional grounded material checked:

- The page locator rule (index N shows printed page N+1) and the three Laxmikanth locators 421, 422 and 433 are all carried correctly in quick-revision Section 2 and Section 9, and in SPEC Section 8.
- The clause 2 wording in quick-revision Section 1 correctly omits "decree" from the clause 2 column, matching the bare text of clause (2). Good fidelity.
- The "not possible to fetter the exercise of this power by any set formula or rule" line from printed page 422 is carried in quick-revision Section 2 (row "No fixed formula") and Section 5, but is absent from SPEC Module 1 beat 5. Low severity, because the companion carries it.
- The Constituent Assembly Debates item (GAP-ART136-05) is absent from all produced content. That is a consistent omission: the gaps file stop rule says "Do not quote and do not paraphrase the Assembly item." No remediation needed.
- The "urgent public importance" condition (CONFLICT-ART136-01) is correctly absent everywhere. Good.
- The Armed Forces Tribunal and the service statutes (Army Act, Navy Act, Air Force Act) are grounded in the bare text resource's own examples and are carried in SPEC S3 and quick-revision Section 4. Good.

**Result A: no material omission.** All mandated clusters (clause 1 non obstante and discretionary plenary power, clause 2 Armed Forces bar, Kunhayammed two gate and merger distinction, Pritam Singh sparing discipline, Laxmikanth pages 421, 422 and 433) are covered. Two low severity notes are recorded in the remediation list (items 6 and 7) but they do not by themselves block acceptance.

---

## Check B: HALLUCINATION

Every factual claim in SPEC.md and quick-revision.md was traced to the bare text, the evidence pack or the claims register.

**Grounded and correct (no issue):** the clause 1 and clause 2 quotations, the non obstante reading, the discretionary character, the final and interlocutory reach, the any court or tribunal reach, the sparing discipline quotation, the page 422 plenary passage, the page 433 item 9 locator, the two gate structure, the no merger in limine rule, the conversion at grant, the Pritam Singh proposition, the forum-not-person reading of clause 2, and the PENDING_SOURCE treatment of both reporter citations. The PENDING_SOURCE discipline is applied consistently in SPEC Section 9 and quick-revision Sections 3, 5 and 9.

**Findings (ungrounded or contradicting the evidence):**

1. **Ungrounded and factually wrong (HIGH):** quick-revision Section 1 Trigger states "Articles 132, 133 and 134 each require a High Court certificate of fitness before an appeal reaches the Supreme Court". The evidence pack's own verbatim excerpt from printed page 421 (evidence pack section 2.1, item (c)) shows that the Article 134 criminal routes (i) reversal of acquittal with death sentence and (ii) case withdrawn and death sentence do NOT rest on a High Court certificate; only route (iii) is a certificate route. The claim also appears twice more: Section 6 item 2 ("displaces the certificate requirement of Articles 132 to 134") and Section 6 item 7 ("Articles 132, 133, 134 need a High Court certificate"). SPEC S1 beat 3 gets this right (only 132 and 133 are described as certificate routes), so the companion contradicts both the verified evidence and the SPEC. This would teach an error.
2. **Ungrounded empirical claim (MEDIUM):** SPEC S1 Outcome, "In practice most of the Court's appellate docket enters through this discretionary door." No local source supports docket composition. Remove or mark as unverified colour and drop it from learner copy.
3. **Ungrounded frequency claim (MEDIUM):** SPEC S2 Mechanism 1, "The ordinary fate of a petition is dismissal in limine, and such dismissals are usually made without a speaking order." The evidence pack grounds the merger rule for dismissal in limine without a speaking order, but not any claim about what the ordinary or usual fate is. Restate without the frequency words.
4. **Ungrounded extension (LOW):** the claim that a non speaking dismissal "cannot be treated as a binding precedent on the question" appears in quick-revision Section 3 (Mechanism), the SVG "Why the distinction matters" box and the twin's last row. The recorded Kunhayammed proposition (E11) covers only the leave stage versus appellate stage distinction and the absence of merger. The precedent effect is a real doctrine but is not in the evidence pack or the bare text. Either source it properly through GAP-ART136-02 or reword to the grounded merger formulation.
5. **Locator nuance (LOW):** SPEC Section 9 row SRC-AFT-ACT-2007 says the Act is "named in `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md`". The file names "the Armed Forces Tribunal Act" without the year 2007. The derived interaction is sound; align the wording or source the year.
6. **Locator nuance (LOW):** SPEC S1 beat 3 attributes certificate granting to "Article 134A where it applies". The opened evidence (page 421 excerpt) does not name 134A; the 134A attribution rests only on secondary leads in gaps.yaml (C-ART136-09, CONFLICT-ART136-05, amendment number unresolved). Acceptable in a spec, but the learner deliverable must not state the 134A amendment attribution without clearance.

No invented page numbers, invented formulas or invented case holdings were found beyond the above. The two case citations are correctly carried as PENDING_SOURCE, not asserted.

---

## Check C: CONSISTENCY

Pairs checked: SPEC versus quick-revision, quick-revision versus SVG, quick-revision versus twin, SVG versus twin.

1. **CONTRADICTION (HIGH):** SPEC S1 beat 3 says only Articles 132 and 133 (with 134A where applicable) need a High Court certificate. Quick-revision Sections 1, 6 (twice) and the Section 7 trap row's framing say Articles 132, 133 and 134 all need one. One of the two must be corrected; the evidence favours the SPEC. See remediation item 1.
2. The two gate model is stated identically in SPEC S2, quick-revision Section 3, the SVG and the twin: Gate 1 decides only whether to grant leave; refusal in limine without a speaking order produces no merger and leaves the judgment below standing; grant converts the petition into a regular appeal; Gate 2 exercises appellate jurisdiction and merger applies there. Consistent across all four.
3. The clause 2 forum-not-person reading is consistent across SPEC S3, quick-revision Section 4 and the Section 7 trap row. Consistent.
4. The Sparing discipline (plenary power, narrow practice, no set formula) is consistent across SPEC S1, quick-revision Sections 2, 5, 6 and 8. Consistent.
5. Citation status is consistent: both reporter citations carry PENDING_SOURCE everywhere they appear (SPEC Sections 9 and 10 vocabulary, quick-revision Sections 3, 5 and 9). Consistent.
6. Page locators are consistent: 421, 422 and 433 appear only in locator form in SPEC Section 8 and quick-revision Sections 2 and 9, matching the claims register E09 and E10. Consistent.
7. The SVG says "The judgment below merges in the decree above" and the twin says "merges in the decree of the Supreme Court". Same meaning, slightly different wording. Acceptable.
8. The stale gaps file (commit `350bdf3b326b92f4402890481fad206a845c2c5c`, `blocking: true`, "Do not write clause wording, do not quote the clause") still sits beside an evidence pack and a claims register that record the bare text as verified and quote the clauses. The gap register was never updated to record closure of GAP-ART136-01 and GAP-ART136-03. The produced slice is right on the merits, but the slice's own evidence trail is internally incoherent until the register is reconciled. See remediation item 5. Note also that the bare text resource is a transcription of the official publication, not the official publication itself, so GAP-ART136-01's original acceptance evidence (an opened official page with a locator pair) is only partially satisfied; the claims register honestly records `printed_page: null` for the bare text claims.

**Result C: one contradiction (item 1), one process inconsistency (item 8), rest consistent.**

---

## Check D: SVG

Verified by parsing with `xml.etree.ElementTree` (result: well formed) and by inspection.

- **Standalone:** yes. No external `href`, no `url(http...)`, no `@import`, no `<script>`, no `<foreignObject>`. Font references are the generic stack `Arial,Helvetica,sans-serif` declared inline on each text element, so no external font is fetched and every glyph degrades to a system sans serif.
- **Valid XML:** yes, parses clean against the ElementTree parser with the SVG namespace declared.
- **Accessible text twin:** yes. `slp-decision-tree.twin.html` carries a full tabular twin (six rows, four columns) whose rows restate every fact in the drawing, with a caption, a `role="group"` and an `aria-label`. The SVG itself also carries `role="img"`, `aria-labelledby` pointing to `<title>` and `<desc>`, and the `<desc>` narrates the whole two gate flow.
- **Models the two gate flow:** yes. Gate 1 (petition, decision only on leave, no merits) branches into a closed path (refused in limine, dashed amber border, "Merger does not operate. The judgment below stands.") and an open path (leave granted, converts into a regular appeal) leading to Gate 2 (full appeal, appellate jurisdiction exercised, "Doctrine of merger applies"). The merger placement matches SPEC S2 and quick-revision Section 3 exactly.
- Cosmetic note, not a defect: the branch connector `M380 180 V204 M200 204 H560 M200 204 V228 M560 204 V228` carries one `marker-end`, so only the right subpath gets an arrowhead; the left branch line at x=200 renders without an arrowhead. Visual only; the box labels carry the meaning.

**Result D: PASS.**

---

## Check E: DASH INVARIANT

Command run over all eight slice files (python 3, counting U+2014 and U+2013):

```
polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md  EM 0 EN 0
work/topics/polity-art136/evidence/ART136-EVIDENCE-PACK.md  EM 0 EN 0
work/topics/polity-art136/evidence/ART136-CLAIMS.yaml  EM 0 EN 0
work/topics/polity-art136/evidence/gaps.yaml  EM 0 EN 0
speckit/polity/article-136-slp/SPEC.md  EM 0 EN 0
work/topics/polity-art136/content/quick-revision.md  EM 0 EN 0
work/topics/polity-art136/visuals/slp-decision-tree.svg  EM 0 EN 0
work/topics/polity-art136/visuals/slp-decision-tree.twin.html  EM 0 EN 0
```

**Result E: PASS.** Zero em-dashes and zero en-dashes in every slice file. Hyphen-minus is used throughout and is allowed.

---

## Check F: TEMPLATE BAN

The ban targets rigid phase-trigger / phase-mech / phase-outcome headings forced onto every section, while allowing narrative structures.

- **SPEC.md:** the three modules are designed with four labelled beats (Trigger, Mechanism, Outcome, Exam Trap). That is the SPEC's own authored design for the eventual module prose, stated in Section 1 as a station anchor requirement, so it is judged when the deliverable HTML is audited, not here.
- **quick-revision.md:** Sections 1 to 4 each close with the four bold labels Trigger, Mechanism, Outcome, Exam Trap rendered as labelled rows. Judgement: these are NOT headings. Each section is led by a different artefact (a two column clause comparison table, an element table, a two gate table, a question and answer table), and Sections 5 to 9 have entirely different structures (case table, answer sketches, trap matrix, recall line, status table). The four labels function as a fixed drill suffix on a drill sheet, which is a legitimate matrix format and does not violate the spirit of the ban. Caveat for the implementor: when the module HTML is assembled, these labels must not be promoted into repeated per-section headings, or the ban would then be violated in the deliverable.
- No section anywhere in the slice is titled "Trigger", "Mechanism", "Phase" or similar as a heading.

**Result F: PASS, with the promotion caveat recorded above.**

---

## VERDICT: REMEDIATION_OPEN

The slice is structurally sound, well grounded on the statutory and textbook side, dash clean, and the visual pair passes all mechanical checks. It is held open by one factual error that contradicts the slice's own verified evidence, two ungrounded empirical claims, one ungrounded doctrinal extension, and an unreconciled gap register.

## Remediation list

1. **(HIGH, required)** Fix the certificate overstatement in `work/topics/polity-art136/content/quick-revision.md` so it matches SPEC S1 beat 3 and the verified printed page 421 excerpt: Articles 132 and 133 require a High Court certificate; the Article 134 death sentence routes do not, and only the certified route under 134 does. Affected lines: Section 1 Trigger, Section 6 item 2 ("Articles 132 to 134"), Section 6 item 7.
2. **(MEDIUM, required)** Remove or explicitly unground the claim "In practice most of the Court's appellate docket enters through this discretionary door" from SPEC S1 Outcome, or source it before it reaches learner copy.
3. **(MEDIUM, required)** Remove the frequency words from SPEC S2 Mechanism 1 ("ordinary fate", "usually made") and restate the grounded rule: a dismissal in limine without a speaking order does not attract merger.
4. **(LOW, required or reworded)** The "not a binding precedent" point (quick-revision Section 3 Mechanism, SVG box, twin last row) goes beyond the recorded Kunhayammed proposition. Reword to the grounded merger formulation, or route it through GAP-ART136-02 and record the source before it is printed.
5. **(MEDIUM, required)** Reconcile the evidence trail: `gaps.yaml` still carries `blocking: true`, the stop rule against quoting clause wording, and GAP-ART136-01 and GAP-ART136-03 as OPEN, while the claims register records the bare text as OPENED_VERIFIED. Record the closure or partial closure of those gaps in a revision bound update to the gaps file or the source register, and note that the bare text resource is a transcription of the official publication without a page locator, so the original acceptance evidence for GAP-ART136-01 is only partially met.
6. **(LOW, optional)** In SPEC Section 9, align the SRC-AFT-ACT-2007 wording with what the bare text file actually names (the Act, without the year 2007) or source the year.
7. **(LOW, optional)** Add the "not possible to fetter the exercise of this power by any set formula or rule" line to SPEC Module 1 beat 5 so the spec carries the full verified page 422 quotation; the companion already carries it.
8. **(Cosmetic, optional)** SVG branch connector renders an arrowhead on only one branch; add per-subpath markers or draw two connector paths if the arrowheads are wanted on both branches.

## Sign-off

- Checks A to F: A PASS (two low severity notes), B FAIL (items listed), C FAIL on one contradiction and one process gap, D PASS, E PASS, F PASS.
- **Verdict: REMEDIATION_OPEN**, items 1 to 5 required, items 6 to 8 optional.
- Repo HEAD: `aa28d1dd5b71da59a9df057fb2b2d806ba7070c0`
- No existing file was modified by this audit; the only created file is this report.
