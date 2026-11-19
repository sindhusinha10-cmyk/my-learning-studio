# H20 Repair Log R3 (Repair Author RA1, DeepAI Legion Stream B)

Chapter H20, The Gandhian Era and Mass Movements, 1915-1942. Response to the independent review `H20-CHAPTER-REVIEW-R2.md` (verdict ACCEPT_WITH_CHANGES, 13 numbered items).

Files this lane wrote: the four lane drafts only, plus this log.

- `drafts/lane-a-bridge-to-1919.md`
- `drafts/lane-b-khilafat-to-purna.md`
- `drafts/lane-c-cdm-to-quit-india.md`
- `drafts/lane-d-mp-synthesis-companion.md`
- `H20-REPAIR-LOG-R3.md` (this file)

Not touched by this lane, per the brief: `H20-CLAIM-COVERAGE.tsv`, `H20-BLUEPRINT-R2.md` and every other blueprint artifact, `figures/`, `build/build_staging.py`, `h20-staging.html`, `BUILD-NOTES.md`, `BUILD-CLAIM-AUDIT.json`, `TEST-LOG.json`. The builder was exercised read-only (its parsing and conversion functions were imported and called; nothing was written), so the controller retains the single rebuild in item 12.

Numbering convention in this log: section numbers are the numbers printed in the drafts and in the build (section 1 is H20-BRIDGE, section 2 is H20-LAB, section 3 is H20-1919), which is the numbering the reviewer used. Blueprint section numbers differ where R2 reorders the chapter; those cases are flagged in item 4.

---

## Item 1: the 1919 Act passage date printed against the F-10 gate

**What was wrong.** Section 1 body printed "a Government of India Act passed in December 1919 and in force in 1921, so passage and commencement are two dates and not one", and T-01 printed the row "December 1919, in force 1921". H20-BLUEPRINT-R2 4.2 (F-10) is explicit that the December 1919 passage does not print until NR-06 is opened, and ledger row N-024 carries the commencement only. A true date was printed through a closed gate.

**What changed.** The body sentence now reads: "the Montford report in July 1918, and a Government of India Act brought into force in 1921. The date the chapter prints is the commencement, the point at which the Act began to operate, and it carries a different function from the passing of a bill." The passage month and the passage-year pairing are gone; the Rule E function teaching survives without them. T-01's last row is now "1921 | Government of India Act brought into force | commencement | [N-024]". The open gate is recorded in the lane's own gaps block: the passage date returns to print only when NR-06 is opened against a printed locator.

**File and section.** `drafts/lane-a-bridge-to-1919.md`, section 1 H20-BRIDGE, subsection "The constitutional answer, 1917-1919", table T-01, and the claims footer's "Gaps recorded" paragraph.

**Status.** REPAIRED. The gate stays shut by design. Reopening question: has NR-06 been opened against a printed locator for the December 1919 passage, in which case the passage and commencement pair returns by the rule and T-01 recovers its fourth function?

---

## Item 3: the Sevres month contradicted inside section 4

**What was wrong.** Section 4 printed "In June 1920 an all party conference at Allahabad approved the boycott programme, in the month the Treaty of Sevres dismembered Turkey", two hundred words after the same section printed "In May 1920 the Treaty of Sevres dismembered Turkey". N-056 carries Sevres May 1920 and Allahabad June 1920, so the trailing clause taught a false month in the section whose subject is date-function discipline.

**What changed.** The clause now reads "a month after the Treaty of Sevres dismembered Turkey in May 1920". The sentence carries both rowed dates and no third one.

**File and section.** `drafts/lane-b-khilafat-to-purna.md`, section 4 H20-KHILAFAT, subsection "Three bodies, three launch dates".

**Status.** REPAIRED. No gate.

---

## Item 4: section 1's heading promised 1907-1915 and taught to 1921

