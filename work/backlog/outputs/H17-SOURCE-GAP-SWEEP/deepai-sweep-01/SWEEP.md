# H17 source-gap sweep 01: second, independent search of the 17 UNSUPPORTED rows

Status of this file: author-side source search only. It is not a review, not an acceptance, and not a release decision. No reviewer, architect or owner decision was observed for any row.

| Field | Value |
| --- | --- |
| Task | Independent second search for the 17 claims that the H17 source-status appendix marks UNSUPPORTED |
| Branch | `arena/deepai-master-factory` (read, not switched) |
| Commit at inspection | `b325383739aedd1ac0685adefd79de3e953ff160` |
| H17 manuscript inspected | `history/book/src/17-great-revolt-1857.html`, 125748 bytes, SHA-256 prefix `57eb8a6f5cbcab46` |
| Claim ledger inspected after the search was run | `work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md`, 45426 bytes, SHA-256 prefix `5dc7e4a0a8be1227` |
| Files written | this file only |
| Edits to the chapter, the ledger or any source | none |

## 1. How a verdict was reached, and one convention

FOUND means a document in this working tree states the substance of the claim, not just the same place or person. NEAR_MISS means a document touches the same subject and supports part of it, or supplies an adjacent fact, without asserting the claim. SEARCHED_NOT_FOUND means the searches listed in section 4 returned no document that asserts the claim.

Quotation convention: where a quoted fragment passes through HTML bold tags or Markdown emphasis markers, the tags are omitted and the words are exact. Nothing inside quotation marks in this file was paraphrased.

Convention used for place-name hits: where the only occurrence is the bare place name in an unrelated context (for example Khandesh in an 1818 cession list, or Betwa as the river Orchha stands on), the row is still marked NEAR_MISS, as the task instruction requires, and the Notes cell says plainly that the hit is name-only and carries no weight. Rows marked NEAR_MISS therefore include both strong partial support and weak name-only hits; the Regrade section separates them.

A repository document that asserts a fact is not a source that establishes the fact. Every FOUND row below means "a repository document states this", which addresses the appendix's own definition of UNSUPPORTED ("no document held in this repository was found to establish them"), not the historical truth of the claim. None of the FOUND rows carries a page, gazetteer, despatch, statute or archival locator.

## 2. Findings

