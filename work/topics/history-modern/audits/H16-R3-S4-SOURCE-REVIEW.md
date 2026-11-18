# H16-R3-S4: Independent source-fidelity review of S4-revenue-and-palace.md

Reviewer: H16-AUD-S4-02. Independent of authoring (different task family; same model family as the earlier DeepAI reviewers, so independence is family-level nominal, as declared). No file other than this report was written; the manuscript was not edited.

## 1. Method and measured hash

- REPO ROOT: C:/Users/AkshatSinha/Documents/avd/mppsc avd. No branch, remote, or history operation of any kind.
- Artifact: work/topics/history-modern/h16/manuscripts/S4-revenue-and-palace.md.
- My measurement (certutil SHA256, cross-checked with hashlib): sha256 6b8ab09e2841df7ef508ce8f26e820f1c4787578e89a76e23f026dc6188e1de3, 33,073 bytes. Both match the CTO's figures exactly.
- Table parsed in code (regex on rows of the form "| n |", Status from the last cell, PDF locator from the fourth). No hand counting.
- Sources opened by me, as extracted text with pypdf, this session, nothing carried from another agent: Spectrum 2020 PDF pages 35, 70, 71, 72, 117, 118, 119, 120, 121, 122, 123, 124, 170; Rajiv Ahir PDF page 125; Krishna Reddy PDF pages 1653, 1654, 1655, 1656. Every page cited by a sampled row was opened in full. No OCR, no rendering; all pages yielded text.
- Offsets re-verified from running heads in my own extractions: Spectrum 2020 printed = PDF minus 31 (p117 head 86, p119 head 88, p123 head 92, p170 head 139, p35 head 4, p71 head 40). Rajiv Ahir printed = PDF minus 30 (p125 head 95). Krishna Reddy printed numbers not visible in extraction, consistent with the table leaving them blank.
- Word counting in code under three definitions (section 7).
- Invariants of this report: zero U+2014, zero U+2013, pure ASCII. Measured on the manuscript too: U+2014 count 0, U+2013 count 0, non-ASCII characters 0. Pass.

## 2. Parsed counts against stated counts

Parsed distribution over 54 rows:

| Status | Parsed | Stated | Match |
| --- | --- | --- | --- |
| Stated as supported (including qualified forms) | 45 | 45 | yes |
| Inference | 4 | 4 (rows 9, 51, 53, 54) | yes, same rows |
| Partial | 3 | 3 (rows 8, 14, 16) | yes |
| Gloss in the textbook | 1 | 1 (row 10) | yes |
| Source conflict | 1 | 1 (row 38) | yes |

Row count parsed 54, matches. Every row carries a non-empty PDF locator, matches the author's statement. The 45 "Stated as supported" rows decompose into 33 bare and 12 with post-semicolon qualifiers; the qualifiers are honest disclosures (single witness, edition identity, correction provenance), not status inflation.

## 3. Row-by-row verdicts for every row whose page I opened

I opened every page cited by the mandatory sample and most others, so all 54 rows below have verdicts from my own extraction. Mandatory sample of 20 rows marked [S], split as instructed: Bengal background 6, Plassey to Buxar 6, Allahabad and Diwani 4, Dual System or famine 4.

