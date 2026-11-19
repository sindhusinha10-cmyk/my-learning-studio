# H20 Findings Disposition R3

Disposition ID: H20-DISP-R3-001.
Author: H20 authoring and design lead, DeepAI Legion Stream B.
Input review: `work/researcher-2/audits/H17-H20-BLUEPRINT-26776310-REVIEW.md` at commit `4f2cf0ed`, SHA-256 `ed6ca8bd...`.
Reviewed design: 190-line blueprint at commit `26776310`, SHA-256 `4e1aa9d4...`.
Current design: `H20-BLUEPRINT-R2.md`, SHA-256 `564f8a7b...`.
Current build: `h20-staging.html`, SHA-256 `a5845432...`.
Evidence packet: `H20-SOURCE-PACKET-R3.md`.
Revision: `H20-BLUEPRINT-R3.md`.
Status: DRAFT_FOR_INDEPENDENT_CHALLENGE. The author does not approve this disposition.

## 0. How to read this file

The review examined a superseded 190-line blueprint. The current R2 and frozen build are later and already repair several findings. Each disposition therefore states three things:

1. What the reviewed text said.
2. What the current R2 or build now says.
3. What R3 adds, and what remains open.

The allowed dispositions are: `REPAIRED`, `DISPUTED WITH EVIDENCE`, `PENDING WITH NAMED DEPENDENCY`, and `PARTLY REPAIRED`. A finding is `REPAIRED` only when the current artifact or the R3 revision resolves the defect at the level the review asked for. A finding is not repaired merely because a later file exists.

Summary:

| Finding | Disposition | One-line reason |
|---|---|---|
| F01 | PARTLY REPAIRED | Claim-level evidence packet supplied for the challenged claims; the full 190-row ledger is not re-verified. |
| F02 | REPAIRED for the 2026 official syllabus; PENDING for a 2024-specific document | Official clauses and pages supplied; no official 1915-1942 boundary or word caps found. |
| F03 | PARTLY REPAIRED | Four creation-ready units supplied; the other sections still carry R2-level obligations. |
| F04 | PARTLY REPAIRED | Eight goal-bound diagnostics supplied; no real learner trial was run. |
| F05 | REPAIRED in the current build and R3; PENDING independent teaching review | Positive inevitability phrases removed; a teleology audit and rule added. |
| F10 | REPAIRED for reader copy; PENDING for the ashram and officer locators | Both old claims are out of reader copy; the correct chronology and the Scott role still need named records. |
| F11 | REPAIRED | The 1935 status table, the six-majority and eight-ministry distinction, and the CP hook are correct. |
| F12 | REPAIRED for the chronology and the joint escape; PENDING for the December 1942 bombing and the distinct prison routes | Cripps is March 1942; the bombing is later; the underground list is supported without the joint escape. |
| F13 | PARTLY REPAIRED | Regional evidence supplied where it exists; Turia, Ghoda Dongri, Mandleshwar and Saraf remain pending and out of H20. |
| F14 | REPAIRED in R2 and R3 | Alliance, majority, negotiation and first-claim distinctions are stated; the Poona signatory is corrected. |
| F15 | PARTLY REPAIRED | Four representation briefs supplied; no asset was generated and no visual specialist has challenged them. |

## 1. F01, source lists presented as completed verification

**Reviewed text:** section 2 listed named works and broad page ranges as if they verified bundles of claims. There was no claim-level locator map, no edition hash, no bounded extract and no verification status.

**Current state:** R2 and the 190-row ledger give every printed fact a claim ID, a source ID, a printed chapter and page, a confidence and a gap note. That is a real improvement. What was still missing was an inspection record for the challenged claims: the exact edition, the hash, the PDF page next to the printed page, the bounded extract and a status that distinguishes VERIFIED from PARTIALLY_SUPPORTED, DISPUTED and PENDING.