| Code | Claim (short) | Verdict | Evidence | Notes |
| --- | --- | --- | --- | --- |
| S4-06 | Rewa, Orchha, Panna and Dhar were treaty states | NEAR_MISS | `work/topics/history-modern/h17/H17-STATION-MAP.md:378`: "The treaty settlements after 1817 to 1818 placed Gwalior under the Scindias, Indore under the Holkars, Bhopal under the Nawabs and Rewa under the Baghelas" | Rewa only. Orchha, Panna and Rewa are treated as dynasties at H25 lines 269 to 271, and Dhar appears only as a place or as a Pawar state (H13 line 201), never as treaty-bound. H16 line 373 says "Bundelkhand/Baghelkhand sanad treaties" without naming these states. H17 line 538 places a rebel campaign "in the hills of Dhar territory", which bears on any statement about Dhar's alignment. Strong on Rewa, silent on the other three, and silent on 1857 for all four |
| S4-07 | Bundelkhand and Bhopal agencies were the most consequential | NEAR_MISS | `polity/prompts/responses/01-historical-background.md:1052` names Malwa and Bundelkhand agencies in a 1948 to 1956 integration passage; `work/topics/history-modern/h17/H17-STATION-MAP.md:378` describes the Central India Agency formed 1854 with Residents at Gwalior, Indore, Bhopal and Rewa | Name-only and weak. No document names a "Bhopal Agency", and no document ranks the agencies or calls any of them consequential. `H17-DETAILED-TEACHING-BLUEPRINT.md:70` cites "C.E. Luard, Bhopal State Gazetteer (1908)" as a source for a Rahatgarh row, not for this judgement |
| S4-08 | Sagar and Narmada territories attached to NWP, commissioner at Jabalpur | NEAR_MISS | `polity/01b-crown-rule.html:5539` to `5540`: "the strip of central India that had been administered from the" "North Western Provinces"; `history/book/src/16-advent-europeans-expansion.html:368` lists the "Sagar and Nerbudda Territories" transferred "directly to British administration" | Attachment half is stated. The commissioner-at-Jabalpur half is stated by no document. Searches for "commissioner at Jabalpur", "Jubbulpore", "Sagar division" and "Commissioner of the Sagar" return only H17 line 446 (the claim) and H17 line 459 (a deputy commissioner at Jabalpur). Strong on attachment, silent on the commissioner |
| S4-10 | Merged into one Central Provinces only in 1861 | FOUND | `polity/01b-crown-rule.html:5537` to `5538`: "and it came in 1861. The Central Provinces" "were created by merging the Nagpur Province with the Saugor and Nerbudda"; `subjects/polity/01-blueprints/part-01/ch-01c/chapter-01c-blueprint.md:112`: "formally established as a distinct administrative province", dated 2 November 1861 | Two repository documents, different chapters, same year. Neither has a page locator; P01B marks the passage with its dagger note and its source note names no gazetteer or statute. The external Spectrum text uses 1861 for the Army Amalgamation Scheme, the Councils Act, the Civil Service Act and the Police Act, not for the Central Provinces |
| S4-11 | Marathas reduced Garha-Mandla in the eighteenth century | FOUND | `history/book/src/13-maratha-empire.html:201`: "Bhonsles controlled Gondwana/Mahakoshal (annexing Garha-Mandla 1781)"; `history/book/src/25-major-dynasties-of-madhya-pradesh.html:249`: "before Maratha Peshwa/Bhonsle annexation in 1781 CE"; `history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md:696`: "who eventually annexed Garha-Mandla in 1781 CE" | Three repository documents. Wording is annexation rather than "reduced", and the year is 1781, inside the eighteenth century. No locator in any of the three. The strongest regrade candidate after S4-10 |
| S4-14 | The verses invoked the goddess Chandi | FOUND | `history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html:243`: "invoking Goddess Chandi", followed by the verse line "Moond muko dushman ko, sangharo angrez" | One repository document, a different chapter from H17. It conflicts with `subjects/polity/01-blueprints/part-01/ch-01c/chapter-01c-blueprint.md:76`, which says Shankar Shah invoked "Goddess Kali". The verse line itself is checked against no external text here. FOUND against the appendix, but the repository is not internally consistent |
| S4-42 | Charkhari's chief stayed with the British and was attacked for it | SEARCHED_NOT_FOUND | Only H17 line 550 states it, plus the staged copy, the claim map, the S4-S5 acceptance spec, the US-07 findings, the US-16 hedge review and the R2-015 docket. No non-H17 document | A grep over all file types, excluding the `.cache` fixtures and the `webapp` build copy, returns only those seven paths. "Charkhari" occurs in none of the PDF texts extracted in this sweep |
| S4-44 | Risings came in two waves, June to September 1857 and January to April 1858 | SEARCHED_NOT_FOUND | Only H17 line 668 and its copies state the periodisation. "first wave" and "second wave" hits elsewhere are chapter 21 revolutionary movements, a covid passage in polity chapter 18 and a factory deployment note | Individual dated events are listed at H17 line 607, but no document groups them into two waves. Both reviewers treat the periodisation as the chapter's own |
| S5-02 | Rose defeated the relieving force at the Betwa on 1 April 1858 | NEAR_MISS | `work/reports/US-11-H17-TEACHING-REVIEW.md:46` names "Battle of the Betwa" with no date; `work/topics/history-modern/visuals/IMAGE-GENERATION-PIPELINE.md:58` names "the Betwa and Narmada rivers" in Tatya Tope's campaign | Name-only. Both documents are derivative of the chapter and postdate it. In the extracted PDFs the Betwa appears only as a river (Ishita, Krishna Reddy, Spectrum, Udaan, Tamil Nadu, NCERT Part 3, Arti Chhawari); no PDF dates a Betwa action or names Rose there |
| S5-03 | Breach carried on 3 April, the Rani left that night | NEAR_MISS | Ishita Banerjee-Dube, *A History of Modern India*, PDF page 136 (printed page 121): chronology row giving "March 19" to "April 3" for the siege and capture of Jhansi; `history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html:245` gives the "fall of Jhansi (April 1858)" and the breakout towards Kalpi | The capture date is corroborated externally at the level of a chronology row. "The Rani left that night" is stated by no document. `H17-DETAILED-TEACHING-BLUEPRINT.md:153` gives the breakout to Kalpi with no date. Strong on the date, silent on the night detail |
| S5-06 | Rose defeated the coalition at Kunch and Kalpi in May 1858 | NEAR_MISS | `polity/book/01c-crown-and-transfer.html:5183`: "23 May 1858" and "Kalpi taken by Sir Hugh Rose"; Ishita, PDF page 136: "April 22 Kalpi" captured by the British | Kalpi in 1858 is stated twice, with conflicting dates (23 May against 22 April). Kunch is named by no document except H17 and its derivatives; the only "Kunch" string in the external texts is "Kunchara" in Krishna Reddy, a different word. Strong on Kalpi, silent on Kunch, and the two Kalpi dates need reconciliation |
| S5-16 | Her retainers cremated her body before the British reached it | SEARCHED_NOT_FOUND | Only H17 line 723 states it. The only other "cremat" occurrences in the repository are chapter 21 line 212 (Bhagat Singh at Hussainiwala) and its copies | No PDF extract contains a cremation sentence for the Rani. "pyre" and "her body" return nothing relevant |
| S5-19 | Gwalior retaken on 20 June 1858, campaign lasted twenty days | NEAR_MISS | Ishita, PDF page 136: "June 16" to "21 Gwalior: British take city" defeating fleeing rebels; `history/resource/modern/14.TheRevoltof1857.pdf`, page 4 of the file: "Gwalior was recaptured by the English in June 1858" | The June window is corroborated by two independent PDFs. 20 June and "twenty days" are stated by no document; `H17-DETAILED-TEACHING-BLUEPRINT.md:71` gives the 1 June occupation and the 16 to 18 June battles and line 261 gives "the recapture of the citadel" without a date. Strong on June 1858, silent on the exact day and on the duration |
| S5-22 | He reached towards Khandesh | NEAR_MISS | `history/book/src/22-peasant-tribal-trade-union.html:237`: "Bhils in Khandesh, Nimar, and Dhar waged continuous guerrilla warfare" (1818 to 1831); `history/book/src/16-advent-europeans-expansion-v2.html:1132`: "Holkar abandoned all territorial claims south of the Narmada River, including Khandesh" | Name-only, and both hits concern other actors and periods. No document connects Tatya Tope with Khandesh. The nearest movement evidence is `history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html:270`, where the Nimar Bhils assist him in crossing the Narmada in late 1858, which is evidence of a different movement |
| S5-23 | He repeatedly slipped away from four separate British forces | NEAR_MISS | `work/topics/history-modern/visuals/IMAGE-GENERATION-PIPELINE.md:58`: "evading British divisions under Napier, Michel, and Roberts"; Ishita, PDF page 136: the British are led on a "ten-month chase" | The asset pipeline asserts three named commanders, H17 line 817 asserts four (Napier, Michel, Showers, Roberts). No non-H17 document asserts four. Multi-column pursuit is corroborated, the count of four is not, and the repository contradicts itself on the number |
| S5-28 | He refused to buy his life by implicating others and said he served the Peshwa | SEARCHED_NOT_FOUND | Only H17 line 813 states it. `H17-DETAILED-TEACHING-BLUEPRINT.md:72` cites "Proceedings of the General Court-Martial on Tatya Tope (Shivpuri, 15-16 April 1859); Presiding Officer Major R. Meade" for its Shivpuri row, but that row's facts do not include the refusal or the Peshwa statement, and the proceedings were not opened here | A source lead exists in the blueprint ledger; the assertion does not. No document records the refusal. "implicat", "Peshwa's service" and "buy his life" return only H17 and the claim map. A theme parallel exists at H26 line 243, where Shankar Shah refuses clemency offered for naming co-conspirators, but that is another person and no Peshwa |
| S5-41 | A loyal Charkhari could supply the column the rebels had to fight | SEARCHED_NOT_FOUND | Only H17 line 880, in the table row "A loyal Charkhari or a loyal Gwalior court could supply the column that the rebels had to fight", plus the staged copy | Same Charkhari search as S4-42. No document states the alignment or the supply judgement |