| Row | Cited page(s) | What the page says (my extraction) | Verdict |
| --- | --- | --- | --- |
| 1 [S] | SPEC20 117 | "Bengal, the richest province of the Mughal Empire ... its Nawab had authority over the region constituting present day states of Bihar and Odisha" | SUPPORTED |
| 2 [S] | SPEC20 70 | Shah Shuja 1651, annual Rs 3,000, "in lieu of all duties" | SUPPORTED |
| 3 | SPEC20 71 | farman of February 10 1691, "continue contentedly their trade in Bengal" on Rs 3,000 | SUPPORTED |
| 4 [S] | SPEC20 71 | 1698 permission to buy zamindari of Sutanuti, Gobindapur, Kalikata for Rs 1,200 | SUPPORTED |
| 5 [S] | SPEC20 71 | fortified 1696, pretext Sobha Singh rebellion; named Fort William 1700, seat of eastern presidency, Sir Charles Eyre | SUPPORTED |
| 6 [S] | SPEC20 71, 72 | Bengal terms (duties except Rs 3,000, dastaks, rent more land) all on p71; the date 1717 itself appears in the chronology on p72, which is why both pages are cited | SUPPORTED |
| 7 [S] | SPEC20 118; RAJIV 125 | "obtaining a permission from the nawab to dig a ditch and throw up an entrenchment around their settlement of Fort William" during the Maratha incursions; identical text in both editions; table correctly counts it as one witness | SUPPORTED |
| 8 [S] | SPEC20 119; KR 1653 | SPEC20: "The English fortified Calcutta without the nawab's permission" as Siraj's grievance; KR: "The fortification of Calcutta by the British against the Nawab's orders" as a cause of Plassey. Framing differs, no conflict; Partial is the right label | SUPPORTED as Partial |
| 9 | SPEC20 118, 119 | Pages do record the licensed ditch (118) and the later unlicensed fortification (119) without dating either precisely; the Inference label and the prose both stay inside that | Inference properly marked |
| 10 | SPEC20 122 | "dastak or trade permit (a permit which exempted the goods specified from payment of duties)" | SUPPORTED as textbook gloss |
| 11 | SPEC20 122 | servants claimed privileges for private trade; sold dastaks for a commission; "used coercive methods to get goods at cheaper rates, which was against the spirit of the duty-free trade" | SUPPORTED |
| 12 | SPEC20 118 | "he died in April 1756 and was succeeded by his grandson, Siraj-ud-daula" | SUPPORTED |
| 13 | SPEC20 118, 119 | rival cousin Nawab of Purnea; hostile aunt Ghasiti Begum; p118 "a rebellious commander of the army, Mir Jafar"; p119 Siraj "dismissed Mir Jafar, appointing Mir Madan in his place"; court group Jagat Seth, Omichand, Rai Ballabh, Rai Durlabh. Prose omits Rai Ballabh; omission, not error | SUPPORTED |
| 14 | SPEC20 118; RAJIV 125 | "rebellious commander" in both editions; string "Bakshi" absent from all nine source pages I extracted, so "no source read attaches" is accurate and the absence caveat is honest | SUPPORTED as Partial |
| 15 | SPEC20 119 | "when Siraj attacked and seized the English fort at Calcutta" | SUPPORTED |
| 16 [S] | SPEC20 35, 119 | p35: "lost during the sack of Calcutta in 1756", year only; p119 gives the event with no month, and no month-name appears anywhere on p119. Content fully verified. But p35 is the archives section, not a chronology; the prose calls it "its chronology", a mischaracterisation of the page (see fix 4) | SUPPORTED as Partial, with prose note |
| 17 | SPEC20 119 | Black Hole recorded (146 imprisoned, 123 suffocated) "However, historians either do not believe this story, or say that the number of victims must have been much smaller"; prose uses no death number | SUPPORTED |
| 18 | SPEC20 119 | "arrival of a strong force under the command of Robert Clive at Calcutta from Madras" | SUPPORTED |
| 19 | KR 1653 | "the capture of Chandranagore by Clive and Watson (1757)"; single witness, and the table honestly flags the page sits one before the map's KR range | SUPPORTED |
| 20 [S] | SPEC20 119, 120 | "secret alliance with the traitors of the nawab - Mir Jafar, Rai Durlabh, Jagat Seth (an influential banker of Bengal) and Omichand. Under the deal, Mir Jafar was to be made the nawab who in turn would reward the Company" | SUPPORTED |
| 21 [S] | SPEC20 120; KR 1654 | "Battle of Plassey (June 23, 1757) was decided before the battle was even fought"; KR "On June 23, 1757 it was the scene of a battle" | SUPPORTED |
| 22 | KR 1654 | "Only two generals, Mir Madan and Mohan Lal fought, while the other three - Mir Jafar, Yar Lutuf Khan and Rai Durlabh - ... stood aside as mere spectators" | SUPPORTED |
| 23 [S] | SPEC20 120 | "Siraj-ud-daula was captured and murdered by the order of Mir Jafar's son, Miran"; the word execution appears nowhere on the page | SUPPORTED |
| 24 | SPEC20 120 | "He gave large sums of money plus the zamindari of 24 parganas to the English" | SUPPORTED |
| 25 | SPEC20 120 | "The sovereignty of the English over Calcutta was recognised, and the English posted a Resident at the nawab's court" | SUPPORTED |
| 26 | SPEC20 120 | "no apparent change in the form of government, though the supreme control of affairs passed to Clive, on whose support the new nawab ... was entirely dependent" | SUPPORTED |
| 27 [S] | SPEC20 121 | 1760 treaty items (i) to (vi): Burdwan, Midnapur, Chittagong ceded; half the Sylhet chunam trade; outstanding dues; Rs 5 lakh for southern India war; enemies/friends; no tenant settlement across boundaries | SUPPORTED |
| 28 | SPEC20 121 | "Under the pressure of the Company, Mir Jafar decided to resign in favour of Mir Kasim. A pension of Rs 1,500 per annum" | SUPPORTED |
| 29 [S] | SPEC20 121 | "ablest nawab among the successors of Alivardi Khan"; capital to Munger, "safe distance from the Company at Calcutta"; reorganised bureaucracy; remodelled army. My grep of p121 for gun, ordnance, factory: zero hits | SUPPORTED |
| 30 [S] | SPEC20 122; KR 1654 | "Mir Kasim decided to abolish the duties altogether, but the British protested ... insisted upon having preferential treatment"; KR cause: "abolition of all duties on internal trade by the nawab" | SUPPORTED |
| 31 [S] | SPEC20 122 | "outbreak of wars ... in 1763. The English gained successive victories at Katwah, Murshidabad, Giria, Sooty and Munger. Mir Kasim fled to Awadh ... confederacy with ... Shuja-ud-daulah, and the Mughal Emperor, Shah Alam II" | SUPPORTED |
| 32 | SPEC20 122; KR 1655 | SPEC20 "Mir Jafar, who was made Nawab in 1763"; KR "reinstatement of Mir Jafar (1763)" | SUPPORTED |
| 33 | SPEC20 122, 123 | "agreed to hand over the districts of Midnapore, Burdwan and Chittagong ... for the maintenance of their army. The English were also permitted duty-free trade in Bengal, except for a duty of two per cent on salt" | SUPPORTED |
| 34 [S] | SPEC20 122; KR 1655 | "under Major Hector Munro at Buxar on October 22, 1764" against Mir Kasim/Qasim, Shuja-ud-daula, Shah Alam II in both | SUPPORTED |
| 35 [S] | SPEC20 122 | "The importance of this battle lay in the fact that not only the Nawab of Bengal but also the Mughal Emperor of India was defeated by the English" | SUPPORTED |
| 36 | KR 1655 | "Lack of coordination among the three disparate allies, each with a different axe to grind, was responsible for their decisive defeat" | SUPPORTED |
| 37 | KR 1655 | "Made the British the de facto rulers of Bengal, Bihar and Orissa ... Made the nawab of Awadh a dependent ... and the Mughal emperor its pensioner" | SUPPORTED |
| 38 [S] | SPEC20 123; KR 1656 | SPEC20 "two important treaties at Allahabad in August 1765"; KR "A tripartite treaty ... on August 16, 1765". Genuinely different accounts; the prose refuses to reconcile them. Correct label | SUPPORTED as conflict |
| 39 [S] | SPEC20 123; KR 1656 | surrender Allahabad and Kara to the Emperor; Rs 50 lakh indemnity; Balwant Singh in possession (KR: Benaras, Ghazipur and other districts) | SUPPORTED |
| 40 | KR 1656 | "Shuja was to maintain, at his expense, an English garrison and also to grant trading privileges to the Company throughout his dominion" | SUPPORTED |
| 41 | SPEC20 124 (sentence starts 123) | "Clive did not want to annex Awadh because it would have placed the Company under an obligation to protect an extensive land frontier from the Afghan and the Maratha invasions. The treaty made the Nawab a firm friend ... and turned Awadh into a buffer state" | SUPPORTED |
| 42 [S] | SPEC20 123 | reside at Allahabad under Company protection; farman granting diwani of Bengal, Bihar and Orissa "in lieu of an annual payment of Rs 26 lakh"; "a provision of Rs 53 lakh to the Company in return for nizamat functions (military defence, police, and administration of justice)". Note: the page does not name who pays the 53 lakh; see fix 3 | SUPPORTED |
| 43 | KR 1656 | "Four days before the conclusion of the treaty, the Mughal emperor ... had conferred upon the Company the diwani rights ... In return, he was to receive from the revenues of Bengal an annual grant of Rs 26 lakh but revert his royal jagir to the Company" | SUPPORTED |
| 44 [S] | SPEC20 124 | "It made the emperor a useful 'rubber stamp' of the Company. Besides, the emperor's farman legalised the political gains of the Company in Bengal" | SUPPORTED |
| 45 | SPEC20 124 | "both the diwani ... and nizamat ... came under the control of the Company. The Company exercised diwani rights as the diwan and the nizamat rights through its right to nominate the deputy subahdar. The Company acquired the diwani functions from the emperor and nizamat functions from the subahdar of Bengal" | SUPPORTED |
| 46 | SPEC20 124 | "two deputy diwans, Mohammad Reza Khan for Bengal and Raja Sitab Roy for Bihar. Mohammad Reza Khan also acted as deputy nazim or deputy subahdar" | SUPPORTED |
| 47 | SPEC20 124 | "left the appearance of authority to the puppet Indian ruler, while keeping the sovereign power in the hands of the Company. The nawab ... depended both for funds and forces upon the Company" | SUPPORTED |
| 48 | KR 1655 | treaty of February 20, 1765 with Najm-ud-daula: "administration to be left in the hands of a deputy subahdar who would be nominated by the British and who could not be dismissed by the nawab without their consent; major part of the army of the nawab to be disbanded" | SUPPORTED |
| 49 | SPEC20 124 | "The dual system led to an administrative breakdown and proved disastrous for the people of Bengal. Neither the Company nor the Nawab cared for administration and public welfare" | SUPPORTED |
| 50 [S] | SPEC20 170 | "The disastrous famine of 1770 and the harsh economic order of the British compelled a group of sanyasis in Eastern India to fight the British yoke"; label "Great Bengal Famine" absent; the page does not mention the dual system or the diwani (grep zero hits) | SUPPORTED |
| 51 | SPEC20 124, 170 | Both silences verified in my own greps: p124 has no famine, p170 has no dual/diwani. The Inference label states the reasoning and the prose gives sequence only | Inference properly marked |
| 52 | SPEC20 124; KR 1656 | "Warren Hastings did away with the dual system in 1772"; KR "He abolished the Dual Government, pensioned off the nawab, took over the direct charge of administering Bengal" | SUPPORTED |
| 53 | SPEC20 117, 123 | Each half on its own page (authority over Bihar and Odisha; diwani of Bengal, Bihar and Orissa); identity of scopes marked as the author's reading | Inference properly marked |
| 54 | SPEC20 120, 121, 123 | The grants exist on those pages; the comparison and the "no provincial revenue title before 1765" claim is the station's argument, labelled so | Inference properly marked |