**R3 repair:** `H20-SOURCE-PACKET-R3.md` supplies that record for the essential claims in F10 to F14 and for NR-01 to NR-05. Each row names the edition hash, the printed page, the PDF page, the exact extract or a bounded note, the status and the H20 disposition. It also states what was not performed, so a source that exists is not confused with a source that was inspected.

**What remains open:** the full 190 rows were not re-verified. A second reviewer must spot-check the packet and then extend the method to the rest of the ledger if the chapter is to claim full source coverage. The packet's statuses are not a substitute for an independent source review.

**Disposition:** PARTLY REPAIRED. The challenged claims now have claim-level evidence; the full ledger remains unverified.

**Retest:** an independent source reviewer opens three packet locators at random, confirms the extract and the edition hash, and checks that no VERIFIED row is supported only by a non-canonical compilation.

## 2. F02, official syllabus and examination constraints unsupported

**Reviewed text:** the old blueprint asserted a "MPPSC 2024 Revised Syllabus, Paper 1, General Studies 1, Part A, Unit 4 & Unit 5" mapping and 15-20, 50 and 200 word answer limits without a dated official document. Some sample answers exceeded their own declared band.

**Current state:** R2 rejects word caps, model-answer bands and mark-allocation tables. It does not print the old unit numbers in the body, but the inherited SpecKit and audit files still carry a "Unit 4" style anchor. The current build's meta-strip and S4 audit are inconsistent on the syllabus label.

**R3 repair:** the official MPPSC State Service Examination 2026 syllabus and its 21 January 2026 revision were downloaded from the commission's domain, hashed and read. The relevant official clauses are:

1. Preliminary Paper I, topic 1: "Independence Struggle and Indian National Movement."
2. Preliminary Paper I, topic 2: "Contribution of Madhya Pradesh in Freedom Movement."
3. Mains First Paper, Part (A) History, Unit-III: "Indian Renaissance- National Freedom Movement and its leaders" and "Freedom Movement in Madhya Pradesh."

Locators: SRC-D pages 7 and 31; SRC-E pages 31 and 32. The inspected syllabus does not prescribe a 1915-1942 boundary, a "Unit 4 and Unit 5" mapping, or 15-20, 50 and 200 word limits. Those are editorial or coaching conventions.

**What remains open:** if the owner wants a 2024 citation, the 2024 notification and syllabus must be opened and hashed. The 2026 document is not a substitute. The exam-plan pages in Devanagari did not extract reliably, so the packet does not claim to have read every instruction in the plan.

**Disposition:** REPAIRED for the 2026 official syllabus; PENDING for a 2024-specific document. No practice word band is called official.

**Retest:** an independent reviewer opens SRC-D page 7 and page 31, confirms the quoted clauses, and confirms that no "official" word cap appears in the chapter's practice design.

## 3. F03, ordered outlines not executable

**Reviewed text:** each topic had a flow and one representation need, but no bounded subunit goals, prerequisites, source-bound claim placements, chosen story developments, transitions, representation specifications or understanding checks.

**Current state:** R2 has content obligations, date discipline, claim markers, a visual register and a no-asset rule. That is more than the reviewed text but still not a full executable design for the revised sections.

**R3 repair:** four creation-ready units were added:

1. R3-U1, section 1: the return, the ashram chronology, the South African method and the three local campaigns.
2. R3-U2, section 8: the 1935 statuses, the 1937 result and the ministries.
3. R3-U3, section 9: the 1940-42 sequence, Cripps, Wardha, the underground and the aftermath.
4. R3-U4, section 10: the MP evidence tiers and the regional units.

Each unit has a goal, prerequisites, an ordered block table with a block goal, a source placement, a story development and a transition, a representation brief and a diagnostic check. The blocks are not a new mandatory template for the other sections.

**What remains open:** sections 2 to 7 and 11 to 12 still carry R2-level obligations rather than the full block treatment. That is a bounded gap, not a defect in the revised units. A full-chapter executable design needs another pass if the architect wants it.

**Disposition:** PARTLY REPAIRED. The revised units are executable; the rest of the chapter remains at R2 level.

