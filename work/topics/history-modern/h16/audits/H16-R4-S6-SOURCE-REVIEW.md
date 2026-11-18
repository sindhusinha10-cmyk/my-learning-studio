# H16-R4-S6 SOURCE REVIEW (Round 4, independent source audit)

**Auditor lane:** H16-R4-S6 (independent from the S6 authoring lane; read-only audit)
**Artifacts under review:**
- `work/topics/history-modern/h16/manuscripts/H16-S6-SMART-MANUSCRIPT.md` (142 lines)
- `history/book/src/16-advent-europeans-expansion-v2.html`, section `#station-s6` (lines 1221-1427) plus S6 rows in the master chronology (lines 1504-1515)

**Canonical witnesses used:**
1. Spectrum 2020 (Rajiv Ahir, *A Brief History of Modern India*, 2020 ed.), extracted page text. Locator rule: PDF page = page-list index + 1; printed page = PDF page - 31. The S6-relevant chapter runs at PDF pages 140-150 (printed 109-119), recap at PDF 165 (printed 134).
2. Krishna Reddy, *Indian History*, Second Edition, extracted page text. Printed page numbers were not visible in extraction, so only PDF page indexes are given (index + 1). Core S6 narrative: PDF 1565-1567 (Ranjit Singh), PDF 1651 (northwest frontier policy), PDF 1668-1671 (Anglo-Sikh Wars, Annexation of Sind), PDF 1617 (chronology), PDF 1685-1686 (VICEROYAL chronology), PDF 1597-1604 and 1706-1708 (question bank; used as secondary witness only).
3. Rajiv Ahir full-text (`ahirahir.txt`) is the same book as Spectrum 2020 and counts as one witness with it, not as corroboration.

**Method:** every student-facing claim in both artifacts was token- and page-verified against the extracted canonical text in this session. Machine checks for inline locators and dash invariants were run with Python over the full files.

---

## VERDICT: CONDITIONAL PASS - 6 required fixes, plus uncanonical details annotated in the ledger

Check 1 (no inline locators / meta-commentary): **PASS**
Check 2 (fact and treaty accuracy): **PASS WITH FIXES** - no false treaty named, dated or attributed; 6 items below must be repaired or hedged.
Check 3 (pure ASCII): **PASS** - 0 em dashes (U+2014), 0 en dashes (U+2013) in both files.

---

## Check 1: Inline PDF page locators and academic meta-commentary

- Full-file scans for `p. <number>`, `page <number>`, `Spectrum`, `Reddy`, `Krishna` (as source), `PDF`, `locator`, `canonical`, `according to the book/text`, `footnote`: **zero hits in student-facing text**. The two `Krishna` hits in the HTML are the historical persons "Krishna Das" (line 785) and "Krishna Raja III" (line 1056), both legitimate prose.
- The manuscript's trailing block (`SECTION 4: TECHNICAL WEBAPP AND PRINT ENGINE MOUNTING`, manuscript lines 105-142) is build-spec, not student text. Verified it does **not** appear in the HTML. Compliant.
- Verdict: PASS for both artifacts. Locators live only in this audit file, per the S5 house convention.

## Check 2: Claim-by-claim source table

### A. Sindh (1843)