**What was wrong.** The h2 read "1. The Bridge Years, 1907-1915: Repression, Home Rule and the Lucknow Turn" while the section teaches the Montford report, the 1919 Act in force in 1921 and its architecture, including the 1926 Public Service Commission. That is the superseded v1 heading, and R2 4.2 replaces it.

**What changed.**

1. The heading is now R2 4.2's own text: "1. The Bridge Behind 1915: Repression, Home Rule and the Constitutional Answer, 1907-1919".
2. Content was capped to match the promise. The 1920 Home Rule League sentence (Gandhi accepting the presidency, the renaming, the merger, N-017) is deleted: R2 Appendix A.4 parks N-017 as a 1920 item the bridge does not carry. The unrowed 1927 in "the legal root of the Simon Commission of 1927" is deleted as well, since N-076 is lane B's row and outside this lane's permitted range of N-001 to N-054; the sentence now reads "the legal root of the commission whose arrival section 6 examines".
3. The 1926 Central Public Service Commission is retained: N-025 carries it and R2 4.2 obligation 8 scopes the Act's architecture to what the row carries.
4. The claims footer moves N-017 from the plain list to "Not used, with reason", and adds the passage-gate note.

**File and section.** `drafts/lane-a-bridge-to-1919.md`, section 1 H20-BRIDGE h2, subsection "Two leagues, two headquarters, two dates", subsection "The constitutional answer, 1917-1919", and the claims footer.

**Status.** REPAIRED for the heading and the range. One piece is GATED: the print order. The build still ships the v1 order with the bridge first, as the reviewer's item 4 alternative allowed only if the deviation is recorded rather than silent, and it is now recorded here. Reopening question for the controller: does assembly apply F-11, printing H20-LAB first and H20-BRIDGE second with the two h2 ordinals swapped? If yes, the section numbers in the drafts and in this log need the same one-step shift.

---

## Item 6: the Delhi Proposals date and the Madras acceptance claim

**What was wrong.** Section 6 printed "The Muslim League's Delhi Proposals of December 1927, accepted at the Madras session that month, were not accommodated in the Nehru Report", while the lane's own claims footer admitted that no coverage row carries the document, its date or Madras's acceptance. The same subsection then drilled the reader to "hold three: December 1927 for the Delhi Proposals", repeating the unrowed date.

**What changed.** The sentence now reads "The Muslim League's Delhi Proposals, which the Nehru Report did not accommodate, come first in the sequence", which is the reviewer's prescribed reduction: the date and the acceptance claim are gone and the document is still named for the blueprint's sequence. The subsection h3 changed from "Three documents, three dates: Delhi Proposals, Jinnah's amendments, Fourteen Points" to "Three documents, two firm dates, and one document named without one", and the closing drill now reads "hold the two the record dates: December 1928 for the Calcutta amendments and March 1929 for the Fourteen Points". The footer's gap (g) now records that neither the date nor the acceptance prints and that both need a row.

**File and section.** `drafts/lane-b-khilafat-to-purna.md`, section 6 H20-SIMON, subsection "Three documents, two firm dates, and one document named without one", and the claims footer gap (g).

**Status.** REPAIRED. GATED piece: the date and the acceptance. Reopening question: will a coverage row be opened for the Delhi Proposals and for Madras's December 1927 acceptance, with a printed locator, so that the date and the acceptance claim return to copy and to the drill?

---

## Item 7: the unrowed Tilak causal clause

**What was wrong.** Section 4 printed "Tilak opposed an alliance built on a religious issue and was sceptical of satyagraha, so the combination could be completed only after his death on 1 August 1920". N-057 carries the death date and the 31 August launch and nothing about Tilak's opposition, his scepticism or the counterfactual "only after".

**What changed.** The sentence is now "The alliance also had a calendar of its own, and the exam keeps the two August dates apart. Tilak died on 1 August 1920, and the Khilafat Committee launched on 31 August 1920, one month later." The lead-in no longer asserts a causal timing problem in the reviewer's own words, and only rowed facts remain.

