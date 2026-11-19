# US-16 peer review: H17 S4/S5 contested-claim labelling and source-status appendix

Reviewer role: bounded non-author peer reviewer. I did not edit the chapter, the claim map, the source findings or the test suite, and I did not commit, push, send mail or switch branch. No gate is closed by this file.

Story under test: US-16, "H17 S4/S5 contested-claim labelling and per-claim source-status appendix".

Acceptance clause under test, quoted verbatim: "the table covers all 31 flagged rows, no claimed verification exceeds the repository evidence, the prose qualifications are present and readable, and a non-author checks that no qualification overstates the evidence in either direction."

## 0. Revision, re-hash, and a concurrent change during review

The brief named the chapter as 136122 bytes, sha256 8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c. I re-hashed it before reading and it matched. All narrative reading and every quotation below is bound to those bytes unless a line is marked otherwise.

While this review was running, the same path changed on disk. The current file is 136477 bytes, sha256 900cc7f17f9fe30f288a5d810b0439194047e0dd458b2ae2518581f7668d05b2, which is the blob committed in a6ccf834 ("docs(h17): add Spectrum 2020 p.125 secondary support to the S4-43 appendix row, status stays CONFLICT"). I diffed a6ccf834: the only chapter change is one table cell, the "what the repository holds" cell of row S4-43. I re-parsed the appendix and re-checked typography at the new bytes and report both. The delta does not change any verdict below except that row S4-43 now also cites Spectrum 2020 p.125, which I did not open.

## 1. Files read, with hashes

| File | Bytes | sha256 | Extent read |
|---|---|---|---|
| work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html (revision under test) | 136122 | 8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c | full for S4, S5 and the appendix |
| work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html (current on disk) | 136477 | 900cc7f17f9fe30f288a5d810b0439194047e0dd458b2ae2518581f7668d05b2 | appendix region re-parsed, delta diffed |
| work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md | 45411 | f763f74ea75b87d8c2325f9f03977472c47b12c16bc430ce51ed95ad434774e7 | full |
| work/tests/h17_static_suite.py (on disk) | 25767 | 28ce8416a27bfe90be885ab6b7bac66877487a804148b4edb48a1716b940427f | full |
| work/tests/h17_static_suite.py (as recorded in the results file) | 23440 | cd48ad348b1ae3c149af122f422e61430795f18ad4e472943ab726b16fdb1461 | not on disk at this hash |
| work/reports/H17-STATIC-SUITE-RESULTS.md | 13115 | 734aa6982fb83a2011453097fe0d777a7e094d1aef1f9b2525fc6c7585bd9839 | full |
| work/backlog/outputs/US-07/deepai-avd-source-researcher/SOURCE-FINDINGS.md | 37583 | 765ae3914b897e0f241ea5a83a3a327f377a44cec1af59ce5925cfdc88f235fb | sections on the five rows, full file skimmed |
| polity/01b-crown-rule.html (P01B) | 855642 | cf99c60faed68399e15756acd184b0839ef3cf551082c57ee71161cdc0e7a1df | lines 5530 to 5550, 5580 to 5584 |
| subjects/polity/01-blueprints/part-01/ch-01c/chapter-01c-blueprint.md (C01C) | 46017 | f4587fe81ba5b3bb52d46e3a2f703a4f68052346d9ac539666ac56b5f49a2da7 | lines 108 to 116 |
| history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md (DYNSVG) | 108265 | 96bd2702ce53c59ad735366c8ef2077a2c07fefca887fb55637e5ed97a3ebb71 | lines 1014 to 1022 |
| history/book/25-major-dynasties-of-madhya-pradesh.html (H25) | 62295 | f490e243099c2cd41869a87c9711da6c4a17bc3524232d38c44860639535f651 | lines 240 to 256, 1857 grep |
| history/book/26-tribal-and-regional-freedom-fighters-of-mp.html (H26) | 50620 | 5401a557e3ee8cda39c9dfa4b0d4d7b9d41c26f7eefe3ca78faa413a362c0078 | lines 236 to 250, targeted greps |
| history/book/16-advent-europeans-expansion.html (H16) | 56417 | e6a3577072e5d3b73053f8d187af40a6e8356726740e13d869f53156c7d22ab0 | lines 366 to 370 |
| history/book/17-great-revolt-1857.html (H17B) | 70167 | bfbe9f6f8e4015ee8547df88dce4b3700a309773468edca91280ede89e1c6190 | targeted greps and lines 645 to 650 |
| history/book/22-peasant-tribal-trade-union.html (H22) | 28312 | 76e841caf5e488a77f3bf749afea6e2cbc2afb9eab5bb9ac5e67607f04211ba1 | line 238 |
| work/topics/history-modern/blueprints/H17-DETAILED-TEACHING-BLUEPRINT.md (BLU) | 39499 | b56f424ab0e020028d74ea19c25ab5d1d4fb885d2880e449c3a454fe541b090a | sections 3, 4 and 6 |
| work/auditor3/H17-OMISSION-AUDIT-REPORT.md (A3) | 38258 | a9d5621876e29af4af6e9c4e0cae8d4eead216890fe6e5dfac4961e904a7c380 | F-H17-04, F-H17-05, line 49 |
| work/researcher-2/audits/H17-STAGED-MANUSCRIPT-REVIEW.md (R2A) | 13277 | 2f2a1463c8dbc701b76c7d0b5604529c9d347a615b8e1c86af24ab15109924da | F09 |
| prompts/agent-directives/AUDITOR-1-MODERN-HISTORY-EXECUTION-PROMPT.md (AD1) | 119871 | 320490a03256a32ba51a750dca26db1dc5de7e0713cee4e80e9603c46bbdeefd | Amjhera and Paron entries |