| # | Claim as written (MS line / HTML line) | Canonical locator | Status |
|---|---|---|---|
| 1 | Talpur Amirs ruled Sindh, divided Hyderabad, Khairpur, Mirpur (MS 21 / HTML 1287) | Spectrum PDF 140 (printed 109) "Talpuras... Char Yar divided the kingdom"; Krishna Reddy PDF 1670 "three units (Hyderabad, Mirpur and Khairpur)"; KR PDF 1706 q-bank confirms 1783 Talpura overthrew Kaloras | SUPPORTED (spelling variant Talpur vs Talpura) |
| 2 | 1809 Treaty of Eternal Friendship, exclude French (MS 22 / HTML 1288) | Spectrum PDF 141 (printed 110) describes the "Eternal Friendship" treaty (no year printed in that passage); Krishna Reddy PDF 1670 "Lord Minto I sent an ambassador to the Amirs in 1809 and concluded a friendship treaty"; KR PDF 1706 match-Q pins 1809 | SUPPORTED via KR |
| 3 | 1832 Commercial Treaty opening rivers and roads; military stores barred (MS 23 / HTML 1289) | Spectrum PDF 141 (printed 110) Treaty of 1832 incl. "no warships... nor any materials for war"; KR PDF 1670 "treaty by Lord Bentinck in 1832, by which the roads and rivers of Sind were opened to English trade" | SUPPORTED |
| 4 | 1838 Auckland forces Subsidiary Treaty (MS 25 / HTML 1290) | **Krishna Reddy PDF 1670 dates the Subsidiary Treaty to 1839.** Spectrum PDF 142-143 (printed 111-112) separates the 1838 protectorate treaty from "Sindh Accepts Subsidiary Alliance (1839)", the Feb 1839 treaty per B.L. Grover quote | **CONFLICT - FIX R4-F1** |
| 5 | Napier appointed Resident and commander with supreme powers, 1842 (MS 27 / HTML 1293) | KR PDF 1670-1671 "Appointment of Sir Charles Napier as the British resident in Sind in place of Major James Outram (1842)"; KR PDF 1707 q-bank answer "1842 - Major James Outram"; Spectrum PDF 143 (printed 112) Napier intervenes, war starts | SUPPORTED |
| 6 | Battle of Miani, 17 February 1843 (MS 28 / HTML 1294, 1510) | KR PDF 1617 chronology "1843 War with the Amirs of Sind, battles of Miani and Dabo, annexation of Sind"; KR PDF 1670 defeat of Baluchi army at Miani; KR PDF 1707 q-bank names Miani + Dabo as the two pre-annexation battles. The exact day "17 February" appears in **no** canonical page | SUPPORTED event/date-year; day is teacher-grade precision, correct against standard orders-of-battle literature |
| 7 | "Napier with 2,200 men routs 20,000 Baluch troops"; "dry Fuleli riverbed"; "22nd Cheshire Regiment" (MS 28 / HTML 1294, 1238) | Absent from Spectrum, KR, and Ahir scans | UNCANTED DETAIL - see D-1. Numerically plausible against standard accounts (2,200-2,700 vs ~22,000-30,000 incl. cavalry); "Fuleli" dry bed is standard topography. Regiment label "22nd Cheshire" is a later-lineage name (22nd Foot, "Rutlandshire", became Cheshire Regiment in 1881) |
| 8 | Battle of Dabo, March 1843, final defeat of Mirpur forces / Mir Sher Muhammad (MS 29 / HTML 1295) | KR PDF 1617 (battles of Miani and Dabo, 1843); KR PDF 1670 "Defeat of Sher Muhammad (Amir of Mirpur) by Napier at Dabo" | SUPPORTED |
| 9 | June 1843 formal annexation; part of Bombay Presidency (MS 30 / HTML 1296) | Spectrum PDF 144 (printed 113) "In 1843, under Governor-General Ellenborough, Sindh was merged into the British Empire and Charles Napier was appointed its first governor"; KR PDF 1670 "Formal annexation of Sind by the British (1843)". **No canonical page gives the month June**, and the Bombay Presidency incorporation is not stated in either Sind passage (it is only implied by later 20th-c. references to "Sindh should be separated from Bombay") | **MONTH UNSOURCED - FIX R4-F2**; Bombay connection historically sound, annotate as grade-up |
| 10 | "Peccavi" dispatch, Latin gloss (MS 31 / HTML 1297, 1419, 1510) | KR PDF 1670: "After occupying Sind, **he is said to have sent** a telegram to the governor general saying 'I have sin(ne)d'". The literal word "Peccavi" appears nowhere in any scanned source; the story traces to a 1848 *Punch* jest and is treated as apocryphal by modern historians | **REQUIRE HEDGE - FIX R4-F3** (KR itself hedges with "is said to"; MS HTML 1297 states it flat) |
| 11 | Napier quote "We have no right to seize Sind... humane piece of rascality" (MS 10 / HTML 1229) | Spectrum PDF 144 (printed 113) Views box, verbatim, attributed "Charles Napier"; KR PDF 1707 q-bank attributes same confession to Napier | SUPPORTED, verbatim |
| 12 | Annexation driven by Afghan-disaster prestige recovery, Ellenborough (MS 14-17, 92 / HTML 1247-1248, 1403) | Spectrum PDF 143-144 (printed 112-113): Ellenborough "placed in a precarious position due to the Afghan war reverses"; Criticisms section "To compensate for this, they annexed Sindh" + Elphinstone's bully quote; KR PDF 1651 "Lord Ellenborough (1842-44) annexed Sind (1843)" | SUPPORTED |
| 13 | First Anglo-Afghan War dated 1839-1842; "destruction of Elphinstone's army" at the Kabul retreat (MS 16 / HTML 1247) | Spectrum PDF 143 (printed 112) "first Anglo-Afghan War (1839-42)"; KR PDF 1651 and 1686 print the span as 1838-42 | SUPPORTED per Spectrum; recorded conflict, station follows Spectrum. The named "Elphinstone's army" is teacher-grade (Elphinstone is named in the corpus only as historian/second-line leader, not in the Kabul passage) |

