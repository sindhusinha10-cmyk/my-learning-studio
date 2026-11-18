# SPEC-VERIFICATION: H16-S2 to H16-S6

**Role:** H16-SA-VER-01, source-verification sub-agent (research lane)
**Artifact under test:** `history/speckit/SPEC-HIS-H16-advent-europeans.md`, stations H16-S2 to H16-S6 only
**Repo:** `C:/Users/AkshatSinha/Documents/avd/mppsc avd`
**Scope statement:** this file verifies spec assertions. It does not review, edit or endorse any draft HTML, and it makes no claim about H16-S1.

**Page convention.** Every locator in this file is a **PDF page index** of the named file, counted from 1. These are not printed page numbers. Where a printed number was visible in the extracted page text, the offset is stated in the locator table and in section 7. Unqualified page numbers from another agent's summary must not be merged with these.

**Locator codes used below**

| Code | File | Page convention and offset evidence |
| --- | --- | --- |
| SPEC20 | `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` | PDF page. Printed page = PDF page minus 31. Verified on PDF p.75 header "44", p.123 header "92", p.138 header "107". |
| AHI | `history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` | PDF page. Printed page = PDF page minus 30. Verified on PDF p.79 header "49", p.125 header "95", p.146 header "116". |
| REV | `history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` | PDF page. Pagination stub reads "Page N of 156"; printed page not otherwise confirmed. |
| SHORT | `history/resource/modern/Spectrum_Short_Notes.pdf` | PDF page. Printed page not confirmed. |
| TN | `history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf` | PDF page. Each PDF page is a two-page scan; footers read e.g. "39-40" on PDF p.26. Printed page not reliably confirmable. |
| UDAAN | `history/resource/modern/Udaan_Modern_History_2021.pdf` | PDF page. Printed page not confirmed. |
| NCERT | `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` | PDF page. Printed page not confirmed. |
| KR | `history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf` | PDF page. Printed page not visible in extracted text. |
| DECK | `history/resource/modern/6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` | Slide page, read **visually as an image**. This file has no text layer. Only pages 2, 6 and 8 were read. |

---

## 1. Source availability: what actually exists

### 1.1 `history/resource/modern/` (25 PDFs, 190.5 MB decimal / 181.7 MiB)

Sizes are bytes from `ls -la`, rounded to 0.1 MB. "Opened" describes exactly what this agent did.

| File | Size | Plausible topic coverage (from title) | Opened |
| --- | --- | --- | --- |
| `1.MODERNHISTORYSlides (1).pdf` | 13.3 MB | Modern history slide deck, broad | Text-layer check only (215 pages, 1297 chars in first 6 pages, so largely image) |
| `2.ModernHistory-syllabus (1).pdf` | 0.3 MB | Syllabus mapping | Text-layer check only, not read |
| `3.Governors1773-1828infographic.pdf` | 8.5 MB | Governors-General 1773-1828 | Text-layer check only: 0 chars, image-only |
| `4.GGofIndia1833-1856infographics.pdf` | 7.3 MB | Governors-General 1833-1856 | Text-layer check only: 0 chars, image-only |
| `5.Viceroys1856-1948infographics.pdf` | 16.1 MB | Viceroys 1856-1948 | Text-layer check only: 0 chars, image-only |
| `6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` | 17.1 MB | **The single most topical file for S2-S5**: European expansion to 1857 | Yes: visual read of pages 2, 6, 8. No text layer on any of 26 pages. See section 2. |
| `7.ModeratePhase1858-1905.pdf` | 0.3 MB | Congress moderate phase | Text-layer check only, outside S2-S6 |
| `8.ModernHistory-1905-1918supM.pdf` | 13.2 MB | 1905-1918 | Text-layer check only: 0 chars, image-only, outside S2-S6 |
| `9.ModernHistory-1918-27supM.pdf` | 7.3 MB | 1918-1927 | Text-layer check only: 0 chars, outside S2-S6 |
| `10.ModernHistory-1927-35supM.pdf` | 16.7 MB | 1927-1935 | Text-layer check only: 0 chars, outside S2-S6 |
| `11.ModernHistory-1935-47supM.pdf` | 18.0 MB | 1935-1947 | Text-layer check only: 0 chars, outside S2-S6 |
| `12.NewspapersandJournals.pdf` | 2.3 MB | Press history | Text-layer check only: 0 chars, outside S2-S6 |
| `13.reformers.pdf` | 0.3 MB | Socio-religious reformers | Text-layer check only, outside S2-S6 |
| `14.TheRevoltof1857.pdf` | 0.2 MB | Revolt of 1857 | Text-layer check only, outside S2-S6 |
| `15.tribalandpeasantsrevolt.pdf` | 2.6 MB | Tribal and peasant revolts | Text-layer check only: 0 chars, outside S2-S6 |
| `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` | 14.4 MB | Standard monograph, 616 pages | Extracted, but **unusable**: 57 KB of text for 616 pages (scanned page images) |
| `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` | 13.0 MB | Academic monograph, 481 pages | Text-layer check only (2807 chars in first 6 pages); not systematically searched |
| `NCERT_Class_12_History_Part3_Modern.pdf` | 7.3 MB | Themes in Indian History Part 3 | Full text extracted and searched |
| `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` | 4.6 MB | Standard exam reference, 805 pages | Full text extracted and searched (AHI) |
| `Spectrum_Modern_India_2020_Edition.pdf` | 3.7 MB | Standard exam reference, 879 pages | Full text extracted and searched (SPEC20) |
| `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` | 2.2 MB | Chapter revision notes, 156 pages | Full text extracted and searched (REV) |
| `Spectrum_Short_Notes.pdf` | 1.3 MB | Short revision notes, 83 pages | Full text extracted and searched (SHORT) |
| `Tamil_Nadu_Board_Class_12_History_Modern.pdf` | 3.3 MB | State board textbook, 203 pages | Full text extracted and searched (TN) |
| `Udaan_Modern_History_2021.pdf` | 3.3 MB | Revision notes, 104 pages | Full text extracted and searched (UDAAN) |
| `Vision_2021_Modern_History.pdf` | 5.1 MB | Vision IAS notes | **FAILED: pypdf raises `FileNotDecryptedError: File has not been decrypted`**. Not readable, not checked. |

### 1.2 `history/resource/exam/` (5 PDFs)