Tally: FOUND 3, NEAR_MISS 9, SEARCHED_NOT_FOUND 5.

## 3. Regrade candidates

Strong, in the order I would check them:

1. S4-10. Two documents state the 1861 merger (`polity/01b-crown-rule.html:5537` to `5538`, `chapter-01c-blueprint.md:112`). What to check: whether the appendix's evidence cell about BLU section 6 is meant to describe the whole repository or only BLU, and whether a chapter assertion with no locator can move the row above SUPPORTED_REPO.
2. S4-11. Three documents state the 1781 Maratha annexation (H13 line 201, H25 line 249, dynasty spec line 696). What to check: whether "annexation" is accepted as the substance of "reduced", and whether the dynasty spec counts as an independent document or as another author-side artefact.
3. S4-14. H26 line 243 asserts Chandi and quotes a verse line. What to check: the conflict with `chapter-01c-blueprint.md:76`, which says Kali, and whether an unverified verse line can support the claim without the verse.
4. S4-08. The attachment half is supported twice (`polity/01b-crown-rule.html:5540`, H16 line 368); the commissioner at Jabalpur is supported nowhere. What to check: whether to regrade to partial or to split the row into an attachment half and a commissioner half.
5. S5-19. June 1858 is corroborated by two PDFs; 20 June and twenty days are not. What to check: whether the two PDFs' date windows (16 to 21 June, and "June 1858") are enough to keep the date but not the duration, and whether Sen pages 290 to 296, cited at BLU line 71 and not opened here, carry both.
6. S5-06. Kalpi in 1858 is asserted twice, with conflicting dates (23 May 1858 in `polity/book/01c-crown-and-transfer.html:5183`; 22 April in Ishita, PDF page 136). What to check: the Kalpi date first, because the row cannot be regraded while the repository disagrees with itself; Kunch remains unsupported and may need to be dropped.
7. S5-03. The 3 April capture is corroborated only at chronology-row level; the night breakout is not. What to check: whether the external row means capture on 3 April or a siege that began on 19 March and ended on 3 April.
8. S4-06. Rewa is treaty-settled in `H17-STATION-MAP.md:378`; Orchha, Panna and Dhar are not. What to check: whether the row should be narrowed to Rewa, and whether the Amjhera campaign in Dhar territory (H17 line 538) makes the phrase "in this alignment" wrong rather than merely unsupported.
9. S5-23. Three commanders are named in the asset pipeline, four in the chapter. What to check: the count against Rose's despatches or Sen before either number is kept.