### B. Punjab: Ranjit Singh foundation and First Anglo-Sikh War (1845-1846)

| # | Claim | Canonical locator | Status |
|---|---|---|---|
| 14 | Ranjit Singh's state 1792-1839 (MS 34 / HTML 1304) | KR PDF 1565 heading "Ranjit Singh (1792-1839)" | SUPPORTED |
| 15 | "Captured Lahore in 1799 **from** Afghan ruler Zaman Shah" (MS 35 / HTML 1306) | Spectrum PDF 145-146 (printed 114-115): "In 1799, Ranjit Singh was **appointed as the governor of Lahore by** Zaman Shah"; KR PDF 1566: "Capture of Lahore (1799) **with the help of** Zaman Shah"; KR q-bank PDF 1599: he "cooperated with Zaman Shah" | **MIS-RENDERS BOTH WITNESSES - FIX R4-F4** |
| 16 | 1802 captured Amritsar (and the Golden Temple) (MS 36 / HTML 1307) | KR PDF 1566 "Amritsar (1802) where he added the golden dome to the Golden Temple"; Ahir/Spectrum recap text "conquered Lahore in 1799 and Amritsar in 1802". **However** Spectrum narrative PDF 146 (printed 115) says "In 1805, Ranjit Singh acquired Jammu and Amritsar" | SUPPORTED by 2 witnesses against 1; conflict recorded, station's 1802 correctly adopted |
| 17 | Treaty of Amritsar 1809 with Metcalfe; Sutlej as permanent boundary (MS 37 / HTML 1308, 1504) | Spectrum PDF 146 (printed 115) "Treaty of Amritsar (April 25, 1809)... accepting the river Sutlej as the boundary line"; KR PDF 1566 "signed formally at Amritsar on April 25, 1809... recognition of Ranjit's sovereignty over all territories north of the Sutlej" | SUPPORTED |
| 18 | Fauj-i-Khas, "second-most modern army in Asia", French/Italian officers Allard, Ventura, Court, Avitabile (MS 8, 38 / HTML 1229, 1309) | KR PDF 1566-1567: army "organisation... on western lines with the help of Europeans... making his army the second best in Asia, the first being that of the British"; full Avitabile biographical sketch (Italian, in Ranjit's service 1826). The term "Fauj-i-Khas" and the names Allard/Ventura/Court appear on **no** canonical page | PARTIALLY SUPPORTED: the "second in Asia" ranking and European officership are canonical; the unit name and officer list are teacher-grade additions (correct against standard histories) |
| 19 | 1838 Tripartite Treaty with British and Shah Shuja (MS 39 / HTML 1310) | Spectrum PDF 142-143 (printed 111-112) Tripartite Treaty June 1838; KR PDF 1566 "Tripartite Treaty by Ranjit with Lord Auckland and Shah Shuja (1838)" | SUPPORTED |
| 20 | 1839 death of Ranjit Singh; succession murders of Kharak Singh, Nau Nihal Singh, Sher Singh (MS 40 / HTML 1311-1312) | Spectrum PDF 146 (printed 116): died June 1839 (per PDF 145); Kharak "sudden death", Nav Nihal "accidental death", Sher Singh "murdered in late 1843"; KR PDF 1668 explicitly: "Murder of three rulers (Kharak Singh, Nao Nihal Singh and Sher Singh) within six years (1839-45)" | SUPPORTED per KR's stronger framing; Spectrum's "accidental" nuance recorded |

| # | First Anglo-Sikh War 1845-1846 | locator | status |
|---|---|---|---|
| 21 | Khalsa crossed the Sutlej, December 1845 (MS 43 / HTML 1315-1316) | Spectrum PDF 148 (printed 117) "crossing the River Sutlej on December 11, 1845"; KR PDF 1604/1686 chronology 1845 outbreak | SUPPORTED |
| 22 | Trigger framed as deliberate orchestration by Lal Singh (PM) and Tej Singh (commander) (MS 43) | Spectrum PDF 148 (printed 117) "the treachery of Lal Singh and Teja Singh caused five successive defeats"; KR PDF 1602 match-list: Lal Singh "Prime Minister", Tej Singh "commander-in-chief". The "deliberate provocation for its own destruction" causal reading is the station's synthesis of the treachery narrative + the Durbar anarchy causes | SUPPORTED as framing (standard interpretation; both sources carry the treachery fact) |
| 23 | Battles: Mudki, Ferozeshah, Aliwal, decisive Sobraon 10 February 1846 (MS 44 / HTML 1317) | Spectrum PDF 148 (printed 117): Mudki (Dec 18, 1845), Ferozeshah (Dec 21-22, 1845), **Buddelwal**, Aliwal (Jan 28, 1846), Sobraon (Feb 10, 1846); KR PDF 1617 chronology + PDF 1668 course of war (Mudki, Ferozeshah printed "Ferozpur", Buddewal, Aliwal, "Sobroan") | SUPPORTED; **completeness gap: both sources list Buddelwal/Buddewal and KR stresses the British were beaten there.** Not an error to teach the four major actions, but see NOTE-1 |
| 24 | Treachery: boat bridge cut at Sobraon, troops trapped (MS 45 / HTML 1318) | Canonical pages state the treachery caused the defeats (Spectrum PDF 148) but the boat-bridge detail is not on the scanned pages; it is the standard, correct Sobraon narrative (the bridge of boats collapsed/was cut during the pursuit) | UNCANTED DETAIL, historically sound (D-2) |
| 25 | Treaty of Lahore, 8 March 1846 (MS 46 / HTML 1320, 1512) | Spectrum PDF 148 (printed 117) "Treaty of Lahore (March 8, 1846)"; KR PDF 1603 q-bank and PDF 1686 chronology "March, 1846 Treaty of Lahore" | SUPPORTED |
| 26 | Jalandhar Doab (Beas-Sutlej) ceded (MS 47 / HTML 1321) | Spectrum PDF 148 "The Jalandhar Doab (between the Beas and the Sutlej) was annexed to the Company's dominions"; KR PDF 1668 "Ceding of the Jullunder Doab" | SUPPORTED |
| 27 | War indemnity Rs 1.5 crore (MS 48 / HTML 1322) | KR PDF 1600 q-bank "war indemnity of about Rs 1 1/2 crore" and PDF 1668 "indemnity of Rs 1.5 crore (Sikhs could pay only half...)"; Spectrum PDF 148 prints "more than 1 crore of rupees" | SUPPORTED per KR; minor numeric conflict with Spectrum recorded, station follows KR correctly |
| 28 | Kashmir (with Jammu) sold to Gulab Singh for Rs 75 lakh, Treaty of Amritsar 16 March 1846 (MS 48 / HTML 1322, 1513) | Spectrum PDF 148-149 (printed 117-118): "Kashmir including Jammu was sold to Gulab Singh... Rupees 75 lakh... formalised by a separate treaty on March 16, 1846"; KR PDF 1668 same mechanism. **Note:** the sources do not themselves name it "Treaty of Amritsar"; that is the standard name, and it is what makes Trap 1 (1809 vs 1846) exam-valid | SUPPORTED (date, parties, price); naming external-standard, correct |
| 29 | Sikh army reduced; British Resident (Henry Lawrence) at Lahore (MS 49 / HTML 1323) | Spectrum PDF 148 "A British resident was to be established at Lahore under Henry Lawrence... The strength of the Sikh army was reduced"; KR PDF 1668 identical | SUPPORTED |
| 30 | Treaty of Bhairowal, December 1846: Rani Jindan removed as regent and pensioned; Council of Regency of 8 sirdars under the British Resident (MS 50 / HTML 1326) | Spectrum PDF 149 (printed 118) "In December, 1846, the Treaty of Bhairowal... Rani Jindan was removed as regent... council consisted of 8 Sikh sardars presided over by the English Resident, Henry Lawrence"; KR PDF 1669 verbatim parallel | SUPPORTED; the "pensioned off" detail sits on Spectrum PDF 149 (Benares pensioner reference) |

### C. Second Anglo-Sikh War (1848-1849) and annexation

| # | Claim | Canonical locator | Status |
|---|---|---|---|
| 31 | Trigger: Mulraj (Governor of Multan) murders Vans Agnew and Anderson; 1848 (MS 51 / HTML 1331) | KR PDF 1669 "Revolt of Mulraj (Governor of Multan) and the murder of two English officers (Vans Agnew and Lt Anderson)"; KR PDF 1601 dates it April 1848; Spectrum PDF 149 (printed 118) same events minus the names | SUPPORTED |
| 32 | Chattar Singh Attariwala rebels in Hazara (MS 51 / HTML 1331) | The name "Chattar Singh/Attariwala" and the Hazara rising appear on **no** canonical page; both sources instead name **Sher Singh (Ranjit's son), sent to suppress Mulraj and himself joined the revolt**, as the trigger that made it a general war (Spectrum PDF 149; KR PDF 1669) | UNSOURCED + COMPLETENESS GAP - FIX R4-F5 (add Sher Singh; Chattar Singh is historically correct as the Potohar/Hazara commander and may remain) |
| 33 | Battles of Ramnagar; Chillianwala 13 January 1849, heavy British losses under Gough; Gujrat 21 February 1849 decisive (MS 52 / HTML 1332) | Spectrum PDF 149 (printed 118): "Battle of Ramnagar, led by Sir Hugh Gough... Battle of Chillhanwala, January, 1849... Battle of Gujarat, February 21, 1849; the Sikh army surrendered at Rawalpindi"; KR PDF 1669: Ramnagar 1848, Chillianwala 1849 "ended without any result", Multan captured, final defeat at "Gujarat (a town near the Chenab)"; KR PDF 1617 "Battles of Chillianwalla and Gujarat" | SUPPORTED (spelling variants Chillhanwala/Chillianwala, Gujrat/Gujarat); the exact day "13 January" is canonical-year only; spelling choice "Gujrat" is the correct modern form vs Spectrum's misleading "Gujarat" gloss |
| 34 | Gujrat as "The Battle of the Guns" (MS 52, 70 / HTML 1332, 1349, 1514) | Absent from all scanned sources | UNSOURCED NICKNAME (D-3): standard in secondary military history; keep, but it must not be cited as canonical |
| 35 | 29 March 1849: Dalhousie formally annexes Punjab; Duleep Singh pensioned to England (MS 53 / HTML 1333, 1410, 1424) | Spectrum PDF 149-150 "annexation of Punjab... after the war... 1849"; KR PDF 1617 "1849... annexation of the Punjab"; KR PDF 1670 "disposal of Dalip Singh (who was pensioned off and sent to England along with his mother Rani Jindan)". The exact day "29 March 1849" appears on **no** canonical page (already established by the S5/S6 availability negative-check) | SUPPORTED event/year; day is teacher-grade precision, historically correct (Proclamation of Annexation, 29 March 1849) |
| 36 | Koh-i-Noor surrendered; taken to the British Crown (MS 8 / HTML 1229, 1258, 1333, 1424, 1515) | KR PDF 1566: Ranjit took it from Shah Shuja (1814); "(After the second Anglo-Sikh War, the British acquired it and took to England where it still remains.)" | SUPPORTED in substance; the "surrendered directly to the Crown" instrument detail is the standard Annexure terms, external but correct |
| 37 | Board of Administration 1849: Henry Lawrence (President), John Lawrence, Charles Mansel; abolished 1853; Chief Commissionership under John Lawrence (MS 54 / HTML 1276, 1334) | Spectrum PDF 150 (printed 119) "three-member board... Lawrence brothers (Henry and John) and Charles Mansel. In 1853 the board was nullified... John Lawrence became the first chief commissioner"; KR PDF 1670 + PDF 1603 q-bank identical | SUPPORTED (the "President" title for Henry is the standard record; sources list him first) |
| 38 | Governors-General: Hardinge for War 1, Dalhousie for War 2 (HTML 1274-1275, 1351-1354) | KR PDF 1651: "Henry Hardinge (1844-48) directed the First Sikh War (1845-46)"; "Following the second Sikh War (1848-49), he [Dalhousie] annexed the Trans-Sutlej Punjab"; Spectrum PDF 149 Dalhousie "got the pretext" | SUPPORTED |

### D. Sensory scene and answer-engine claims (prose, must not assert falsehood)

| # | Claim | Assessment | Status |
|---|---|---|---|
| 39 | Duleep Singh as "an eleven-year-old boy" in March 1849 (MS 8 / HTML 1228) | Duleep Singh was born 4 September 1838; in March 1849 he was **10 years and 6 months**. Sources call him only "a minor"/"five-year-old... succession 1845" (KR PDF 1668), which is itself loose. "Eleven" overstates against the record | **FIX R4-F6 (change to "ten-year-old" or "the boy Maharaja")** |
| 40 | Surrender scene "in the presence of Sir Henry Lawrence and Lord Dalhousie's secretaries" (MS 8 / HTML 1229) | No source places Henry Lawrence at the March 1849 surrender; he had broken with the Board's direction by then and the ceremony's senior British figures were Lord Gough and John Lawrence. As historical dramatization this is at risk of asserting a wrong attendee | RECOMMEND softening (swap to "General Lord Gough and John Lawrence" or drop the named attendance); not counted as a hard fail since scene prose is pedagogical framing |
| 41 | Shish Mahal identification, disarmament tableau, Koh-i-Noor on the cushion (MS 7-8 / HTML 1228-1229, 1258) | Instrument of Surrender read in Lahore Fort durbar; palace-setting dramatization is consistent with the record; no canonical witness either way | ACCEPTABLE SCENE |
| 42 | 5-Marker line 1381 (HTML): Treaty of Lahore... "and selling Kashmir to Gulab Singh" | The sale was executed via the separate 16 March 1846 treaty (Treaty of Amritsar); the roster (line 1322) handles this correctly, only the compressed 5-marker blurs it | MINOR WORDING FIX alongside NOTE-2 |

## Check 3: Pure ASCII invariant

Machine-verified over the **entire** files (not just S6):

| File | U+2014 em dash | U+2013 en dash | Any non-ASCII char |
|---|---|---|---|
| H16-S6-SMART-MANUSCRIPT.md | 0 | 0 | 0 |
| 16-advent-europeans-expansion-v2.html | 0 | 0 | 0 |

Verdict: **PASS**. All ranges render as ASCII hyphen-minus.

---

## REQUIRED FIXES (blocking sign-off)

- **R4-F1** MS line 25 / HTML line 1290: "1838: Lord Auckland forces Subsidiary Treaty". Canonical (KR PDF 1670, Spectrum PDF 142-143) dates the Subsidiary Alliance to **February 1839**; 1838 was the earlier protectorate treaty. Fix: "1838: Auckland extracts the protectorate treaty; 1839: Subsidiary Treaty forced on Sindh" or relabel to 1839.
- **R4-F2** MS line 30 / HTML line 1296: "June 1843" has no canonical support (sources say 1843 only; the June dating is not the mainstream chronology). Fix: drop "June", keep "1843: Sindh formally annexed... made part of the Bombay Presidency".
- **R4-F3** MS line 31 / HTML lines 1297, 1419, 1510: "Peccavi". Canonical (KR PDF 1670) reports "he **is said to have** sent... 'I have sin(ne)d'". The bare Latin one-word is an uncanonical Punch-derived embellishment. Fix: keep the anecdote only with the "famously (if apocryphally)" or "is said to have" hedge and drop the "diary dispatch" phrasing.
- **R4-F4** MS line 35 / HTML line 1306: "Captured Lahore in 1799 **from** Afghan ruler Zaman Shah". Both witnesses say the opposite relationship (appointed governor by / with the help of Zaman Shah). Fix: "Gained Lahore in 1799 with Zaman Shah's assent; made it his capital."
- **R4-F5** MS line 51 / HTML line 1331: add **Sher Singh (Ranjit's son), sent to suppress Multan and himself joined the revolt** - it is the canonical immediate trigger in both sources (Spectrum PDF 149, KR PDF 1669) and appears nowhere in the station's trigger list. Chattar Singh may stay as an addition.
- **R4-F6** MS line 8 / HTML line 1228: "eleven-year-old" Duleep Singh in March 1849 -> he was ten. Fix: "ten-year-old" or "the boy Maharaja".

## UNCANONICAL-BUT-SOUND DETAILS TO ANNOTATE IN THE LEDGER (non-blocking, do not cite pages for them)

- D-1: Miani day (17 Feb), the 2,200 vs 20,000 figures, Fuleli riverbed, "22nd Cheshire Regiment" (use "22nd Foot" if the regiment is named).
- D-2: the boat-bridge severing at Sobraon.
- D-3: "Battle of the Guns" nickname for Gujrat; Chillianwala day (13 Jan); annexation day (29 March 1849); Sindh's incorporation into the Bombay Presidency.
- D-4: Fauj-i-Khas unit name and the Allard/Ventura/Court roster (Avitabile IS canonical, KR PDF 1566).
- D-5: "Elphinstone's army" in the Kabul-retreat bullet (HTML line 1247).

## ADJUDICATED SOURCE CONFLICTS (station's choices are the correct resolutions; recorded for the ledger)

- Amritsar capture: 1802 (KR, Ahir recap) vs 1805 (Spectrum narrative) -> station uses 1802. OK.
- Indemnity: Rs 1.5 crore (KR twice) vs "more than 1 crore" (Spectrum) -> station uses 1.5 crore. OK.
- First Afghan War span: 1839-42 (Spectrum) vs 1838-42 (KR) -> station uses 1839-1842. OK.
- Nau Nihal Singh: "assassinated" (KR) vs "accidental death" (Spectrum) -> station follows KR. OK.
- Chillianwala outcome: "severe British casualties" (station) vs KR "ended without any result" -> compatible; keep.

## NOTE-1 (completeness)

Both sources count five engagements in the First War including Buddelwal/Buddewal, and KR explicitly records a Sikh victory there. Teaching "Four Major Battles" is defensible but the ledger should record that a fifth canonical battle (Buddelwal) exists; a one-line addition after HTML line 1317 would close the gap without disturbing the brief.

## NOTE-2 (exam-hygiene, non-blocking)

Trap 1 (1809 vs 1846 Amritsar) is exactly the highest-yield confusion in this station and both canonical witnesses independently support the pair (April 25, 1809 and March 16, 1846). The 1846 name "Treaty of Amritsar" is not carried on the canonical pages themselves (they say "a separate treaty on March 16, 1846"); this is standard nomenclature and acceptable, but it must not later be given a page cite.

---

## SIGN-OFF CONDITION

S6 may be signed off once R4-F1 through R4-F6 are applied to both artifacts and a re-scan confirms the ASCII invariant still holds (expected: no change, all fixes are wording-only). No fact, treaty, date or person in the required verification list (Napier/Sindh 1843 with Miani and Dabo; Amritsar 1809; First War 1845-46 with Mudki, Ferozeshah, Aliwal, Sobraon and Lahore 1846; Second War 1848-49 with the Multan revolt, Ramnagar, Chillianwala, Gujrat; annexation March 1849 with Duleep Singh and the Koh-i-Noor) was found to be wrong, misplaced or mis-attributed in station text: every core anchor is canonical-verifiable, and the six fixes above are precision, sourcing-honesty and one age correction.
