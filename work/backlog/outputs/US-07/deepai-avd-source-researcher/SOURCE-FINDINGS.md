# US-07 bounded source-research return: Malwa, Nimar and Gondwana / Garha-Mandla claims

**This is author-side research. It is not independent review, not a reviewer verdict, not acceptance, and not a release decision. No reviewer, architect or owner decision was observed for any row below.**

| Field | Value |
| --- | --- |
| Story | US-07, "Current source and syllabus evidence acquisition", priority HIGH |
| Worker | DeepAI AVD research subagent, bounded single-deliverable task (app message id f88ffd33-db74-4fcb-9ca4-fc4ebffc873a) |
| Date of inspection | 2026-11-19, working tree on the branch named below |
| Branch | `arena/deepai-master-factory` (checked, not switched) |
| Commit at start of inspection | `ba5f9807c481e154e14f1a00733d3eb480a2c7f6` |
| Commit state at write time | HEAD advanced to `00ad73b41830c9c4fea56745dac0069c638c86ee` while this task ran, from other workers' commits. The three primary input hashes were re-taken after that advance and were unchanged, so the file hashes in section 1, not the commit id, are the binding record of what I read |
| Files written | this file only |
| Commits, pushes, mailbox writes | none |
| Claim subset | 9 UNSUPPORTED rows in `H17-S4-S5-CLAIM-MAP.md` that concern Malwa, Nimar, Gondwana or Garha-Mandla |

**Binding disclaimer.** A repository document that asserts a fact is not a source that establishes the fact. Five of the nine rows below are graded SUPPORTED_REPO only because an author-side chapter or blueprint in this same repository asserts them. Every one of those assertions carries no page, despatch, gazetteer or archival locator. Read the status column as "what the repository says", never as "what happened".

---

## 1. Inputs, with byte sizes and hashes

Primary inputs to this task:

| Code | Path | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| CMAP | `work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md` | 45411 | `f763f74ea75b87d8c2325f9f03977472c47b12c16bc430ce51ed95ad434774e7` |
| STG | `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html` | 136122 | `8ee2bab803bf4005646151c7e205d1e56be2b6619616c827e3460123139fb74c` |
| BLU | `work/topics/history-modern/blueprints/H17-DETAILED-TEACHING-BLUEPRINT.md` | 39499 | `b56f424ab0e020028d74ea19c25ab5d1d4fb885d2880e449c3a454fe541b090a` |

Note on STG: it carries the byte size and hash `8ee2bab8...`, which differs from the pin `d5033a63...` recorded in `work/topics/history-modern/avd/H17-S4-S5-ACCEPTANCE-SPECS.md`. Every line number I quote for STG belongs to `8ee2bab8...` only.

Repository documents actually opened for this return:

| Code | Path | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| H16 | `history/book/16-advent-europeans-expansion.html` | 56417 | `e6a3577072e5d3b73053f8d187af40a6e8356726740e13d869f53156c7d22ab0` |
| H17B | `history/book/17-great-revolt-1857.html` | 70167 | `bfbe9f6f8e4015ee8547df88dce4b3700a309773468edca91280ede89e1c6190` |
| H22 | `history/book/22-peasant-tribal-trade-union.html` | 28312 | `76e841caf5e488a77f3bf749afea6e2cbc2afb9eab5bb9ac5e67607f04211ba1` |
| H25 | `history/book/25-major-dynasties-of-madhya-pradesh.html` | 62295 | `f490e243099c2cd41869a87c9711da6c4a17bc3524232d38c44860639535f651` |
| H26 | `history/book/26-tribal-and-regional-freedom-fighters-of-mp.html` | 50620 | `5401a557e3ee8cda39c9dfa4b0d4d7b9d41c26f7eefe3ca78faa413a362c0078` |
| P01B | `polity/01b-crown-rule.html` | 855642 | `cf99c60faed68399e15756acd184b0839ef3cf551082c57ee71161cdc0e7a1df` |
| C01C | `subjects/polity/01-blueprints/part-01/ch-01c/chapter-01c-blueprint.md` | 46017 | `f4587fe81ba5b3bb52d46e3a2f703a4f68052346d9ac539666ac56b5f49a2da7` |
| DYNSVG | `history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md` | 108265 | `96bd2702ce53c59ad735366c8ef2077a2c07fefca887fb55637e5ed97a3ebb71` |
| PH02 | `.planning/phases/02-colonial-administration-machinery/02-CONTEXT.md` | 2849 | `8d47199a8c753978f2554fa8adfd97bf108f5b2f436a179d401dd0a537761973` |
| P01RESP | `polity/prompts/responses/01-historical-background.md` | 560077 | `52b22b18dbb28e13260e1dd0915f9f41d050a6e9e01e5e03ad21e38e4c9fe1a3` |
| CAREG | `polity/CURRENT-AFFAIRS-REGISTER.md` | 9309 | `5527cc4208b09b6010d28e5915d80707188fc6076a6c13dd42f473b3645c461a` |
| DHAR01 | `history/research/01-dhar-court-and-maheshwar-administration-dossier.md` | 8482 | `105b0d3347b539ebd29d3f10e308b7808d5063723d3e36ef3e6cf7e045d040c8` |
| H16GAPS | `work/topics/history-modern/h16/COVERAGE-GAPS.md` | 36134 | `4aca27446e9799f7352edf5ebc0ac4a5aeb5a4a9b1d0aae83547faabf8020ba0` |
| RR08 | `economy/research/requests/RR-08-syllabus-notification-pattern-lock.md` | 1501 | `dbd472e89172450942bc699d7ae3b7c3e1d8696691872e28fb8bb9719e2c2636` |
| SPEK17 | `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md` | 7202 | `92b868d5e388ccd670f5649b869a6f18419fd82ee0fed3431d5be58adccec347` |
| POC | `subjects/history/poc/1857-revolt-mp-key-leaders.md` | 3631 | `b094415e5f8fc477b5c2dea6c0b0e37319b8c973d81f44c82a9ebba2b34ec567` |
| HISTDIR | `prompts/agent-directives/HISTORIAN-MP-DIRECTIVE.md` | 7789 | `abebebf5ca6b909595703c440729f64f3acda4528a2cf65e1f2632afbf7a41ec` |

