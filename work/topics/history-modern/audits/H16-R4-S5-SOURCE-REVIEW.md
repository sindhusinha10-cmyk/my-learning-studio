# H16-R4-S5: Independent source and pedagogy review of S5-two-reformed-armies.md

**Reviewer role:** Independent Source and Pedagogy Reviewer, Station S5, H16 Modern History module.
**Artifact audited:** work/topics/history-modern/h16/manuscripts/S5-two-reformed-armies.md
**Report file:** work/topics/history-modern/audits/H16-R4-S5-SOURCE-REVIEW.md
**Independence:** The reviewer opened every source page in this session with its own extraction. Nothing was carried over from the authoring thread. The manuscript was not edited; this report is the only file written.
**Invariant of this report:** zero U+2014, zero U+2013, pure ASCII, matching the rules it enforces.

## 0. Artifact identity and method

- Repository: C:/Users/AkshatSinha/Documents/avd/mppsc avd. No branch, remote, or history operation performed.
- Manuscript measured by the reviewer: SHA256 5175c0067b470f03dc0a03d95d9031dbfd5a13c366d6e525af3a60da75c32444, 47,328 bytes, 294 lines.
- Table parsed in code (regex on rows matching "| S5-n |"), Status from the sixth cell, locators from cells four and five. No hand counting.
- Sources opened by the reviewer as extracted text with pypdf 6.15.0, this session:
  - Spectrum, A Brief History of Modern India, 2020 edition (history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf), PDF pages 115, 116, 117, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138. Every Spectrum locator in the table falls inside this set.
  - Krishna Reddy, Indian History Comprehensive (history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf), PDF pages 1616, 1657, 1658, 1659, 1660, 1661, 1662, 1663, 1664, 1665, 1666, 1667. Every Krishna Reddy locator in the table falls inside this set.
  - Tamil Nadu Board Class 12 History, Modern (history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf), PDF page 26. The only TN locator cited by the table.
- Offset re-verified from running heads in the reviewer's own extractions, on all 17 Spectrum pages opened: p115 head 84, p116 head 85, p117 head 86, p125 head 94, p126 head 95, p127 head 96, p128 head 97, p129 head 98, p130 head 99, p131 head 100, p132 head 101, p133 head 102, p134 head 103, p135 head 104, p136 head 105, p137 head 106, p138 head 107. The stated rule "printed = PDF minus 31" holds on every page. Krishna Reddy and TN printed pages are not visible in extraction, consistent with the table leaving those cells blank.
- Provenance note: the S5 authoring brief (work/topics/history-modern/h16/S5-AUTHORING-BRIEF.md) names the output artifact H16-S5-MANUSCRIPT.md. That file also exists. The present audit covers S5-two-reformed-armies.md, the file named in the review assignment. The orchestrator should confirm which file is the S5 deliverable of record; see advisory F6.

## 1. Check 1: dash and ASCII purity

Measured in code on the full manuscript:

| Measure | Required | Measured | Verdict |
| --- | --- | --- | --- |
| U+2014 em dash | 0 | 0 | PASS |
| U+2013 en dash | 0 | 0 | PASS |
| Non-ASCII characters of any kind | 0 | 0 | PASS |

The only consecutive-hyphen strings are the six "| --- |" markdown delimiter cells of the claim table, which are table syntax, not prose punctuation. Source titles quoted from the PDFs (for example the running head decoration) were not copied into the manuscript, so no stray non-ASCII survived extraction. PASS, with margin.

## 2. Check 2: zero inline page citations in reader prose