**Retest:** an author who was not in this session can draft R3-U2 from the unit alone and should not need to invent a fact, a sequence or a diagram meaning.

## 4. F04, no goal-bound transfer tests or real independent review evidence

**Reviewed text:** recall prompts and broad model-answer rubrics did not establish diagnostic understanding or transfer. No revision-bound source or teaching return accompanied the submission.

**Current state:** R2 has a reasoning section and no answer bands, but no mapped diagnostic suite. The build's tests T1 to T6 are technical and do not test understanding.

**R3 repair:** eight diagnostics, T-R3-01 to T-R3-08, were added. Each names the goal, the prompt, the expected reasoning, acceptable alternatives, the misconception it detects and the pass criterion. The tests cover the six review errors directly: the 1915 Sabarmati claim, dyarchy at the centre, "majorities in eight", the pre-Cripps Calcutta bombing, the joint Hazaribagh escape, and the Charan Paduka and Mandleshwar claims. The coverage map shows every goal G1 to G5 has at least one diagnostic.

**What remains open:** no learner was tested. No independent teacher has scored the tests. No result is simulated. The tests are a design, not evidence of learning.

**Disposition:** PARTLY REPAIRED. The diagnostic design is supplied; real learner evidence is pending.

**Retest:** an independent teacher reads the eight prompts and explains which failure each detects; a small learner trial is run only when the owner authorises it, and its results are reported honestly.

## 5. F05, teleology and leading questions

**Reviewed text:** phrases such as "irresistible mass mobilization," "successfully balancing," "total collapse of constitutional loyalty," "elimination of enabling conditions" and "making post-war British withdrawal inevitable" prejudged contested conclusions. The reviewed blueprint said it avoided inevitability and then made withdrawal inevitable.

**Current state:** the frozen build already says "No phase led inevitably to the next" and treats the 1942 aftermath as Spectrum's interpretation. The old positive phrases are gone from reader copy. R2's learner question for FIG H20.2 is explicitly "without implying inevitability."

**R3 repair:** a phrase-by-phrase teleology audit was added, with six old phrases and their replacements. The R3 rule requires a cause to be stated as a contribution, names participants and abstainers, distinguishes rhetoric, inference and outcome, names an alternative explanation where the record supports one, and forbids "inevitable" except as a negation. The new 1940-42 prose is written under that rule, and the MP section is written under it too.

**What remains open:** no independent teaching reviewer has read the new prose for tone or leading questions. The audit is the author's own check, and the author cannot approve it.

**Disposition:** REPAIRED in the current build and in R3; PENDING independent teaching review.

**Retest:** an independent reviewer reads section 9 and section 10 and asks whether a student who rejects the chapter's causal emphasis is penalised. The answer must be no.

## 6. F10, ashram chronology and named police officer

**Reviewed text:** "Gandhi returns 9 Jan 1915; establishes Sabarmati Ashram (1915)" and "Lala Lajpat Rai assaulted by Saunders at Lahore."

**Current state:** the build prints only the January 1915 return and the October and November 1928 events. It prints neither the Sabarmati 1915 claim nor the Saunders attribution. The Saunders killing is handed to H21 in one sentence.

**R3 repair:** the source packet records the correct ashram chronology as Kochrab 1915 and Sabarmati 1917, marks it PARTIALLY_SUPPORTED and PENDING because the inspected local Spectrum print does not carry the founding, and keeps it out of reader copy. The police-officer row is DISPUTED: Spectrum calls Saunders responsible for the lathi charge, while the standard literature identifies J.A. Scott and treats Saunders as the later victim. The chapter prints neither name, which is the safe repair. H21 must open its own row if it names the officer.

**What remains open:** the CWMG or institutional record for the ashram dates, and a Lahore police, HSRA or scholarly biography for the Scott attribution. Neither was opened.

**Disposition:** REPAIRED for reader copy; PENDING for the two named locators.

**Retest:** grep the built page and the lane drafts for "Sabarmati Ashram (1915)" and "Saunders" in a lathi-charge sentence. Both must return zero reader-copy hits. The source packet must show the correct chronology and the dispute.

