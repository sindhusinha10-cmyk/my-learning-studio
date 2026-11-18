# H16-R3-S3: independent source-fidelity review of station H16-S3, "Troops for a throne, 1740 to 1763"

Reviewer id: H16-AUD-S3-01. Reports to the CTO. Not the author of this manuscript. The manuscript was not edited by this review; this file is the only output written.

Artifact reviewed: `work/topics/history-modern/h16/manuscripts/S3-troops-for-a-throne.md`
Specification: `work/topics/history-modern/h16/REVISED-STATION-MAP.md`, section 3.1.
Comparison text: `work/topics/history-modern/h16/manuscripts/S2-carnatic-wars.md` (the quarantined draft, 42 rows) and `work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md` (the accepted previous station).

Independence: family-level and nominal only. This reviewer runs PI_MODEL=qwen-3.8-flash on PI_PROVIDER=deepai, a different model family from the authoring lane and the same family as the earlier DeepAI reviewers on this chapter (H16-AUD-S2-01 also ran qwen-3.8-flash). That is a difference of model family from the author, not institutional separation, not a second newsroom, and not a check on the author's judgement beyond the sources themselves. I read the artifact, not the author's intent.

## 1. Method

1. Sources opened, not cited from memory. Pages were extracted with `pypdf 6.15.0`, `PdfReader(...).extract_text()`, page by page and page tagged, from a helper script written to the session temp directory and never into the repo. Files and ranges actually opened: Spectrum 2020 PDF 74 to 83; Spectrum Brief (Rajiv Ahir) PDF 78 to 81; Spectrum Revision Notes PDF 8 to 10; Udaan PDF 6 to 8; Krishna Reddy PDF 1651 to 1654.
2. Corpus-wide negative tests were run over the full text of four files, not only the read ranges: Spectrum 2020 (879 pages), Rajiv Ahir (805), Revision Notes (156), Udaan (104). Strings tested: "Treaty of Pondicherry" and "Godeheu".
3. The claim table was parsed with code, not counted by eye: 53 data rows, row numbers checked for contiguity from 1 to 53, locator presence read from the PDF page cell, status read as the text before the first semicolon in the Status cell.
4. Every direct quotation in the manuscript prose was extracted by regular expression and matched against the concatenated extracted source text after whitespace and curly-quote normalisation. This is how the one non-verbatim quotation in section 4 was found.
5. Every number in the prose before the claim table was extracted and traced to a page. Locator offsets were re-verified from the running heads rather than trusted: Spectrum 2020 PDF 75 prints 44, PDF 76 prints 45, PDF 77 prints 46, PDF 79 prints 48, PDF 80 prints 49, PDF 81 prints 50, PDF 82 prints 51 (offset 31); Rajiv Ahir PDF 79 prints 49 (offset 30); Revision Notes PDF 9 prints "Page 9 of 156"; Udaan PDF 7 prints "3" in the footer; Krishna Reddy shows no printed page number in extracted text, which matches the table's blank column.
6. The quarantined draft was compared to S3 by exact-sentence intersection, not by impression.
7. Invariants checked in Python on the raw bytes of the manuscript.
8. Where a claim concerns what a page omits, the page range tested is stated. Where I did not open a page, the verdict is NOT_CHECKED.

## 2. Measured hash and byte count, and the reporting discrepancy

| Measure | Value | Source of the value |
| --- | --- | --- |
| sha256 | c07375964d2eeffb9b40ccfa4af22890ea943e7dfc767f79a9af55f21a89f8cb | my own hashlib over raw bytes |
| Size on disk, raw bytes | 31,455 | my own measurement; `stat` agrees |
| Size on disk, LF normalised | 31,268 | my measurement with the 187 carriage returns removed |
| Author self-report | 31,455 bytes, 53 rows | correct on both counts |
| CTO brief | 31,268 bytes, 53 rows, hash as above | the hash is correct; the byte figure is the LF normalised length |

The discrepancy runs the other way from what the brief assumed, and the brief should be corrected on the record. The author's numbers are right. The CTO's 31,268 is exactly 31,455 minus 187, and the file contains exactly 187 CRLF line pairs, so the CTO's tool counted LF normalised bytes while the file on disk is CRLF. The file is CRLF throughout; the other four manuscripts in that directory (S2-carnatic-wars, S2-dutch-english-entry, S4-revenue-and-palace) are LF only, so S3 is the odd one out. This is what makes two honest measurements of the same file disagree. It is a hygiene problem, not a fidelity problem, and it is the kind of thing that will keep generating false "the author's numbers do not match" findings.