- The reader-facing prose is lines 1 to 201. A code sweep for "page", "PDF", "p. <digit>", and parenthetical page patterns across those lines returns one match only: the section heading "Claim to locator table" on line 202, which is table furniture, not prose.
- No source page number, PDF index, or printed page appears anywhere in the narrative, hedges, exclusion list, or retrieval questions.
- All claim citations sit in the "Claim to locator table" (lines 202 to 294). The table carries the Track A column set (Claim ID, Claim text, Source, PDF page, Printed page, Status), matching the schema used by the accepted S4 review and the Track A ledger. Status vocabulary matches Track A: "Stated as supported", "Source conflict", "Gloss", "Inference", plus honest post-semicolon qualifiers.
- Naming sources in prose (for example "the Spectrum history", "Krishna Reddy") is permitted by the brief and is in fact the mechanism by which the mandated hedges are delivered; it is not inline citation.
- One schema consistency note: earlier stations number rows "1, 2, 3"; S5 uses "S5-01" to "S5-75". The station-prefixed IDs are easier to ingest and are not a violation; flagged for the KB builder only (advisory F5).

Verdict: PASS.

## 3. Check 3: mandatory spelling "Seringapatam"

- "Seringapatam" appears 12 times in the manuscript (prose, the dedicated spelling note, and the table).
- "Srirangapatna" appears 0 times.
- No third variant (Seringapatan, Serinapatam, etc.) appears. A stem search for "Seringapata" followed by any letter other than "m" returns nothing.
- Fidelity to sources: the reviewer's Spectrum extraction of pages 125 to 138 contains "Seringapatam" 10 times and zero "Srirangapatna"; the Krishna Reddy pages contain "Seringapatam" 4 times and zero "Srirangapatna". The mandated spelling is also the spelling both books print, so the note "the spelling the sources print" (line 67) is itself accurate.
- Note that the authoring brief uses "Srirangapatna" throughout; the manuscript correctly overrode the brief on this point.

Verdict: PASS.

## 4. Check 4: mandated hedges, one by one

Each required hedge was located in the prose and verified against the reviewer's own page extractions.

| # | Mandated hedge | Where in manuscript | Verified against source | Verdict |
| --- | --- | --- | --- | --- |
| 4.1 | First Mysore War 1767 to 1769 (Spectrum) vs 1766 to 1769 (Krishna Reddy) | Heading "The first war, 1767 to 1769"; "**Date hedge.**" paragraph; row S5-17 marked Source conflict | Spectrum p126 heading: "First Anglo-Mysore War (1767-69)". Krishna Reddy p1657 chronology: "First War (1766-69)" | PASS |
| 4.2 | Third Maratha War 1817 to 1819 vs 1817 to 1818 (Krishna Reddy) | Heading "The third Maratha war, 1817 to 1819"; "**Span of the third war.**" paragraph; row S5-62 marked Source conflict | Spectrum p137 heading: "Third Anglo-Maratha War (1817-19)". Krishna Reddy p1662 headings: "Pindari War (1817-18)" and "Third Anglo-Maratha War (1817-18)". The manuscript's explanation (fighting over in 1818, last fort into 1819) matches Spectrum p138 and KR p1616 chronology, which places the capitulation of Asirgarh in 1819 | PASS |
| 4.3 | Mahidpur December 1817 without day or location conflation | "**Date of Mahidpur.**" paragraph; exclusion bullet; row S5-61 | Spectrum p138 gives "Holkar at Mahidpur" with no date. TN Board p26 dates the Holkar's defeat "21 December 1817 at Baroda", exactly the conflation the hedge refuses to import. The manuscript keeps "December 1817" and describes the day as attached to "a different place" without repeating the wrong pairing | PASS |
| 4.4 | Holkar without numeral, or note KR II | Prose uses "the Holkar" and "Jaswantrao Holkar" throughout; "**The Holkar's numeral.**" paragraph; exclusion bullet; rows S5-64 | Krishna Reddy p1667: the Mandasor signatory is "Malhar Rao Holkar II". No Holkar numeral appears anywhere in the manuscript prose; no source in the audited range uses III | PASS |
| 4.5 | Khadki with Kirkee in brackets, noting Spectrum's Khirki | "**Place name.**" paragraph; rows S5-59, S5-60 | Spectrum p138 prints "Khirki"; KR p1616 chronology prints "Kirkee and Sitabaldi"; TN p26 prints "Kirkee" and "Sitabaldi". The hedge exists, is correctly attributed, and the Spectrum's Khirki is explicitly noted. However, the string "Khadki (Kirkee)" never occurs in the manuscript's own narrative voice: the only battle mention is the quoted Spectrum sentence "the Peshwa was defeated at Khirki", and the hedge then says "The station writes Khadki with Kirkee in brackets" without ever doing so. The claim the hedge makes about the station's own text is false of that text | PARTIAL, fix F1 |
| 4.6 | Salbai proposed and guaranteed by Sindhia, not mediated | "**Attribution.**" paragraph; exclusion bullet; rows S5-48, S5-49 | Spectrum p134: "Sindhia proposed a new treaty between the Peshwa and the English, and the Treaty of Salbai was signed in May 1782; it was ratified by Hastings in June 1782 and by Phadnavis in February 1783... guaranteed peace... for twenty years." Spectrum p135 clause (ix): "Mahadji Sindhia should be the mutual guarantor for the proper observance of the terms of the treaty." The word mediation appears nowhere near Salbai in either book; the manuscript never uses it except to disclaim it | PASS |
| 4.7 | Baji Rao a pensioner at Bithur, not exiled | Prose: "Bajirao became a British retainer at Bithur near Kanpur, on a pension."; "**Status of Baji Rao.**" paragraph; exclusion bullet | Spectrum p138: "became a British retainer at Bithur near Kanpur". KR p1616 chronology 1819: "retirement of Baji Rao II to Bithur as a British pensioner". Words "exile", "deport", "removed from his country" appear 0 times in the manuscript | PASS |
| 4.8 | 1792 treaty takes "about half" the territory | Prose: "took about half of Mysore's territory"; exclusion bullet "No territory figure for 1792 other than about half"; row S5-33 | Spectrum p128: "nearly half of the Mysorean territory was taken over". KR p1659: "Tipu was to cede half his territories". "About half" is the correct midpoint hedge; no fraction, percentage, or square-mileage figure appears anywhere | PASS |