## 7. F11, 1935 provisions, election majorities and ministry formation

**Reviewed text:** "GoI Act 1935: Provincial autonomy, dyarchy in provinces abolished, dyarchy at federal center. 1937 Elections: Congress wins majorities in 8 provinces; Central Provinces and Berar ministry formed under Dr. N.B. Khare, followed by Pt. Ravi Shankar Shukla."

**Current state:** the build has T-05, a four-row provision and status table: All India Federation never formed; federal government never operated; provincial autonomy operative 1937 to 1939; statutory apparatus partly operative. It also separates the 716 of 1,161 result and the 1,585 seats, the six absolute majorities, the largest-party status in Bengal, Assam and the NWFP, and the eight ministries with the NWFP and Assam later. It does not name a Central Provinces premier.

**R3 repair:** the source packet confirms the status table against SRC-A printed pages 404 to 406 and confirms the result and ministry split against printed pages 410 and 411. The old "majorities in 8" is permanently replaced by "six absolute majorities and eight ministries, two later." The Central Provinces premier names are marked PENDING and are not printed.

**What remains open:** the CP premier names, if the owner wants them, need a gazetteer or assembly record.

**Disposition:** REPAIRED.

**Retest:** an independent reviewer matches every T-05 status to a source sentence and confirms that the reader copy does not say "majorities in 8" or name a premier.

## 8. F12, Cripps and underground-network chronology and identities

**Reviewed text:** the bombing of Calcutta was placed among the conditions preceding the March-April 1942 Cripps Mission; JP and Lohia were jointly described as operating after escaping from Hazaribagh; Gandhi's "post-dated cheque" quotation was used without an exact version.

**Current state:** the build gates the 1940-42 opening and does not print the Calcutta bombing, the joint escape or the extended quotation. Section 9 opens at Wardha with a gap note because NR-01 to NR-03 were not open.

**R3 repair:** NR-01 to NR-05 are now supplied from SRC-A:

1. August Offer, August 1940, printed page 446.
2. Individual satyagraha, October 1940, printed page 441; 25,000 convictions by May 1941.
3. Cripps Mission, March 1942, printed pages 442 to 445; Japan reaches Rangoon; proposals; failure; "a post-dated cheque."
4. Wartime prices and shortages, boat commandeering, printed page 447.
5. South-East Asia reverses and evacuation, printed pages 447 to 448.

The packet marks the pre-Cripps Calcutta bombing DISPUTED and assigns it to December 1942, after the mission. It marks the joint Hazaribagh escape DISPUTED and keeps the underground list, including Usha Mehta's radio, without a prison story. The quotation is limited to "a post-dated cheque," which is the exact SRC-A wording.

**What remains open:** a dated record for the December 1942 bombing, and separate prison records or biographies for JP and Lohia. Neither is needed for the chapter's teaching point.

**Disposition:** REPAIRED for the chronology, the quotation and the joint escape; PENDING for the December bombing and the distinct prison routes.

**Retest:** an independent reviewer reads the new section 9 opening and confirms the order: 1939 resignation, August Offer 1940, individual satyagraha 1940, Cripps March 1942, Wardha July 1942, Gowalia Tank August 1942. The reviewer confirms that no pre-Cripps Calcutta bombing and no joint Hazaribagh escape appear.

## 9. F13, regional casualty, leadership and 1942 claims

**Reviewed text:** Turia casualties and names, Ghoda Dongri associations, the Mandleshwar armed jailbreak, the Saraf Bazaar firing and the complete Jabalpur administrative shutdown were stated definitively, supported only by broad file categories. Earlier uncertainty had vanished.

**Current state:** R2 and the build remove the Turia, Ghoda Dongri, Mandleshwar and Saraf claims. They keep one attributed Charan Paduka cross-reference and one attributed Vidisha 1942 sentence. The MP section has a category-level pending note with no names.

**R3 repair:** the source packet supplies what the inspected record actually contains:

1. Canonical forest programme and region-level execution: SRC-A printed page 415 and printed page 419. VERIFIED.
2. Charan Paduka: SRC-C PDF 120, 14 January 1931, Navgaon, Urmil river, Chhatarpur, Colonel Fisher, 21 killed and 26 injured. PARTIALLY_SUPPORTED, non-canonical, MED. H26 gives Singhpur and Agent Fisher; the conflict is recorded.
3. Ghunghuti: SRC-C PDF 120, Umariya, 1930, Shambhunath Shukla. PARTIALLY_SUPPORTED, MED.
4. Vidisha 1942: SRC-C PDF 119, foreign cloth burnt on Holi, Ram Sahay ji. PARTIALLY_SUPPORTED, single source, MED.
5. Manshu Ojha: SRC-C PDF 317, Gond of Ghodadongri, Betul, active in 1942. PARTIALLY_SUPPORTED, MED; cross-reference to H26 only.
6. Turia, Ghoda Dongri, Ganjan Singh Korku, the three women's names, Mandleshwar, Saraf Bazaar and the complete Jabalpur shutdown: not found in the inspected record. PENDING. The dependencies are the MP State Archives Home Political files for 1930 and 1942, the district gazetteers, the Tribal Research and Training Institute, NMML's Towards Freedom 1942 volumes and an OCR pass on the image-only files.

The cross-chapter conflict is recorded: H22 gives Gona Bai, Resso Bai and Mudde Bai; H26 gives Muddobai, Renubai and Debobai and adds Birju Bhoi. H20 inherits neither. H20 also records that H26 and the local compilation disagree on the Charan Paduka village and the officer's office.

**What remains open:** the named regional records. Until they are opened, H20 prints the programme item, the region-level execution, the attributed Charan Paduka cross-reference and the attributed Vidisha sentence, and nothing else.

**Disposition:** PARTLY REPAIRED. The unsupported claims are out of H20; the specific regional events remain pending.

**Retest:** grep the built page for Turia, Ghoda Dongri, Ganjan, Koma, Mandleshwar, Saraf and "complete shutdown." None may appear in H20 reader copy. The source packet must show the exact regional extracts and the pending dependencies.

## 10. F14, movement labels and institutional relationships

**Reviewed text:** the Khilafat Committee "merges with Congress"; satyagraha and passive resistance are equated; the boycott is described as unanimous; the Poona Pact is called a Gandhi-Ambedkar agreement while the table names signatories; early experiments use unqualified "first" labels.

**Current state:** R2 presents the Khilafat and Congress as separate bodies with separate launch dates, names the departures in 1920, and avoids "merger" and "unanimous." It does not state the Poona signatory precisely. It qualifies Champaran as "first civil disobedience of his Indian career" and Kheda's "first non-cooperation" as exam shorthand, but a general rule is missing.

**R3 repair:** section 2.8 of the blueprint states five distinctions:

1. Alliance is not merger. The Khilafat Committee launched on 31 August 1920; the Congress approved at Calcutta in September and endorsed at Nagpur in December.
2. Satyagraha is not passive resistance. The chapter may compare them; it may not use them as synonyms.
3. Majority is not unanimity. The 1920 boycott had named departures and a sceptical business section.
4. Negotiation is not signature. Ambedkar signed the Poona Pact for the depressed classes on 24 September 1932; Rajah and Malaviya were negotiators; Gandhi was in jail.
5. A first claim must name its domain. No unqualified "first" prints.

The source packet confirms the Khilafat dates and separate bodies at SRC-A printed pages 331 to 333, the departures at printed page 333, and the Poona signatory at printed page 392.

**What remains open:** a line edit in R2 if the reader copy still uses an unqualified "first." The current build mostly qualifies its first claims, but the rule is now binding for future edits.

**Disposition:** REPAIRED in R2 and R3.

**Retest:** an independent reviewer greps the built page for "merges with Congress," "unanimous," and unqualified "first." Each hit must be either absent or qualified in the same sentence.