Sampled verdict counts, 20 [S] rows: 20 SUPPORTED, 0 WRONG_PAGE, 0 UNSUPPORTED. Full-open coverage: 54 of 54 rows checked against pages I opened; the only content-level findings are three prose sentences listed in section 8, none of which is a wrong page or an unsupported claim in the table itself.

## 4. Correction and prohibition checklist

Correction C1, nizamat. VERIFIED. SPEC20 p124 says both diwani and nizamat came under Company control and the nizamat was exercised through a nominated deputy subahdar; Reza Khan held deputy diwan and deputy nazim/subahdar at once (p124, quoted above). The prose shows it through the name, not the assertion: "One man held the Company's revenue deputyship and the Nawab's administration deputyship at once. There is no puppet Nawab holding the nizamat; there is a Company nominee holding both." KR p1655 adds the February 20, 1765 ordering. Matches SPEC-VERIFICATION C1 wording. PASS.
Correction C2, Awadh garrison. VERIFIED. KR p1656: "Shuja was to maintain, at his expense, an English garrison". Prose: "The garrison was paid for by Awadh, not by the Company, and it was a clause in a treaty with a defeated ruler rather than a policy." PASS.

- No month for the 1756 sack: PASS. Prose states no month; p35 and p119 give year only; no month-name on p119 in my grep. Caveat: "within twelve months" in the payoff implies an interval the year-only dating cannot bound; see fix 1.
- No Bakshi for Mir Jafar: PASS, and the CTO's reading is correct. "Bakshi" occurs exactly twice, row 14 ("no source read attaches the title Bakshi to him") and the exclusion list ("No Bakshi title for Mir Jafar"). Both are denials; no bare use anywhere. "Bakshi" is absent from all source pages I extracted.
- No execution of Siraj: PASS. Prose: "Siraj was captured and murdered by the order of Mir Jafar's son Miran", matching p120; "execution"/"executed" appear only inside the qualifier "the source does not use the word execution" and the denial "Siraj was not executed".
- No ordnance works at Munger: PASS. All three "gun"/"ordnance" occurrences are explicit denials; p121 contains neither word (grep zero).
- No Great Bengal Famine label: PASS, CTO reading confirmed. Exactly two occurrences, row 50 ("gives no such label as Great Bengal Famine") and the exclusion list ("Not the label Great Bengal Famine"). Both denials, no bare use.
- No causal claim tying the Dual System to the 1770 famine: PASS. Prose states sequence, then: "the page describing the dual system does not mention a famine, and the page recording the famine does not mention the dual system. Whether the first produced the second is a question a candidate should see, and not be able to answer from this evidence." Both silences independently verified by me.
- No quarantined-legacy figures: PASS. "1.77", "crore", "40,000", "ten million", "one-third": zero occurrences. The only casualty/army figures in the file are inside source pages I extracted, none carried into the prose.
- No drain thesis or revenue quantification: PASS. "drain" occurs once, inside the denial. All Rs figures in prose (3,000; 1,200; 5 lakh; 1,500; 50 lakh; 26 lakh; 53 lakh) are on cited pages; none is an invented total.

