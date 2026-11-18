# H16-RV-S2: independent retest of the S2 repair (Dutch and English entry)

Reviewer id: H16-RV-S2-01. Independent retest reviewer. I did not author the manuscript, did not perform the repair, and edited nothing. I report to the CTO.
Independence: family-level and nominal only. I run on a different model family from the authoring and repair lanes, but the SAME family as the original S2 reviewer (H16-AUD-S2-01, qwen-class). Confirmation risk toward my predecessor's framing is real and was one of my explicit targets; every count below is my own tool output, not inherited from the review or the repair log.

## 1. Method, measurements, timestamp

- Artifact: work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md
- sha256 measured by me: 1346424a260241e0bb6ef113501546ac2484d17215e3c40528299e5598514f04. This MATCHES the CTO's stated hash.
- Byte count: 21432 bytes (wc -c).
- Timestamp of run: 2026-11-18T16:42Z to 2026-16:46Z UTC, from date -u in the repo shell.
- Inputs read in full: H16-R2-S2-SOURCE-REVIEW.md, S2-REPAIR-LOG.md, the repaired manuscript.
- Tooling: python string parsing for the table (row-by-row split on pipes, all 47 rows verified to have 6 cells), pypdf 6.15.0 extract_text on my own reads. No OCR, no network, no git state changes (I ran only read-only git status/log/cat-file probes; the manuscript is untracked and the pre-repair blob 4bb81be2 is not in git, so no original was recoverable from version control).
- Pages I opened myself as extracted text, for this retest only: Spectrum 2020 PDF 66, 69, 72, 88; Rajiv Ahir PDF 75; Udaan PDF 11; Krishna Reddy PDF 1444. Everything else is NOT_CHECKED by me and I say so per row.

## 2. Seven-item retest table

| # | Defect (from the review's section 6) | Repair claim | My independent finding | Outcome |
| --- | --- | --- | --- | --- |
| 1 | Row 2 must not credit the territorial power to Spectrum PDF 88 | PDF 66 has all four, PDF 88 three of four | Opened both. PDF 66 verbatim: "empowered to carry on war, to conclude treaties, to take possession of territory and to erect fortresses" (all four). PDF 88 verbatim: "had the powers to wage wars, make treaty and build forts" (three; territorial power absent). The Status cell now states exactly this and the prose quotes only PDF 66 for the four powers. | CLOSED |
| 2 | Row 41 dates rested on PDF 69 alone | Corroborated via Udaan 11 (1662) and Krishna Reddy 1444 (1668, ten pounds) | Opened all three. PDF 69: 1662 dowry and 1668 transfer at ten pounds, both present. PDF 88: substance without either year, and does not name the King of Portugal; the Status cell says exactly that. Udaan PDF 11 timeline: "1662 The British King, Charles II, was given Bombay as dowry ... (Catherine of Braganza)". Krishna Reddy PDF 1444: "acquired Bombay from Charles II on lease at an annual rental of ten pounds in 1668" (extraction shows "often pounds", an OCR join of "of ten pounds"). Verdict on multi-witness: genuinely multi-witness piecewise: 1662 on Spectrum 69 plus Udaan 11, 1668 plus ten pounds on Spectrum 69 plus KR 1444. No second source carries the whole sentence, and the "by the King of Portugal" granule remains single-witness (p69 only), which the Status cell does not misclaim. | CLOSED |
| 3 | Row 42 "single witness" was wrong | Multi-witness now, with the one-book-twice warning recorded | Opened all three locators. Spectrum 2020 PDF 72 prints the Catherine of Braganza line; Rajiv Ahir PDF 75 prints the same line; Udaan PDF 11 names her. The Status cell in row 42 literally contains the warning: "the 2020 edition (PDF 72) and the Ahir edition (PDF 75) are one book twice, so they count as one witness, not as two". True witness count: Udaan plus Spectrum, two independent. "More than one witness" is correct. | CLOSED |
| 4 | Farman gloss excluded the Golden Farman it introduces | Widened "Mughal emperor" to "ruler" in prose and row 47 | Prose now reads "A farman is a written order of a ruler granting or confirming something"; row 47 matches, with the reason recorded. Coverage check against every use in the manuscript: Surat 1613 (Jahangir, ruler), Golconda 1632 (Sultan, ruler), "despite the farmans" (Mughal), 1691 (imperial), 1691 re-entry (fresh farman). All covered. Vagueness check: the gloss still says written order, still sits under a heading that keeps grants short of sovereignty, and row 47 still admits no page read defines the term. It is wider, not mush. | CLOSED |
| 5 | Surat 1613 called a farman on a permission page | Now presents Spectrum "permission" vs Krishna Reddy "farman" | Opened both. Spectrum PDF 69: "granted permission ... to establish a factory at Surat", no farman word. KR PDF 1444: "a farman was issued by Jahangir permitting the English to erect a factory at Surat (1613)". The mechanism sentence now names both sources and both words; that is a disagreement, not a fact. BUT: "Where candidates go wrong" still reads flatly "1613 is a farman permitting a factory", one side of the recorded disagreement stated as fact with no locator, and the repair log admits it deliberately abstained. Two further sub-clauses of the review's item 5 were also dropped without flagging to the reviewer: KR 1445 was never added to the 1698 corroboration, and the prose still says "The Tamil Nadu textbook dates the zamindari purchase to 1690" although TNB 6 never uses the word zamindari. | PARTIALLY_CLOSED |
| 6 | Tally unreachable | "47 rows, 43 with locators, 3 conflicts, 40 supported (7 qualified: 2, 18, 28, 33, 34, 41, 42), 4 locatorless (5, 45, 46, 47)" | See section 3. Components are individually true, but the headline "40 supported" is still not what the Status column says. | STILL_OPEN |
| 7 | "five separate events" should be six | Word corrected | Prose reads "Sutanuti is six separate events inside ten years". The list beneath names six distinct acts: treaty Feb 1690, return Aug 1690, factory 1691, fortification 1696, zamindari 1698, Fort William named 1700. Strings "five events" and "five separate events" occur zero times. | CLOSED |