Weak or name-only, unlikely to change a grade but worth recording: S4-07 (agencies named, never ranked), S5-02 (Betwa as a river and as a review heading, never dated), S5-22 (Khandesh named only for the Bhils and the 1818 cession).

Rows I would leave as SEARCHED_NOT_FOUND on this evidence: S4-42, S4-44, S5-16, S5-28, S5-41. For S5-28 only, a genuine primary lead exists (the court-martial proceedings cited at BLU line 72) but it is a citation, not an inspected record, and it says nothing about the refusal.

## 4. Search log

Commands actually run in this working tree, in the order they were used. `head` truncation of long hit lists is noted where it applied. `.cache/` fixtures and the `webapp/` build copies were excluded after the first pass because they are copies of the chapter and of the appendix, not independent documents.

```
ls; ls history; ls history/book; ls history/book/src; ls work; ls work/backlog; ls work/backlog/outputs
ls work/topics/history-modern; ls work/topics/history-modern/blueprints; ls history/speckit; ls history/resource; ls history/research
grep -ril "Charkhari" . --include=*.md --include=*.html --include=*.txt 2>/dev/null | head -40
grep -ril "Betwa" history work --include=*.md --include=*.html --include=*.txt 2>/dev/null | grep -v "/.cache/" | head -40
for t in "Rewa" "Orchha" "Panna" "Dhar"; do grep -ril "$t" . --include=*.md --include=*.html --include=*.txt 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/.next" | head -25; done
for t in "Bhopal agency" "Bundelkhand agency" "Central Provinces" "Sagar and Narmada" "Narmada territories" "Jubbulpore" "Jabalpur commissioner"; do grep -ril "$t" . --include=*.md --include=*.html --include=*.txt 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/.next" | head -20; done
for t in "Garha" "Garha-Mandla" "Gondwana" "Chandi" "Khandesh"; do grep -ril "$t" . --include=*.md --include=*.html --include=*.txt 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/.next" | head -25; done
for t in "Kunch" "Kalpi" "cremat" "twenty days" "1861" "3 April" "1 April"; do grep -ril "$t" history work --include=*.md --include=*.html --include=*.txt 2>/dev/null | grep -v "/.cache/" | head -25; done
grep -n -i "garha" history/book/src/25-major-dynasties-of-madhya-pradesh.html
grep -n -i "garha" history/book/src/13-maratha-empire.html history/book/src/22-peasant-tribal-trade-union.html history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html
grep -rn -i "treaty state|treaty states|Bundelkhand|Bhopal Agency|Agent to the Governor|Political Agent" history/book/src/*.html
grep -rn -i "Saugor and Nerbudda|Sagar-Narmada|Sagar-Nerbudda|Saugor" polity/01b-crown-rule.html
grep -rn -i "North-Western Provinces|North Western Provinces" polity/01b-crown-rule.html subjects/polity/01-blueprints/part-01/ch-01c/chapter-01c-blueprint.md
grep -rn -i "commissioner of the sagar|sagar division|jubbulpore division|commissioner at jabalpur|commissioner, jabalpur" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -20
grep -rn -i "sagar and narmada|sagar-narmada|saugor and nerbudda|sagar and nerbudda" polity/blueprints/01-historical-background.md polity/blueprints/01-historical-background-antigravity.md polity/audit/ALL-CHAPTERS-BLUEPRINT-FOR-ARCHITECTURE-AI.md
grep -rn -i "rewa" . --include=*.md --include=*.html 2>/dev/null | grep -i "treaty|sanad|subsidiary|alliance" | grep -v "/.cache/" | grep -v "webapp/" | head -20
grep -rn -i "treaty|sanad|subsidiary|1818|1817" history/research/01-dhar-court-and-maheshwar-administration-dossier.md
grep -rn -i "central india agency" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -15
grep -rn -i "most consequential" . --include=*.md --include=*.html --include=*.json 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -10
grep -rn -i "two waves|first wave|second wave|June to September|January to April" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -20
grep -rl -i "charkhari" . 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | grep -v "\.git/" | head -20
grep -rl -i "kunch" . 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | grep -v "\.git/" | head -20
grep -rn -i "cremat" history/book/src/21-revolutionary-movements.html work/backlog/outputs/US-16/deepai-avd-peer-reviewer/US-16-HEDGE-REVIEW.md
grep -rn -i "peshwa's service|peshwa service|buy his life|implicat" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -15
grep -rn -i "pyre|her body|remains|Peshwa's service|service of the Peshwa|confess" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -5
grep -rn -i "Battle of the Betwa|breach|last rites|funeral|ashes|Shivpuri|court martial|court-martial" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | grep -v "17-great-revolt-1857" | head -6
grep -rn -i "20 June|1 April 1858|3 April 1858|May 1858" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -8
grep -rn -i "kotah-ki|kotah ki" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | grep -v "17-great-revolt" | head -8
grep -rn -i "napier|michel" . --include=*.md --include=*.html --include=*.json 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -20
grep -rn -i "luard" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -6
grep -rn -i "raghuraj singh" . --include=*.md --include=*.html 2>/dev/null | grep -v "/.cache/" | grep -v "webapp/" | head -6
grep -rn -i "tope" history/book/src/*.html | grep -v "17-great"
grep -rn -i "jhansi" history/book/src/25-major-dynasties-of-madhya-pradesh.html history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html
grep -rn -i "1857" history/prompts/*.md; grep -rl -i "1857" "mppsc important"
grep -n -i "khandesh" history/book/src/16-advent-europeans-expansion.html history/book/src/16-advent-europeans-expansion-v2.html history/book/src/11-mughal-empire.html
grep -n -i "sikandar" history/book/src/25-major-dynasties-of-madhya-pradesh.html
grep -n -i "1781" history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md
grep -o "Rose turned on the relieving force and defeated it at the Betwa on 1 April 1858" history/book/src/17-great-revolt-1857.html
grep -o "The breach was carried on 3 April" history/book/src/17-great-revolt-1857.html
grep -o "and that night the Rani left the city" history/book/src/17-great-revolt-1857.html
grep -o "Rose defeated it at Kunch and Kalpi in May 1858" history/book/src/17-great-revolt-1857.html
grep -o "Gwalior was retaken on 20 June 1858" history/book/src/17-great-revolt-1857.html
grep -o "the strip of central India that had been administered from the" polity/01b-crown-rule.html
grep -o "Bhils in Khandesh, Nimar, and Dhar waged continuous guerrilla warfare" history/book/src/22-peasant-tribal-trade-union.html
grep -o "including Khandesh" history/book/src/16-advent-europeans-expansion-v2.html
diff <(sed 's/></>\n</g' history/book/17-great-revolt-1857.html) <(sed 's/></>\n</g' history/book/src/17-great-revolt-1857.html) | head -40
git rev-parse --abbrev-ref HEAD; git rev-parse HEAD; git status --porcelain
python -c "import pypdf; print(pypdf.__version__)"; python -c "import fitz"; which pdftotext
python (pypdf 6.15.0): text extraction of the 13 PDFs listed in section 4 into a temporary directory, then the same term greps inside that extracted text
python (pypdf): page lookup loop over Ishita pages and 14.TheRevoltof1857 pages to recover the PDF page number for each quoted row
python: ASCII, em dash and en dash check on this report
```