Independent verification of the rest of the self-report: 53 rows contiguous 1 to 53, pure ASCII, no dashes. The author's self-reported facts in this brief all held. There is no evidence of number inflation in this station's reporting.

## 3. Parsed status distribution against the stated one

My parse, derived in code:

| Status | Stated | Parsed by me | Match |
| --- | --- | --- | --- |
| Rows total | 53 | 53 | yes |
| Rows with locators | 49 | 49 | yes |
| Rows without locators | 4 (rows 50 to 53) | 4 (rows 50 to 53) | yes |
| Stated as supported | 40 | 40 | yes |
| Source conflict | 4 | 4 | yes |
| Partial | 4 | 4 | yes |
| Gloss in the textbook | 1 | 1 | yes |
| Inference | 4 | 4 | yes |

Row contiguity is exact: the parsed row numbers equal `range(1, 54)`. Rows 50 to 53 each carry "none" in the Source column, empty PDF page and printed page cells, and the reason inside the Status cell itself, as stated. Every one of the four names a reason and a derivation set (rows 21 to 45; rows 23, 25 and 37; rows 42 to 46; rows 14, 41, 42, 43, 47 and 49). The four Source conflict rows are 6, 7, 31 and 34. The four Partial rows are 11, 15, 24 and 36. The single Gloss row is 4.

The hand-count trap flagged in the brief did not bite here, because nothing was hand-counted.

## 4. Rows opened, with verdicts

Verdict key: SUPPORTED = the cited page, read by me, states it. PARTIAL = the substance is on the page but the wording, the quotation or the attribution is off. UNSUPPORTED = the page does not state it. WRONG_PAGE = the cited page does not carry the event at all.