Counts: CLOSED 5, PARTIALLY_CLOSED 1, STILL_OPEN 1, REGRESSION 0.

## 3. Independent Status-column count and the tally

I parsed the Status column of all 47 rows myself, by cell, not by reading. True distribution:

| Label as literally written | Rows | Count |
| --- | --- | --- |
| "Stated as supported" (some with trailing qualifiers) | incl. 2, 33, 41, 42 | 37 |
| "Source conflict" | 12, 24, 37 | 3 |
| "Partial" | 18, 34 | 2 |
| Gloss-type labels | 28 "Gloss in the textbook"; 47 "Standard usage gloss" | 2 |
| "Inference from claims" | 5, 45, 46 | 3 |
| Total | | 47 |

Rows with an empty PDF-page cell: 4, exactly rows 5, 45, 46, 47. The CTO's count (37/3/3/2/2, 4 locatorless) is CORRECT and matches mine exactly. I checked the CTO's work rather than accepting it.

Is 40 supported reachable under any honest bucketing? Only one: "supported" redefined as "locator-carrying rows that are not conflict rows", which folds rows 18, 34 (labelled Partial) and row 28 (labelled Gloss) into the supported set. That bucketing is defensible in substance (the claims as written are backed by their pages; the two Partials and the Gloss are qualified, not contradicted), but it is a bucketing by the PDF-page column, not the Status column, and the manuscript presents it as "counted mechanically from this table" with the seven qualifier rows "of which" the 40 are made. That phrasing says rows 18, 28 and 34 carry "Stated as supported" with a qualifier. They do not; they carry different labels. It is also inconsistent in kind: row 28 (a gloss) sits in "supported" while row 47 (also a gloss) sits in "inference-or-gloss", distinguished only by locator presence, which the paragraph never states. The fixable core: the review itself proposed "40 supported, 3 conflicts, 4 inference-or-gloss", so the repair implemented its predecessor's number; the predecessor's own section 5 item 9 had already shown the literal count is 37. Verdict: every checkable component of the new sentence is true (47 rows, 43 with locator, 4 without, conflict rows 12/24/37, the seven qualifiers listed match exactly the rows whose labels carry extra clauses), but the headline 40 still misdescribes the Status column and the paragraph still cannot be counted the way it claims. ITEM 6 REMAINS OPEN, in a narrower form than before.