## 11. F15, independently executable visual and story briefs

**Reviewed text:** every representation need had an intent but no sourced entities, edges, route dates, projection, scale, legend, exclusions, caption, text equivalent, provenance or print acceptance. A cause chain could make subsidiary alliance always lead to annexation; an MP map could imply historical boundaries matched the current state.

**Current state:** R2 has a visual register, one owner per ID, a no-asset rule and a decision that some sections carry no visual. It does not have full semantic briefs for the revised units.

**R3 repair:** four selected representation briefs were added:

1. R3-REP-01, T-05, the 1935 provision and status table: rows, statuses, exclusions, caption, twin, source anchors and validation.
2. R3-REP-02, STEP H20.2, the 1942 decision chain: four steps, a visible void, exclusions, caption, twin, source anchors and validation.
3. R3-REP-03, T-07, the local record: four rows, confidence labels, exclusions, caption, twin, source anchors and validation.
4. R3-REP-04, FIG H20.1, the three campaigns: entities, the constant strip, the ashram correction, exclusions, caption, twin, source anchors and validation.

No map is selected for the MP section. If a map is ever requested, it must use present-day state boundaries as an overlay and must label historical jurisdictions separately. No asset was generated.

**What remains open:** a visual specialist has not challenged the briefs, and no asset has been tested for print or accessibility. The author cannot approve the visual design.

**Disposition:** PARTLY REPAIRED. The semantic briefs are supplied; independent visual challenge and asset validation are pending.

**Retest:** an independent visual reviewer reads each brief and confirms that a worker could build the asset without inventing an entity, an edge or a date; a learner can obtain the same essential understanding from the twin alone.

## 14. Lane divergence recorded on 19 November

A second session wrote `s1-gandhi-foundation.html` (65,027 bytes, 05:28) in this staging directory under a brief that mandates SpecKit four-phase scaffolding, a 3-marker, 5-marker and 11-marker answer engine and a set of MP satyagrahas. The file is not referenced by `build/build_staging.py`, so the built page is unaffected and still hashes to `a5845432...`.

This is an ownership divergence, not a review finding. It is recorded here because two of its consequences touch findings already dispositioned:

1. The S1 file prints the Jabalpur Jhanda Satyagraha of 1923 and a 1930 jungle satyagraha as established MP history. F13 remains as dispositioned: those claims are PENDING under NR-12 and NR-13 and are not admitted to H20 without rows.
2. The S1 file carries the 3-marker, 5-marker and 11-marker answer engine. F02's objection was to calling the bands official, not to teaching answer reasoning. The blueprint's section 2.9 reconciliation governs: keep the teaching, label the band as a coaching convention, print no word cap and no mark allocation, and never let a fact live only in an answer box.

This lane did not edit, delete or overwrite that file. The controller decides which treatment of section 1 reaches canonical assembly.

## 15. Items this disposition does not claim

1. It does not claim that the full 190-row ledger is verified.
2. It does not claim that the H26 or H22 chapters are correct. Their conflicts are recorded as exposures for their owners.
3. It does not claim that the 2024 MPPSC syllabus has been inspected. Only the 2026 document was opened.
4. It does not claim a learner trial, an independent teaching review, an independent source review or an independent visual review.
5. It does not claim design acceptance, canonical promotion or publication approval.

## 16. Next required actions

1. Independent challenge of R3 and the source packet, by a reviewer who is not this author.
2. Architect decision on the challenge return: APPROVE, CHANGES_REQUESTED or BLOCKED.
3. If approved, the integrator applies the R3 rows and the patch manifest, rebuilds in staging, and reruns the technical tests.
4. Researcher opens NR-09 to NR-15 in priority order: ashram chronology, Scott and Saunders, JP and Lohia, Turia and Ghoda Dongri, Mandleshwar and Saraf, CP premier names, December 1942 bombing.
5. Validator carries the H26 and H22 conflicts to their owners without editing those chapters from this lane.

End of disposition. No em-dash and no en-dash used.