**File and section.** `drafts/lane-b-khilafat-to-purna.md`, section 4 H20-KHILAFAT, subsection "The Khalifa as a political fact", third paragraph.

**Status.** REPAIRED. No gate: the deleted motive and counterfactual have no row and none is requested, so nothing would reopen them except a new row that states them.

---

## Item 8: beyond-envelope detail in sections 3, 7 and 8 and in sections 2, 4 and 6

**What was wrong.** The reviewer's F5 to F8 listed unsourced superlatives, venue and day detail, motive and counterfactual connective tissue between otherwise well-rowed sentences. The two most load-bearing were named as mandatory.

**What changed.**

1. Section 3, mandatory: "hearings began in Delhi on 29 October and moved to Lahore in November, where Dyer testified" is now "in the autumn of 1919 the hearings began in Delhi and moved to Lahore". The testimony detail is dropped as well, since N-052 carries neither.
2. Section 7, mandatory: "the largest number of arrests and the highest violence" is now "the heaviest record of arrests and violence in the narratives read here".
3. Section 3, also from F5: "with his half pay and pension intact" is deleted (N-053 stops at the March 1920 relief of command), and "into an unarmed crowd of men, women and children" is now "into that gathering" (N-048 carries the rounds, and N-047 carries the 20,000 gathered).
4. Section 7, from F6: "the decisive entry of women into public political life" is now "a marked entry", which is N-102's own word; "was released in August 1933 with Wardha as his base" is deleted, N-122 carrying the Harijan sequence and the tour but not the release; the unrowed "the viceroy was now Willingdon and London was governed by a Conservative dominated national government" is replaced by the rowed refusal, "the viceroy had already refused to meet Gandhi at the end of December 1931", and N-114 is added to that paragraph's markers; "strongest in Agra and Rai Bareilly" is deleted from the United Provinces item, N-099 carrying no-revenue then no-rent from October 1930 and no sub-region.
5. Section 8, from F7: "bans on the Hindustan Seva Dal, youth leagues and listed publications lifted" and "press blacklists removed" reduce to "bans lifted" and "press curbs removed"; "with benefits reaching occupancy and statutory tenants rather than sub tenants and labourers" is deleted; "socialists arrested in Madras, the CID turned on the left in Bombay" is deleted. All three details are recorded, with the row-extension that would restore them, as a new item (o) in the lane's build-time gap block.
6. Section 2, from F8: "Anusuya Sarabhai, sister of the mill owner Ambalal Sarabhai, brought Gandhi in" is now "Anusuya Sarabhai brought Gandhi in"; N-035 carries the mediation and the 1920 association, not the sibling relation.
7. Section 4, from F8: "ward committees" is deleted from the Nagpur rebuild list and the "Four changes of four kinds" count becomes "Each change does its own work"; the departures no longer say "over the constitutional question" (N-060 carries the departures, not their ground); N-059's, N-060's and N-085's missing detail is recorded as footer gap (i).
8. Section 6, from F8: Jinnah's three amendments are named by topic, "on central representation, on reservation in Bengal and Punjab, and on residual powers for the provinces", and the unrowed substance (one third centrally, by population until adult suffrage) is deleted.

**File and section.** `drafts/lane-a-bridge-to-1919.md` section 3 (subsections "The April sequence: launch, massacre, withdrawal" and "After the firing: martial law, honours and the price of inquiry") and section 2 (subsection "Ahmedabad: the fast as a bargaining instrument"); `drafts/lane-b-khilafat-to-purna.md` sections 4, 5 and 6 (`drafts/lane-b-khilafat-to-purna.md` section 4 subsections "Nagpur December 1920: the creed changes" and "Who moved, and who left", section 5 subsection "Council work: the ceiling of obstruction", section 6 subsection "What the Nehru Report conceded and to whom"); `drafts/lane-c-cdm-to-quit-india.md` section 7 (subsections "The regional forms MPPSC asks for" and "The Harijan follow up, and the closing nuance") and section 8 (subsection "The ministries: real relief, hard ceilings"), plus gap block item (o). Also the "Gaps recorded" paragraph of lane A's footer now records the N-052, N-053 and N-048 envelope limits.