| File | Size | Plausible coverage | Opened |
| --- | --- | --- | --- |
| `Krishna_Reddy_Indian_History_Comprehensive.pdf` | 18.6 MB | 2230-page state-exam reference with chronology and treaty detail | Full text extracted and keyword scanned; targeted pages read (KR) |
| `Modern_History_10000_MCQs.pdf` | 13.7 MB | MCQ bank | Text extracted (145 pages, 200789 chars) and scanned for 11 terms: no hits for Asirgarh, Mahidpur, Mandasor, Pollilur, Sitabuldi, Chillianwala, Khadki, Kirkee, Gulab Singh, Multan |
| `MCQs_Based_on_History_NCERTs.pdf` | 13.4 MB | NCERT-based MCQs | Text extracted and scanned; only "Mandasor" hit (p.141) is the ancient silk-weavers inscription, unrelated |
| `Prayas_Ancient_Medieval_Question_Booklet.pdf` | 2.5 MB | Ancient/medieval only | Not opened, outside scope |
| `Prayas_Ancient_Medieval_Answer_Booklet.pdf` | 3.8 MB | Ancient/medieval only | Not opened, outside scope |

`history/resource/ancient/` and `history/resource/medieval/` contain no modern-history material and were not opened.

### 1.3 Architect claim A: "there is NO Madhya Pradesh local-history source anywhere in the repo"

**Verdict: CONFIRMED in substance, with one narrow exception that does not help S6.**

- There is no MP-specific history book, gazetteer or state-board textbook anywhere in `history/resource/`. The 46 files in the resource library are national/UPSC histories.
- The one MP-adjacent research file is `history/research/01-dhar-court-and-maheshwar-administration-dossier.md`. It is a synthesis dossier, not a source, and it says so itself: "the source files needed for page-level citation were not supplied in this checkout". Its subject matter is Raja Bhoja at Dhara and Ahilyabai at Maheshwar, not the 1817-1819 Malwa campaign. It cannot witness any S6 claim.
- MP **events** do appear inside national sources: SPEC20 p.138 (Mahidpur, Mandasor, Gwalior), KR p.1616 (Mahidpur, Asirgarh), KR p.1666-1667 (Asirgarh with Burhanpur, Treaty of Gwalior, Treaty of Mandasor). So "no MP content" would be false; "no MP local-history source" is true.
- Consequence: S6 can source the three treaty/battle names, but **cannot** source MP local detail (district, residency, fort description, ruler numeral) from this repo.

### 1.4 Architect claim B: "NO source witnessing the Anglo-Sikh wars"

**Verdict: REFUTED. This claim is false as stated.**

Four text-extractable sources in this repo narrate the Anglo-Sikh wars:

| Source | Locator | What it witnesses |
| --- | --- | --- |
| SPEC20 | PDF p.147-150 | First and Second Anglo-Sikh Wars, all four first-war battles with dates, Treaty of Lahore 8 March 1846, Henry Lawrence as Resident, Kashmir sale to Gulab Singh, Mulraj revolt, Chillianwala, Gujarat 21 February 1849, annexation of Punjab |
| AHI | keyword hits at PDF p.155-159 | Amritsar, Mudki, Ferozeshah, Aliwal, Sobraon, Mulraj, Gulab Singh. Hits only, not read in full; same narrative as SPEC20 in the other Spectrum edition. |
| KR | PDF p.1668-1670 | First and Second Wars, Treaty of Lahore March 1846, Henry Lawrence, Gulab Singh, Ramnagar, Chillianwala, Gujarat, annexation by Dalhousie, Board of Three Commissioners 1849 |
| UDAAN | PDF p.14 | Compact list: Treaty of Lahore, indemnity, Jalandhar Doab, Henry Lawrence, Gulab Singh, Bhairowal, Mulraj, annexation |
| REV | keyword hits at PDF p.24-25 | Mudki, Ferozeshah, Aliwal, Mulraj, Gulab Singh. Hits only, not read in full; same compact list as UDAAN. |

What is *not* in the repo is a **Sikh-specific** source (no Khushwant Singh, no Sikh-history monograph). That is a narrower and different claim from the one the architect made. Authors may treat the Sikh war narrative as sourced; they may not treat Sikh internal politics as sourced beyond what these pages say.

---

## 2. Extraction tooling: what worked, and what that allowed

| Tool | Result |
| --- | --- |
| `python -c "import pypdf"` | **WORKS**: pypdf 6.15.0 |
| `PyPDF2` | Not installed (`ModuleNotFoundError`) |
| `pdfminer` | Not installed (`ModuleNotFoundError`) |
| `fitz` (PyMuPDF) | Not installed (`ModuleNotFoundError`) |
| `pdftotext` | Not on PATH |
| `qpdf` | Not on PATH |
| `tesseract` | Not on PATH |
| `pytesseract` | Not installed |
| `pdf2image` | Not installed |
| `PIL` | Installed (12.3.0), used only to inspect extracted page images |

Consequences, stated plainly:

1. pypdf text extraction is the only text route. Every SUPPORTED verdict below rests on pypdf-extracted text from one of the nine text-bearing files listed in section 1, except where DECK is cited.
2. **No OCR exists on this machine.** Four relevant files are image-only with no text layer: `6.ModernHistory-EuropeanExpansion...`, `3.Governors...`, `4.GGofIndia...`, `5.Viceroys...`. The most topical file for this chapter, `6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf`, returns 0 characters on all 26 pages. I therefore read three of its pages as images (pages 2, 6, 8). The remaining 23 pages are NOT_CHECKED in that file, so no "absent from DECK" claim is made anywhere below.
3. `Vision_2021_Modern_History.pdf` is encrypted and could not be opened at all.
4. `B_L_Grover...pdf` and `Ishita_Banerjee_Dube...pdf` are effectively unusable by text extraction (Grover: about 93 characters per page over 616 pages). Neither is cited below.
5. Extraction is bounded: I searched the full extracted text of the nine usable files for a fixed list of terms (battle names, treaty names, years, personal names, MP place names), then read only the pages that hit. False positives were checked by context (for example the "Mandasor" hit in the MCQ file is a fifth-century inscription, not the 1818 treaty).

---

## 3. Per-station claim tables

Verdict vocabulary:
**SUPPORTED** = the source says it, at the locator given.
**PARTIAL** = the source supports part of the assertion and not the rest, or supports it only in weaker wording.
**CONFLICT** = a repo source says something different; the spec may still be defensible, but it cannot inherit the claim without a hedge.
**UNSUPPORTED** = no source in this repo states it, after variant-spelling search.
**NOT_CHECKED** = the page or file could not be read.

### 3.1 H16-S2: Anglo-French struggle and the Carnatic Wars