## 4. Repair-induced damage

- Reversibility claim: NOT CONFIRMED, and as stated it fails. I reversed all eight replacements using the repair log's own Before texts (the log's Before strings each match the current file exactly once; my tally-removal and formatting variants were tried) and hashed the reconstruction: 84a6fb27..., not 4bb81be2... The log is internally incomplete for this claim: it does not record the pre-repair text of row 47's Status cell or of the tally paragraph, so no third party can reproduce the claimed byte-for-byte reversal from the log alone. Either the Before column paraphrases or the eight-replacement list is incomplete. The claim may still be true, but it is unverifiable as documented, and its unverifiable form was quoted as proof.
- Prose and teaching sections: intact. The accepted prose passages quoted in the review (the 1612 block, the Bombay framing sentence, retrieval question 3, the candidates-go-wrong bullets, the does-not-claim bullets) all occur verbatim in the repaired file. Every visible delta is inside the table cells or the named sentences. Zero non-ASCII characters of any kind in the file, which is also the dash proof.
- "Five" to "six": correct and minimal; the six-item list was already there.
- New numbers or quotations introduced by the repair: none unsupported. The new cells quote "wage wars, make treaty, build forts" (p88, matches), the Udaan 1662 dowry line (matches), "ten pounds in 1668" (KR 1444, matches), and the Catherine of Braganza line (Spectrum 72, Ahir 75, Udaan 11, all match). I found no new locator I could not open and no opened locator that the cell misdescribed.
- Hedge judgement: the hedging improved precision, not mush. The added clauses are all falsifiable scope notes (which page carries which power, which year, which name), each backed by a page I opened. The station still states firm teaching claims: grants are not sovereignty, 1612 bought nothing, the Dutch left by bargain. The row 47 gloss widening ("emperor" to "ruler") is the only place where generality increased, and it stays anchored by "no page read defines the term".

## 5. Invariants

- U+2014 count: 0. U+2013 count: 0. Both pass.
- Claim table rows: 47 now (my parse). The review verified 47 before repair; the repair log claims 47 before and after; I cannot measure "before" directly (the original file is not in git and not recoverable), so the before-count rests on the review's own row-pipe count.

## 6. Verdict

CHANGES_STILL_REQUIRED.

Items 1, 2, 3, 4, 7 are closed on my own source reads. Item 5 is half done: the mechanism line presents the disagreement, but the candidates-go-wrong line still asserts one side as fact, and two sub-clauses of the same review item (KR 1445 on 1698; "purchase of the three villages" for TNB) were quietly dropped. Item 6, the one the CTO flagged, is still not honest as written: the true Status distribution is 37 supported / 3 conflicts / 2 partial / 2 gloss / 3 inference; the paragraph should say 37 with those sub-buckets named, not 40. Minimum fix for acceptance: rewrite the tally sentence to the label-true distribution, either qualify or locator-attribute the bare "1613 is a farman" sentence, apply or formally waive the two dropped item-5 sub-clauses, and have the repair log record exact before-texts so reversibility is reproducible.

## 7. Limits

- I opened 8 pages personally. Rows 1, 3 to 27, 29 to 39, 43, 44, and 46 locators were NOT re-opened by me; their integrity rests on the original review's 43-of-43 reads, which I had no means to independently repeat in this pass and no specific reason to doubt. TNB 6 was NOT_CHECKED by me in this retest.
- The reversibility test used the log's Before texts as given; if a Before text paraphrases, my hash mismatch proves only non-reproducibility, not that other prose was touched. Visible evidence (verbatim matches of all review-quoted prose) points the other way.
- Same model family as the original S2 reviewer: independence is family-level and nominal. I mitigated by re-deriving the Status count, the locator reads and the reversal hash from files and PDFs, and I did break with my predecessor on one point (item 5's completion) while confirming her on the count she disputed.
- I judged source fidelity only where the brief asked. No syllabus-spec check, no HTML check, no comparison against scholarship beyond the cited pages, no verification of the author's session-history claim that every page was self-opened.
- The manuscript, review, repair log and all PDFs were left unmodified; I wrote exactly this one file.