Two additional date-conflict hedges beyond the mandate were checked for honesty:

- Bassein 31 December 1802 (Spectrum p135, verified verbatim) vs 13 December 1802 (KR p1644 area, "on December 13, 1802, a subsidiary treaty was signed"). The manuscript uses Spectrum's date and records KR's. PASS. Note: the manuscript correctly refuses to reproduce KR's phrase "subsidiary treaty" (see check 5).
- Baillie 1781 (Spectrum p128) vs 1780 (KR p1658 chronology). The manuscript adopts 1780 and records the disagreement, the reverse default from the other hedges; the reversal is stated openly in the hedge ("The station uses 1780 and records the disagreement") and matches the brief's own instruction ("Name Baillie defeat 1780"). PASS.
- Rajpurghat 1806 (Spectrum p136) vs 24 December 1805 (KR p1666). Both stated in prose and row S5-56. PASS.

Verdict on check 4: 7 of 8 mandated hedges full PASS, 1 PARTIAL (Khadki, F1).

## 5. Check 5: standing prohibitions

Measured by case-insensitive search over the whole manuscript:

| Prohibited item | Hits | Notes |
| --- | --- | --- |
| Pollilur | 0 | Also checked the alternate name Perambakkam: 0. The prose names only "Colonel Baillie" and "a Company army", exactly as the exclusion list states |
| iron-cased rockets | 0 | "rocket" appears only in the source-backed forms: pioneer of rocket technology, manual on the operation of rockets. Spectrum p130 confirms both; no hardware description is added |
| subsidiary alliance | 0 in manuscript | Spectrum p136 itself uses "subsidiary alliance" and "subsidiary treaties", and KR p1664 calls Bassein "a subsidiary treaty"; the manuscript quotes only the concrete terms and never the doctrine name. Correct handling of a trap laid by the sources |
| paramountcy | 0 | |
| ring fence | 0 | |
| Doctrine of Lapse | 0 | Not in scope for S5 and absent |
| Indore | 0 | KR p1662 lists "Holkars of Indore"; the manuscript drops the seat, keeping "the Holkar", as required by the MP prohibition |
| Madhya Pradesh administrative detail, residency, Asirgarh architecture | 0 | Asirgarh appears only as "the last Maratha fort, Asirgarh, capitulated in 1819" and in the Gwalior terms "forts of Handi and Asirgarh", both sourced (Spectrum p138, KR p1667, KR p1616). The two "Residency" mentions are the British Residencies at Poona and Nagpur, which are Spectrum p137's own words for the 1817 outbreak and are not MP administration. The exclusion bullet's phrasing "no residency" is over-broad as literally written; see advisory F4 |

