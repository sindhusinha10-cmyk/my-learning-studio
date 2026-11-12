# Auditor 2: Initial Polity improvement suggestions

## Scope and status

- Reviewed remote branch: `arena/fee670f7-mp`.
- Fetched commit: `588ec6e81c5fccef3cf91024920df60cd6b4db72`.
- Review date: 25 October 2026. The commit's Git author date is 12 November 2026, later than this review date. This discrepancy does not establish when its content was researched, but it should be reconciled before relying on timestamps.
- This is a targeted review of the latest sweep report and selected chapter passages, not a full chapter audit or acceptance.
- No Polity production files were edited. Reported gate results were not independently rerun.

## Positive observations

The sweep attempts to replace stale claims, distinguish unverified counts, and reconcile current affairs with chapter content. The chapter gives the learner legal text, legal controversies, MP connections and recall questions. Retain these strengths, but do not treat a mechanical gate as a substitute for a primary-source and cross-chapter check.

## Priority 1: Correct Article 156 references throughout the Governor chapter

`polity/book/src/14-state-executive.html`, lines 166 and 182, attribute continuance until a successor assumes office to Article 156(1). Lines 469 to 470 attribute the five-year term to Article 156(1). These references are wrong: Article 156(1) concerns the President's pleasure. Article 156(3) provides the five-year term subject to the article, and its proviso provides continuance until the successor enters upon office. The newly added passage at lines 463 to 470 identifies Article 156(3) as relevant but then contradicts itself.

Use the authoritative Constitution: https://www.legislative.gov.in/static/uploads/2025/07/88cca69e868e50b217f855be2fb8bdba.pdf . Correct every source, generated page, summary, figure and recall answer. Verify the reported MP High Court order independently before describing its reasoning, using the actual order and paragraph references. Add a regression fixture that distinguishes pleasure, term and continuance rather than merely searching for the article number.

## Priority 1: Resolve Article 200 count and context

The same chapter, lines 15, 31, 186 and 535, teaches four courses: assent, withhold, return and reserve. Lines 507 onward and 587 report three options under the Presidential Reference. This may involve a difference between the constitutional text's enumeration and the judgment's legal categorisation, but the reader is not told how to reconcile them. The book must quote and cite the relevant paragraphs of the actual advisory opinion, explain exactly how return relates to the enumerated options, and distinguish a Money Bill and a re-passed Bill. Do not simply replace one count with another until the primary source has been checked. Update the summary, diagrams and recall answers consistently.

## Priority 1: Prove time-sensitive claims and align the as-of date

`polity/work/CURRENT-AFFAIRS-SWEEP-01.md` states that claims were checked live on 22 October 2026, yet its verification run uses `GATE_DATE=2026-11-08`, a date later than the review date. The document gives a useful list of unresolved claims but the excerpted sweep summary does not provide direct official links and paragraph or page pins for each headline finding. In particular, independently check the alleged 2026 amendment Bill defeat and its consequences, the Election Commission litigation, Supreme Court sanctioned strength and MP Governor litigation against official Bills, parliamentary records, Gazette notices and actual judicial orders. Distinguish a present legal position from a forecast about a future election. Record the source, publication date, access date, exact location, status and affected chapter locations for every changing claim. Preserve the original report and explain the gate-date discrepancy; do not backdate verification.

## Priority 2: Repair ambiguous dating in the Sixth Schedule chapter

`polity/book/src/22-uts-scheduled-tribal-areas.html`, lines 281 to 282, says the count of ten councils is valid "at the time of reading" and says a date is given, although no date appears. A printed book cannot automatically know when it is read. Check the relevant official notifications and state the verified date, jurisdiction and whether the count concerns district councils, regional councils or both. Keep a pending label if verification is incomplete. Audit other replacements of future dates for the same problem.

## Priority 2: Reconcile the source of truth and generated outputs

The latest commit changes both `polity/book/src/` and `polity/book/`, and the repository also contains root-level chapter pages. The top-level `polity/README.md` describes an older status and includes dynamic details controls. Establish the manifest and canonical source, identify generated and legacy surfaces, rebuild through the declared pipeline, and check that corrections propagate to every served surface without overwriting separate work. Update the reader-facing instructions to the current book-only static contract, and identify any dynamic legacy pages that remain reachable. This review has not determined whether the current book itself contains JavaScript.

## Priority 2: Improve depth and learning without a universal template

- Cite Constitutional articles and provisos, CAD debate dates, judgments with paragraph pins, official MP rules and academic sources beside the relevant proposition.
- Teach each difficult question through trigger, mechanism, outcome and exam trap. Use a side-by-side table, decision tree, timeline, annotated judgment or grounded prose as appropriate.
- For Governor, show ordinary and Money Bills, reservation, return and re-passage, and Supreme Court developments with their dates and hierarchy. Do not present contested positions as settled without verification.
- For Fifth Schedule and PESA, distinguish plan approval, consultation, recommendations and ownership; verify MP-specific rules separately.
- Add exact MPPSC paper and unit anchors, official question provenance where available, distinct MPPSC and UPSC practice, and Mains answers with explicitly labelled original models.
- Keep legal detail intact. The Polity ceiling has been abolished; do not delete statutory substance to fit a word target.
- For scenes and visuals, use factual locks, static accessible SVG, adjacent complete text twins and print proofs. Clearly label reconstructed dialogue; do not imply a synthetic scene is an archival photograph.

## Independent acceptance evidence requested

Supply exact commit, commands and output for all 12 gates; prove nonempty and negative fixtures. Separately provide a sampled fact-to-primary-source ledger, source-to-topic coverage, cross-chapter contradiction report, current-affairs as-of register, asset placement and provenance, browser/mobile/A4/grayscale and screen-reader proofs. Test all 44 claimed canonical chapters against the actual manifest and explain whether 42 chapter pages excludes supporting chapters or uses a different unit of count. These are requests for evidence, not a finding that either count is wrong.

## Handoff

Implementor 1 owns correction on its assigned branch. Chief Validator or Auditor 1 independently reviews; Auditor 2 can review the return. No branch integration, agent dispatch, final certification or comprehensive fact verification has occurred in this review.