PDFs opened with a real text extraction (`pypdf`), with title as printed or as filed:

| Code | Path | Bytes | Pages | SHA-256 | What the file is |
| --- | --- | ---: | ---: | --- | --- |
| PDF-1857 | `history/resource/modern/14.TheRevoltof1857.pdf` | 240947 | 7 | `45200dfb63cd55d924ed6de35a578fb9306b05d4c74a0ada8ea4343fdec5cfea` | Title page reads "Arti Chhawari / The Revolt of 1857". Coaching notes, national narrative. Text layer present on all 7 PDF pages |
| PDF-TRIBAL | `history/resource/modern/15.tribalandpeasantsrevolt.pdf` | 2679836 | 2 | `f4c4243bef941c5d14d8357b406530aeabdeb2898a246352bd33760a765a50dd` | No title page reachable: text layer empty on both PDF pages, so the file is image only. Treated as EXTERNAL_UNAVAILABLE |
| PDF-SPEC | `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` | 3872588 | 879 | `c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416` | Title page reads "A Brief History of Modern India by Rajiv Ahir I.P.S.", "Revised and Enlarged Edition 2019", Spectrum Books (P) Ltd. The filename says 2020 edition; the printed title page says 2019. Both fields recorded, neither reconciled |
| PDF-SYL1 | `history/resource/modern/2.ModernHistory-syllabus (1).pdf` | 331552 | 15 | `2c6db25fda723ca4537b5c161c7ad806e3787758ff048163131dac6eb2bdde6a` | PDF page 1 reads "UPSC CSE- Modern History Arti Chhawari / Modern Indian History / UPSC CSE (Prelims + Mains) / Syllabus". A coaching syllabus, not an MPPSC notification |
| PDF-SYL2 | `economy/resource/exam/State_Service_Syllabus_2020.pdf` | 8602355 | 37 | `58d3eb67bc7d74e13a725fdba62394cb98bb5fe61ed4d7b3f764713aa12e67d1` | Text layer empty on all 37 PDF pages, so image only. No word of it was read. EXTERNAL_UNAVAILABLE |

---

## 2. What was searched, and how to read a miss

Method: `grep -rn` over `*.md` and `*.html` in the working tree, excluding `.cache/` and the `webapp/` build duplicates, for the terms Chandi, Narsinghpur, Hoshangabad, "Central Provinces", "North-Western Provinces", "commissioner at Jabalpur", Khandesh, "Bhopal agency", "Bundelkhand agency", "Malwa agency", "Central India Agency", "first wave", "second wave", Garha, Mandla, Nimar, Rewa, Orchha, Panna, Dhar, Amjhera, Bhopal, political agent. Plus full-text extraction of the five PDFs above and targeted greps inside that extracted text.

A miss means "not found by these searches in text-bearing files in this working tree". It does not mean the claim is false, and it does not mean the repository is silent in files I did not search (binaries, images, unevaluated PDFs, other branches).

Two searches are worth recording as genuine negatives because they were run against full extracted text:

- PDF-SPEC (879 PDF pages, full text extracted) contains no occurrence of Nerbudda, Narbada, Narsinghpur, Hoshangabad, Nimar, Garha or Mandla as free text. Its only Central Provinces hits are late nineteenth and twentieth century political contexts. It is therefore silent on every claim below, and it cannot be used either to support or to refute them.
- PDF-1857 (7 PDF pages, full text extracted) is a national narrative of causes, events and results. Its only regional mentions are Bundelkhand, central India as a general phrase, Jhansi, Gwalior and Rani Laxmibai. It names no Malwa or Nimar leader and gives no administrative geography.

---

## 3. Status table

Status vocabulary is limited to SUPPORTED_REPO, UNSUPPORTED, CONFLICT and EXTERNAL_UNAVAILABLE. "SUPPORTED_REPO (partial)" means a repository document establishes part of the printed proposition and no document establishes the rest. That is still a weaker result than VERIFIED_LEDGER, and no row here becomes VERIFIED_LEDGER.

| Code | Claim as printed (short) | CMAP grade | Status after this search | What the repository actually holds | Effect on CMAP |
| --- | --- | --- | --- | --- | --- |
| S4-02 | Company districts were Jabalpur, Sagar, Narsinghpur, Hoshangabad and Nimar | UNSUPPORTED | SUPPORTED_REPO (partial) | H16 lists Sagar, Damoh, Jabalpur, Hoshangabad, Narsinghpur, Mandla, Seoni as the Sagar and Nerbudda Territories transferred to direct British administration in 1818/1820. P01B puts Nimar in a separate track, "added in 1864". No document prints the staged five-name list | Grade is wrong about the repository. Four of five names are corroborated, the fifth is not, and the grouping label differs |
| S4-06 | Rewa, Orchha, Panna and Dhar were treaty states in this alignment | UNSUPPORTED | UNSUPPORTED | H17B establishes Orchha only, as a "tributary sanad state under paramountcy". Rewa appears as an agency-supervised princely state, with no 1857 status stated. Panna and Dhar appear as dynastic histories only | Grade stands. One of four names gains partial support, which is not enough to carry a conjunctive sentence |
| S4-07 | The Bundelkhand agency and the Bhopal agency were the most consequential | UNSUPPORTED | UNSUPPORTED | The repository describes one Central India Agency (1854) with its headquarters at Indore and resident oversight at Gwalior, Indore, Bhopal and Rewa, and elsewhere names the Malwa and Bundelkhand agencies. The string "Bhopal agency" occurs nowhere outside the staged chapter and the claim map | Grade stands. The agency naming is also inconsistent with the repository, so the sentence needs rewriting rather than a citation |
| S4-08 | The Sagar and Narmada territories were attached to the North-Western Provinces and answered to a commissioner at Jabalpur | UNSUPPORTED | SUPPORTED_REPO (partial) | P01B states that the Saugor and Nerbudda Territories were "the strip of central India that had been administered from the North Western Provinces". No document states a commissioner at Jabalpur | Grade is wrong about the attachment half. The commissioner-at-Jabalpur half remains unestablished |
| S4-10 | The territories were not merged into a single Central Provinces until 1861 | UNSUPPORTED | SUPPORTED_REPO | P01B and C01C both state the 1861 merger of Nagpur Province with the Saugor and Nerbudda Territories, C01C dating it 2 November 1861, P01B dating it 1861 | Grade is wrong. Two documents assert it, in two different documents' words |
| S4-11 | The Marathas reduced Garha-Mandla in the eighteenth century | UNSUPPORTED | SUPPORTED_REPO | H25 records "Maratha Peshwa/Bhonsle annexation in 1781 CE". DYNSVG bounds the Gond kingdom of Garha-Mandla at "c. 14th Century CE to 1781 CE" | Grade is wrong. Support is a bare date with no locator, and "reduced" is looser than the "annexation" the repository asserts |
| S4-14 | The verses invoked the goddess Chandi | UNSUPPORTED | SUPPORTED_REPO | H26 asserts it directly, with a quoted vernacular line. H17B and the BLU ledger both say "devotional" or "patriotic" verses and name no deity | Grade is wrong. Support is one author-side chapter, and the quoted verse line is unverified by me |
| S4-44 | The risings came in two waves, June to September 1857 and January to April 1858 | UNSUPPORTED | UNSUPPORTED | The only documents containing the two-wave phrasing are STG and its copy at `history/book/src/17-great-revolt-1857.html` line 668. A3 F-H17-04 asks for a claim ledger rather than a periodisation | Grade stands. The periodisation is the chapter's own |
| S5-22 | Tatya Tope reached towards Khandesh | UNSUPPORTED | UNSUPPORTED | H22 places Khandesh in the Bhil revolts of 1818 to 1831 and in Bhima Nayak's Nimar campaign of 1857. No document puts Tatya Tope in or towards Khandesh in 1858 or 1859 | Grade stands. Khandesh is also outside the spatial bounds the blueprint sets for this chapter |