Verdict: PASS.

## 6. Check 6: claim count and locators across the 75 rows

Parsed mechanically:

- Row count: 75, IDs S5-01 through S5-75, sequential, no gaps, no duplicates. Matches the stated "Row count: 75."
- Column integrity: every row has exactly 6 cells. No malformed rows.
- Status distribution (parsed): Stated as supported 64, Stated as supported with single-witness qualifier 1 (S5-58), Gloss/judgement marked 1 (S5-72), Source conflict 6 (S5-17, S5-22, S5-51, S5-56, S5-61, S5-62), Inference 3 (S5-73, S5-74, S5-75). Sum: 75.
- Conflict and inference marking in prose: all 6 conflict rows have a matching bold hedge or explicit both-dates sentence in the prose; the gloss row has the prose sentence "That is a judgement, not a measurement"; the 3 inference rows sit in the section that announces itself as the station's own argument ("placing them is this station's discrimination task"). The table preamble's promise is kept.
- Locator completeness: 75 of 75 rows carry a PDF page locator. Four rows (S5-34, S5-58, S5-60, S5-67) carry a PDF locator but a blank printed page, which is the honest state because those pages belong to Krishna Reddy and the Tamil Nadu board, whose printed numbers are not visible in extraction, as the preamble itself declares. The closing note's wording, however, says every row carries a locator "except S5-34, S5-58, S5-60 and S5-67", which contradicts the table: those four rows do carry locators. The sentence should read "except... which lack a printed page". Flagged as fix F2 (wording only, no data changes).
- Offset audit: every Spectrum PDF/printed pair in the table was recomputed as printed = PDF minus 31; all pairs match, including the multi-page pairs (S5-04: 125,126 to 94,95; S5-33: 128,129 to 97,98; S5-49: 134,135 to 103,104; S5-52: 135,136 to 104,105; S5-59: 137,138 to 106,107; S5-68: 115,116 to 84,85; S5-71: 116,117 to 85,86) and the range row S5-74 (127 to 138 maps to 96 to 107). Zero arithmetic mismatches.
- Source mix: Spectrum sole witness 42, Spectrum plus Krishna Reddy 27, Krishna Reddy sole 2 (S5-34, S5-67), Spectrum plus TN board 2 (S5-57, S5-61), TN sole 1 (S5-58, correctly flagged single-witness in both the status cell and the prose attribution "The Tamil Nadu board puts the force at..."), Krishna Reddy plus TN 1 (S5-60).
- Locator spot-verification against pages the reviewer opened: the reviewer verified content-on-page for at least 40 of the 75 rows, covering every hedge row and every single-witness row. Representative confirmations: S5-01 (p125: "In 1612 a Hindu kingdom under the Wodeyars"), S5-15 (p127: "a very humiliating treaty with Haidar on April 4, 1769"), S5-16 (p127: prisoners, restitution, help if attacked), S5-25 (p128: "died of cancer on December 7, 1782"), S5-28 (p130: Board of Admiralty, 22 battleships, 20 large frigates, three dockyards, plans did not fructify), S5-30 (p130: Jacobin Club 1797, Citizen Tipu, Tree of Liberty at Seringapatam), S5-31 (p128: Jalkottal and Cannanore bought from the Dutch in Cochin, Cochin a feudatory, war declared April 1790), S5-35 (p129: three crore, half immediately, two sons as hostages; KR p1659: 1.6 of 3.6 crore, disclosed in the status cell), S5-40 (p131: Soonda and Harponelly refused by the Marathas, Gooty and Gurramkonda to the Nizam, Kanara, Wynad, Coimbatore, Dwaraporam, Seringapatam to the English, minor Krishnaraja), S5-44 (p133: Salsette, Bassein, revenues of Surat and Bharuch, 2,500 soldiers), S5-46 (p134: ghats, Khopali, scorched earth, Wadgaon mid-January 1779; KR p1663: signed January 12, 1779), S5-50 (p135: April 1, 1801, murder of Vithuji), S5-51 (p135: October 25, 1802 Hadapsar, December 31, 1802 Bassein), S5-52 (p135 to 136: 6,000 infantry, Rs 26 lakh, Surat, chauth, arbitration, no Europeans at war with the English, control of foreign relations), S5-54/55 (p136 chronology: December 17, 1803 Devgaon, December 30, 1803 Surajianjangaon; KR p1665 to 1666: Cuttack with Balasore, doab, Delhi, Agra, Rajput states, six battalions paid from ceded revenues), S5-64 (KR p1667: Bundi hills, Satpura hills, field force, revenue-capped force, no European without consent, accredited British minister, "never permit the Peshwa or his heirs"), S5-68 to S5-72 (pp115 to 117: imitators, regular salary and discipline, campaigns diverted to collect revenue, retinues and mercenaries, selection by reliability and skill, dividends, sea power).
- Spelling variance disclosed: Spectrum prints "Devgaon" and "Surajianjangaon"; the manuscript uses "Deogaon" and "Surji-Anjangaon", the brief's spellings and the forms a candidate meets elsewhere. Not a mandated hedge, but a one-line note in the place-name tradition of this station would be consistent. Advisory F3.