| Row | Claim as written (short) | Cited | What the page actually says | Verdict |
| --- | --- | --- | --- | --- |
| 1 | Both came to trade; both had visions of political power | SPEC20 75 | "Though the British and the French came to India for trading purposes, they were ultimately drawn into the politics of India. Both had visions of establishing political power over the region." | SUPPORTED |
| 3 | 1740: Nizam old, fighting Marathas; coast had "no strong ruler to maintain a balance of power" | SPEC20 75 | "Nizam Asaf Jah of Hyderabad was old and fully engaged in battling the Marathas in the western Deccan while his subordinates were speculating upon the consequences of his death. To the south of his kingdom lay the Coromandel coast without any strong ruler to maintain a balance of power." The quoted words are the page's, but the page reads "without any strong ruler", not "no strong ruler" | PARTIAL (quotation not verbatim; see fix 1) |
| 5 | Four files head it "First Carnatic War (1740-48)" | SPEC20 75; Ahir 79; REV 9; Udaan 7 | Heading present at all four: SPEC20 75 "First Carnatic War (1740-48)"; Ahir 79 same string; REV 9 "First Carnatic War (1740-48)"; Udaan 7 "First Carnatic war (1740-48)". Printed pages 44, 49, 9, 3 all verified | SUPPORTED (Udaan lowercases "war"; immaterial, and the table counts it as a heading) |
| 6 | Krishna Reddy dates it 1745 to 1748 | KR 1652 | "CARNATIC WARS / First War (1745-48)" | SUPPORTED |
| 8 | France did not want hostilities extended; Barnet seized ships to provoke | SPEC20 76; KR 1652 | SPEC20 76: "Although France, conscious of its relatively weaker position in India, did not favour an extension of hostilities to India, the English navy under Barnet seized some French ships to provoke France." KR 1652: "Capture of the French ships by the English navy under Barnett (1745)" | SUPPORTED (KR spells it Barnett and dates the seizure 1745; the provocation framing is SPEC20's alone) |
| 11 | The French refused to obey the Nawab | KR 1652 | KR 1652: "Refusal of the French to obey the nawab (Anwarud-din)". SPEC20 76 carries the appeal and no refusal, exactly as the row says | SUPPORTED as Partial; the one-witness caveat is correct and the locator is correct |
| 13 | About 10,000 against around 1,000 | KR 1652 | "the battle between the forces of the nawab (10,000) and the French (around 1,000) at St. Thome" | SUPPORTED |
| 15 | St Thome dated 1746, and the date is not on the battle page | SPEC20 79 | 79: "didn't give Madras to the nawab and even defeated him at St. Thome (1746)". Page 76, which narrates the battle, carries no year for it | SUPPORTED as Partial; the framing is accurate |
| 16 | Aix-la-Chapelle 1748 ended the war, returned Madras, French got North American territories | SPEC20 76; KR 1652 | 76: "The First Carnatic War ended in 1748 when the Treaty of Aix-La Chapelle was signed ... Madras was handed back to the English, and the French, in turn, got their territories in North America." KR 1652 gives the end of hostilities and "restoration of Madras to the English by the French" but does not name the treaty | SUPPORTED (compound row; the naming is SPEC20's, which is the locator given) |
| 18 | Muzaffar Jang, the Nizam's grandson, opposed Nasir Jang | SPEC20 77 | "The accession of Nasir Jang, the son of the Nizam, to the throne of Hyderabad was opposed by Muzaffar Jang, the grandson of the Nawab, who laid claim to the throne saying that the Mughal Emperor had appointed him as the governor of the Carnatic." The page's word is "the Nawab" | PARTIAL (silent substitution of Nizam for Nawab; see fix 4) |
| 20 | Ambur near Vellore, 1749; Anwar-ud-din defeated and killed | SPEC20 77 | "The combined armies of Muzaffar Jang, Chanda Sahib and the French defeated and killed Anwar-ud-din at the Battle of Ambur (near Vellore) in 1749." | SUPPORTED |
| 24 | The page does not call the Orissa coast cession the Northern Sarkars | SPEC20 77 | 77: "Territories near Pondicherry and also some areas on the Orissa coast (including Masulipatnam) were ceded to the French." The string "Sarkar" appears nowhere in the extracted text of any page I opened | SUPPORTED as Partial; the negative is real and the name is correctly withheld |
| 25 | Dupleix first European to interfere in internal politics; army at Hyderabad at the subahdar's expense | SPEC20 79 | 79: "Dupleix was the first European to interfere in the internal politics of the Indian rulers." and "He placed a French army at Hyderabad at the expense of the subahdar." The very next clause on that page is "Dupleix was, in fact, the originator of the practice of subsidiary alliance in India", which S3 does not reproduce | SUPPORTED |
| 26 | Clive then an agent ("factor"); diversionary proposal to Saunders | SPEC20 77 | "Robert Clive, then an agent ('factor') of the English company, put forward the proposal for a diversionary attack on the governor of Madras, Saunders. He suggested a sudden raid on Arcot, the capital of the Carnatic, so as to relieve the pressure on Trichinopoly." | SUPPORTED |
| 27 | August 1751, Arcot taken with 210 men | SPEC20 77 | "Thus, in August 1751, with only a force of 210 men Robert Clive attacked and captured Arcot." | SUPPORTED |
| 28 | 4,000 returned; siege of 53 days, 23 September to 14 November; page gives no year | SPEC20 77 | "Chanda Sahib hastened to his capital, taking a force of 4,000 men from Trichinopoly, but failed to get back the fort even after a siege of 53 days, from September 23 to November 14." No year is attached to the two dates on the page | SUPPORTED; both Arcot figures and the no-year note are exact |
| 29 | Mysore, Tanjore and Morari Rao on the English side; Srirangam surrender June 1752 | SPEC20 77 | "Now Mysore, Tanjore and the Maratha chief, Morari Rao, came to the aid of Trichinopoly, and of Clive and Stringer Lawrence ... General Law of France with Chanda Sahib remained cooped up in the island of Srirangam. They were forced to surrender in June 1752" | SUPPORTED ("came to the aid of" compressed to "joined the English side", fair) |
| 30 | Muhammad Ali executed Chanda Sahib, British not interfering | SPEC20 77 | "when Muhammad Ali executed Chanda Sahib, the British failing to interfere" | SUPPORTED |
| 31 | KR: killed by a general of Tanjore, a British ally, 1752 | KR 1653 | "Capture and execution of Chanda Sahib (he was killed by a general of Tanjore, an ally of the British during the war-1752)" | SUPPORTED |
| 33 | Dupleix recalled 1754 over initial defeat and heavy cost | SPEC20 79 | "Dupleix was recalled in 1754 due to the initial defeat of the French army in the Second Carnatic War and the heavy cost incurred by the company due to Dupleix's political decisions." | SUPPORTED |
| 41 | English inflicted heavy losses on D'Ache's fleet at Masulipatnam | SPEC20 80 | 80: "the English became offensive and inflicted heavy losses on the French fleet under Admiral D'Ache at Masulipatnam." | SUPPORTED (the prose quotation is verbatim) |
| 43 | Wandiwash 22 January 1760; Coote routed Lally; Bussy prisoner | SPEC20 81; KR 1653 | 81: "won by the English on January 22, 1760 at Wandiwash (or Vandavasi) ... General Eyre Coote of the English totally routed the French army under Count Thomas Arthur de Lally and took Bussy as prisoner." KR 1653 corroborates the date, Coote and the defeat | SUPPORTED |
| 46 | Paris 1763 restored factories; political influence gone; confined to enclaves and commerce | SPEC20 81; KR 1653 | 81: "Although the Treaty of Peace of Paris (1763) restored to the French their factories in India, the French political influence disappeared after the war. Thereafter, the French, like their Portuguese and Dutch counterparts in India, confined themselves to their small enclaves and to commerce." KR 1653: "Conclusion of peace and restoration of the settlements to the French (1763)" | SUPPORTED at row level; the prose sentence built on it is not, see fix 2 |
| 47 | Dodwell on Bengal supplies, recruits, grain; Coote's superiority; Lally hemmed in | SPEC20 81 | The whole block quote on 81 matches the manuscript's quotation word for word, and the page supplies the attribution itself: "--H.H. Dodwell (The Cambridge History of India, Vol V)" | SUPPORTED |
| 49 | Causes list: private enterprise vs state concern; superior navy; three places vs one; French short of funds | SPEC20 82 | All four are on 82. The page's list does not stop there: "A major factor in the success of the English in India was the superiority of the commanders in the British camp ... there was only Dupleix on the French side." | PARTIAL (the prose says "Spectrum's own list on PDF page 82 gives" four items when the page gives five; see fix 3) |

Rows not individually tabled above (2, 4, 7, 9, 10, 12, 14, 17, 19, 21, 22, 23, 32, 34, 35, 36, 37, 38, 39, 40, 42, 44, 45, 48) sit on pages I opened in full; none showed a locator error. Two notes from them. Row 40 is SUPPORTED but its compound locator is loose: SPEC20 80 gives the capture of St David and Vizianagaram in 1758, while KR 1653 gives only "the arrival of Count de Lally to retrieve the position of the French in India (1758)", not the two forts. Row 48 is SUPPORTED: 82 reads "natives served in both the armies as sepoys ... irrespective of which side won, there was an inevitability about the fall of India to European invaders. There was a lack of sensitivity to geopolitics of the day as well as a lack of foresight on the part of native rulers", and both quoted fragments in S3 are verbatim.

Verdict counts over the 25 rows tabled: SUPPORTED 22, PARTIAL 3 (rows 3, 18, 49), UNSUPPORTED 0, WRONG_PAGE 0. Across all 49 located rows, no wrong page was found and no locator points at a page that does not carry the event.

Prose findings outside the table, both real:

1. Locator overreach on the 1763 paragraph. S3 writes: "They kept their settlements and their trade and lost the ability to install a claimant and keep him installed (Krishna Reddy PDF page 1653)." KR 1653 records the restoration of the settlements in 1763 and says nothing about their trade and nothing about the ability to install a claimant. That second clause is the station's own inference, and row 52 labels almost exactly this proposition as an inference with no locator. The prose credits to a page what the table correctly refuses to credit to a page. The table is right and the prose contradicts it.
2. The taxonomy section attributes a warning to S2 that S2 does not contain. See section 6.

## 5. The five mandatory hedges

Hedge 1, the first war's span. VERIFIED. The section heading is "1740 to 1748, with the fighting reaching India in 1746" and the prose repeats it: "the war there is 1740 to 1748, with the fighting reaching India in 1746." "1746 to 1748" occurs 3 times in the file, all three inside an explicit negation: "No source read here gives 1746 to 1748 as the span" (prose), row 7 ("No source read gives 1746 to 1748 as the first war's span"), and the non-claim bullet ("It does not give the first war as 1746 to 1748"). No hyphenated "1746-48" span exists anywhere; the only hyphenated spans in the file are the two quoted "First Carnatic War (1740-48)" headings. Krishna Reddy's 1745 to 1748 is recorded in prose, in row 6 and in the non-claim bullet, and is presented as a conflict rather than dropped. Page check: SPEC20 75, Ahir 79, REV 9 and Udaan 7 all print "(1740-48)"; KR 1652 prints "First War (1745-48)". Hedge held.

Hedge 2, the treaty name. VERIFIED. "Treaty of Pondicherry": 0 occurrences in the manuscript. The prose states the position plainly: "That treaty has no name on any page read for this station, and this station will not supply one", plus row 36 and the non-claim bullet. Page check: SPEC20 79 ends at "The English and the French agreed not to interfere in" and 80 opens with the terms and no name; no name appears on 75 to 82. I extended this corpus-wide as a negative test: "Treaty of Pondicherry" occurs 0 times in Spectrum 2020 (all 879 pages), 0 times in Rajiv Ahir (805), 0 times in the Revision Notes (156) and 0 times in Udaan (104). "Godeheu" occurs only at SPEC20 PDF 79 and Ahir PDF 84, and neither names the treaty. The hedge is held and the underlying negative claim is stronger than the station claims. NOT_CHECKED: Krishna Reddy beyond PDF 1651 to 1654, Tamil Nadu Board, NCERT Part 3, Grover and Banerjee-Dube.

Hedge 3, no Lally siege of Madras. VERIFIED. "Lally" appears 8 times: the 1758 capture of St David and Vizianagaram, Coote routing Lally's army at Wandiwash, Lally defending Pondicherry for eight months, two occurrences inside the Dodwell quotation, row 40, row 43 and the non-claim bullet "It does not give a Lally siege of Madras." There is no Lally-Madras event in prose, no such row, and the string "siege of Madras" appears once, inside the denial. Page check: 80 gives St David and Vizianagaram; 81 gives Wandiwash and Pondicherry; no page in range has Lally before Madras.

Hedge 4, no "unfortified" posts. VERIFIED. "unfortified" appears exactly once, in "It does not call the French settlements after 1763 unfortified, and states no ban on fortification; the pages say the French kept their factories." "fortification" appears only inside that same denial. The 1763 material in the prose ("Paris in 1763 restored the French factories", "kept their settlements") is the pages' own wording from 81. Note that the quarantined draft had carried this hedge as row 42 with a locator of "none" and three mentions of the word in prose; S3 reduced it to a single denial, which is the cleaner treatment.

Hedge 5, Dodwell and inevitability. VERIFIED. The Dodwell passage is introduced as "The sharpest statement it prints is a historian's, as judgement, not fact", is quoted in full, and is cited with name, edition and page: "H.H. Dodwell, The Cambridge History of India, Vol V, quoted at Spectrum PDF page 81, printed page 50". Both the name and the edition are on the page itself, so this is not an invented attribution. The quote is word-for-word against PDF 81. The inevitability passage is separately marked: "That is the book's authorial judgement, printed as a reflection and not as a finding of the pages it cites, and this station does not adopt it: a contest whose outcome was inevitable would leave nothing to explain." Row 47 and row 48 both record the labelling in their Status cells, and the non-claim bullet restates it. All five hedges held. None refuted.

## 6. The taxonomy test and the deliberate non-payoff

The taxonomy test WORKS. It is not a mention; it is an exercise the reader is made to do, and the failure is shown rather than asserted. The section sorts six items first, then attempts the seventh:

"Madras in 1746 is a seizure, and the dual-category shape Nagapatam already showed: no Indian ruler is involved. Madras in 1748 is a European treaty returning what the fleet took. The territory near Pondicherry and on the Orissa coast including Masulipatnam, ceded in 1749, is an Indian grant, the oldest route in the chapter, made by a subahdar to a company. Dupleix's appointment south of the Krishna is also an Indian grant, and what it granted was an office, not a district."

"Then sort the client network: two subahdars and a Nawab, installed, protected, and by 1760 partly transferred to the other company. You cannot sort it. Route one did operate in the Carnatic, twice over, and the French lost anyway. What they lost was not a grant: no page read records those cessions revoked, or a ruler taking Masulipatnam back."

"So the taxonomy has three boxes for places and no route that describes a client."

That is exactly what section 3.1(d) of the map required: route one shown operating through the French cessions, and the client network left unclassifiable. The point is made twice more, in the earlier section ("these are grants, made by an Indian ruler in the ordinary way, the paper the previous station taught you to recognise, and what is new is the grantor") and in retrieval question 3, which hands the sort to the learner including "the Nizam's protectorate" and asks "Where does the sort fail?". The route-one content is page-true: PDF 77 records the cessions, PDF 77 records Dupleix's appointment, PDF 79 records the army at the subahdar's expense.

One defect in it, and it is the only one. The section opens: "The previous station left a three-part classification: an Indian grant, a seizure, and a European treaty or dowry, with the warning that the boxes are not always exclusive." S2 contains no such warning. I searched S2 for "exclusive", "not always", "overlap", "two categories": no hits. What S2 actually has is a retrieval question that warns the sort "exposes the blurring of a permission, a capture and a dowry", which is a warning about learner error, not a caveat that the categories themselves are non-exclusive, plus the bare Nagapatam sentence that the Dutch "took it from the Portuguese, not from an Indian ruler". S3 is importing authority for its own move. The move is legitimate; the attribution is not. See fix 5.

Second, a deviation from the map that favours the station: the map's section 3.1(d) says the French acquired "Masulipatnam and the Northern Sarkars" by grant. S3 refuses the name "Northern Sarkars" because PDF 77 says only "some areas on the Orissa coast (including Masulipatnam)", and it says so twice, in row 24 and in the non-claim bullet. I checked the pages: the string "Sarkar" appears nowhere in the pages opened. S3 is right and the map's phrasing is loose. The CTO should note that the map, not the manuscript, is the inaccurate document here, and should either fix section 3.1(d) or expect the same correction downstream.

The non-payoff is RESPECTED, and it is the strongest part of the station. It is a named section, it states the debt in S2's own terms, it explains why the tempting case is not the case, and it names the two things that must not be spent:

"The fourth link was deferred with a stated payout, that a later station would show how a wall was finally used to change what a ruler granted. That station is not this one."

"The payoff requires a company standing inside a grant relationship with a ruler it did not make, and then using force to change what that ruler will grant. The Carnatic offers something else. The French placed an army at Hyderabad at the expense of the subahdar, which looks like leverage; but the subahdar was Muzaffar Jang, whom the French had installed. Pressing a client is not leverage over a grantor: it is managing a dependent, and a dependent's grant is worth whatever his throne is worth."

"So do not fill the gap with the Carnatic. Not Arcot: 210 men took a town and were besieged in it, and the result turned on which claimant could be kept in the field. Not the 1754 treaty either, which renounced interference, the opposite of leverage ... Until then, hold the fourth link unpaid."

The restatement of S2's spine is faithful: S2's own words are "a farman grants a right, the right becomes a factory, the factory becomes a fortified factory, and the garrison becomes leverage" with the deferral "how a wall was finally used to change what a ruler granted", and S3 reproduces both without drift. There is no quiet spending anywhere else in the file: the 1760 change of protectors is explicitly declined as a grant change ("No page read records a new grant to the English for that role, or the Nizam revoking one from the French"), and the only other "cashed" in the file is the separate and permitted cashing of S1's condition four, which is a different debt. The spine is intact and section 3.5's requirement that "S3 is designed so as not to cash the link" is met.

## 7. The quarantined draft, and the boundaries with S2 and S1

Opening third discarded. VERIFIED. The draft opened with a standfirst about permission being "sold back" and a section titled "A European quarrel needs an Indian field". S3 replaces both with a new frame built on S1's permit model. Exact-sentence intersection between the draft and S3 returns 0 shared sentences over 93 draft sentences and 144 S3 sentences, so nothing was copied whole. Draft vocabulary that is gone: "sell permission back" 0, "buyers turned into brokers" 0, "kingmaker" 0. The draft's own title also changed the span to the forbidden "1746 to 1763"; S3's title is "1740 to 1763".

Plassey-versus-Wandiwash turning-point section discarded. VERIFIED, and this is a boundary win rather than a loss. The draft's section 5 "Wandiwash and 1763: which one is the turn" and its rows 34 and 36 (Plassey decisive versus Wandiwash the true turning point, Plassey 23 June 1757 at SPEC20 p.120) are absent: "Plassey" 0 occurrences, "turning point" 0, "Bidara" 0 in S3. That content belongs to S4 by section 3.1(f). The station keeps only the permitted forward arrow: "One arrow runs backwards: Dodwell's supplies came from Bengal (PDF page 81), a province a later station covers."

"subsidiary alliance". VERIFIED ABSENT. 0 occurrences in S3, and 0 for the stem "subsidiary" at all, so it is not hiding in a hyphenated form. The draft used it twice, once in prose and once in row 19. S3 keeps the practice and refuses the name, and says why twice: row 25 ("the policy name that a later module owns is deliberately not used") and the non-claim bullet ("It does not use the policy name for the arrangement Dupleix is credited with originating"). This matters because the name is in the source at PDF 79, so the omission is a deliberate boundary, correctly executed and correctly disclosed.

The Spectrum PDF 76 refusal row was genuinely corrected, not relabelled. The draft's row 9 reads: "The English appealed to Anwar-ud-din and the French refused to obey him | SPEC20 p.76; KR p.1652 | supported", which is wrong as to Spectrum, since page 76 records only the appeal. S3 splits it in two: row 10 for the appeal, cited to SPEC20 76, and row 11 for the refusal, cited to Krishna Reddy 1652 only, with the Status cell and the prose both carrying the asymmetry: "Spectrum records the appeal and not the refusal, so the refusal rests on one witness". I read page 76: the appeal is there, the refusal is not. I read KR 1652: the refusal is there. The correction is real, the new locator is right, and the witness count is stated rather than papered over.

Newly invented numbers, dates or quotations. None found in the deliverable, and the Arcot figures are clean: 210, 4,000, 53 days, 23 September to 14 November are all verbatim on SPEC20 77, and 10,000 against around 1,000 is verbatim on KR 1652, with the page attributions kept distinct rather than blended. The non-claim bullet "It gives no casualty or money figures, and no strengths beyond the 10,000 against 1,000 at St Thome and the 210 against 4,000 at Arcot" is true: the only numerals in the prose are years, page numbers, the four Arcot figures, the two St Thome figures, 53 days, eight months, 22 January, 16 January, and small counts (two companies, three battles, three places, four conditions, three witnesses). All 14 double-quoted strings in the prose were tested against the extracted source text. Thirteen are source quotations: 12 are verbatim and 1 is not (fix 1). The fourteenth is the previous station's title, "Dutch and English entry, factory diplomacy", which matches S2's own heading and was checked there rather than in the PDFs.

Contradictions with S2, and re-teaching. No contradiction found. S3's recap of the previous station is one bridge sentence ("By 1700 the Company in Bengal held a fort, a farman for the trade of a province and a zamindari over three villages, and all of it had been asked for"), which matches S2's own material at 1691, 1696, 1698 and 1700 and is used as a test object, not as a lesson. The taxonomy section refers to "the paper the previous station taught you to recognise" rather than re-explaining farmans. S3 does not touch the cartaz, the charters, the factories or 1613 to 1698. It does not re-teach S1 either: it names S1's four conditions in one sentence and then uses them.

One structural note for the CTO rather than a fix: the draft carried 42 rows and S3 carries 53, which is not padding. The added rows are the conflict, partial and negative rows that the draft folded into prose (rows 6, 7, 15, 24, 31, 34, 36) plus the four inference rows. The table got more honest, not longer.

## 8. Invariants

Printed from Python on the raw file bytes, then repeated:

```
bytes: 31455
sha256: c07375964d2eeffb9b40ccfa4af22890ea943e7dfc767f79a9af55f21a89f8cb
U+2014 (em dash): 0
U+2013 (en dash): 0
bytes above 127 (non-ASCII): 0
```

Pure ASCII, zero em dashes, zero en dashes. The only typographic characters in the sources are curly quotes and the Spectrum bullet glyphs; the manuscript normalises every quotation to ASCII straight quotes, and the verbatim tests above were run after normalising the sources the same way, so the matches are real and not an artefact of the comparison method.

## 9. Verdict

CHANGES_REQUESTED. This is a strong station and close to acceptance. The claim table parses exactly as reported, which no earlier station in this chapter achieved on first report; all five mandatory hedges hold and two of them hold more strongly than the station claims; the taxonomy test does the intellectual work the map asked for; the deferred fourth link is left standing and defended against being spent; the quarantined draft's three known errors are genuinely fixed rather than relabelled; and no locator points at a page that does not carry its event. The fixes below are all small, all local, and four of the six are wording, not facts.

Required fixes, in priority order:

1. Make the PDF 75 quotation verbatim. "the Coromandel coast had \"no strong ruler to maintain a balance of power\"" is not what the page says. The page reads "the Coromandel coast without any strong ruler to maintain a balance of power". Quote "without any strong ruler to maintain a balance of power", or drop the quotation marks and paraphrase. Then align row 3 to whatever is chosen.
2. Strip the Krishna Reddy PDF 1653 attribution from the clause "and lost the ability to install a claimant and keep him installed". Page 1653 restores the settlements; it does not state that loss. Either mark that clause as the station's inference in place, consistent with row 52, or move the citation so it covers only the settlements. As written the prose credits to a page what the table correctly calls an inference, and a later reader will treat the two as inconsistent.
3. Repair the causes list on PDF 82. The prose says "Spectrum's own list on PDF page 82 gives" four items; the page gives five, the fifth being the superiority of the British commanders against only Dupleix on the French side. Either add the fifth or change "gives" to "gives four of the five; the fifth, the contrast in commanders, is not used here because it belongs to a later station's argument". Do not silently trim the source's list while attributing the trimming to the source.
4. Row 18, restore the page's word or mark the resolution. SPEC20 77 says Muzaffar Jang was "the grandson of the Nawab"; S3 prints "the Nizam's grandson". The identification is the usual one, but the page's noun is being replaced without notice. Use "the grandson of the Nawab" with a bracketed gloss that the page means the Nizam, or put the substitution in the row's Status cell.
5. Remove the misattributed warning in the taxonomy section. S2 contains no warning that "the boxes are not always exclusive"; it has a retrieval question about learners blurring a permission, a capture and a dowry. Restate as the station's own caveat, or cite the Nagapatam sentence in S2, which is the actual precedent the next paragraph uses.
6. Tighten row 40's compound locator. The capture of St David and Vizianagaram is at SPEC20 80; KR 1653 supplies Lally's arrival in 1758, not the two forts. Split the row or state which source carries which half, the way rows 11, 16 and 39 already do.

Recommended, not required: normalise the file to LF endings like the other four manuscripts, or have the CTO measure in raw bytes. This discrepancy is a measurement artefact and will keep producing false alarms.

## 10. Limits of this review

I read five source files' worth of pages: Spectrum 2020 PDF 74 to 83, Rajiv Ahir PDF 78 to 81, Revision Notes PDF 8 to 10, Udaan PDF 6 to 8 and Krishna Reddy PDF 1651 to 1654, all as extracted text layer. Every verdict above about what a page says applies to that text layer only, and a text layer can reorder or drop matter. My two corpus-wide negative tests cover Spectrum 2020, Rajiv Ahir, the Revision Notes and Udaan in full; they do not cover Krishna Reddy in full, the Tamil Nadu Board text, NCERT Class 12 Part 3, or the four image-only modern files and the three token-layer scans that this machine cannot search or OCR. Vision 2021 is encrypted. So any claim of the form "no source in the repository says X" is bounded to the four files I swept, and where the manuscript itself makes such a claim I have reported the scope I actually tested. Rows 50 to 53 carry no locator by design, so they cannot be page-checked; I judged them only on whether the prose marks them and whether the derivation holds. I did not audit the teaching quality, the word budget, the retrieval questions as assessment items or the visual plan; those belong to other reviews. Independence is family-level and nominal only, as stated at the head of this file: same repo, same orchestrator, same corpus, same model family as the earlier DeepAI reviewers on this chapter, and I had read the map and the quarantined draft before writing. Nothing in this file was inferred from the author's stated intent; the only self-reports I used are the hash, the byte count and the row count, and all three were re-derived. This review edited no file except its own output.
