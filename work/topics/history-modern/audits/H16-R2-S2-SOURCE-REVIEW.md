# H16-R2-S2: independent source-fidelity review of station S2 (Dutch and English entry, 1612 Swally to 1690 Sutanuti)

Reviewer id: H16-AUD-S2-01. Reports to the CTO. Not the author of the manuscript. The manuscript was not edited by this review.
Manuscript under review: work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md
Independence: family-level and nominal only. This reviewer runs PI_MODEL=qwen-3.8-flash (PI_PROVIDER=deepai), a different model family from the authoring lane. That is a difference of model family, not institutional separation, not a second newsroom, and not a check on the author's judgement beyond the sources themselves.

## 1. Method

Timestamp of run: 2026-11-18T16:05Z start, extraction continued to 2026-11-18T16:2xZ (UTC), from `date -u` in the repo shell.

Tooling actually used:
- pypdf 6.15.0, `PdfReader(...).extract_text()`, run from the repo root with a helper script written to the session temp dir (not into the repo).
- Shell: `ls`, `find`, `grep`. Python one-off scripts for per-page head/tail dumps and keyword scans.

Files opened and page ranges read (all as extracted text, this reviewer's own extraction, nothing carried from another agent's summary):
- history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf (879 pages). Bounded read: PDF pages 55 to 95 in full. Full-file keyword scan (all 879 pages) for "Swally", and keyword scans for Muqarrab, Osiander, Aldworth, Catherine of Braganza, Golden Farman, 1639, 1691, Pulicat, lease of Madras.
- history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf (805 pages). Bounded read: PDF pages 60 to 78 in full, plus PDF 92. Keyword scan of pages 1 to 100 for Swally, Pulicat, Catherine of Braganza, 1612.
- history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf (2230 pages; not in history/resource/modern/, see section 7). Bounded read: PDF pages 1440 to 1455 in full. Keyword scan of pages 1 to 1460 for "Swally".
- history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf (203 pages). Bounded read: PDF pages 1 to 12, page 6 read in full. Keyword scan for Swally.
- history/resource/modern/Udaan_Modern_History_2021.pdf (104 pages). Bounded read: PDF pages 8 to 14, page 11 flattened-text read. Keyword scan for Swally, 1691, Catherine of Braganza, zamindari.
- history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf, B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf, NCERT_Class_12_History_Part3_Modern.pdf: keyword scan for "Swally" only (negative controls for row 18), not otherwise read.
- ls of history/resource/modern/ (17 PDFs listed), ls of the manuscripts and audits directories, grep of the repo for the name Krishna Reddy.

NOT_RUN, with reasons:
- OCR, image rendering, pdftotext, fitz, tesseract: NOT_RUN. Not installed and explicitly excluded by the brief. Consequence: any page that is image-only yields no evidence here, and printed page numbers that exist only in a page image are invisible.
- history/resource/modern/Vision_2021_Modern_History.pdf: NOT_OPENED. Not cited by this manuscript, so no locator depended on it.
- The numbered supplementary PDFs (1 to 15) and Spectrum_Revision_Notes / Spectrum_Short_Notes: NOT_OPENED. None is cited in the S2 table.
- The chapter HTML and the spec for H16-S2: NOT_READ in this pass. The brief scoped this review to locator fidelity in the manuscript, not to layout or to syllabus coverage.
- Any check of the author's own claim that "every page below was opened by me as extracted text": NOT_RUN as stated. This review can confirm that the pages say what the table says they say; it cannot audit the author's session history.

## 2. Offset verification

Both reported offsets hold.

Spectrum 2020, printed = PDF minus 31. Read from running heads in this reviewer's own extraction:
- PDF 58 head "Advent of the Europeans in India 27" -> 58-31=27 correct
- PDF 62 head "Advent of the Europeans in India 31" -> correct (this is the 1612 Dragon/Osiander page)
- PDF 66 head "Advent of the Europeans in India 35" -> correct
- PDF 69 head "38 A Brief History of Modern India" -> correct
- PDF 70 head "Advent of the Europeans in India 39" -> correct
- PDF 71 head "40 A Brief History of Modern India" -> correct
- PDF 88 head "Advent of the Europeans in India 57" -> correct
The offset is not uniform across the whole file: PDF 90 is a chapter opener head ("Chapter 4"), so the -31 rule applies to the Advent chapter body and summary, which is exactly the range the table uses.