| # | Spec assertion | Verdict | Locator or reason |
| --- | --- | --- | --- |
| 2.1 | War of the Austrian Succession 1740-1748 triggered the conflict | PARTIAL | War named as the cause: SPEC20 p.75; DECK p.6 (visual). End dated 1748: KR p.1652; SPEC20 p.76. **No source in the repo gives 1740 as this war's start:** 1740 appears on SPEC20 p.75 only as the year the South Indian political situation became uncertain, not as a war date. |
| 2.2 | Seven Years War (1756-1763) | SUPPORTED | SPEC20 p.80: "Seven Years War (1756-63)". |
| 2.3 | First Carnatic War (1746-1748) | CONFLICT | Four sources give a different span: SPEC20 p.75 "(1740-48)"; AHI p.79 "(1740-48)"; REV p.9 "(1740-48)"; DECK p.6 "(1740-48)"; KR p.1652 "First War (1745-48)". No repo source gives 1746-1748 as the war's span. |
| 2.4 | Battle of St. Thome / Adyar (1746): small French force defeated Anwar-ud-din's large army | SUPPORTED | SPEC20 p.76 and p.79 ("St. Thome (1746)"); KR p.1652 gives the odds: nawab's forces 10,000 against about 1,000 French. Note: SPEC20 p.76 names the Indian commander as Mahfuz Khan, fighting for Anwar-ud-din. |
| 2.5 | Ended by Treaty of Aix-la-Chapelle (1748) | SUPPORTED | SPEC20 p.76 "Treaty of Aix-La Chapelle", Madras returned to the English; KR p.1652 restoration of Madras 1748. |
| 2.6 | Second Carnatic War (1749-1754) | SUPPORTED | SPEC20 p.76 "(1749-54)"; AHI p.80; KR p.1652 "(1749-54)". |
| 2.7 | Proxy war: Chanda Sahib against Anwar-ud-din in the Carnatic; Muzaffar Jang against Nasir Jang in Hyderabad | SUPPORTED | SPEC20 p.77 sets out both pairings and which European power backed which. |
| 2.8 | Robert Clive's siege of Arcot (1751) | SUPPORTED | SPEC20 p.77: August 1751, force of 210, siege of 53 days. KR p.1653: capture of Arcot by Clive 1751. |
| 2.9 | Treaty of Pondicherry (1754) | UNSUPPORTED | No source in the repo names a "Treaty of Pondicherry". SPEC20 p.79-80 describes Godeheu concluding **an unnamed treaty** with the English; KR p.1653 mentions only Dupleix's recall (1754). The name cannot be cited from this repo. |
| 2.10 | Recall of Dupleix | SUPPORTED | SPEC20 p.79 "recalled in 1754"; KR p.1653 recall 1754. |
| 2.11 | Third Carnatic War (1758-1763) | SUPPORTED | SPEC20 p.80 "(1758-63)"; KR p.1653. |
| 2.12 | Count de Lally's siege of Madras | UNSUPPORTED | Sources give Lally's capture of St. David and Vizianagaram (1758) and the defence of Pondicherry (SPEC20 p.80-81), and the Wandiwash campaign (KR p.1653). **No source mentions a Lally siege of Madras.** |
| 2.13 | Battle of Wandiwash, 22 January 1760, Eyre Coote decisively defeated the French | SUPPORTED | SPEC20 p.81 "January 22, 1760", "General Eyre Coote ... totally routed ... Lally"; KR p.1653 "January 22, 1760". |
| 2.14 | Treaty of Paris (1763) restricted the French to unfortified trading posts | PARTIAL | Treaty and restoration of French factories: SPEC20 p.81; KR p.1653. The word "unfortified" appears in **no** source in the repo, and no source states a fortification ban. Sources say the French "confined themselves to their small enclaves and to commerce" (SPEC20 p.81). |
| 2.15 | French military power in India "permanently eliminated" | PARTIAL | SPEC20 p.81 supports "French political influence disappeared", and that the English became the supreme European power. "Permanently" is an interpretation, not a source statement, and the same page notes the French kept enclaves. |

**S2 tally:** 15 claims tested: 9 SUPPORTED, 3 PARTIAL, 1 CONFLICT, 2 UNSUPPORTED.

### 3.2 H16-S3: Plassey, Buxar, Allahabad, dual government

| # | Spec assertion | Verdict | Locator or reason |
| --- | --- | --- | --- |
| 3.1 | Siraj-ud-daulah captured Calcutta (Fort William) in June 1756 | PARTIAL | Year supported: SPEC20 p.35 "sack of Calcutta in 1756"; the attack itself at SPEC20 p.119. **The month June is not stated by any source read.** |
| 3.2 | Motives: British fortification without permission and abuse of dastaks | SUPPORTED | SPEC20 p.119 (fortified Calcutta without permission, misuse of trade privileges); KR p.1653 lists dastak misuse, the 1717 farman, fortification of Calcutta. |
| 3.3 | Plassey fought 23 June 1757 | SUPPORTED | SPEC20 p.120 "June 23, 1757"; KR p.1654 "On June 23, 1757". |
| 3.4 | Clive's secret pact with Mir Jafar, Jagat Seth, Rai Durlabh, Omichand | SUPPORTED | SPEC20 p.119 names all four, with Jagat Seth identified as a banker; KR p.1654 confirms Mir Jafar and Rai Durlabh stood aside. |
| 3.5 | Mir Jafar described as "Bakshi / commander" | PARTIAL | "A rebellious commander of the army, Mir Jafar" (SPEC20 p.118; AHI p.125) supports "commander". The office title **Bakshi is not attached to Mir Jafar anywhere** in the extracted corpus. |
| 3.6 | Mir Jafar's treachery caused Siraj's defeat; Siraj was executed | PARTIAL | Defeat and treachery supported (SPEC20 p.120; KR p.1654). Death is described as capture and murder on the order of Mir Jafar's son Miran (SPEC20 p.120). "Execution" is not the source's description. |
| 3.7 | Mir Qasim became Nawab in 1760 | SUPPORTED | SPEC20 p.121 (treaty of 1760, Mir Jafar resigns in his favour); KR p.1655 (replacement of Mir Jafar by Mir Qasim, 1760). |
| 3.8 | Mir Qasim shifted the capital to Munger | SUPPORTED | SPEC20 p.121 "shifted the capital from Murshidabad to Munger in Bihar". |
| 3.9 | Mir Qasim established gun and ordnance factories | UNSUPPORTED | SPEC20 p.121 says only that he reorganised the bureaucracy and "remodelled the army". No source mentions gun or ordnance factories at Munger. |
| 3.10 | Mir Qasim abolished inland duties for all traders | SUPPORTED | SPEC20 p.122 "decided to abolish the duties altogether"; KR p.1654 "abolition of all duties on internal trade by the nawab". |
| 3.11 | Battle of Buxar, 22 October 1764, Hector Munro defeated Mir Qasim, Shuja-ud-daulah and Shah Alam II | SUPPORTED | SPEC20 p.122 ("Major Hector Munro ... October 22, 1764"); KR p.1655 (same date, same three allies, Munro). |
| 3.12 | Buxar was "a genuine military triumph, unlike the treason of Plassey" | PARTIAL | Interpretive framing. KR p.1655 supports English "superiority ... in military skills and arms" and the allies' "lack of coordination"; no source contrasts the two battles in these words. |
| 3.13 | Treaty of Allahabad, August 1765; Clive negotiated two treaties | PARTIAL | August 1765 supported (SPEC20 p.123). But KR p.1656 calls it "a tripartite treaty ... at Allahabad on August 16, 1765" involving Clive, Najm-ud-daula and Shuja-ud-daulah. "Two treaties" is Spectrum's framing, not the only one. |
| 3.14 | Awadh paid 50 lakh indemnity | SUPPORTED | SPEC20 p.123 "pay Rs 50 lakh to the Company as war indemnity"; KR p.1656 "Shuja was to pay Rs 50 lakh as war indemnity". |
| 3.15 | Awadh ceded Kora and Allahabad to the Emperor | SUPPORTED | SPEC20 p.123 "surrender Allahabad and Kara"; KR p.1656 "the two districts of Allahabad and Kara, which were given to Shah Alam". Spelling is Kara/Kora. |
| 3.16 | The British maintained a defensive garrison in Awadh | **WRONG** | KR p.1656: "Shuja was to maintain, at his expense, an English garrison". The cost fell on Awadh, not on the British. See CORRECTIONS. |
| 3.17 | Shah Alam II granted perpetual Diwani of Bengal, Bihar and Orissa | SUPPORTED | SPEC20 p.123 farman granting the diwani of the three provinces; KR p.1656 conferment of diwani rights. Note KR p.1656 places the conferment four days before the treaty. |
| 3.18 | Emperor received 26 lakh annual tribute | SUPPORTED | SPEC20 p.123 "in lieu of an annual payment of Rs 26 lakh"; KR p.1656 "annual grant of Rs 26 lakh" from Bengal revenues. |
| 3.19 | Dual system 1765-1772: Diwani (revenue) with the Company, Nizamat (police and administration) with the puppet Nawab | **WRONG as a statement of power** | SPEC20 p.124: "both the diwani ... and nizamat ... came under the control of the Company"; the Company "acquired ... nizamat functions from the subahdar of Bengal" and exercised them through a deputy subahdar it nominated. Nominal Nawabi authority is not the same as Nizamat being "with" him. See CORRECTIONS. |
| 3.20 | Result: administrative paralysis and the Great Bengal Famine of 1770 | PARTIAL | Administrative breakdown supported (SPEC20 p.124). A "disastrous famine of 1770" is supported at SPEC20 p.170, but that page does not link it causally to the dual system, and the label "Great Bengal Famine" appears in no source in the repo. |