Note on the loops above that end in a `head` limit: the term list in each loop is complete and only the printed output was truncated. No term was dropped from any search.



PDFs opened for text extraction, with the identity as printed or as filed (13 files; all were searched for every claim term):

| File | Pages | Text layer | What was read |
| --- | ---: | --- | --- |
| `history/resource/modern/14.TheRevoltof1857.pdf` | 7 | present | Title page reads "Arti Chhawari / The Revolt of 1857". National narrative |
| `history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf` | 481 | present | Monograph with a dated chronology table on PDF page 136 |
| `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` | 879 | present | Full text extracted and searched |
| `history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` | 805 | present | Full text extracted and searched |
| `history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` | 156 | present | Full text extracted and searched |
| `history/resource/modern/Spectrum_Short_Notes.pdf` | 83 | present | Full text extracted and searched |
| `history/resource/modern/Udaan_Modern_History_2021.pdf` | 104 | present | Full text extracted and searched |
| `history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf` | 203 | present | Full text extracted and searched |
| `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` | 178 | present | Full text extracted and searched |
| `history/resource/modern/1.MODERNHISTORYSlides (1).pdf` | 215 | sparse but present | Full text extracted and searched |
| `history/resource/exam/Modern_History_10000_MCQs.pdf` | 145 | present | Full text extracted and searched |
| `history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf` | 2230 | present, thin per page | Full text extracted and searched |
| `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` | 616 | about 44k characters across the whole file, so effectively image only | Extracted and searched; nothing usable was recovered |