Counts for this subset of 9: SUPPORTED_REPO 5 (all partial or single-document), UNSUPPORTED 4, CONFLICT 0, EXTERNAL_UNAVAILABLE 0.

The single most consequential line in this return: the claim map's own definition says UNSUPPORTED means "no inspected repository document asserts it". For five of the nine rows that definition is now false, and STG restates all five grades in its public `h17-source-status` appendix (STG lines 1008 to 1170). That appendix therefore currently tells a reader the repository holds nothing on the 1861 merger, on the North-Western Provinces attachment, on the 1781 Maratha annexation, on the Chandi invocation and on the district list, when the repository does hold material on each. This is a correction to a published learner-facing status table, not a new historical discovery, and I did not edit STG.

---

## 4. Per-claim detail

### S4-02 Company districts

Printed at STG line 444: "First came the districts administered directly by the Company: Jabalpur, Sagar, Narsinghpur, Hoshangabad, Nimar and the surrounding country."

Files inspected:

- H16, `history/book/16-advent-europeans-expansion.html` line 368, mechanism item 3. Supports: the Sagar and Nerbudda Territories were transferred "directly to British administration (1818/1820)" and comprised "Sagar, Damoh, Jabalpur, Hoshangabad, Narsinghpur, Mandla, Seoni". Does not support: Nimar in that list, and does not print a five-name list.
- P01B, `polity/01b-crown-rule.html` lines 5543 to 5544. Supports: a Nimar district existed as a unit of administration and was "added in 1864". Does not support: Nimar being inside the Sagar and Nerbudda group in 1857. The sentence implies the opposite, that Nimar was on a separate track until 1864.
- C01C, `subjects/polity/01-blueprints/part-01/ch-01c/chapter-01c-blueprint.md` line 112. Supports: the Sagar-Narmada Territories were "ceded in 1818" and amalgamated in 1861. Silent on the district list.
- H26, `history/book/26-tribal-and-regional-freedom-fighters-of-mp.html` line 238. Supports: "Colonial territorial annexations across the Sagar and Nerbudda Territories" as an administrative framing. Silent on the district list.
- BLU, section 3 ledger, Garha-Mandla row. Names Jabalpur only, which is what CMAP recorded.

Status SUPPORTED_REPO (partial). Four of the five named districts are independently named by H16 as directly administered. Nimar's status in 1857 is not established, and P01B's 1864 line is the nearest repository statement about it. Because that 1864 line sits close to a real trap for a learner, a defensible repair is to write the four Sagar and Nerbudda districts and treat Nimar separately, citing P01B's 1864 transfer.

### S4-06 Rewa, Orchha, Panna and Dhar

Printed at STG line 444: "the smaller states of Rewa, Orchha, Panna, Dhar and their neighbours".

Files inspected:

- H17B, `history/book/17-great-revolt-1857.html` line 369, mechanism item 3, and the trap line at 380. Supports: "Orchha survived as a tributary sanad state under paramountcy", and "Orchha never lapsed". That is the only one of the four names for which the repository states an 1857-era status.
- H25, `history/book/25-major-dynasties-of-madhya-pradesh.html` lines 215 and 249 and the Bundela section at 265 onward. Supports: dynastic histories of the Paramaras of Dhar, the Bundelas of Orchha and Panna, and the Baghelas of Rewa. Does not support any 1857 alignment for Panna or Dhar.
- PH02, `.planning/phases/02-colonial-administration-machinery/02-CONTEXT.md` line 25. Supports: "Central India Agency (1854) under Sir Robert Hamilton, showing Resident oversight at Gwalior (Scindia), Indore (Holkar), Bhopal (Nawabs), and Rewa (Baghelkhand)". That places Rewa under agency oversight by 1854, which is treaty-adjacent but is not a statement of treaty terms.
- P01RESP, `polity/prompts/responses/01-historical-background.md` line 1052. Supports: "Princely states of the Central India Agency (Malwa, Bundelkhand agencies - including Gwalior, Indore, Bhopal, Rewa, and others)". Same limitation, and this line is about 1947 to 1948 MP formation, not 1857.

Status UNSUPPORTED, unchanged. One of four names is supported. A conjunctive sentence that asserts treaty status for all four is not established by any inspected document, and the honest options are to cite per state or to drop Panna and Dhar from the list.

### S4-07 Bundelkhand and Bhopal agencies "most consequential"

Printed at STG line 444: "of which the Bundelkhand agency and the Bhopal agency were the most consequential in 1857".

Files inspected:

- PH02 line 25 and line 38. Supports: a single "Central India Agency (1854)" with headquarters at Indore and resident oversight at four courts. Does not support: separate Bundelkhand and Bhopal agencies, and does not support any comparative judgement about which mattered most in 1857.
- P01RESP line 1052. Supports: the names "Malwa" and "Bundelkhand" as agency names. Does not support "Bhopal agency".
- CAREG, `polity/CURRENT-AFFAIRS-REGISTER.md` line 63. Supports: "the princely states of the Malwa/Bundelkhand agency and Bhopal", which treats Bhopal as a state listed alongside the Malwa and Bundelkhand agency, not as an agency of its own.
- Full-tree search for the string "Bhopal agency". Hits occur only in STG and in CMAP. No other file in the working tree contains it.

Status UNSUPPORTED. In addition to being unsupported, the sentence is out of step with the repository's own description of the agency structure, so citing something for it would not be enough; the clause needs rewriting. Convenient near-trap for a learner: the repository contains three different phrasings of the same agency geography and none of them is sourced to a document.

### S4-08 Sagar and Narmada territories and the North-Western Provinces

Printed at STG line 446: "The Sagar and Narmada territories were still attached to the North-Western Provinces and answered to a commissioner at Jabalpur".

Files inspected:

- P01B lines 5537 to 5544. Text: the Central Provinces "were created by merging the Nagpur Province with the Saugor and Nerbudda Territories, the strip of central India that had been administered from the North Western Provinces". Supports: the attachment to the North-Western Provinces. Does not support: a commissioner at Jabalpur, or the word "still", which implies continuous attachment up to 1857.
- P01B line 5839, timeline table row for 1861. Supports: "Central Provinces formed from Nagpur and the Saugor and Nerbudda Territories". Silent on the commissioner.
- C01C line 112. Supports: cession in 1818 and amalgamation in 1861. Silent on the North-Western Provinces and on the commissioner.
- H16 line 368. Supports: direct British administration of those territories from 1818/1820. Silent on which province they were attached to.

Status SUPPORTED_REPO (partial). The attachment half is asserted by one document, P01B. The Jabalpur commissionership is asserted by no document I could find, and it is the half an examiner is more likely to ask about, so it should stay flagged.

### S4-10 Central Provinces merged only in 1861

Printed at STG line 446: "The two were not merged into a single Central Provinces until 1861".

Files inspected:

- P01B lines 5537 to 5543. Supports fully: "The province of 1861 ... came in 1861. The Central Provinces were created by merging the Nagpur Province with the Saugor and Nerbudda Territories".
- P01B line 5839 and line 5872. Supports: a timeline row and a question-answer pair on the same point.
- C01C line 112. Supports: "On 2 November 1861, by a resolution of the Government of India, the Central Provinces was formally established as a distinct administrative province. It was formed by amalgamating the Sagar-Narmada Territories (ceded in 1818) with the Nagpur Province".
- BLU section 6, cited by CMAP. Uses 1861 only for the Police Act and the Councils Act, which is why CMAP graded the row UNSUPPORTED. That reading was correct for BLU and wrong for the repository.

Status SUPPORTED_REPO. Two independent repository documents, P01B and C01C, state the 1861 merger. They agree with each other and with STG on the year. They differ on framing, not on the date. Neither supplies a primary citation, so this remains a repository assertion.

One adjacent conflict, noted and not graded here because it belongs to another claim: P01B line 5531 puts the Nagpur lapse in 1853 and the creation of Nagpur Province in December 1853, while H17B prints 1854. That is a live repository conflict about Nagpur, not about the merger.

### S4-11 Marathas reduced Garha-Mandla in the eighteenth century

Printed at STG line 450: "The Marathas had reduced it in the eighteenth century and the Company inherited the arrangement."

Files inspected:

- H25 line 249. Text: "later Gond rulers Prem Narayan (killed by Jujhar Singh Bundela, 1634) and Hirde Shah shifted capitals to Ramnagar and Mandla ... before Maratha Peshwa/Bhonsle annexation in 1781 CE". Supports: an eighteenth-century Maratha annexation of Garha-Mandla. Does not support: the word "reduced" as distinct from annexation, and carries no locator.
- DYNSVG line 1019, table row `GOND`. Supports: "Gond Kingdom of Garha-Mandla, c. 14th Century CE to 1781 CE". Consistent, and equally without a locator.
- DYNSVG line 644. Supports: "Historical Era & Span: c. 14th Century CE to 1781 CE" and the capital sequence Garha, Singorgarh, Chauragarh, Mandla. Silent on the Marathas by name.
- DHAR01, `history/research/01-dhar-court-and-maheshwar-administration-dossier.md`, in full. Silent on Garha-Mandla; this dossier is about the Paramara court and Ahilyabai's Maheshwar.

Status SUPPORTED_REPO. The 1781 date has two repository witnesses and no external one. Because 1781 falls within the eighteenth century, the printed sentence is consistent; because the repository says "annexation", "reduced" is a slight weakening that a reader may take as "defeated" rather than "absorbed".