**Status.** REPAIRED for everything above. One residual is GATED: the framing of the Assam item. Reopening question: does N-099's locator at printed pp. 373-377 carry the Cunningham Circular agitation as a student strike, and does the same locator carry the sub-regional strength of the United Provinces no-rent campaign? If yes, either phrase may return under a row extension; the Agra and Rai Bareilly place names are not claimed by any row text and are not requested. A second GATED question, for the controller rather than the ledger: blueprint 4.3's date line still reads "hearings from 29 October", which is beyond N-052; does the blueprint take the month-level correction that the drafts now print?

---

## Item 9: the jungle satyagraha sentence without its basis and confidence

**What was wrong.** Section 10 printed "A jungle satyagraha in the Umariya region in 1930 completes the list in one clause, detail again left to H26", which broke the section's own closing rule that a local statement prints with its basis named and its confidence stated in the same sentence. Every other MED print in the section complied.

**What changed.** The sentence is now "A local MP compilation records, at medium confidence, a jungle satyagraha in the Umariya region in 1930, and its detail belongs to H26." The basis, the confidence word and the H26 ownership are all in the sentence, and the M-010 marker is unchanged.

**File and section.** `drafts/lane-d-mp-synthesis-companion.md`, section 10 H20-MP, subsection "What the local record adds, and how far it can be trusted".

**Status.** REPAIRED. No gate. A note for the row owner, not a gate: M-010's row text spells the place Ghunghuti and this chapter prints Umariya, which the lane's gap register already records as an open spelling question for H26 and the gazetteer.

---

## Item 10: the boundary promise against the printed 1945 to 1947 items

**What was wrong.** The meta-strip promises "Boundary 1915 to 1942", section 9's heading promises 1942-1944, section 12 claimed the chapter "carries nothing after 1944 except the ledger's items", and three printed items run past all three: the federation clause "the centre ran on the 1919 Act until 1946" (N-124), Satara's "mid 1943 to 1945" (N-149) and Ambedkar "denouncing the Pact until 1947" (N-121).

**What changed.** The reconciliation is stated once, in the section that owns the closing boundary, and referenced, not repeated, in the two other affected sections.

1. Section 9, new second paragraph immediately after the gating honesty note: "The boundary of this module is the movement boundary and not a calendar year: it runs from the return of January 1915 to the 1942 resolution and its suppression, and this section's own window closes in 1944. Three named rows carry a date past that window, and the chapter infers nothing beyond them: the Satara parallel government to 1945, the centre running on the 1919 Act until 1946, and Ambedkar denouncing the Pact until 1947. [N-149][N-124][N-121]". Section 9's heading keeps its printed window, 1942-1944, which the paragraph defines as the section window rather than the module boundary.
2. Section 1, closing paragraph of the bridge: "This is the chapter's one backward step, and it serves the module's boundary rather than moving it: that boundary is the movement boundary of 1915 to 1942, and the bridge runs back to 1907 to show what had already failed and what had already been conceded before the return."
3. Section 12: "Nothing after 1944 is narrated, and the three rows that carry a date past the window print their own range and nothing more, as section 9 states."

**File and section.** `drafts/lane-c-cdm-to-quit-india.md` section 9 H20-QUIT opening; `drafts/lane-a-bridge-to-1919.md` section 1 H20-BRIDGE closing paragraph; `drafts/lane-d-mp-synthesis-companion.md` section 12 H20-COMPANION, subsection "What this chapter does not claim".

**Status.** REPAIRED. One piece is outside this lane: the meta-strip string "Boundary 1915 to 1942" lives in `build/build_staging.py`, which the brief places with the controller. Reopening question for the controller: does the meta-strip need a second span (for example "Bridge from 1907" is already there) or a wording change so that the banner matches the module-boundary sentence now printed in section 9?