Not opened: work/mailboxes/deepai-avd/DISPATCH.md, REPLY.md, ACTION-H17-ALIGNMENT.md, ACTION-H17-ALIGNMENT-RESOLVED.md, work/mailboxes/arena-researcher2/DISPATCH-FLEET-DO-NOT-STOP.md, work/coordination-v1/data/mail/chief/e769be399cd0482b981e292d34b46876.json, and work/topics/history-modern/blueprints/H17-TEACHING-BLUEPRINT-PROPOSAL.md. Rows that lean on those documents are marked PARTIAL below.

## 2. Claim map counts

Parsed from Table A and Table B only, counting rows whose first cell begins "S4-" or "S5-". Table C (the ten doubts) is not graded and is excluded.

| Grade | Rows |
|---|---|
| VERIFIED_LEDGER | 35 |
| SUPPORTED_REPO | 25 |
| UNSUPPORTED | 20 |
| CONFLICT | 11 |
| Total gradeable | 91 |

Flagged rows are therefore 20 UNSUPPORTED plus 11 CONFLICT, which is 31. This matches the figure in the brief and in the suite.

## 3. Appendix coverage

Parsed from the table under heading id="h17-source-status".

| Measure | Result |
|---|---|
| Rows | 31 |
| UNSUPPORTED | 20 |
| CONFLICT | 11 |
| Unique codes | 31 |
| Duplicated codes | none |
| Missing flagged codes | none |
| Extra codes not flagged in the map | none |
| Grade disagreements with the map | none |
| Flagged-code coverage 1:1 | yes |