### S4-14 The verses and Chandi

Printed at STG line 452: "The verses attributed to them, composed in the devotional idiom of the region, invoked the goddess Chandi".

Files inspected:

- H26 line 243. Text includes: "Shankar Shah composed fiery devotional-patriotic verses in vernacular Hindi/Bundeli invoking Goddess Chandi ('Moond muko dushman ko, sangharo angrez...')". Supports the claim directly. Does not support the verse text: the quoted line is given without a manuscript, printed source or collection.
- H17B line 616, mechanism item 3. Text: "composed patriotic verses inciting rebellion". Silent on any deity, so it neither supports nor contradicts.
- BLU section 3 ledger, Garha-Mandla row. Text: "composing anti-British devotional verses". Silent on any deity.
- Full-tree search for Chandi in `*.md` and `*.html`: no other hit. PDF-1857 and PDF-SPEC full text: no hit.

Status SUPPORTED_REPO. CMAP's statement that "no inspected document names Chandi" is false as of H26 line 243. This is the clearest case in my subset where a repository search, not a new source, changed the grade. It does not make the claim safe: H26 is an author-side chapter, the same pipeline wrote both texts, the verse line is unverifiable from what I opened, and H26 in the same paragraph flags that the execution year is "reported as 1857 or 1858 in conflicting PIB accounts". A reader checking STG against the repository will find the chapter and the repository disagreeing about how confident they are allowed to be.

### S4-44 Two waves

Printed at STG line 668: "The risings in this region came in two waves ... The first wave ran from June to September 1857 ... The second wave ran from January to April 1858".

Files inspected:

- Full-tree search for "first wave" and "second wave" in `*.md` and `*.html`. Hits outside the H17 file family are unrelated (a revolutionary-movements chapter, a covid passage, a factory deployment note). The only H17 hits are STG line 668 and the identical sentence at `history/book/src/17-great-revolt-1857.html` line 668.
- H26 line 238. Gives a different chronological anchor, "the outbreak of the 1857 Revolt in Madhya Pradesh at Neemuch Cantonment on 3 June 1857". That is a single outbreak date, not a two-wave scheme, and it is not in tension with one.
- BLU section 4 Block 4. Orders events by region, not by wave.
- PDF-1857 pages 1 to 7. Gives the conventional national sequence and no regional periodisation.

Status UNSUPPORTED, unchanged. This is an interpretive periodisation. It may be defensible on the evidence an author could gather elsewhere, but nothing in this repository asserts it, and the second-wave explanation STG offers, that defeated northern armies were pushed south and west, is itself an unsupported causal statement.

### S5-22 Khandesh

Printed at STG line 809: "he marched through Malwa, Rajasthan and Bundelkhand and reached towards Khandesh".

Files inspected:

- H22 line 235. Supports: "Bhil Revolts (1818-1831): Bhils in Khandesh, Nimar, and Dhar waged continuous guerrilla warfare". Supports a Khandesh connection for a different period and a different set of actors.
- H22 line 237. Supports: Bhima Nayak's 1857 Nimar and Barwani campaign. Silent on Khandesh in 1858.
- H16 line 1132 area and the surrounding Maratha sections. Khandesh appears as territory ceded by Holkar in 1818. Silent on 1858.
- H17B in full for the Tatya Tope passages, and BLU section 3 Shivpuri row and section 4 Block 5 item 4. Both give the route as Malwa, Rajasthan and Bundelkhand with the Chambal, Betwa and Narmada crossings. Khandesh is absent from both.
- PDF-SPEC full text: Khandesh appears only in a tribal-revolts line. PDF-1857: no occurrence.

Status UNSUPPORTED, unchanged. Two further problems beyond the missing evidence: Khandesh lies outside the spatial bounds the blueprint sets for this chapter ("Bundelkhand, Mahakoshal, Malwa, Nimar, Gwalior", BLU line 18), and the Narmada is the boundary the chapter itself uses elsewhere, so a movement "towards Khandesh" would be the one place the campaign leaves the theatre without the chapter saying so.

---

## 5. Syllabus section

**No dated official MPPSC syllabus was opened in this task. I therefore certify no unit number, no paper code, no marks allocation and no word limit. Nothing in this section should be read as certification of an examination pattern.**

What the repository asserts, and what I could check:

- BLU, header and section 2, lines 1 to 57, asserts a "SYLLABUS ANCHOR: MPPSC 2024 Revised Syllabus, General Studies Paper 1 (Code 01), Part A (History), Unit 4 and Unit 5" and quotes six syllabus lines, including "The First Struggle of Independence (1857): Causes, nature, major centers, leaders, reasons for failure, and historical consequences" and a Unit 5 line on the freedom movement in Madhya Pradesh. None of it carries a notification number, a gazette date or a URL. I did not open any document that would confirm or refute it.
- BLU section 2 also states examination word limits: 3-markers "15 to 20 words", 5-markers "50 to 60 words", 11-markers "approximately 200 words (maximum 2 pages)". These are unverified assertions. I do not certify them. They are also in tension with AGENTS.md section 3.1, which bans fixed word ceilings in accepted learner content, while SPEK17 line 15 sets a "Target Word Ceiling: 3,200 words (approx 500 to 550 words per station across 6 stations)" for this same chapter.
- The repository contradicts itself on the unit number for the same content. BLU says Unit 4 and Unit 5. SPEK17 line 16 says "MPPSC Paper 1 Part A (Unit 2 & 3: British Expansion & 1857 Revolt); UPSC GS Paper 1". Two repository documents, two different units, no primary document consulted.
- RR08, `economy/research/requests/RR-08-syllabus-notification-pattern-lock.md` lines 1 to 13, is precisely the task that would settle this. Its stated objective is to "Lock current UPSC and MPPSC syllabus units, paper structure, marks, word limits, language and negative marking from official notifications", and its status field reads "**Status:** NOT_STARTED". So the repository itself records that the syllabus lock has not been done. That is the cleanest available evidence that no current official syllabus certification exists in this repository.
- PDF-SYL2, `economy/resource/exam/State_Service_Syllabus_2020.pdf`: 37 PDF pages, 8602355 bytes, sha256 `58d3eb67...`. `pypdf` `extract_text()` returned an empty string on all 37 pages, so the file carries no text layer and is a scan or image export. Tesseract and pytesseract are not installed in this environment, so OCR was not run. Result: EXTERNAL_UNAVAILABLE. I did not read a single word of it, and I cannot even confirm from its contents that it is an official MPPSC notification rather than a coaching compilation. Its filename is not evidence of its issuing authority or its date.
- PDF-SYL1, `history/resource/modern/2.ModernHistory-syllabus (1).pdf`: text does extract. PDF page 1 reads "UPSC CSE- Modern History Arti Chhawari ... UPSC CSE (Prelims + Mains) Syllabus". This is a coaching syllabus for UPSC CSE and not an official MPPSC document. `work/topics/history-modern/h16/COVERAGE-GAPS.md` line 138 reaches the same conclusion independently: "Not a syllabus of record for MPPSC. It is a UPSC coaching syllabus". H16GAPS line 85 also records that this file is "The only syllabus file in the library" and that it lists "Conquest of Sindh" as a required item.

Consequence for US-07 acceptance: the acceptance line "Open dated official syllabus before certifying unit/word limits" is not met by this return and cannot be met from the files I could open. Any chapter text or blueprint that prints MPPSC unit numbers or word limits is currently printing an unverified claim. The two honest options are to run RR08 against an official notification, or to strip the unit numbers and word limits from learner-facing text until that lock exists.

---

## 6. Adjacent contradictions observed but not graded

Recorded because they sit inside the same passages. They are not part of my nine claims and I did not resolve them.

1. Garha-Mandla execution year. H26 line 243 says the year is "reported as 1857 or 1858 in conflicting PIB accounts". HISTDIR line 54 says "executed by cannon on 18 September 1858 in Jabalpur". H17B, BLU and STG all print 1857. Three against one, but the one is not nothing.
2. Garha-Mandla agency. H26 line 243 adds a betrayal by "domestic spy Girdhari Lal Das to Deputy Commissioner Lt. E. Clark" and a refused clemency offer. BLU names the deputy commissioner as "Lt. Clarke" and gives no spy. STG names "Lieutenant Clarke" and no spy. Surname spelling and the spy are both unresolved.
3. Whether Shankar Shah raised forces. POC, `subjects/history/poc/1857-revolt-mp-key-leaders.md` line 1, says Shankar Shah "reorganized the Gond forces and launched attacks on British outposts". STG presents written verses instead of an army. POC is a low-authority proof-of-concept file, but it is the only repository document that tells the opposite story, and it is the kind of file a future author could lift from.
4. Nagpur lapse year. P01B line 5531 says 1853 and December 1853. H17B prints 1854. C01C line 112 says "annexed under Dalhousie's Doctrine of Lapse in 1853".
5. Agency geography. Three phrasings coexist: one Central India Agency with four residencies (PH02), Malwa and Bundelkhand agencies (P01RESP), and Malwa/Bundelkhand agency plus Bhopal as separate (CAREG).

---

## 7. Limits and NOT_INSPECTED