**S3 tally:** 20 claims tested: 11 SUPPORTED, 6 PARTIAL, 2 WRONG (corrections), 1 UNSUPPORTED. Claims 3.16 and 3.19 are counted as corrections, not as partial.

### 3.3 H16-S4: Anglo-Mysore and Anglo-Maratha

#### 3.3.1 Mysore

| # | Spec assertion | Verdict | Locator or reason |
| --- | --- | --- | --- |
| 4.1 | Haidar Ali and Tipu modernised the army with French artillery | SUPPORTED | SPEC20 p.126 (French help to set up an arms factory at Dindigul); p.127 (French guns, saltpetre and lead via Mahe); p.130 (French officers trained his soldiers). |
| 4.2 | Iron-cased Mysorean rockets | PARTIAL | Rockets are supported: SPEC20 p.130 "pioneer of rocket technology", military manual on the operation of rockets. **"Iron-cased" is not stated by any source read.** |
| 4.3 | Silk agriculture | SUPPORTED | SPEC20 p.130 "pioneer in introducing sericulture to the Mysore State". |
| 4.4 | Jacobin Club at Srirangapatna | SUPPORTED | SPEC20 p.130: Jacobin Club 1797, "Citizen Tipu", Tree of Liberty at Seringapatam. |
| 4.5 | First Anglo-Mysore War (1767-69) | CONFLICT | SPEC20 p.126 "(1767-69)" supports it; **KR p.1657 says "First War (1766-69)"**. Sources in this repo disagree on the start year. |
| 4.6 | Haidar dictated the Treaty of Madras | SUPPORTED | SPEC20 p.127 (4 April 1769, "very humiliating treaty" forced on the English); KR p.1657 (defensive treaty, April 1769, terms listed). |
| 4.7 | Second Anglo-Mysore War (1780-84) | SUPPORTED | SPEC20 p.127 "(1780-84)"; KR p.1658 "(1780-84)". |
| 4.8 | Battle of Pollilur | UNSUPPORTED | **No source in the repo mentions Pollilur**, searched as Pollilur, Pullilur, Pollilore. The second-war battles the sources do name are Porto Novo (1781) and Baillie's defeat (1780): SPEC20 p.128, KR p.1658. |
| 4.9 | Death of Haidar Ali (1782) | SUPPORTED | SPEC20 p.128 "Haidar Ali died of cancer on December 7, 1782". |
| 4.10 | Treaty of Mangalore (1784) | SUPPORTED | SPEC20 p.128 "Treaty of Mangalore (March, 1784)"; KR p.1658 (March 1784, with Macartney). |
| 4.11 | Third Anglo-Mysore War (1790-92), Cornwallis campaign | SUPPORTED | KR p.1659 "(1790-92)" and Cornwallis assumes command January 1791; SPEC20 p.128 gives the same events. |
| 4.12 | Treaty of Srirangapatna (1792) ceded half of Mysore territory | SUPPORTED | KR p.1659 "Tipu was to cede half his territories"; SPEC20 p.128 says "nearly half of the Mysorean territory". "Half" is defensible from KR; "nearly half" is the safer wording. |
| 4.13 | Fourth War (1799); Wellesley invaded | SUPPORTED | SPEC20 p.129 (Wellesley governor-general 1798, war 17 April to 4 May 1799); KR p.1660. |
| 4.14 | Tipu killed defending Srirangapatna on 4 May 1799 | SUPPORTED | KR p.1660 "Retreat of Tipu to Seringapatam where he died defending it (4th May)"; SPEC20 p.129 war ended 4 May 1799 with the fall of Seringapatam, and p.131 "laid down his life fighting bravely". |
| 4.15 | Mysore placed under the Wodeyar dynasty under Subsidiary Alliance | SUPPORTED | SPEC20 p.131 (Krishnaraja III, subsidiary alliance); KR p.1660 (subsidiary treaty 1799). |

#### 3.3.2 Maratha