## 5. The payoff verdict

The promise from S2: "you will be able to answer the learner question in full ... how a wall was finally used to change what a ruler granted. Until then, hold the fourth link as a stated intention, and do not fill the gap with Hooghly or with 1698, since neither is an example of it."

Step 1. SHOWN. The failed case is re-quoted from S2's own pages: Hooghly sacked October 1686, expulsion to the river mouth, return only by treaty February 1690 and farman February 1691 on the same Rs 3,000 (pp 70, 71, all verified by me). The 1756 admission is genuinely in the text: "The successful case is 1756, and it must be stated with the same honesty. The wall did not save Calcutta: Siraj attacked and seized the fort (PDF page 119)." The argument then rests not on impregnability but on what followed, and the load-bearing sentence is: "In 1686 the problem was solved by a ruler's permission; in 1757 by the Company's army, with the permission coming afterwards from its own nominee." Does the admission damage it? No, it strengthens it. Without the admission the section would assert something p119 flatly contradicts, and one refutable overclaim would poison the rest; with it, the claim is exactly what the sources carry (fort seized, fort retaken from outside, Nawab replaced inside a year, Chandernagore taken, no three-year wait for permission), and the 1698 contrast lands: "Revenue without a wall is 1698; revenue with a wall is 1756." One residual wrinkle: the step's title "the wall survives the test it was built for" sits awkwardly against a fort that fell; the section redefines survival as the Company still being in Bengal, which the map's own step-1 wording ("the reason the Company is still in Bengal after 1756 rather than expelled as it was at Hooghly") authorises. Acceptable.
Step 2. SHOWN, not asserted. Three grants of one office: 1757 (pp 119-120 pact and installation), 1760 ("Under the pressure of the Company, Mir Jafar decided to resign", p121, with the six-clause price list), 1763 ("made Nawab in 1763", p122; KR p1655 "reinstatement"). The mechanism sentence: "a garrison that can remove a Nawab decides which Nawab signs the next grant", plus the escalation test ("each grant contains more than the last") and the February 1765 clause from KR p1655 where the Nawab's administration itself passes to a British-nominated deputy. The 1763 Company agency is stated passively by the sources; the KR governor-note placement under Vansittart carries it. Adequate.
Step 3. SHOWN. "At Plassey the army had removed a grantor; at Buxar it removed the man above the grantor, who was the only person who could grant a revenue title. In 1765 that man issued a farman granting the diwani of Bengal, Bihar and Orissa in lieu of Rs 26 lakh a year (PDF page 123), and the farman legalised the Company's political gains in Bengal (PDF page 124)." Every element on the cited pages as quoted in section 3.
S2's vocabulary and negatives: used throughout ("the fourth link, paid", "the garrison becomes leverage", the four-link spine quoted in order, route one and route three, both exclusions Hooghly 1686 and the 1698 zamindari as contrasts). S2's learner question is quoted (with minor paraphrase, not verbatim) and answered in its own terms: "The Company never fought a war of conquest in Bengal ... What changed was the ruler's freedom to refuse."
VERDICT: the promise is redeemed. A learner who finished S2 is no longer waiting; the three steps of 3.5 are each delivered from locators I have personally opened.