---

## Item 11: the ownership register in sections 10, 11 and 12

**What was wrong.** The register in H20-BLUEPRINT-R2 section 6 gives the Nagpur session to section 4, the forest-law item's national decision to section 7, and the three withdrawal explanations to section 4. Section 10 restated the Nagpur creed analysis almost word for word, printed the three-part no-tax enumeration that section 7 owns (and which M-002's row does not carry either), and section 11's eleven-marker example re-narrated the three explanations at near full length before re-judging them.

**What changed.**

1. Section 10, Nagpur: the creed analysis sentence ("The second is the larger change, because a creed is a rule a party imposes on itself rather than a demand it makes of a government") is deleted, and the cross-reference absorbed it: "Section 4 carries both, and carries what the creed change did to the party's own machinery." The rowed facts (endorsement, creed change, its wording) stay.
2. Section 10, forests: the three-part enumeration is reduced to the execution only: "After Gandhi's arrest in May 1930 the Congress Working Committee sanctioned violation of forest laws in the Central Provinces as an all-India programme item. Section 7 carries the wider programme of no-tax and no-law action; what belongs here is the execution, and the province the item named is the region this section is about." This also brings the sentence inside M-002's row text, which carries the forest item and not the other two limbs.
3. Section 10, geography caveat: unchanged, as the reviewer directed. Nagpur's Central Provinces status, the 1956 transfer and the present-day state all still print.
4. Section 11, eleven-marker example: the three narrating sentences are replaced by two referencing sentences: "Three explanations of Bardoli exist in the record, and section 4 sets them out without harmonising them: Bose's contemporary criticism, the Marxist reading, and the leadership's own method-based account. The third explanation is structural and dated after the order, since the Khilafat question collapsed on its own in November 1922, which explains why the movement was never resumed and not why it was suspended." The markers are unchanged.

**File and section.** `drafts/lane-d-mp-synthesis-companion.md`, sections 10 H20-MP (subsections "December 1920: a national decision taken at Nagpur" and "The programme item that reached the forests") and 11 H20-SYNTHESIS (subsection "A worked example of an eleven-marker answer").

**Status.** REPAIRED. No gate.

---

## Item 13: glosses, table captions and table order

**What was wrong.** Five technical terms printed without a gloss at first use, every table's caption was a bold paragraph rather than the single-cell row the builder turns into a `<caption>`, so no table in the build carried a caption element at all, and lane C's two tables ran T-05 before T-04.

**What changed.**

1. Glosses at first use, one each, definitional only and carrying no historical claim: hartal in lane A section 3 ("a nationwide hartal, a day of suspended business and public mourning, kept with fasting and prayer"); anna in lane B section 4 ("an entry fee cut to four annas, a quarter of a rupee"); Responsivist in lane B section 5 ("so called because they were willing to respond to the government's reform offers"); weightage in lane B section 6 ("meaning seats in excess of that minority's population share"); sibiram in lane C section 7 ("district marches and sibirams in Andhra, the volunteer camps that gave the campaign its movable headquarters").
2. Captions: the bold "Table" paragraphs above T-01, T-02, T-03, the Award and Pact table and the 1935 framework table are replaced by the builder's single-cell caption row, and the companion's phase ladder, which had no caption at all, gained one. The build now emits six `<caption>` elements; it emitted none before. The four gap-register tables in lane D are build-time metadata that the builder strips, so they carry no caption and none is requested.
3. Order: the Award and Pact table in section 7 is now T-04 and the 1935 framework table in section 8 is now T-05, so lane C's IDs ascend in document order. The lane's footer "Visuals used" line records the swap.

**File and section.** `drafts/lane-a-bridge-to-1919.md` section 3 and tables T-01 and T-02; `drafts/lane-b-khilafat-to-purna.md` sections 4, 5 and 6 and table T-03; `drafts/lane-c-cdm-to-quit-india.md` sections 7 and 8 and their captions, plus the claims footer; `drafts/lane-d-mp-synthesis-companion.md` section 12 table T-08.