Rajiv Ahir edition, printed = PDF minus 30. Read from running heads:
- PDF 70 head "40", PDF 71 head "41", PDF 73 head "43", PDF 74 head "44" (the 1691 farman page cited in the table), PDF 92 head "62".
Row 33's "identical text in both editions" claim holds verbatim. One typographic difference: the Ahir edition prints "Rs 3000" where the 2020 edition prints "Rs 3,000". Substance identical.

## 3. Spot-check table

Rows with a locator: 43 of 47. Every one of the 43 was opened by this reviewer. All rows carrying a year, a personal name or title, or a number fall inside those 43; the 3 conflict rows and the 3 inference rows plus the 1 gloss row were all reviewed. Total rows touched: 47 of 47. Locator checks: 43. Clean MATCH: 40. Partial MISMATCH: 2 (rows 2 and 41). MATCH with a wrong status label: 1 (row 42). NOT_CHECKED as locators: 4 (rows 5, 45, 46, 47; they have no locator by design, see section 5).

| Row | Locator cited | What the page actually says (this reviewer's extraction) | Verdict |
| --- | --- | --- | --- |
| 1 | Spectrum 2020 66 / pr 35 | "In 1602, the States-General of the Netherlands amalgamated many trading companies into the East India Company of the Netherlands." | MATCH |
| 2 | Spectrum 2020 66, 88 | p66: "empowered to carry on war, to conclude treaties, to take possession of territory and to erect fortresses" (all four). p88: "had the powers to wage wars, make treaty and build forts" (three only; the territorial power is ABSENT from p88) | MISMATCH, partial: the 88 leg overstates coverage |
| 3 | Krishna Reddy 1443 | "In March, 1602, by a charter of the Dutch parliament the Dutch East India Company was formed with powers to make wars, conclude treaties, acquire territories and build fortresses." | MATCH (all four powers present here) |
| 4 | Spectrum 2020 68 / pr 37 | "On December 31, 1600, Queen Elizabeth I issued a charter with rights of exclusive trading to the company named the 'Governor and Company of Merchants of London trading into the East Indies'. Initially, a monopoly of fifteen years was granted" | MATCH |
| 5 | none | no locator exists; reasoning assessed in section 5 | NOT_CHECKED (by design) |
| 6 | Spectrum 2020 66 | "the Dutch founded their first factory in Masulipatnam (in Andhra) in 1605" | MATCH |
| 7 | Spectrum 2020 67 / pr 36 | "They captured Nagapatam near Madras (Chennai) from the Portuguese and made it their main stronghold in South India" | MATCH |
| 8 | Spectrum 2020 64 / pr 33 | chronology line "1663: The Dutch win all Portuguese forts on the Malabar coast to oust the Portuguese." | MATCH |
| 9 | Spectrum 2020 65 / pr 34 | "The spice trade came under the control of the Dutch" | MATCH |
| 10 | Krishna Reddy 1443 | "In the 17th century, they supplanted the Portuguese as the most dominant power in European trade with the East, including India." | MATCH |
| 11 | Krishna Reddy 1451 | "Nonetheless, in the 17th century the English were still lagging behind the Dutch even in this field." | MATCH |
| 12 | Spectrum 2020 67 and 88; Krishna Reddy 1443 | p67: "In 1609, they opened a factory in Pulicat". p88: "Pulicat (1610)". KR 1443: "Pulicat (1610)". Verified the same split in the Ahir edition: main text PDF 69 says 1609, its summary PDF 92 says 1610 | MATCH, conflict is real and is internal to both Spectrum editions |
| 13 | Spectrum 2020 68 | "The Dutch were not much interested in empire building in India; their concerns were trade. In any case, their main commercial interest lay in the Spice Islands of Indonesia" | MATCH |
| 14 | Spectrum 2020 67 | "at Amboyna ... where they massacred ten Englishmen and nine Japanese in 1623" | MATCH |
| 15 | Krishna Reddy 1451 | "since the English had no access to the Spice Islands particularly after their massacre by the Dutch at Amboyna in 1623, they concentrated on India and on the textile trade" | MATCH |
| 16 | Spectrum 2020 67 | "both the parties came to a compromise in 1667 by which the British agreed to withdraw all their claims on Indonesia, and the Dutch retired from India" | MATCH |
| 17 | Spectrum 2020 62 / pr 31 | "in November 1612, the English ship Dragon under Captain Best along with a little ship, the Osiander, successfully fought a Portuguese fleet" | MATCH |
| 18 | Spectrum 2020 69; Krishna Reddy 1444 | p69: "Captain Thomas Best defeated the Portuguese in the sea off Surat" (anchorage unnamed). Full 879-page scan of Spectrum 2020 returned ZERO hits for "Swally"; negative scans also clean in TNB, Udaan, Dube, Grover, NCERT. KR 1444: "under Captain Best at Swally (near Surat) in 1612" | MATCH; the single-source label is correct and this reviewer verified it harder than the manuscript did |
| 19 | Spectrum 2020 62 | "Jahangir, who had no navy worth its name, learnt of the English success and was greatly impressed" | MATCH |
| 20 | Spectrum 2020 69 | "an impressed Jahangir granted permission to the English in early 1613 to establish a factory at Surat under Thomas Aldworth" | MATCH (note: the page says "permission", not "farman"; see section 5 item 3) |
| 21 | Spectrum 2020 88 / pr 57 | "With Captain Thomas Best's victory over the Portuguese (1612), the English established their first factory at Surat (1613)" | MATCH |
| 22 | Spectrum 2020 69 | "In 1615, Sir Thomas Roe came as an accredited ambassador of James I ... till February 1619. Though he was unsuccessful in concluding a commercial treaty ... permission to set up factories at Agra, Ahmedabad and Broach" | MATCH |
| 23 | Spectrum 2020 62 | "In 1613, the Portuguese offended Jahangir by capturing Mughal ships, imprisoning many Muslims, and plundering the cargoes. An enraged Jahangir ordered Muqarrab Khan, who was then in charge of Surat, to obtain compensation" | MATCH |
| 24 | Spectrum 2020 64 / pr 33 | the line "1612: Loss of Surat to the English." is present, inside the "Portuguese Rise and Fall" box; the same box also carries "1596: Ouster of the Portuguese by the Dutch from South-east Asia" and "1663: ..." | MATCH (source-conflict row, confirmed as real) |
| 25 | Spectrum 2020 70 / pr 39 | "'Golden Farman' issued to them by the Sultan of Golconda in 1632. On a payment of 500 pagodas a year" | MATCH |
| 26 | Spectrum 2020 70 | "Shah Shuja, the subahdar (or governor) of Bengal in 1651, allowed the English to trade in Bengal in return for an annual payment of Rs 3,000, in lieu of all duties" | MATCH |
| 27 | Spectrum 2020 70 | "despite the privileges of the farmans, the Company's business was now and then obstructed by customs officers in the local checkposts who asked for payment of tolls" | MATCH |
| 28 | TNB 6; Spectrum 2020 60 | TNB p6: "to establish a 'factory' (store house of goods) at Surat". Spectrum p60: "The fortresses ... were under captains, assisted by 'factors'" | MATCH |
| 29 | Spectrum 2020 70 | "the British merchant Francis Day in 1639 received from the ruler of Chandragiri permission to build a fortified factory at Madras which later became the Fort St. George" | MATCH |
| 30 | Spectrum 2020 70 | "the Company wanted to have a fortified settlement at Hooghly so that force could be used if necessary" | MATCH (verbatim) |
| 31 | Spectrum 2020 70, 71 | "Hooghly was sacked by the imperial Mughals in October 1686. The English retaliated by capturing the imperial forts at Thana ..., raiding Hijli ... and storming the Mughal fortifications at Balasore. However, the English were forced to leave Hooghly and were sent to an unhealthy location at the mouth of the River Ganga." | MATCH |
| 32 | Spectrum 2020 71 / pr 40 | "Charnock signed a treaty with the Mughals in February 1690, and returned to Sutanuti in August 1690" | MATCH |
| 33 | Spectrum 2020 71; Rajiv Ahir 74 / pr 44 | both: "an English factory was established on February 10, 1691, the day an imperial farman was issued permitting the English to 'continue contentedly their trade in Bengal' on payment of Rs 3,000 a year in lieu of all dues" | MATCH, identical text (Ahir prints "Rs 3000" without the comma) |
| 34 | Krishna Reddy 1445 | "The farman of 1691 granted by Aurangzeb exempted the Company from payment of customs duties in Bengal in return for an annual payment" | MATCH. "Krishna Reddy alone names him" holds: Spectrum p71 says only "imperial farman", Spectrum p72 chronology and Udaan p11 name Aurangzeb only for the 1667 farman, TNB names no one for 1691 |
| 35 | Spectrum 2020 71 | "A zamindar in Bardhaman district, Sobha Singh, rebelled, subsequently giving the English the pretext they were looking for, to fortify their settlement at Sutanuti in 1696" | MATCH |
| 36 | Spectrum 2020 71 | "In 1698, the English succeeded in getting the permission to buy the zamindari of the three villages of Sutanuti, Gobindapur and Kalikata (Kalighat) from their owners on payment of Rs 1,200" | MATCH |
| 37 | TNB 6 | "By the year 1690, Job Charnock, the agent of the East India Company purchased three villages namely, Sutanuti, Govindpur and Kalikatta, which, in course of time, grew into the city of Calcutta." | MATCH (conflict is real; TNB says purchase of three villages and does NOT use the word zamindari, see section 5 item 2) |
| 38 | Spectrum 2020 71 | "The fortified settlement was named Fort William in the year 1700 when it also became the seat of the eastern presidency (Calcutta) with Sir Charles Eyre as its first president" | MATCH (faithful to the source; the source's own Eyre-and-1700-presidency claim is a known weak spot, but the row reports the source correctly) |
| 39 | Spectrum 2020 70 | "Bengal was then a large and rich province in India, advanced in trade and commerce" | MATCH |
| 40 | Spectrum 2020 67 | "They carried indigo manufactured in the Yamuna valley and Central India, textiles and silk from Bengal, Gujarat and the Coromandel, saltpetre from Bihar and opium and rice from the Ganga valley." | MATCH (the prose narrows the list but misstates nothing) |
| 41 | Spectrum 2020 69, 88 | p69: "Bombay had been gifted to King Charles II by the King of Portugal as dowry when Charles married the Portuguese princess Catherine in 1662. Bombay was given over to the East India Company on an annual payment of ten pounds only in 1668." p88: "Bombay came under the control of the Company, with Charles II (who received it as a part of the Portuguese dowry) leasing it out ... for an annual rent of 10 pounds" | MISMATCH, partial: p88 carries no year for 1662 or 1668 and does not name the King of Portugal; the 88 leg supports the substance, not the dated claim |
| 42 | Udaan 11 | Udaan p11 timeline: "1662 The British King, Charles II, was given Bombay as dowry for marrying a Portuguese princess (Catherine of Braganza)" | MATCH on the locator, but the status label "single witness" is wrong: Spectrum 2020 PDF 72 (pr 41) and the Rajiv Ahir edition PDF 75 (pr 45) both print "Catherine of Braganza" |
| 43 | Spectrum 2020 59 / pr 28 | "On the west coast from Mumbai to Daman and Diu to the approaches to Gujarat, they controlled a narrow tract with four important ports and hundreds of towns and villages." | MATCH |
| 44 | Spectrum 2020 69; Krishna Reddy 1444 | p69: "shifting the seat of the Western Presidency from Surat to Bombay in 1687". KR 1444: "Surat was replaced by Bombay as the headquarters of the Company on the west coast in 1687" | MATCH |
| 45 | none | no locator; reasoning assessed in section 5 | NOT_CHECKED (by design) |
| 46 | none | no locator; reasoning assessed in section 5 | NOT_CHECKED (by design) |
| 47 | none | no locator; assessed in section 5 | NOT_CHECKED (by design) |

## 4. The three conflict adjudications

a. Dutch Pulicat founding year. CONFIRMED, and stronger than the table states. Spectrum 2020 main text PDF 67 (pr 36): "In 1609, they opened a factory in Pulicat, north of Madras." Spectrum 2020 summary PDF 88 (pr 57): "Dutch Factories in India Masulipatnam (1605), Pulicat (1610)". The same split repeats in the Rajiv Ahir edition: main text PDF 69 says 1609, its summary PDF 92 says 1610. Krishna Reddy PDF 1443 lists Pulicat (1610). So the 1609/1610 disagreement is internal to both Spectrum editions, and the summary pages and Krishna Reddy both favour 1610. The manuscript's handling is correct: it states no year, it records the conflict, and it refuses to pick 1610 despite that being the majority reading. One wording slip: the prose never mentions Pulicat at all, so row 12's "the year is therefore omitted from the prose" describes an omission of the whole factory, not of a year.

b. "1612: Loss of Surat to the English" against Spectrum's own narrative. CONFIRMED as a genuine internal contradiction inside one book. The line sits at Spectrum 2020 PDF 64 (pr 33) inside the "Portuguese Rise and Fall" chronology box. The same book's narrative at PDF 69 (pr 38) says Jahangir "granted permission to the English in early 1613 to establish a factory at Surat", its summary at PDF 88 says "the English established their first factory at Surat (1613)", and its "Formative Years" chronology at PDF 72 (pr 41) says "1611: Captain Middleton obtains the permission of the Mughal governor of Surat to trade there" and "1613: A permanent factory of East India Company is established at Surat". Nothing in the book anywhere says Surat was lost or ceded in 1612; the full 879-page scan found no cession language. The manuscript handles it correctly: it names the compression as a defect of the reference book, does not use it as a narrative fact, and states that Surat stayed a Mughal port with Mughal officials still stopping goods at checkposts (PDF 70, verified). No change needed.

c. Sutanuti zamindari date: TNB 1690 against Spectrum 1698. CONFIRMED. TNB Board PDF 6 dates Charnock's purchase of the three villages to 1690. Both Spectrum editions date the permission to buy the zamindari of Sutanuti, Gobindapur and Kalikata to 1698 with Rs 1,200 (2020 PDF 71; Ahir PDF 74). Krishna Reddy PDF 1445 is a third witness for 1698 and, helpfully, splits the two events the way the manuscript does: "In 1690 a factory was established at Sutanuti by Job Charnock and the zamindari of the three villages of Sutanuti, Kalikata and Govindpur was acquired by the British (1698)." The manuscript follows 1698, which is right, and the conflict row 37 is honest. Two refinements for the author: (i) the apparent conflict is largely a description difference, not a date dispute, since TNB's 1690 is about a village purchase and Spectrum's 1698 is about a zamindari permission, and Krishna Reddy carries both years in one sentence; (ii) the table should cite KR 1445 as the corroborating witness for 1698 rather than leaving the row as Spectrum against TNB.

## 5. Failure-mode findings

Ranked. None of the five hard failure modes was found in the critical form.

1. Grant versus sovereignty blur: NOT FOUND, and this is the strongest part of the manuscript. Every instrument stays short of sovereignty. Surat 1613 is a permission, Hooghly 1686 is a loss, February 1690 is a treaty that lets Charnock return, 1691 is a farman for trade, 1696 is a wall, 1698 is a "permission to buy the zamindari", 1700 is a name. The Bombay passage is the one place a European title is reported at length ("Bombay came under the control of the Company" is the source's wording at PDF 88, and the manuscript deliberately did not adopt it; the manuscript says "handed to the Company", which is the p69 wording). The sentence "the island lay inside the Portuguese tract ... which is why a Portuguese king could give it away" reports the source's own framing of Portuguese control; it does not assert that Portugal had a right. The three-way sort (granted / taken by force / acquired from another European power) never collapses into "sovereignty", and retrieval question 3 forces the learner to keep them apart. Recommendation, not a defect: one clause saying explicitly that the station makes no claim about which of these parties had a legitimate title would close the gap for a weak learner.
2. 1612 and 1690 correctly denied territorial status: YES, both. Verified in three places: the 1612 section ("A naval action cannot transfer a right the emperor had not yet given"), the "Where candidates go wrong" block, and the "does not claim" list. No contradiction found elsewhere in the prose.
3. Fabricated numbers: NONE FOUND. All five figures in the manuscript were located verbatim: 500 pagodas (p70), Rs 3,000 (p70, p71, p72, p88), Rs 1,200 (p71), ten pounds (p69, p88), ten Englishmen and nine Japanese (p67), fifteen-year monopoly (p68). No troop counts, no ship counts, no revenue or lakh figures appear anywhere in the prose. The "three homebound English ships" detail that exists at PDF 68 was correctly left unused.
4. Anachronism: NONE FOUND. "Governor and Company of Merchants of London" (1600), "States-General" (1602), "subahdar" (1651), "Western Presidency" (1687), "eastern presidency" (1700) all appear at the dates the sources give them. The 1717 farmans and dastaks, which sit on the same pages the author read (p71 to p72), are explicitly excluded and appear nowhere in the prose.
5. Single-source items stated as settled: one slip, in the safe direction. Rows 18, 34 and the "does not claim" list show the author marking single-witness items correctly. Row 42 goes the wrong way the other direction: it labels Catherine of Braganza a "single witness" when at least three sources carry the name (Spectrum 2020 PDF 72, Rajiv Ahir PDF 75, Udaan PDF 11). This under-claims the evidence; it is not a fidelity failure, but it is a table error and it also under-reads the book it cites.
6. Prose versus table slip on "farman" for 1613 Surat. The mechanism section lists "The Company collected them: Surat in 1613 (PDF page 69)" under the heading "A farman grants a right", but PDF 69 says only "granted permission", and never uses the word farman for that grant. The claim is true and it is supportable, just not from the cited page: TNB PDF 6 says "in 1613, Jahangir issued the firman permitting the East India Company to establish its first trading post at Surat", and Krishna Reddy PDF 1444 says "a farman was issued by Jahangir permitting the English to erect a factory at Surat (1613)". Fix: cite KR 1444 or TNB 6 on that clause.
7. Row 47, the farman definition, is too narrow for the manuscript's own examples. The prose states "A farman is a written order of the Mughal emperor granting or confirming something", and the table honestly admits no page read defines the term. But the very next paragraph lists the Sultan of Golconda's Golden Farman (1632, p70) under that definition, and the Golden Farman is not an order of the Mughal emperor. Either widen the gloss to "a written order of a sovereign or ruler granting or confirming something" or split the Golconda item out. This is the one place where an unsourced definition is load-bearing for a list of sourced facts.
8. Row 37 wording drift. The prose says "The Tamil Nadu textbook dates the zamindari purchase to 1690". TNB PDF 6 dates the purchase of the three villages to 1690 and does not use the word zamindari at all. The row as written in the table is accurate; the prose adds a term the textbook does not use, which matters precisely because the station's teaching point turns on the difference between buying villages and buying a zamindari.
9. Reported tally does not reconcile. The table has exactly 47 rows (verified by counting the row pipes). The conflict count of 3 and the inference count of 3 are both right, where inference means rows 5, 45 and 46. But "42 stated as supported" is not reachable from the table: 37 rows literally read "Stated as supported", rows 18, 34 read "Partial", row 28 reads "Gloss in the textbook", and row 47 reads "Standard usage gloss". 42 plus 3 plus 3 is 48, one row more than the table contains. The consistent reading is 40 supported, 3 conflicts, 4 inference-or-gloss rows. Bookkeeping error, not a substantive one, but the numbers in the handoff should be restated before the tally is quoted anywhere else.
10. "Sutanuti is five separate events inside ten years" then lists six (1690 treaty, 1690 return, 1691 factory, 1696 fortification, 1698 zamindari, 1700 fort name). The count is wrong by one; the list is right.

## 6. Verdict

CHANGES_REQUESTED.

Scope of the request is narrow and mechanical, and no change to the station's argument is required. The prose narrative is ACCEPTED at stated authority: it is accurate to the pages cited, it keeps grants, leases, dowries and farmans strictly short of sovereignty, it flags its own single-witness items, it omits the contested Pulicat year rather than choosing one, and it refuses the two errors it exists to refuse (1612 as acquisition, 1690 as acquisition).

Authority ceiling. This station may carry, at source-backed authority, exactly what appears in the 40 clean MATCH rows. It may not carry, on the strength of the pages cited: the territorial power in the Dutch charter as a two-Spectrum-page claim (row 2: p88 lists three powers only; use p66 and KR 1443), the dated Bombay transfer as a two-page claim (row 41: years come from p69 alone), and the 1613 Surat grant described as a farman on p69 (row 20 wording; p69 says permission). Rows 5, 45 and 46 stay inference-marked and may not be re-stated as sourced facts. The author's reported 42/3/3 tally may not be quoted until it is restated as 40/3/4.

Required changes, in priority order:
1. Row 2: drop "88" or annotate it "three of the four powers only".
2. Row 41: annotate "years 1662 and 1668 from PDF 69 only".
3. Row 42: change "single witness" to at least three witnesses, citing Spectrum 2020 PDF 72 and Ahir PDF 75.
4. Row 47: widen the farman gloss so it does not exclude the Golden Farman it is used to introduce.
5. Section prose: add TNB 6 or KR 1444 where Surat 1613 is called a farman; add KR 1445 to the 1698 corroboration; say "purchase of the three villages" for TNB rather than "the zamindari purchase".
6. Fix "five separate events" to six, and restate the handoff tally as 40 supported, 3 conflicts, 4 inference-or-gloss.

## 7. Limits

- Sources visible to this review: 5 of the 17 PDFs in history/resource/modern/ were read in bounded ranges, 3 more were keyword-scanned, and the rest were not opened because the S2 table does not cite them. Krishna Reddy, the most-cited single source after Spectrum, is NOT in history/resource/modern/ at all: it sits at history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf. Any station that cites it should record the path, or a later auditor will report it as a missing source.
- No OCR and no image rendering. Printed page numbers that exist only as page images are invisible here, which is exactly the reason the table leaves the Krishna Reddy, TNB and Udaan printed pages blank. One qualification: TNB PDF 6 does appear to carry a page marker (the extraction ends with "1112", consistent with a printed two-page spread 11 to 12), so the blanket statement that TNB printed numbers "were not visible in the extracted text" is slightly too strong.
- Two Spectrum editions are one book twice, not two independent witnesses. Rows that lean on "both editions" (row 33) are therefore one witness, not two. Krishna Reddy, TNB and Udaan are independent of Spectrum, which is why row 34's and row 42's witnesses matter more than the table credits.
- Spectrum's own accuracy was not tested against scholarship. Where the manuscript is faithful to a source that is itself dubious (Fort William's "eastern presidency" and "Sir Charles Eyre as its first president" in 1700; "Amboyna ... which the Dutch had captured from the Portuguese in 1605"; the 1759 battle spelled "Bidara" at PDF 88 against "Bedera" in Krishna Reddy), this review records fidelity, not truth.
- This review did not check the manuscript against the H16 spec, against the chapter HTML, or against the earlier R1 review; those are outside the brief. It did not edit the manuscript, the spec, any HTML, or any existing audit file, and it did not run any git command that changes state.
- Independence is family-level and nominal only, as stated at the head of this file.
- Locator honesty check: this reviewer invented nothing. Every quotation above was copied out of the page dumps produced by pypdf in this session, and every page cited in section 3 was opened by this reviewer.