## 6. S2 contradictions and repeats

No contradiction found: the 1651/1691 Rs 3,000, the 1696 pretext, the 1698 Rs 1,200 zamindari, the 1700 naming, the October 1686 sacking and the 1690/1691 return all match S2 and the pages. The four-document opening and the step-1 Hooghly recap repeat S2's facts in compressed form; this is the recap the map's step-1 design requires (the wall's licence dates are the contrast term), and it carries S2's locators rather than re-teaching S1's 1717 instrument. One internal inconsistency: the exclusion list promises "It does not re-teach ... the dastak", yet the grievance section teaches the dastak gloss and its misuse from p122. The map assigns that material to S4 (3.2b "the 1717 farman and its dastak as the standing grievance"), so the prose is right and the exclusion line is overbroad. See fix 4.

## 7. Overage judgement

The manuscript itself does not print 3,686 anywhere; the figure is recorded in CTO-TASK-REGISTRY.md section S4. My counts: tokens excluding the claim-table rows = 3,686 exactly, so the registry figure reproduces under "everything except the table", which includes headings, the table preamble, the exclusion list and the six retrieval questions. The narrative prose alone, which is what a 3,500 bound should mean, is about 2,990 words. Judged on the registry's own number, the 5 per cent overage is sourced content, not padding: it sits in the three-step payoff, the Reza Khan demonstration, and the C2 clause, all mandated by the map (3.5, corrections C1 and C2). No filler paragraph found; the only candidates for trimming (the interpretation of the payment "directions" and of Mir Kasim's duty logic) are marked in the prose as argument. No fix required.