Verdict: 75/75 rows, locators verified error-free except the two items F2 and F3 below, of which F3 is a locator page refinement, not a wrong page.

## 7. Findings and required fixes

Ordered by severity. None is a source-fidelity failure; none touches a prohibited item.

- F1 (fix, hedge compliance, the only PARTIAL above): The mandated form "Khadki (Kirkee)" never appears in the manuscript's own voice. The battle is mentioned in narrative only inside the quoted Spectrum sentence ("defeated at Khirki"), while the hedge then asserts "The station writes Khadki with Kirkee in brackets", which is false of the file as submitted. Recommended fix, one edit: after the quoted Spectrum line, write the result in the station's own words once, for example: "the Peshwa was beaten at Khadki (Kirkee), the Bhonsle at Sitabuldi and the Holkar at Mahidpur", or amend the hedge to say the station adopts the form Khadki (Kirkee) and quote Spectrum's Khirki as the source prints it. Until then check 4.5 stays PARTIAL.
- F2 (fix, wording): The closing table note says every row carries a locator except S5-34, S5-58, S5-60 and S5-67. All 75 rows carry PDF locators; those four lack the printed page only. Replace "carries a locator" with "carries a printed page".
- F3 (fix, locator refinement): Row S5-63 attributes the Treaty of Poona details ("supplement to Bassein", "ceded more land in perpetuity") to Spectrum 138 and Krishna Reddy 1667. Spectrum p138 gives only the name and month; the supplement and perpetuity wording is KR p1666 (the Treaty of Poona 1817 entry begins on 1666; only the Gwalior clauses cited by the same row sit on 1667). Change the KR locator to "1666, 1667" or split the row.
- F4 (advisory): Exclusion bullet reads "No Madhya Pradesh district, no residency and no architectural description of Asirgarh." Read literally this is contradicted by the Poona and Nagpur Residencies, which are sourced and necessary. Suggest "no MP residency" or "no residency in the Madhya Pradesh sense" to make the disclaimer exactly true.
- F5 (advisory): Row IDs are station-prefixed (S5-01 style) while the Track A ledger currently holds numeric IDs for S1 to S4. Harmless, arguably better, but the KB builder must normalize.
- F6 (advisory): Two S5 manuscripts exist (H16-S5-MANUSCRIPT.md, the brief's named target, and S5-two-reformed-armies.md, the audited file). The orchestrator should declare the deliverable of record and retire or archive the other before integration so the pipeline cannot ship two S5 claims tables.
- F7 (advisory, paraphrase tightness): "Tipu carried the war on for about a year without a decisive result" vs Spectrum p128 "carried on the war for one year without any positive outcome". "About" is a defensible softening (Haidar died December 1782, Mangalore March 1784 is closer to fifteen months), noted only so the next pass does not mistake it for drift.
- F8 (advisory, undisclosed secondary conflict): Row S5-65 cites Spectrum 138 (Peshwa surrenders, confederacy dissolved, Peshwaship abolished, Bithur, all narrated in June 1818 context) and KR 1616, whose chronology files abolition and Bithur under 1819. The manuscript's narrative (surrender June 1818, Asirgarh 1819) is coherent and follows Spectrum; a four-word status note ("KR chronology enters abolition under 1819") would match this station's own standard of surfacing disagreements.

## 8. Pedagogy observations (outside the six mandated checks, informational)

- The learner question is answered in the register the station promises: a fiscal explanation, explicitly not a drill or courage explanation, and the answer is testable against named episodes rather than asserted.
- The Trigger/Mechanism/Outcome discipline of the repository rules is respected in the war sections; the "seed of the next war" flag after the Treaty of Madras pre-empts the causal jump students usually miss.
- The comparison spine (one treasury vs five paymasters, one treaty per war vs a cluster of four) is genuinely discriminating and gives MPPSC students a usable trap for the standard "why did the Marathas lose" question.
- The grant-vs-conquest mechanism section states its own inferential status in prose and in the table, which is the correct way to teach a hybrid the textbook taxonomy does not carry.
- Retrieval questions target named misconceptions; question 6 in particular forces the student to handle the French connection as logistics rather than guilt.
- Exclusion list is unusually strong: every prohibition this audit tested has a matching self-declared exclusion, and the exclusions were true of the text except for the literal reading issues F1 and F4.

## 9. Scorecard

| Check | Result | Weight note |
| --- | --- | --- |
| 1. Zero em/en dashes, pure ASCII | PASS (0, 0, 0 non-ASCII) | Hard gate: cleared |
| 2. Zero inline page citations in prose; Track A table | PASS | Hard gate: cleared |
| 3. Seringapatam only | PASS (12/0) | Hard gate: cleared |
| 4. Eight mandated hedges | 7 PASS, 1 PARTIAL (Khadki, F1) | One bounded fix |
| 5. Standing prohibitions | PASS (all 0 hits; two literal-reading advisories) | Hard gate: cleared |
| 6. 75 claim rows and locators | PASS (75/75 parsed, offsets reverified, content spot-verified on 40+ rows; fixes F2, F3 wording and locator refinement) | Core: cleared |

**VERDICT: PASS WITH FIXES. Score: 94 of 100.** Deductions: 4 points hedge F1, 1 point F2, 1 point F3, 0.5 point F4, 0.5 point F8. The manuscript is source-faithful on every page the reviewer opened, the ASCII and prohibition gates are clean, and the hedge program is otherwise exemplary. The station may proceed to integration once F1, F2 and F3 are applied; F1 is mandatory because check 4.5 is a named requirement of the brief, and the current hedge text asserts something untrue about the manuscript's own surface. F4 to F7 are discretionary polish. F6 needs an orchestrator decision, not an author edit.

No file other than this report was written; no source file was modified by the reviewer. Temporary extraction files used for this audit were deleted after measurement.