**Status.** REPAIRED in the drafts, with one controller dependency. Blueprint 7.1 assigns T-04 to section 8 and T-05 to section 7, which is the reverse of what now prints, and blueprint 2.2's div-03 handling still says "T-02 and T-05 do not carry the day". Reopening question for the controller: does the register accept the swap, in which case blueprint 7.1 and the div-03 sentence take the same two-line change, or does the register govern, in which case the two caption IDs are swapped back in one edit and the tables print out of document order as before? Two further parts of item 13 are assembly-side and remain with the controller: `scope` and header attributes on the table cells, and `break-after: avoid` on whatever now precedes a table.

---

## Items handled by the controller, listed so the thirteen are all accounted for

- **Item 2**, stripping the build-time blocks from the reader DOM and relocating the gap register: the builder now diverts claims footers, gap blocks and the register into `BUILD-NOTES.md`, so the drafts keep them and the built page does not.
- **Item 5**, the empty Claim columns: the builder drops a trailing claim-only column, so the reader surface carries no empty column and the markers still reach the audit sidecar.
- **Item 12**, rebuild and test re-run against one frozen hash: the controller rebuilds once after this repair wave; this lane deliberately wrote no HTML and ran no build.

---

## Verification performed by this lane

1. **Zero dashes.** A Python scan of the four drafts plus this log for U+2014, U+2013, U+2012 and U+2015 returns zero hits in all five files. Hyphens are used for ranges and compounds only, as in "1907-1919" and "1942-1944".
2. **Every marker resolves.** Parsing the four drafts with the builder's own section and marker patterns yields 166 distinct claim IDs, and `claimsUnknownToLedger` is empty: every ID added or kept exists in `H20-CLAIM-COVERAGE.tsv`. IDs added to a paragraph: N-114 in section 7; N-149, N-124 and N-121 in section 9's boundary paragraph. No ID was removed except N-017, which left section 1 with the sentence that carried it.
3. **No new unsourced assertion.** Every sentence added or rewritten was checked against its row: the boundary paragraph against N-149, N-124 and N-121; the Sevres clause against N-056; the Tilak sentences against N-057; the renumbered captions against nothing new; the five glosses are definitions, not claims. Where a fix would have needed a source this lane does not hold, the claim was removed and the removal recorded in a lane gap block (lane A: the passage date, the hearing dates and venues, Dyer's testimony, the pay-and-pension detail, the crowd description; lane B: ward committees, the departures' ground, the amendments' substance, the Delhi Proposals date; lane C: the three ministry details).
4. **The builder still resolves everything.** The conversion functions were run over the four drafts read-only: twelve sections in lane order, ten tables, six captions, no unknown marker, no malformed table. The built artifact, the audit sidecar and the build notes were not written.

## Residual gates and controller actions, collected

| Item | Gate | What reopens it |
|---|---|---|
| 1 | F-10, NR-06 unopened | a row for the December 1919 passage with a printed locator |
| 4 | F-11 print order | the controller reordering assembly so H20-LAB prints first, with the two ordinals swapped |
| 6 | Delhi Proposals row | a row for the Proposals and Madras's acceptance, with a printed locator |
| 8 | N-099's Assam and United Provinces locators | a locator check that carries the student-strike framing and any sub-regional strength |
| 8 | blueprint 4.3's "hearings from 29 October" | the blueprint taking the month-level correction the drafts print |
| 10 | the meta-strip boundary string | the controller aligning `build_staging.py`'s banner with the section 9 boundary sentence |
| 13 | T-04 and T-05 in blueprint 7.1 and 2.2 | the controller accepting or reversing the ID swap |

No gate above was opened or closed by this lane. No source, date or row was invented to close a gap.

End of R3 repair log. Zero em-dash and zero en-dash characters appear in this file.