## 8. Overall verdict: CHANGES_REQUESTED

The claim table is accurate, honestly labelled, and survives page-level audit; the chapter's central promise is redeemed. The fixes are small and surgical; none touches a sourced fact.

1. "within twelve months the Company had defeated the Nawab and replaced him": the sack is year-only by the station's own prohibition, so if the sack fell in, say, January or February 1756 the interval exceeds twelve months and the bound is unverifiable from repo sources. Write "the following year" or mark the interval as arithmetic. This is the only near-invented quantification found.
2. "waited three and a half years for a treaty and a farman": October 1686 to February 1690 is nearer three and a third years. Write "more than three years".
3. "the Emperor pays the Company Rs 53 lakh for the nizamat functions": p123 says "a provision of Rs 53 lakh to the Company in return for nizamat functions ... of the said provinces" and does not name the payer. Hedge to "a provision of Rs 53 lakh to the Company" or mark the payer as the station's reading.
4. Two accuracy-of-description edits: the prose calls SPEC20 p35 "its chronology" when p35 is the archives section (the year-only fact stands); and the exclusion list line should be narrowed so it does not disclaim the dastak grievance the map assigns to S4.

## 9. Limits

- Locator-honesty about the author's session is unobservable; I verified that the pages say what the table says they say, not that the author opened them.
- No OCR or rendering; text-layer extraction only. All 25 pages needed yielded text, so no row is NOT_CHECKED in this review.
- Rajiv Ahir was checked at PDF 125 only, the page the table cites; the 1717-farman text and the Black Hole passage were not checked in the Ahir edition.
- The quarantined legacy HTML was not opened; prohibitions were enforced by absence of its signature figures from the manuscript.
- Family-level independence only; a same-family reviewer can share the author's blind spots. The prose-level fixes above were found at that limit; nothing here guarantees a teaching-quality review, which is a separate role.