PDFs probed and left NOT_ASSESSED because the text layer is empty or the file is encrypted:

`3.Governors1773-1828infographic.pdf`, `4.GGofIndia1833-1856infographics.pdf`, `5.Viceroys1856-1948infographics.pdf`, `6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf`, `8.ModernHistory-1905-1918supM.pdf`, `9.ModernHistory-1918-27supM.pdf`, `10.ModernHistory-1927-35supM.pdf`, `11.ModernHistory-1935-47supM.pdf`, `12.NewspapersandJournals.pdf`, `15.tribalandpeasantsrevolt.pdf`, `Vision_2021_Modern_History.pdf` (encrypted, pypdf raised FileNotDecryptedError).

PDFs whose text layer is present but which were not extracted, because their subject matter is outside the 1857 MP question and they were judged low value for a bounded sweep. These are NOT_ASSESSED, not searched:

`13.reformers.pdf` (8 pages, reformers), `2.ModernHistory-syllabus (1).pdf` (15 pages, syllabus), `7.ModeratePhase1858-1905.pdf` (11 pages, 1858 to 1905 politics), `exam/MCQs_Based_on_History_NCERTs.pdf` (150 pages), `exam/Prayas_Ancient_Medieval_Answer_Booklet.pdf` (79 pages), `exam/Prayas_Ancient_Medieval_Question_Booklet.pdf` (45 pages). The syllabus file is a coaching syllabus and the last three are ancient and medieval. A future sweep that wants to close S4-42, S5-16 or S5-28 properly should extract these rather than inherit this omission.