- **Not a source verification.** No gazetteer, despatch, court-martial proceeding, statute, proclamation or archival page was opened. The sources BLU names, such as the Clarke letter to Commissioner C. Erskine, the Jabalpur District Gazetteer 1968, the Waddington report, the Durand war diary, the Luard Bhopal State Gazetteer 1908 and Rose's despatches, were not inspected. Every SUPPORTED_REPO row above rests on a repository document, not on any of those.
- **No independent review.** No reviewer identity, reviewer task, review hash or architect decision was observed. This return cannot substitute for a source reviewer's acceptance.
- **PDF coverage is 5 files out of about 30 in the resource library.** Not opened: Grover, Ishita Banerjee-Dube, NCERT Class 12 Part 3, Spectrum revision and short notes, Rajiv Ahir brief history, Udaan, Vision 2021, Tamil Nadu Board, the infographic modules 1 and 3 to 13, the exam question banks, and every ancient and medieval file. Two files were opened and found image-only.
- **No OCR.** Tesseract and pytesseract are absent, so PDF-TRIBAL and PDF-SYL2 were not read. I did not install anything.
- **No browser, no rendering, no print proof, no accessibility test, no HTML validation.** Not my scope.
- **No claim-map row other than mine was assessed.** STG's `h17-source-status` appendix and CMAP were read as the input under test, not as evidence. Where an appendix row and a repository document disagree, I treated the repository document as the finding and the appendix as the thing to be corrected.
- **UNSUPPORTED rows in the same region that I did not take**, and which therefore remain exactly as CMAP graded them with no work from me: S4-42 and S5-41 (Charkhari), S5-02, S5-03, S5-06, S5-16, S5-19, S5-23, S5-28, S5-33, S5-35. They are outside the Malwa, Nimar, Gondwana and Garha-Mandla boundary set for this task, not judged weak.
- **Search is text only.** It covered `*.md` and `*.html` in the working tree and full text of five PDFs. It excluded `.cache/`, the `webapp/` build copies, `history/book/src/` duplicates except where quoted, and all binaries and images. Other branches were not fetched or searched.
- **Absence is not proof.** A miss in my searches is a miss in my searches.
- **Peers.** Two app-level peer messages reported other workers active on US-09, US-10 and US-15 artifacts and on this same US-07 output path. I did not open or edit `work/reports/STORY-FEATURE-COMPLETENESS-AUDIT.md`, `work/reports/H17-STATIC-SUITE-RESULTS.md`, `work/backlog/outputs/US-09/**`, `tools/tests/test_h17_staging_verification.py` or STG. One peer stated that a separate subagent is writing the identical deliverable path. I wrote the path my brief names, this file, and nothing else. If a second file now exists at or replaces this path, the duplication and the reconciliation belong to Chief, not to me.

---

## 8. Next safe step

Ranked, smallest first. None of these is a completion claim for US-07.

1. **Correct the learner-facing status table before anything else.** Five rows in STG's `h17-source-status` appendix (S4-02, S4-08, S4-10, S4-11, S4-14) currently tell the reader the repository holds nothing, and it holds material on each. Whoever owns STG should either reword those five rows to "repository asserts, no locator" or supply the locators. This is a factual correction to a published appendix, it needs no new source, and it is the only item here that a learner can be misled by today. I did not edit STG.
2. **Fix the two sentences that a citation cannot rescue.** S4-07 names a "Bhopal agency" that no repository document names, and S4-06 assigns treaty status to four states on one witness. Both need rewriting to match what exists, not more searching.
3. **Re-scope or cut S5-22.** Khandesh is outside the chapter's stated spatial bounds and has no witness. The lowest-risk repair is to delete the phrase rather than to source it.
4. **Run the locator hunt as a new bounded task, with primary documents.** The live gaps that matter most for teaching are the Jabalpur commissionership (S4-08 second half), Nimar's 1857 administrative position (S4-02), the per-state 1857 status of Rewa, Panna and Dhar (S4-06), and the Garha-Mandla verse text behind the Chandi claim (S4-14). Each needs a named gazetteer or despatch with a page, not another repository search.
5. **Settle the syllabus question through RR08, not through a chapter edit.** Until `RR-08` runs against an official dated notification, no unit number and no word limit in BLU or STG should be treated as current. If RR08 cannot run, the unit numbers and word limits should come out of learner-facing text rather than stay as unverified assertions.
6. **Reconcile the duplicate US-07 return with Chief.** Two workers were pointed at one path. Chief should decide which return is canonical and record the other as a superseded or complementary read, and should not average or merge the two sets of grades without re-checking each row.

**Status of US-07: not complete.** This return covers 9 of the 20 UNSUPPORTED rows in CMAP and none of the 11 CONFLICT rows, opens no primary source, and cannot certify the syllabus. It supplies one class of finding the brief did ask for and the repository did not previously have: five UNSUPPORTED grades are wrong about what the repository contains, and the chapter's own public appendix repeats them.