| # | Spec assertion | Verdict | Locator or reason |
| --- | --- | --- | --- |
| 4.16 | First Anglo-Maratha War (1775-82); Raghunath Rao pact | SUPPORTED | SPEC20 p.133 "(1775-82)", Treaty of Surat 1775 with Raghunathrao. |
| 4.17 | Ended by Treaty of Salbai (1782) with 20-year peace | SUPPORTED | SPEC20 p.134: signed May 1782, "guaranteed peace between the two sides for twenty years"; UDAAN p.14 "Peace was signed for 20 years". |
| 4.18 | Peace mediated by Mahadji Scindia | PARTIAL | SPEC20 p.134 says Sindhia "proposed a new treaty"; p.135 clause (ix) makes him "the mutual guarantor for the proper observance of the terms". The source's role is proposer and guarantor; "mediated" is an inference. |
| 4.19 | Second Anglo-Maratha War (1803-05) | SUPPORTED | SPEC20 p.135 "(1803-1805)"; UDAAN p.14. |
| 4.20 | Treaty of Bassein (1802) accepted by Peshwa Baji Rao II | SUPPORTED | SPEC20 p.135: Baji Rao II signed at Bassein on 31 December 1802; treaty terms at p.135-136. |
| 4.21 | Defeat of the Scindias, Treaty of Surji-Anjangaon | SUPPORTED | SPEC20 p.136 "Defeat of Sindhia (December 30, 1803, Treaty of Surajianjangaon)"; KR p.1665-1667 uses "Surji Arjangaon". Spelling varies, event agrees. |
| 4.22 | Defeat of the Bhonsles, Treaty of Deogaon | SUPPORTED | SPEC20 p.136 "Defeat of Bhonsle (December 17, 1803, Treaty of Devgaon)"; KR p.1665 "Deogaon". Spelling varies, event agrees. |
| 4.23 | Third Anglo-Maratha War (1817-18) | CONFLICT | KR p.1616 supports "1817-18". **Four sources say 1817-19**: SPEC20 p.137 heading "(1817-19)"; REV p.22; UDAAN p.14; TN p.26. The spec matches one source and contradicts four. |
| 4.24 | Pindari campaign | SUPPORTED | SPEC20 p.137 (Pindaris, Hastings' operations); KR p.1616 ("The Pindari war"). |
| 4.25 | Peshwa defeated at Khadki | SUPPORTED (spelling variants) | SPEC20 p.138 "Khirki"; TN p.26 "Kirkee"; KR p.1616 "Kirkee". Khadki/Kirkee is the attested name; Spectrum's "Khirki" looks like a slip but is what the page says. |
| 4.26 | Holkar defeated at Mahidpur (MP) | SUPPORTED | SPEC20 p.138 "Holkar at Mahidpur"; KR p.1616 "battle of Mahidpur". |
| 4.27 | Appa Sahib Bhonsle defeated at Sitabuldi | SUPPORTED | SPEC20 p.138 "Bhonsle at Sitabuldi"; TN p.26 "Battle of Sitabaldi in November 1817"; KR p.1616 "Sitabaldi". |
| 4.28 | Peshwaship abolished | SUPPORTED | SPEC20 p.138 "The peshwaship was abolished"; KR p.1616 (under 1819). |
| 4.29 | Baji Rao II exiled to Bithoor | PARTIAL | Sources say "a British retainer at Bithur near Kanpur" (SPEC20 p.138) and "retirement ... to Bithur as a British pensioner" (KR p.1616). Residence under British control is supported; "exiled" is a characterisation the sources do not use. |

**S4 tally:** 29 claims tested: 23 SUPPORTED, 3 PARTIAL, 2 CONFLICT, 1 UNSUPPORTED.

### 3.4 H16-S5: Anglo-Sikh Wars

| # | Spec assertion | Verdict | Locator or reason |
| --- | --- | --- | --- |
| 5.1 | Maharaja Ranjit Singh created the Khalsa army | PARTIAL | The Khalsa as the Sikh army is supported (SPEC20 p.145 on the Dal Khalsa; KR p.1668 "the army (Khalsa)"). "Created by Ranjit Singh" is not what those pages say: SPEC20 p.145 attributes the Dal Khalsa to Kapur Singh Faizullapuria in 1784. |
| 5.2 | The Khalsa army had French officers named Allard and Ventura | UNSUPPORTED | **No source in the repo names Allard or Ventura.** A search for "French officers" returns only the Tipu Sultan passage at SPEC20 p.130. |
| 5.3 | Treaty of Amritsar 1809 fixed the Sutlej as the boundary | SUPPORTED | SPEC20 p.146 "Treaty of Amritsar (April 25, 1809)", accepting the Sutlej as the boundary; UDAAN p.14 "Treaty of Amritsar (1809)". |
| 5.4 | First Anglo-Sikh War (1845-46) | SUPPORTED | SPEC20 p.147 "(1845-46)"; KR p.1668. |
| 5.5 | Battles of Mudki, Ferozeshah, Aliwal, Sobraon | SUPPORTED | SPEC20 p.148 with dates: Mudki 18 December 1845, Ferozeshah 21-22 December 1845, Aliwal 28 January 1846, Sobraon 10 February 1846. KR p.1668 names Mudki, Ferozpur (sic), Buddewal, Aliwal, Sobraon. |
| 5.6 | Treaty of Lahore (1846) | SUPPORTED | SPEC20 p.148 "March 8, 1846"; KR p.1668 "Treaty of Lahore (March, 1846)". |
| 5.7 | Henry Lawrence appointed British Resident | SUPPORTED | SPEC20 p.148 "A British resident was to be established at Lahore under Henry Lawrence"; KR p.1668 "Sir Henry Lawrence"; KR p.1602 lists him as Resident at Lahore after the First War. |
| 5.8 | Kashmir sold to Gulab Singh | SUPPORTED | SPEC20 p.148-149 (sold to Gulab Singh, Rs 75 lakh, formalised 16 March 1846); KR p.1668. Note: KR p.1604 states the price differently ("1 million rupees"), so do not state an amount. |
| 5.9 | Second Anglo-Sikh War (1848-49) | SUPPORTED | SPEC20 p.149 "(1848-49)"; KR p.1669. |
| 5.10 | Revolt of Multan under Mulraj | SUPPORTED | SPEC20 p.149 (Mulraj, governor of Multan, revolted and murdered two English officers); KR p.1669 (names Vans Agnew and Lt Anderson). |
| 5.11 | Battles of Chillianwala and Gujarat | SUPPORTED | SPEC20 p.149 ("Battle of Chillhanwala, January, 1849"; "Battle of Gujarat, February 21, 1849"); KR p.1669. |
| 5.12 | Gujarat is the "Battle of Guns" | UNSUPPORTED | No source in the repo uses that label. "Guns" hits are unrelated, for example TN p.26 (Hastings' 300 guns). |
| 5.13 | Dalhousie formally annexed Punjab on 29 March 1849 | PARTIAL | Annexation by Dalhousie in 1849 is supported (SPEC20 p.150; KR p.1670; TN p.36). **The date 29 March appears in no source read**: "29 March" and "March 29" were searched; the hits in SPEC20 p.412 and AHI p.450 are unrelated, and the only "29 March" in the corpus is 29 March 1857 at Barrackpore (TN p.62). |

**S5 tally:** 13 claims tested: 9 SUPPORTED, 2 PARTIAL, 2 UNSUPPORTED. No CONFLICT in this station; the Sikh narrative is well witnessed (see section 1.4).

### 3.5 H16-S6: MP flashpoints and model answers

| # | Spec assertion | Verdict | Locator or reason |
| --- | --- | --- | --- |
| 6.1 | Battle of Mahidpur, 21 December 1817 | PARTIAL | The battle is supported (SPEC20 p.138; KR p.1616 under 1817-18) but **neither gives a day**. The only source that dates it, TN p.26, says the Holkar was defeated "on 21 December 1817 at Baroda", which mislocates it. The date is witnessed; the date-plus-place pairing is not. |
| 6.2 | Mahidpur is in Ujjain district | UNSUPPORTED | No source states the district. KR and SPEC20 name the battle only. |
| 6.3 | The defeated Holkar was Malhar Rao Holkar III | CONFLICT | **KR p.1667 says "Malhar Rao Holkar II"** in its account of the Treaty of Mandasor. No repo source uses the numeral III. The numeral cannot be inherited from the spec. |
| 6.4 | Decisive British defeat of the Holkar | SUPPORTED | SPEC20 p.138 (Holkar defeated at Mahidpur); KR p.1616; the treaty with Holkar follows (KR p.1667). |
| 6.5 | Treaty of Mandasor (January 1818) | SUPPORTED | SPEC20 p.138 "January 1818, Treaty of Mandasor, with Holkar"; KR p.1667 "concluded on January 6, 1818" (printed "Mandalor" in the extracted text, evidently an OCR or typographic variant). |
| 6.6 | British residency established at Indore | UNSUPPORTED | No locator found. "Indore" appears in KR and SPEC20 only in unrelated contexts. |
| 6.7 | Treaty of Gwalior, November 1817, Daulat Rao Scindia forced to accept British terms | SUPPORTED | SPEC20 p.138 "November 1817, Treaty of Gwalior, with Sindhia"; KR p.1667 "with Daulat Rao Sindhia on November 5, 1817", and "virtually made Sindhia a mere spectator". |
| 6.8 | Asirgarh Fort captured by the British in 1819 | SUPPORTED | KR p.1616, under 1819: "Capitulation of Asirgarh". |
| 6.9 | Asirgarh is in Burhanpur district and commands the Deccan gateway | PARTIAL | Asirgarh and Burhanpur are associated in a treaty clause (KR p.1666: territory "restored to Bhonsle Asirgarh, Burhanpur, Powanghul and Dohud"), and KR p.1667 has British forces permitted into "the forts of Handi and Asirgarh". Neither "district" nor "gateway" is stated. |
| 6.10 | 3-marker: Treaty of Allahabad 1765 with Clive, Shah Alam II, Diwani, 26 lakh | SUPPORTED | Content supported at SPEC20 p.123 and KR p.1656 (see 3.13 to 3.18). |
| 6.11 | 5-marker: Plassey versus Buxar comparison | SUPPORTED as content | Both battles and their outcomes are sourced (SPEC20 p.120, p.122; KR p.1654-1655). The comparison itself is pedagogy, not a fact claim. |
| 6.12 | 11-marker: Dual Government 1765-1772 and its outcomes | SUPPORTED with the 3.19 caveat | SPEC20 p.124 for the system and the administrative breakdown; SPEC20 p.170 for the 1770 famine. Do not reproduce the "Nizamat with the Nawab" formulation. |
| 6.13 | The station presents an MPPSC "PYQ Bank" | BLOCKING GAP | No MPPSC previous-year question paper exists anywhere in the repo. The exam folder holds generic MCQ compendiums, not MPPSC papers. See section 5. |

**S6 tally:** 13 claims tested: 7 SUPPORTED (two of them only as teaching content, with the caveats stated), 2 PARTIAL, 1 CONFLICT, 2 UNSUPPORTED, 1 BLOCKING GAP.

---

## 4. Corrections, conflicts and unverified assertions

### 4.1 CORRECTIONS: assertions shown to be wrong, with the replacement

These are the only spec statements I can show are contradicted by a citable page in this repo. Each needs a spec edit, not a hedge.

| # | Spec says | Correction | Locator |
| --- | --- | --- | --- |
| C1 | S3: the Dual System left "Nizamat (police and administration) with puppet Nawab" | Both diwani and nizamat came under Company control. The Company acquired nizamat functions from the subahdar of Bengal and exercised them through a deputy subahdar it nominated; the Nawab's authority was nominal. Write: "Diwani and nizamat were both effectively controlled by the Company; the Nawab retained only the appearance of authority, and the Company exercised nizamat through a deputy subahdar it appointed." | SPEC20 PDF p.124 |
| C2 | S3: after the Treaty of Allahabad "British maintained defensive garrison" in Awadh | Awadh was required to maintain an English garrison **at its own expense**, and to grant trade privileges. Write: "Shuja-ud-daulah was to maintain an English garrison at his own cost and grant the Company trading privileges throughout his dominions." | KR PDF p.1656 |

Note on the architect's report: the architect stated that at least two spec **dates** are wrong as written. **I could not confirm that.** Every date I tested is either supported, or conflicts between sources that disagree with each other (section 4.2), or is unverified (4.3). No spec date is flatly contradicted by all available sources, and the two most likely candidates (S2 First Carnatic War, S4 Third Anglo-Maratha War) are each supported by at least one repo source. Authors must not "correct" those dates on the strength of a summary. They must hedge, or cite the source they are following.

### 4.2 CONFLICTS: repo sources disagree; the spec matches one side

These are **not** corrections. They are places where the spec picked one version and a learner could be marked wrong against another, so the wording must be hedged or the date dropped.

| # | Spec says | The disagreement | Locators |
| --- | --- | --- | --- |
| D1 | First Carnatic War (1746-1748) | Four sources give 1740-48; one gives 1745-48; the spec gives 1746-48, which no source uses as a span. | SPEC20 p.75; AHI p.79; REV p.9; DECK p.6 (all 1740-48); KR p.1652 (1745-48) |
| D2 | First Anglo-Mysore War (1767-69) | Spectrum says 1767-69; Krishna Reddy says 1766-69. | SPEC20 p.126; KR p.1657 |
| D3 | Third Anglo-Maratha War (1817-18) | Krishna Reddy says 1817-18; Spectrum, Spectrum Revision, Udaan and Tamil Nadu all say 1817-19. | KR p.1616; SPEC20 p.137; REV p.22; UDAAN p.14; TN p.26 |
| D4 | "Malhar Rao Holkar III" | Krishna Reddy's treaty account says "Malhar Rao Holkar II". No source uses III. | KR p.1667 |
| D5 | Treaty of Allahabad as "two treaties" | Spectrum: two treaties in August 1765. Krishna Reddy: a tripartite treaty on 16 August 1765 with Clive, Najm-ud-daula and Shuja. | SPEC20 p.123; KR p.1656 |
| D6 | "Peshwa at Khadki" | Spelling split: Spectrum prints "Khirki"; Tamil Nadu and Krishna Reddy print "Kirkee". | SPEC20 p.138; TN p.26; KR p.1616 |

Safe handling for each: state the range the author is actually citing, or write "1817-19 (some texts give 1817-18)", "1767-69 (some texts give 1766-69)", and for the Holkar "the young Holkar ruler Malhar Rao, with the regency at Indore" without a numeral until a source is obtained.

### 4.3 UNVERIFIED: not found in any source I could read

These belong here, **not** in CORRECTIONS. Absence from a keyword search is not proof of falsehood; it means no author may present the item as sourced.

| # | Spec assertion | What I searched and found |
| --- | --- | --- |
| U1 | "Treaty of Pondicherry (1754)" | No occurrence of the treaty name in any extracted file. Spectrum p.79-80 has an unnamed treaty by Godeheu; KR p.1653 has only the recall. |
| U2 | Lally's "siege of Madras" | No occurrence. Sources give St. David and Vizianagaram (1758), the fleet actions, Wandiwash, and Pondicherry's defence. |
| U3 | Treaty of Paris "restricted French to unfortified trading posts" | No occurrence of "unfortified" anywhere. Sources say the settlements were restored and the French confined themselves to enclaves and commerce. |
| U4 | Calcutta captured in "June 1756" | "June 1756" not found; only "sack of Calcutta in 1756" (SPEC20 p.35) and Alivardi's death in April 1756 (SPEC20 p.118). |
| U5 | Mir Qasim's "gun and ordnance factories" | No occurrence of "ordnance" or "gun factory". Munger is given only as the new capital, with army remodelling. |
| U6 | "Iron-cased" Mysorean rockets | Rockets and a rocket manual are sourced; "iron-cased" is not. |
| U7 | Battle of Pollilur | No occurrence under any spelling. The only second-war battles named are Porto Novo and Baillie's defeat. |
| U8 | French officers "Allard, Ventura" | No occurrence of either name in any extracted file. |
| U9 | Battle of Gujarat as "Battle of Guns" | No occurrence. |
| U10 | Punjab annexed on "29 March 1849" | No occurrence of that date in any extracted file. The only "29 March" hit in the corpus is 29 March 1857 at Barrackpore (TN p.62), unrelated. 1849 is sourced; the day is not. |
| U11 | Mahidpur on "21 December 1817" | The day appears once (TN p.26) but attached to "Baroda". KR and SPEC20 give no day. |
| U12 | Mahidpur in "Ujjain district" | No occurrence of the district in this connection. |
| U13 | British residency at Indore | No locator found. |
| U14 | Asirgarh "commanding the Deccan gateway", "Burhanpur district" | Asirgarh and Burhanpur co-occur in a treaty clause (KR p.1666); the description and the district are not stated. |
| U15 | Mir Jafar as "Bakshi" | The office title is not attached to him; he is called "a rebellious commander of the army" (SPEC20 p.118). |
| U16 | Siraj-ud-daulah's "execution" | Sources say he was captured and murdered on Miran's order (SPEC20 p.120). |
| U17 | Salbai "mediated by Mahadji Scindia" | The source's roles are proposer and mutual guarantor (SPEC20 p.134-135). |
| U18 | Baji Rao II "exiled" to Bithoor | Sources say British retainer/pensioner at Bithur near Kanpur (SPEC20 p.138; KR p.1616). |
| U19 | "Great Bengal Famine of 1770" | A famine of 1770 is sourced (SPEC20 p.170) without that label and without a causal link to the dual system. |
| U20 | War of the Austrian Succession "1740-1748" | The war is named as the cause and its end is dated 1748; no source read dates its start to 1740. SPEC20 p.75 uses 1740 for the South Indian political situation, not for the war. |

---

## 5. BLOCKING GAPS

A blocking gap means the station's core cannot be written truthfully from this repo. Naming the missing source is part of the finding.

1. **H16-S6 is blocked as specified.** Its core is MP local history, and the repo contains no MP local-history source. Specifically blocked: Mahidpur's date and district, the Holkar's numeral, the Indore residency, Asirgarh's location and strategic description. `history/research/01-dhar-court-and-maheshwar-administration-dossier.md` does not help: it is a synthesis, it self-declares that its page sources were not supplied, and it covers Bhoja and Ahilyabai, not 1817-1819.
   **Source needed:** an MP-focused history with citable pages. Acceptable classes: a Madhya Pradesh state gazetteer volume for Ujjain and Burhanpur; a standard MP history textbook used in MPPSC coaching; a Malwa campaign study or a modern edition of a participant's memoir (for example John Malcolm's accounts of the 1817-18 campaign) for Mahidpur and Asirgarh; and an Indore residency or Holkar dynasty monograph for the residency and the ruler's numeral.

2. **H16-S6 "PYQ Bank" is blocked outright.** There is no MPPSC question paper in the repo. The `history/resource/exam/` folder holds generic compilations (10000 MCQs, NCERT-based MCQs, Krishna Reddy, Prayas ancient/medieval booklets) but no MPPSC Prelims or Mains history paper.
   **Source needed:** actual MPPSC previous-year question papers, or an official-syllabus-mapped PYQ compilation that states the year and paper for each question. Until then, no text may call any question a PYQ, and no "PYQ frequency" claim may be made.

3. **H16-S4's only named Second Mysore War battle is blocked.** The spec names Pollilur; no repo source mentions it.
   **Source needed:** any source that names Pollilur (1780). Alternatively, drop the battle and name the sourced ones: Baillie's defeat (1780) and Porto Novo (1781).

4. **H16-S5 is not blocked overall, but three items in it are.** The 29 March 1849 annexation date, the Allard/Ventura detail, and the "Battle of Guns" label have no witness. The rest of the station is well sourced (section 1.4). Drop the three items or obtain a Sikh-history source.

5. **H16-S2 is not blocked overall, but two items are.** The treaty name "Pondicherry" and Lally's siege of Madras. The Carnatic narrative otherwise has three independent witnesses (SPEC20, KR, DECK/S2 pages).

---

## 6. Instructions for station authors

### 6.1 Facts you may state as sourced, with these locators

Use the locator exactly as written. If you need a printed page number, convert with the offsets in the locator table (SPEC20 minus 31, AHI minus 30) and say that you converted it.

- Plassey 23 June 1757: SPEC20 p.120; KR p.1654.
- Buxar 22 October 1764, Hector Munro, three allies: SPEC20 p.122; KR p.1655.
- Treaty of Allahabad August 1765: SPEC20 p.123; 16 August 1765 and tripartite framing: KR p.1656.
- 50 lakh indemnity, Allahabad and Kara to Shah Alam, diwani of Bengal-Bihar-Orissa, 26 lakh annual grant: SPEC20 p.123; KR p.1656.
- Dual system 1765-72, Warren Hastings abolishes it 1772: SPEC20 p.124.
- Wandiwash 22 January 1760, Eyre Coote: SPEC20 p.81; KR p.1653.
- St. Thome 1746 with the 10,000 against about 1,000 ratio: SPEC20 p.76; KR p.1652.
- Aix-la-Chapelle 1748: SPEC20 p.76; KR p.1652.
- Treaty of Madras April 1769: SPEC20 p.127; KR p.1657.
- Haidar's death 7 December 1782; Treaty of Mangalore March 1784: SPEC20 p.128; KR p.1658.
- Treaty of Seringapatam March 1792, cession of half: KR p.1659 (use "about half", since SPEC20 p.128 says "nearly half").
- Tipu's death defending Seringapatam, 4 May 1799: KR p.1660.
- Wodeyar restoration under subsidiary alliance 1799: SPEC20 p.131; KR p.1660.
- Salbai May 1782, twenty years: SPEC20 p.134.
- Bassein 31 December 1802: SPEC20 p.135.
- Surji-Anjangaon 30 December 1803 and Deogaon 17 December 1803: SPEC20 p.136.
- Gwalior 5 November 1817 with Daulat Rao Sindhia: KR p.1667; month only: SPEC20 p.138.
- Mandasor 6 January 1818: KR p.1667; month only: SPEC20 p.138.
- Asirgarh capitulation 1819: KR p.1616.
- Treaty of Amritsar 25 April 1809 and the Sutlej boundary: SPEC20 p.146.
- Mudki 18 December 1845, Ferozeshah 21-22 December 1845, Aliwal 28 January 1846, Sobraon 10 February 1846, Treaty of Lahore 8 March 1846, Henry Lawrence as Resident, Kashmir to Gulab Singh: SPEC20 p.148-149.
- Mulraj's Multan revolt, Chillianwala, Gujarat 21 February 1849: SPEC20 p.149; KR p.1669.
- Annexation of Punjab in 1849: SPEC20 p.150; KR p.1670; TN p.36.

### 6.2 Facts you must hedge, and the hedge to use

- **First Carnatic War span.** Write "1740-48 (fighting reached India in 1746)" and cite SPEC20 p.75. Do not write "1746-1748" as the war's span without naming a source that says so.
- **Third Anglo-Maratha War span.** Write "1817-19" and cite SPEC20 p.137, or "1817-18" and cite KR p.1616. Do not present one as the only dating.
- **First Anglo-Mysore War start.** Write "1767-69 (some texts give 1766)".
- **Holkar numeral.** Write "the young Holkar ruler Malhar Rao" without a numeral, or state both numerals with their sources.
- **Khadki/Kirkee.** Write "Khadki (Kirkee)" and note that Spectrum prints "Khirki".
- **Salbai and Scindia.** Write "Scindia proposed the treaty and stood as its mutual guarantor", not "mediated".
- **Baji Rao II.** Write "settled at Bithur near Kanpur as a British pensioner", not "exiled".
- **Mysore territory 1792.** Write "about half", not a bare "half".
- **Bengal famine 1770.** Write "the famine of 1770", and do not call it the "Great Bengal Famine" or claim the dual system caused it, unless you obtain a source that does.
- **Paris 1763.** Write "restored the French settlements, after which French power in India was confined to trading enclaves", not "unfortified trading posts".
- **Awadh garrison.** Use C2's wording: Awadh maintained an English garrison at its own expense.
- **Nizamat.** Use C1's wording: the Company controlled nizamat through a deputy subahdar it nominated.

### 6.3 Facts you must not write at all until a source is obtained

- Battle of Pollilur.
- Officers Allard and Ventura, and any "French officers in the Khalsa" detail.
- "Battle of Guns" as a name for Gujarat.
- "June 1756" as the month Calcutta fell.
- Gun and ordnance factories at Munger.
- "Iron-cased" rockets.
- 29 March 1849 as the annexation date.
- "Treaty of Pondicherry" as a treaty name.
- Lally's siege of Madras.
- "Unfortified" as a treaty term.
- Mahidpur dated 21 December 1817 and placed in Ujjain district, as a single sourced statement.
- A British residency at Indore.
- Asirgarh as "the gateway to the Deccan" or as being in Burhanpur district.
- Any statement that a question is an MPPSC previous-year question.

---

## 7. Limits of this verification

1. **Scope.** Only the spec assertions in H16-S2 to H16-S6. H16-S1, the draft HTML and all other specs and chapters were not verified. Nothing here should be read as a whole-chapter clearance.
2. **Page numbers.** All locators are PDF page indices. Printed offsets are confirmed only for SPEC20 (minus 31) and AHI (minus 30). For KR, TN, UDAAN, REV and SHORT the printed page was not confirmed, so a printed-page citation built from my locator would be an inference, not a verification.
3. **Coverage of sources is not exhaustive.** I searched the extracted text of nine files by keyword and read only the pages that hit. A term's absence from extracted text is not proof of absence from the printed book: OCR errors, hyphenation and spelling variants can hide a real passage. Where I mark UNSUPPORTED, the safe reading is "not present in the sources I could search", not "false". The one exception is the architect's Anglo-Sikh claim, which is refuted positively by the presence of the narrative in four files.
4. **Unreadable files.** `Vision_2021_Modern_History.pdf` is encrypted and could not be opened. `6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` has no text layer; I read only its pages 2, 6 and 8 as images, so 23 of its 26 pages are NOT_CHECKED. `B_L_Grover...pdf` is a scanned book with a token text layer and was not usable. `Ishita_Banerjee_Dube...pdf` was sampled but not systematically searched. Four other modern files (governors, governors-general, viceroys, 1905-47 modules) are image-only and outside S2-S6.
5. **No OCR.** No OCR binary or Python binding exists on this machine. I did not install anything.
6. **No external checks.** No network calls, no model calls, no external databases. Nothing here is verified against a source outside this repository.
7. **Keyword verification only.** I did not read whole books. A claim marked SUPPORTED is supported by the page I cite; I did not check whether a later page in the same book contradicts it.
8. **The two architect claims.** Claim A (no MP local-history source) is confirmed in substance. Claim B (no source witnessing the Anglo-Sikh wars) is refuted. Neither claim should be carried forward as the architect worded it.
9. **What this file does not do.** It does not edit the spec, does not prescribe final prose, and does not certify that an author applied these corrections. Re-verification after authoring is a separate pass.