## 5. What this sweep does not establish

- Absence in this working tree is not absence in the world, and it is not absence in this repository's other branches. I read one branch at one commit.
- I did not open the print or PDF proof of the book, the gazetteers, the despatches, the court-martial proceedings, the statutes or any web source. A named citation in a blueprint is a lead, not an inspected record. That applies directly to S5-28 (the Tatya Tope court-martial proceedings), S5-19 (Sen pages 290 to 296 and Rose's despatch) and S4-07 (Luard's Bhopal State Gazetteer).
- Thirteen PDFs were text-extracted and searched; eleven more were probed and left NOT_ASSESSED because they are image only or encrypted, and six further PDFs with a text layer were not extracted at all. The NOT_ASSESSED files, especially the 1857 infographic set, the Viceroys set and the image-only tribal revolt file, could contain regional material that this sweep would not see.
- I did not OCR any image, so an assertion present only inside a scanned page is outside this sweep.
- A FOUND verdict means a repository document states the substance. It does not mean the claim is verified, and it does not mean the repository document is itself sourced. The appendix's word UNSUPPORTED is what is being tested, not the history.
- I did not verify the authenticity, independence or competence of the documents that carry the FOUND and NEAR_MISS rows. Counts of documents are counts of files, not counts of independent authorities. H13, H25, H26 and P01B are author-side chapters, and several of the strongest rows rest on two author-side chapters that may share an unstated common source.
- Line numbers belong to the working tree at the commit recorded above. The staged copy at `work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html` has its own numbering and its appendix cells sit at lines 1006 to 1032.
- Two other delegated tasks were observed running in this workspace on H16 Station S5 claim verification. That is a different chapter and was not inspected here.
- I did not read the H17 source-status appendix until the section 4 searches were run. The claim map, the US-07 findings file and the US-16 hedge review were compared after the table above was drafted. Where those files independently reach the same place, the agreement is noted in the Notes cells; where they differ, the difference is recorded rather than resolved, and none of their verdicts was copied as evidence.