Every one of the 31 flagged codes appears exactly once and carries the same grade as the claim map. The claim text is identical for 24 rows; the other 7 differ only by HTML entity encoding of apostrophes and quotation marks (for example S4-40 uses &#x27; where the map uses a literal apostrophe). That is correct HTML, not a text difference.

So the clause "the table covers all 31 flagged rows" is satisfied at the level of code coverage and grade agreement. It is not satisfied at the level of claim-text fidelity: see section 7, where three rows describe sentences the chapter no longer contains.

## 4. The five stale-grade claims, tested against the repository

I opened every named file and locator. The brief attributes S4-02 to P01B lines 5537 to 5543; the findings file itself attributes the district list to H16 line 368 and the Nimar point to P01B line 5543. I tested both, because the brief and the findings disagree about which file carries the list.

| Row | Verdict | Quoted line found | Path and line | Consequence |
|---|---|---|---|---|
| S4-02 | CONFIRMED_STALE (partial) | "transferred the strategic Sagar and Nerbudda Territories (Sagar, Damoh, Jabalpur, Hoshangabad, Narsinghpur, Mandla, Seoni) directly to British administration (1818/1820)" | history/book/16-advent-europeans-expansion.html line 368 | Four of the five named districts (Jabalpur, Sagar, Narsinghpur, Hoshangabad) are named in the repository as directly administered. The appendix's evidence cell "BLU section 3 ledger names Jabalpur only" is incomplete and misleads the reader about the repository. Nimar is a separate matter: P01B line 5543 says "The Nimar district was added in 1864", which points against Nimar being in the same Company district group in 1857. Correct grade: SUPPORTED_REPO (partial), not UNSUPPORTED. |
| S4-08 | CONFIRMED_STALE (partial) | "the strip of central India that had been administered from the North Western Provinces" | polity/01b-crown-rule.html lines 5538 to 5540 | The attachment half of the claim is asserted by P01B. The appendix's "None found" is wrong for that half. The commissioner-at-Jabalpur half is still asserted by no document I found. Correct grade: SUPPORTED_REPO (partial). |
| S4-10 | CONFIRMED_STALE | "The Central Provinces were created by merging the Nagpur Province with the Saugor and Nerbudda Territories" and "On 2 November 1861, by a resolution of the Government of India, the Central Provinces was formally established as a distinct administrative province" | polity/01b-crown-rule.html line 5538; subjects/polity/01-blueprints/part-01/ch-01c/chapter-01c-blueprint.md line 112 | Two repository documents state the 1861 merger. The appendix's "BLU section 6 uses 1861 only for the Police Act and the Councils Act" is true of BLU but incomplete about the repository. Correct grade: SUPPORTED_REPO. |
| S4-11 | CONFIRMED_STALE | "before Maratha Peshwa/Bhonsle annexation in 1781 CE" and "Gond Kingdom of Garha-Mandla, c. 14th Century CE to 1781 CE" | history/book/25-major-dynasties-of-madhya-pradesh.html line 249; history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md line 1019 | The eighteenth-century end of Garha-Mandla is stated twice. The wording differs ("reduced" against "annexation"), and neither carries a locator, so the correct grade is SUPPORTED_REPO, not UNSUPPORTED. |
| S4-14 | CONFIRMED_STALE | "composed fiery devotional-patriotic verses in vernacular Hindi/Bundeli invoking Goddess Chandi" | history/book/26-tribal-and-regional-freedom-fighters-of-mp.html line 243 | H26 asserts the Chandi detail directly and quotes a verse line. The appendix's "None found" is false about the repository. Because the support is one author-side chapter and the verse line is unverified, the correct grade is SUPPORTED_REPO, not VERIFIED_LEDGER. |

Verdicts in brief: all five are CONFIRMED_STALE in the direction of understating the repository. Four are partial (S4-02, S4-08) or qualified by wording (S4-11, S4-14); S4-10 is the cleanest. The findings file's own grading (SUPPORTED_REPO, with "partial" on two) is more accurate than the appendix.

## 5. Two further stale grades the findings file did not catch

I checked every other appendix row whose evidence cell says "None found" or "No inspected document". Two of those cells are false, which makes them fresh instances of the same defect.

| Row | Verdict | Quoted line found | Path and line | Consequence |
|---|---|---|---|---|
| S5-33 | CONFIRMED_STALE | "British Imperial historians (John Kaye, John Lawrence): Mere 'Sepoy Mutiny' driven by fanaticism and caste superstition." | history/book/17-great-revolt-1857.html line 647 | The appendix says "No inspected document mentions John Lawrence". H17B names John Lawrence in exactly the colonial-reading role the staged sentence gives him. Correct grade: SUPPORTED_REPO. |
| S5-35 | CONFIRMED_STALE | "V.D. Savarkar (1909): 'First War of Indian Independence'." | history/book/17-great-revolt-1857.html line 648 | The appendix says "The ledger names Savarkar without a date". The ledger does, but H17B gives 1909. Correct grade: SUPPORTED_REPO. |

Both are small claims, but the acceptance clause asks whether any qualification overstates the evidence in either direction. These two cells tell the reader that the repository holds nothing when it holds the exact fact.

## 6. Further evidence spot-checks

Each row was checked against the file its evidence cell names. "Found" means the quoted content exists at or near the locator and supports the cell. "Partial" means part of the cell is accurate and part is not. "Contradicted" means the cell's factual statement about the repository is false.

| Row | Result | What I found |
|---|---|---|
| S4-06 | Found | H25 covers Orchha, Panna and Rewa as dynasties in its figure, and its only 1857 sentence is about Sikandar Begum of Bhopal at line 446. No 1857 alignment for the four states is stated, so the cell holds. |
| S4-07 | Found | BLU line 70 cites "C.E. Luard, Bhopal State Gazetteer (1908)" in the Rahatgarh row and nowhere makes the comparative judgement. |
| S4-25 | Found | BLU line 68 says "martyred herself with a dagger"; BLU line 146 and line 242 say "with her own sword"; H26 line 243 says "piercing herself with her own sword"; P01B line 5582 says "took her own life"; H17B line 617 says only "attained martyrdom". Every element of the cell exists. |
| S4-27 | Found (BLU half) | BLU line 278, in the section 6 model answer, says "Seized 9 lakh rupees from the residency treasury and marched to Gwalior". The ledger row at line 71 records the assault and Durand's flight without the figure. CHIEF D4 was not opened, so the approval half is PARTIAL. |
| S4-32 | Found | AD1 line 129 says "captured and hanged at Indore (10 February 1858)"; BLU line 150 says "executed at Indore" with no date; H17B line 573 says "Bakhtawar hanged" with no date. |
| S4-40 | Found | H22 line 238 says "Captured in 1867"; H26 line 280 dates the uprising 1857 to 1867; H17B line 573 says "until 1867"; P01B line 5584 says "was not hanged until 1888". |
| S4-42 | Found (absence holds) | A repository-wide grep for "Charkhari" returns only the staged chapter, the claim map and the US-07 findings. No other document states its 1857 alignment. |
| S4-43 | Found | BLU line 65 says "Jhansi annexed under Lapse in 1854 following death of Gangadhar Rao"; BLU lines 82 to 84 adjudicate 1854; H17B lines 211, 249 and 312 print 1853. Both sides exist. |
| S4-44 | Partial | A3 F-H17-04 (line 98 onward) does say "build a claim ledger before adding reader copy", but it says nothing about periodisation or two waves. The cell's citation is a demand for a ledger, not a statement about the two-wave claim. The core assertion (no document asserts the two waves) may still hold; the locator does not establish it. |
| S5-02 | Found | R2A F09 (line 53 onward) says "the actual campaign route remains unsourced". |
| S5-03 | Found | BLU Block 4 item 4 (line 154) gives "daring equestrian breakout to Kalpi" with no date. |
| S5-06 | Found | R2A F09 says "the sentence sequences Kalpi and Kunch without separately explaining the battles" and asks for dated locations. |
| S5-08 | Found (BLU half) | BLU line 161 says "access to the locked state treasury"; BLU line 260 says the flight deprived the rebels of "the state treasury". DISP and MBX were not opened, so the "for" half is PARTIAL. |
| S5-09 | Partial | BLU Block 5 item 1 (line 155) says "Nana Saheb was proclaimed Peshwa at Phool Bagh". ALIGN, ALIGN-R and CHIEF D1 were not opened, so the "for" half is PARTIAL. |
| S5-10 | Partial | H17B line 573 places Nana Saheb at Kanpur, which is consistent with absence from Gwalior. DOUBT D1 and CHIEF D1 were not opened. |
| S5-16 | Found (absence holds) | No cremation sentence exists in H17B, BLU or H26. The only repository occurrences of "cremat" are in chapter 21 (Bhagat Singh) and the chapter's own src duplicate. |
| S5-18 | Found | H17B line 567 says "Hugh Rose called Rani Lakshmibai 'the only man among the rebels'"; line 573 attributes the hail to Rose. |
| S5-19 | Partial | A3 line 49 says "Timeline jumps from Jhansi to Gwalior; Kalpi and the Gwalior resource claim are absent", but that sentence is in A3's gap table, not under F-H17-04, and it is not about a missing date. 20 June 1858 appears in no other repository document except the chapter's own src/17 duplicate. The "no inspected document gives 20 June" half holds; the locator is misattributed. |
| S5-22 | Found (absence holds) | Khandesh appears only in Mughal subah lists and 1818 Maratha cession contexts (H16 line 1132, H22 line 233). No 1857 to 1859 movement. |
| S5-23 | Found (absence holds) | "four separate British forces" appears only in the staged chapter and its src duplicate, not in any blueprint or earlier chapter. |
| S5-28 | Found (absence holds) | No repository document records Tatya Tope refusing to implicate others; "implicat" returns nothing in H17B or BLU. |
| S5-31 | Partial | H17B line 573 says "Nana escaped to Nepal". DOUBT D1 was not opened, so the default half is PARTIAL. |
| S5-33 | Contradicted | H17B line 647 names John Lawrence as a British Imperial historian of the mutiny reading. |
| S5-35 | Contradicted | H17B line 648 gives Savarkar's date as 1909. |
| S5-40 | Found | BLU line 167 lists "Scindia, Holkar, Nizam, Nepal, Sikh rulers of Patiala and Jind" as breakwaters; BLU line 284 lists Scindia, Holkar, the Nizam, Patiala, Jind and Nepal as loyal. |
| S5-41 | Found (absence holds) | Same Charkhari grep as S4-42. |

Rows whose stated evidence could not be found: none in the sense of a fabricated locator, but S5-33 and S5-35 state the opposite of what the file says, and S4-44 and S5-19 attach a real sentence to the wrong location or to the wrong proposition.

One process observation, not an appendix grade: the claim map says the 10 February 1858 date was omitted by design at CHIEF D7, but the staged chapter now prints "the day given is 10 February" in the S4-32 paragraph. Either the chapter has moved past the recorded decision or the map is stale. I did not open CHIEF, so this is UNVERIFIED and belongs to whoever owns D7.

## 7. Claim-text fidelity of the appendix rows

Code coverage is 1:1, but the "Claim" column is supposed to describe the chapter. Three rows describe text the chapter no longer contains, so the appendix is auditing a superseded sentence.

| Row | Appendix claim text | What the chapter now says | Consequence |
|---|---|---|---|
| S4-40 | "Bhima Nayak's resistance was broken only years later, with no year printed" | "dated to 1867 by most accounts and as late as 1888 by one, so the year of his end is not settled" | A year is printed, twice. The claim text is false about the chapter. |
| S5-18 | "'The only man among them' is a later retelling, not a line from the despatch" | "attributed to Rose himself in an earlier treatment of the campaign, but it cannot be traced to his own despatch" | "later retelling" and "attributed to Rose in an earlier treatment" are not the same claim. The appendix audits a sentence that was replaced. |
| S5-40 | "the British allies were Scindia, Holkar, Bhopal and most Rajput and Sikh rulers" | "Scindia, Bhopal and most Rajput and Sikh rulers ... Holkar's court stayed neutral while its state troops joined the rebels" | The table row was corrected, which is why the results file calls this row CORRECTED. The appendix still quotes the pre-correction sentence and still grades it CONFLICT. |

The table therefore covers all 31 codes but does not accurately describe 3 of the 31 claims. Recommendation: CHANGES_REQUIRED, with the three claim cells re-derived from the current chapter. S5-40 in particular should either be removed from the appendix (if the contradiction is now gone from the chapter) or reworded to describe the corrected row. Keeping a CONFLICT row for a sentence the chapter no longer makes tells the reader there is a live contradiction where the chapter has already fixed it.

## 8. All 11 CONFLICT rows adjudicated for hedging

Definition used, as instructed: broad. The prose counts as hedged when it stops asserting the contested detail as settled, including by attribution, by naming a divided record, or by explicit uncertainty. A correction that removes the contested claim counts as CORRECTED, not HEDGED.

| Row | Verdict | Narrative passage | Sentence relied on |
|---|---|---|---|
| S4-25 | HEDGED | S4, "Ramgarh: Rani Avantibai and the Court of Wards" | "The manner of her death is not settled. Local tradition holds that she took her own life rather than be taken, and the accounts differ on the weapon, naming a dagger in some versions and her own sword in others; none of them has her killed in the fighting itself." |
| S4-27 | HEDGED | S4, "Malwa: the Indore Residency and the Holkar army" | "Rebel guns bombarded the building, and the Residency treasury was emptied in the confusion of the assault, though how much was carried off, and into whose hands it went, is not something the surviving accounts fix." |
| S4-32 | HEDGED | S4, "Malwa" second paragraph | "before he was captured, in circumstances the accounts call betrayal rather than battle, and hanged at Indore in 1858; not every account carries the date, and the day given is 10 February." |
| S4-40 | HEDGED | S4, "Nimar and the Satpura forests" third paragraph | "dated to 1867 by most accounts and as late as 1888 by one, so the year of his end is not settled." |
| S4-43 | NOT_HEDGED | S4, "Sagar, Rahatgarh, and the Bundelkhand frontier" second paragraph | "the same legal order that had annexed Jhansi in 1854, the year after its ruler died in 1853; accounts that print 1853 for the annexation have taken the date of the death." |
| S5-08 | HEDGED | S5, "1 June 1858: the seizure, the treasury, and the payment of the troops" | "Tatya Tope is said to have used that money to distribute pay and arrears ... The money is nevertheless one of the points on which the accounts divide: one strand of the record has the state treasury locked and refused to the rebels, and on that version the arrears went unpaid." |
| S5-09 | HEDGED | S5, paragraph after the Gwalior entry figure | "The new regime governed in the name of the Peshwa, and Rao Saheb acted as its head in most accounts, though one version has Nana Saheb himself proclaimed Peshwa at Phool Bagh." |
| S5-10 | HEDGED | same paragraph | "Nana Saheb himself was probably not present: one account keeps him in the Awadh country, another places him at Kanpur." |
| S5-18 | HEDGED | S5, "The counter-offensive: Morar, Kotah-ki-Serai, and the death of the Rani" | "The sentence that examiners quote most often, that she was the only man among them, is attributed to Rose himself in an earlier treatment of the campaign, but it cannot be traced to his own despatch, so it is safer to quote it as a reported remark than as a line he wrote." |
| S5-31 | HEDGED | S5, "Tatya Tope's ten months" third paragraph | "An earlier treatment of these events has him escaping to Nepal without qualification, but the reports that he went there cannot be verified in the same detail." |
| S5-40 | CORRECTED | S5, Table H17-S5, row Allies | "Holkar's court stayed neutral while its state troops joined the rebels." |

My count: 9 HEDGED, 1 CORRECTED, 1 NOT_HEDGED. That is 10 of 11 addressed by hedge or correction, and 9 of 11 literally hedged.

Why S4-43 is not hedged: the appendix's own definition says a CONFLICT row means "the repository does contain documents on the point and they disagree with each other, so the chapter has to carry the disagreement instead of resolving it quietly." The chapter resolves the disagreement, and it does so openly, by naming the 1853 accounts and explaining them as a confusion between the death date and the annexation date. That is a legitimate editorial choice, and arguably better than a hedge. But it does assert 1854 as settled, so it does not meet the broad hedge test. I record it as NOT_HEDGED (openly adjudicated), not as a defect in the prose.

## 9. My coverage number against the suite's

| Source | Claim | My assessment |
|---|---|---|
| Suite, first run (recorded in the results file) | 5 of 11 CONFLICT rows hedged | Underestimate. The first lexicon looked for doubt words only and missed attribution constructions the chapter actually uses. I agree with the results file on the direction of that error. |
| Results file, hand adjudication | 10 hedged, 1 corrected (S5-40) | One too many hedged. I count 9 hedged, 1 corrected, 1 openly adjudicated (S4-43). |
| Suite on disk now | 11 of 11 hedged, includes S5-40 via CORRECTED_IN_TEXT | One too many. The 11th is S4-43, matched because its sentence contains "accounts that print" and "have taken the date". Those words acknowledge an alternative date and then dismiss it; they do not stop asserting 1854. Counting it as a hedge makes the suite's coverage look complete when one row is adjudicated rather than hedged. |
| This review | 9 hedged, 1 corrected, 1 adjudicated, 10 of 11 addressed | My number. No row is silently asserted, which is the substantive point the suite is trying to protect. |

Two defects in the results file itself, independent of the count:

1. Section 3 prints a captured run with "PASS R9 ... coverage 11 of 11" and "SUMMARY: 9 PASS, 0 FAIL", while section 5 opens "R9 is the only check still failing" and discusses "R9's 5 of 11". The file contains both the old and the revised verdict without reconciling them. The final "Checker revision and final run" section prints 11 of 11 again, so a reader who stops at section 5 gets the opposite conclusion from a reader who stops at section 3.
2. The hand table swaps two quotes. The S4-32 row quotes "Nana Saheb's own end is obscure ... the reports that he went there cannot be verified in the same detail", which is the S5-31 sentence, and the S5-31 row says "same passage as S4-32". The correct S4-32 sentence is about Bakhtawar Singh and the accounts calling it betrayal. This matters because the table is presented as the independent check that replaces the suite's count.

Reproducibility defect: the results file names the runner as sha256 cd48ad348b1ae3c149af122f422e61430795f18ad4e472943ab726b16fdb1461, 23440 bytes. The runner on disk is 28ce8416a27bfe90be885ab6b7bac66877487a804148b4edb48a1716b940427f, 25767 bytes, which is the revision that contains CORRECTED_IN_TEXT and the expanded lexicon. The recorded run cannot be reproduced from the recorded hash. I ran the current runner against the current chapter (900cc7f1) and it printed 9 PASS, 0 FAIL, with R9 at 11 of 11. That is a new run, not a reproduction of the recorded one, and it should be recorded as such.

## 10. Opposite overstatement: qualifications that imply doubt where the repository is firm

| Location | Qualification | Why it overstates doubt | Recommendation |
|---|---|---|---|
| S4-25, Ramgarh paragraph | "The manner of her death is not settled." | Every inspected repository document that describes the death says it was self-inflicted: BLU line 68 "dagger", BLU lines 146 and 242 "her own sword", H26 line 243 "piercing herself with her own sword", P01B line 5582 "took her own life". The repository is divided on the weapon, not on whether she took her own life. The next clause narrows the doubt ("none of them has her killed in the fighting itself"), but the topic sentence still tells the reader the manner as a whole is unsettled. | CHANGES_REQUIRED: lead with the settled part, for example that every account has her taking her own life and the accounts differ only on the weapon. |
| Appendix rows S4-02, S4-08, S4-10, S4-11, S4-14, S5-33, S5-35 | "None found", "No inspected document mentions John Lawrence", "The ledger names Savarkar without a date" | These cells imply the repository is silent where it is not. This is the mirror image of the acceptance test and the largest defect in the appendix. | CHANGES_REQUIRED: regrade the seven rows and rewrite the evidence cells. |
| S5-08, figure fig-h17-img-05 accessible twin, and the timeline marker at 1 June 1858 | "State treasury: Captured by rebels / Pay arrears and bonuses distributed to soldiers"; marker text "treasury pays troops"; text twin item 4 "the state treasury is used to pay arrears and bonuses" | The prose hedges the payment, but the figure twin and the timeline marker do not. A reader who uses the accessible text twin, which is the print-safe equivalent, gets the contested payment as settled. | CHANGES_REQUIRED: carry the hedge into the twin and the marker, or drop the payment detail from them. |
| S5-09 and S5-10, figure twin | "Rao Sahib: Administration chief after entry" | The prose says "acted as its head in most accounts" and that Nana Saheb was "probably not present"; the twin asserts the arrangement without qualification. Minor, but it is the same accessible-surface problem. | CHANGES_REQUIRED (minor): add "in most accounts" to the twin. |
| S5-18 | "it cannot be traced to his own despatch" | This is a claim about Rose's despatch that no repository document tests. H17B attributes the line to Rose; the chapter says it cannot be traced. The cautious wording is defensible, but "cannot be traced" is asserted, not evidenced, so it is UNVERIFIED rather than overstatement. | No change required for hedging; flag the evidential status. |

The S4-43 sentence added in a6ccf834 ("Secondary support for 1854 now exists: Spectrum 2020, printed page 125 (PDF page 156)") is a new repository assertion. I did not open the PDF, so I mark it UNVERIFIED and it does not change the hedge verdict. It also does not fix the seven stale grades above.

## 11. Typography

| Region | U+2014 | U+2013 | Non-ASCII characters |
|---|---|---|---|
| Appendix region at 8ee2bab8 (id h17-source-status to the section close, 10262 characters) | 0 | 0 | 0 |
| Appendix region at 900cc7f1 (current) | 0 | 0 | 0 |

The appendix is clean. For completeness, the claim map, the US-07 findings file, the results file and the suite also contain zero U+2014 and zero U+2013.

Typography is technical evidence only. It does not establish factual accuracy, reader understanding or source completeness.

## 12. Rows not checked, and limits

All 31 appendix rows were read and their evidence cells compared with the named repository file at least once. Five rows are PARTIAL because part of their evidence cites a document I did not open: S4-27 (CHIEF D4), S5-08 (DISP, MBX), S5-09 (ALIGN, ALIGN-R, CHIEF D1), S5-10 (same), S5-31 (DOUBT D1). Nothing in those five is reported as found or contradicted on the unopened half.

I did not open any primary source: no gazetteer page, despatch, court-martial proceeding, statute, proclamation page or the Spectrum PDF. The appendix row S4-43 in the current revision cites Spectrum 2020 page 125 and I did not check it. I did not render the chapter in a browser, print it, or test it with a screen reader, so I make no claim about the readability of the hedges as rendered, only about their presence in the bytes. I did not review any image asset, prompt or rights record. The .cache/us16/appendix.html snapshot was not treated as evidence.

Blocker for the primary-source questions named in the appendix: the pages themselves were not available to me in this bounded pass. That is a scope limit, not a finding that the sources do not exist.

## 13. Findings and recommendations

| ID | Finding | Recommendation |
|---|---|---|
| F1 | Appendix coverage is 31 of 31, 20 UNSUPPORTED and 11 CONFLICT, with no missing, duplicated, extra or misgraded code relative to the claim map. | ACCEPT for code coverage. |
| F2 | Seven appendix rows understate the repository: S4-02 and S4-08 (partial), S4-10, S4-11, S4-14, S5-33 and S5-35. Five were flagged by US-07; S5-33 and S5-35 are new. | CHANGES_REQUIRED: regrade to SUPPORTED_REPO, with "partial" on S4-02 and S4-08, and rewrite the evidence cells. |
| F3 | Three appendix claim cells describe sentences the chapter no longer contains: S4-40, S5-18, S5-40. | CHANGES_REQUIRED: re-derive the claim text from the current chapter; consider removing S5-40 from the appendix now that the table is corrected. |
| F4 | Hedging is present for 9 of 11 CONFLICT rows, corrected for 1 (S5-40), and openly adjudicated for 1 (S4-43). No row is silently asserted. The suite's original 5 of 11 is wrong; the current 11 of 11 is one too high. | ACCEPT the prose hedging; CHANGES_REQUIRED to the count and to the results-file narrative. |
| F5 | The S4-25 topic sentence overstates doubt about Avantibai's manner of death where the repository is firm on self-inflicted death and divided only on the weapon. | CHANGES_REQUIRED. |
| F6 | The S5-08 hedge is dropped in the figure twin, the timeline marker and the text twin; the S5-09 and S5-10 hedge is dropped in the figure twin. | CHANGES_REQUIRED so the accessible surfaces match the prose. |
| F7 | The results file contradicts itself about R9, swaps the S4-32 and S5-31 quotes, and records a runner hash that is not the runner on disk. | CHANGES_REQUIRED to the results file, not the chapter. Record a fresh run bound to the current runner hash. |
| F8 | Appendix typography is clean: zero U+2014, zero U+2013, zero non-ASCII in both revisions. | ACCEPT. |

Overall recommendation: CHANGES_REQUIRED. The appendix is structurally complete and its typography is clean, and the hedging work is substantially present. It fails the acceptance clause at "no qualification overstates the evidence in either direction" because seven rows understate the repository and one prose sentence overstates doubt, and it fails claim-text fidelity on three rows.

This file reviews. It does not accept. No gate is closed here; the architect decides.
