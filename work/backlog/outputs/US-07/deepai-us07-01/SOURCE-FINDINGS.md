# US-07 bounded source-findings return: the two syllabus PDFs, and seven unresolved 1857 claims

**This is source-side research support. It is not independent review, not an acceptance, not a chapter edit and not a release decision.**

| Field | Value |
| --- | --- |
| Story | US-07, current source and syllabus evidence acquisition |
| Worker | DeepAI source-research subagent, one bounded deliverable (Part A syllabus locators, Part B seven claims) |
| Date of inspection | 2026-11-19 |
| Branch | `arena/deepai-master-factory` (checked, not switched) |
| Commit at inspection | `a44bf17a66291a3d8ca4a6df46f0ed8beff7c303` |
| Files written | this file only |
| Commits, pushes, mailbox writes | none |
| Temporary artifacts | per-page text dumps written under `scratch/` during the search and deleted before this return; no book, PDF or source file was modified |

**Two conventions used throughout.**

1. Printed page and PDF page are separate columns everywhere. Where a document prints a folio, the folio is quoted as observed on that page. Where a page carries no printed folio in its text layer, the printed-page cell reads `NOT_PRINTED` or `NOT_ESTABLISHABLE` and no offset is computed.
2. Quotations are verbatim except that typographic apostrophes are printed here as ASCII apostrophes and source en dashes as ASCII hyphens, to meet the repository ASCII and dash rules. Text-layer spacing artifacts inside a quote (for example `T ope`) are left as extracted and are not silently corrected.

---

## 1. Documents opened

Text-layer status is from `pypdf` extraction of the actual file. "Read" means I read extracted text from that file, not that I read every page closely.

| Path | Printed title, as printed | Pages | Text layer | Read status |
| --- | --- | ---: | --- | --- |
| `history/resource/modern/2.ModernHistory-syllabus (1).pdf` | "Modern Indian History / UPSC CSE / (Prelims + Mains) / Syllabus", page header on every page "UPSC CSE- Modern History Arti Chhawari" | 15 | yes, all 15 pages | FULLY_READ |
| `economy/resource/exam/State_Service_Syllabus_2020.pdf` | NOT_READ (no text layer, so no title could be read) | 37 | no, 0 characters on all 37 pages | NOT_READ |
| `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` | "A Brief History of Modern India by Rajiv Ahir I.P.S.", "Revised and Enlarged Edition 2019", SPECTRUM BOOKS (P) LTD. File name says 2020; printed edition line says 2019. Both recorded, not reconciled | 879 | yes | READ (1857 chapter, pages cited below) |
| `history/resource/modern/Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` | "A Brief History of Modern India by Rajiv Ahir I.P.S.", "Revised and Enlarged Edition 2017", "23rd Edition 2017", ISBN 81-7930-654-2, Price 365 | 805 | yes | READ (1857 chapter) |
| `history/resource/modern/Ishita_Banerjee_Dube_History_of_Modern_India.pdf` | "Ishita Banerjee-Dube / A History of Modern indiA", Cambridge University Press | 481 | yes | READ (1857 chapter and chronology) |
| `history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf` | "INDIAN HISTORY / SECOND EDITION / for Civil Services Main Examinations" | 2230 | yes | READ (revolt chapter, suppression table, glossary) |
| `history/resource/modern/Tamil_Nadu_Board_Class_12_History_Modern.pdf` | "Higher Secondary - Second Year", Government of Tamil Nadu textbook; every page carries "Download From : http://www.iasexamportal.com" | 203 | yes | READ (Dalhousie, 1857, 1858 administration chapters) |
| `history/resource/modern/Udaan_Modern_History_2021.pdf` | "UDAAN - Quick and Comprehensive Revision Series MODERN HISTORY", onlyias contact line | 104 | yes | READ (1857 revision tables) |
| `history/resource/modern/14.TheRevoltof1857.pdf` | "Arti Chhawari / The Revolt of 1857", page header "Arti Chhawari" | 7 | yes | FULLY_READ |
| `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` | PART III, THEMES IN INDIAN HISTORY (headings partly glyph garbled) | 178 | yes, but partly garbled | PARTIALLY_READ, see section 4 |
| `history/resource/modern/Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` | "Modern History Spectrum -Revision Notes Complete Notes Last Update - 14th Feb 2021", www.AroraIAS.com | 156 | yes | READ (searched only) |
| `history/resource/modern/Spectrum_Short_Notes.pdf` | as filed, no title page read | 83 | yes | SEARCHED ONLY |
| `history/resource/modern/1.MODERNHISTORYSlides (1).pdf` | as filed, slide deck | 215 | yes on most pages, 11 with no text | SEARCHED ONLY |
| `history/resource/exam/Modern_History_10000_MCQs.pdf` | question bank with Hindi and English stems | 145 | yes | SEARCHED ONLY |
| `history/resource/exam/MCQs_Based_on_History_NCERTs.pdf` | www.achieveias.co.in header | 150 | yes | SEARCHED ONLY |

Files opened only far enough to establish that they have no usable text layer are in section 4.

SHA-256 of the files cited in this return, computed by me with `sha256sum`:

| File | SHA-256 |
| --- | --- |
| `2.ModernHistory-syllabus (1).pdf` | `2c6db25fda723ca4537b5c161c7ad806e3787758ff048163131dac6eb2bdde6a` |
| `State_Service_Syllabus_2020.pdf` | `58d3eb67bc7d74e13a725fdba62394cb98bb5fe61ed4d7b3f764713aa12e67d1` |
| `Spectrum_Modern_India_2020_Edition.pdf` | `c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416` |
| `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` | `0ad305209e31b8e46a2d10e0842f002fafdb816c79cf334bae374a2f6dd4c58f` |
| `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` | `e63a3cb434cf770171af27028e53d101c6c0cd365d1aa553ec07a5bbe78d3852` |
| `Krishna_Reddy_Indian_History_Comprehensive.pdf` | `811bbccc1df5b70ecb07d00f2c05a15cb9f18fda29c16007bee454eb726f63d3` |
| `Tamil_Nadu_Board_Class_12_History_Modern.pdf` | `406006e0c62e019d12336bab48fae4fa129d25652ef45e5a5708231ff89f775d` |
| `Udaan_Modern_History_2021.pdf` | `fce9671c552b02d2a99aecbbdbf3790158ee5bf09dfb02726eff74fcdcf38714` |
| `14.TheRevoltof1857.pdf` | `45200dfb63cd55d924ed6de35a578fb9306b05d4c74a0ada8ea4343fdec5cfea` |
| `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` | `5c2388ca32fc240ec6540e558b809bc6a232061a8ec4f216f5c14fde61a850c6` |

---

## 2. Syllabus findings

### 2.1 `history/resource/modern/2.ModernHistory-syllabus (1).pdf`

| Field | Value, as observed in the file |
| --- | --- |
| Printed title | Page 1 reads, on separate lines: "Modern Indian History", "UPSC CSE", "(Prelims + Mains)", "Syllabus", and beneath it "-Arti Chhawari". Every page header reads "UPSC CSE- Modern History Arti Chhawari" |
| Issuing body or examination as printed | Examination named: "UPSC CSE (Prelims + Mains)". No commission, board, ministry or institute is named as issuer. The only name is an individual, Arti Chhawari |
| Date or edition printed | None printed. The only years in the text are chart axis years 2013 to 2019 on PDF page 2. PDF metadata carries `/CreationDate D:20200420132923`, `/Producer Online2PDF.com`, `/Creator Online2PDF.com`; metadata is not a printed date and is recorded as metadata only |
| Total pages | 15 |
| Text layer | readable on all 15 pages |
| Printed page numbers | NOT_PRINTED. No folio appears on any of the 15 pages; the only standalone numbers in the extracted text are chart axis values (0 to 4.5 and 0 to 16) on PDF page 2 |

What it says that bears on the revolt of 1857. The printed-page column reads NOT_PRINTED because the document prints no folios; the PDF page is the only locator it supports.

| PDF page | Printed page | Exact wording |
| ---: | --- | --- |
| 7 | NOT_PRINTED | "Revolt of 1857" (section heading), followed by "Nature of revolt", "Causes of revolt", "Economic Causes", "Political Causes", "Army discontent", "Socio-religious causes", "Reasons for the failure of revolt" with items "Lack of military expertise", "Lack of unified leadership", "Limited territorial spread", "No support from middle class/masses" |
| 8 | NOT_PRINTED | "Impact of War of 1857" followed by "GoI Act 1858", "Rule in the name of  Crown", "Governor General replaced by Viceroy", "Secretary of State", "Policies with respect to princely states", "Principle of subordinate rule", "Changes in army" |
| 6 and 8 | NOT_PRINTED | "Social reform movements of 19th century India ( Before 1857)" and "Social reform movements of 19th century India (after 1857)" |
| 15 | NOT_PRINTED | "1857 revolt- Rani Laxmi Bai" as one item under "Women in militant phase" |

What it says that bears on Madhya Pradesh regional history: NOT_STATED_IN_DOCUMENT. Term counts over the whole 15-page text: "Madhya" 0, "MPPSC" 0, "Bundelkhand" 0, "Malwa" 0, "Jhansi" 0. The single occurrence of "Central India" is on PDF page 12, in a twentieth-century list: "Punjab-NWFP-Central India" under "Militant Nationalism in 1920's". That is not regional history of Madhya Pradesh and it says nothing about 1857.

Marks, weightage, word limits, question counts and paper structure. NOT_STATED_IN_DOCUMENT. The document lists topics only. PDF page 2 does carry a heading "Relevance in Prelims and Mains Examination" over two bar charts whose extracted axes read 0 to 4.5 by year for 2013 to 2019 and 0 to 16 by year for 2013 to 2019, legend "UPSC CSE Prelims" and "UPSC CSE Mains". The axis quantities have no printed label in the text layer, so I cannot say what they count and I report no weightage from them.

Scope caution that follows from the above: this file is a coaching educator's topic outline for the UPSC Civil Services Examination. It is not an MPPSC syllabus, not a state service syllabus, and not an official commission document. Nothing in it can be used as evidence about the MPPSC modern Indian history syllabus.

### 2.2 `economy/resource/exam/State_Service_Syllabus_2020.pdf`

| Field | Value |
| --- | --- |
| Printed title | NOT_READ. The file has no text layer on any page, so no title was read |
| Issuing body or examination as printed | NOT_READ |
| Date or edition printed | NOT_READ. PDF metadata: `/Creator PaperStream Capture 1.5`, `/Producer PFU PDF Library 1.2.1`, `/CreationDate D:20201230162730+05'30'`. These identify capture software and a metadata timestamp, not a printed date or edition |
| Total pages | 37 |
| Text layer | NO. `pypdf` returns 0 characters on all 37 pages. Each page holds one full-page JPEG, /Width 1640 /Height 2353 /Filter DCTDecode, so each page is a scan image |
| Printed page numbers | NOT_ESTABLISHABLE from this file. Because no page yields any text, no printed folio from any of the 37 pages can be read. The PDF page labels run 1 to 37 and are page indices, not printed folios |
| Read status | NOT_READ |

What it says about the 1857 revolt and about Madhya Pradesh regional history: NOT_READ, therefore NOT_REPORTED. I did not OCR this file. No OCR engine or PDF renderer is installed in this environment: `tesseract` is not on PATH, and the Python modules `fitz` (PyMuPDF), `pdf2image` and `pytesseract` are all absent, so the pages could not be rasterised or recognised here. I therefore cannot quote any syllabus wording from this document, cannot state which unit or paper covers modern Indian history, and cannot state any marks, word limit, question count or paper structure, because none of it was read. I also cannot say the document does not contain such wording; I can only say it was not read.

Consequence for US-07: the state-service syllabus acquisition is still open. This file is a real, present, 37-page scanned document, and it is the only file in the repository filed as a state service syllabus, but no word of it is machine-readable in this environment, and I did not visually read it either.

---

## 3. The seven claims

Verdict vocabulary: FOUND means an opened document states the substance with a locator. FOUND (partial) means one conjunct of the claim is established and another is not. NEAR_MISS means the document states something adjacent, given in one sentence. NOT_FOUND means no opened document states it, with the commands in section 6.

| # | Claim | Verdict | Evidence with locators | Note |
| ---: | --- | --- | --- | --- |
| 1 | Charkhari's chief stayed with the British in 1857 and rebel columns attacked Charkhari for that reason | NOT_FOUND | No occurrence of Charkhari, Charkharee or Churkaree in any of the 27 PDF text extractions, which cover all 25 files in `history/resource/modern` (24 of them extracted; `Vision_2021_Modern_History.pdf` is encrypted), Krishna Reddy, and two MCQ compilations. Nearest loyalty statements: Spectrum 2020, PDF page 209, printed page 178, "Rulers who did not participate included the Sindhia of Gwalior, the Holkar of Indore, the rulers of Patiala, Sindh and other Sikh chieftains and the Maharaja of Kashmir"; the same list verbatim at `14.TheRevoltof1857.pdf`, PDF page 5, printed page NOT_PRINTED | The claim appears in this repository only as an author-side assertion: `history/book/src/17-great-revolt-1857.html` line 550, "Charkhari, whose chief stayed with the British, was attacked by rebel columns for that reason". A repository document asserting it is not a source establishing it. No document I opened names Charkhari in 1857 at all |
| 2 | Rose defeated the relieving force at the Betwa on 1 April 1858 (the date is the contested part) | NOT_FOUND | No battle of the Betwa in any opened document. The two "Betwa" hits in Krishna Reddy are unrelated: PDF page 56 (Chalcolithic Malwa, "the Chambal, Kali Sindh, Narmada, Sipra, Betwa and other rivers") and PDF page 753 (Deogarh Dashavatar temple "on the banks of River Betwa"). None of the 27 extractions contains "Betwa" together with Rose, Jhansi or 1858 | Nearest dated material is the siege of Jhansi, and it conflicts: Ishita printed page 120, PDF page 136, "March 19- ... April 3 of Jhansi" (a two-line table cell reading "March 19" then "April 3", siege and capture by Rose); Tamil Nadu Board, PDF page 63, printed pages 106 and 107, "Sir Hugh Rose defeated Tantia Tope and stormed Jhansi on 3 April 1858"; Krishna Reddy, PDF page 1910, printed page NOT_ESTABLISHABLE, "Jhansi's recapture by Sir Hugh Rose on 4th April, 1858". So the documents disagree on 3 or 4 April for Jhansi and none of them puts Rose at the Betwa on 1 April |
| 3 | Rose defeated the coalition at Kunch and Kalpi in May 1858 (Kunch contested; Kalpi asserted with two conflicting dates) | NEAR_MISS | Kunch: no occurrence of Kunch or Koonch in any of the 27 extractions. Kalpi: Ishita printed page 120, PDF page 136, "April 22 Kalpi:(Gathering place of rebels under the Rani and Tantia T ope.) Captured by British." | The one dated Kalpi statement I found is 22 April 1858, not May 1858, and it is a British capture of a rebel gathering place, not a defeat of a coalition at Kunch and Kalpi. The 27 extractions contain no other Kalpi entry in a revolt context. On this evidence the May 1858 date, and Kunch as a named action, remain unsourced |
| 4 | Gwalior was retaken on 20 June 1858, and the campaign lasted twenty days | FOUND (partial) | Date part, two independent secondary texts. Krishna Reddy, PDF page 1910, printed page NOT_ESTABLISHABLE: "death of Rani on 17th June, 1858 and recapture of Gwalior by Rose on 20th June." Udaan, PDF page 22, printed page 18, table cell: "Hugh Rose  Suppressed the revolt at Jhansi and recaptured Gwalior on 20th June, 1858." | The twenty-day duration is NOT_FOUND: no extraction contains "twenty days", "twenty-day" or "20 days" in any context. Other dates for the same fighting differ: Ishita printed page 120, PDF page 136, "June 16-21 Gwalior: British take city and defeat fleeing rebels at nearby Jaura-Alipur"; Spectrum 2020 printed page 176, PDF page 207, "Gwalior was recaptured by the English in June 1858" (no day). Printed pages for the two supporting citations are separately established: Udaan prints 18 on that page, Krishna Reddy prints no folio in its text layer |
| 5 | The Sagar and Narmada territories were administered by a commissioner at Jabalpur before 1861 | NEAR_MISS | No extraction contains "commissioner at Jabalpur", "Saugor", "Nerbudda", or "Sagar and Narmada". Nearest statements: Tamil Nadu Board, PDF page 36, printed pages 57 and 58 (the page is a two-page spread carrying both folios), "The new province was governed by a Chief Commissioner from 1861"; Ishita printed page 111, PDF page 127, "the Sagar and Narbada territories" described as backward tracts settled with colonists | The Tamil Nadu sentence places a Chief Commissioner over the new Central Provinces from 1861, which is a different office, a different date and no named place. The Ishita sentence names the territories and says nothing about their administration. No document establishes a Jabalpur commissionership before 1861. The adjacent repository assertion is `polity/01b-crown-rule.html` line 5538, which states the Saugor and Nerbudda Territories were "the strip of central India that had been administered from the North Western Provinces", and does not name a commissioner at Jabalpur either |
| 6 | Rani Lakshmibai's retainers cremated her body before the British reached it | NOT_FOUND | No extraction links cremation, pyre, funeral or samadhi to Lakshmibai. The only "cremat" and "cremation" hits are the anti-sati campaign, for example Spectrum 2020, PDF page 239, printed page 208, "He also visited the cremation grounds, organised vigilance groups and filed counter petitions to the government during his struggle against sati." Death is reported without any disposal of the body: Tamil Nadu Board, PDF page 63, printed pages 106 and 107, "The Rani of Jhansi died a soldier's death on 17 June 1858"; Krishna Reddy, PDF page 1910, printed page NOT_ESTABLISHABLE, "death of Rani on 17th June, 1858" | The repository asserts the cremation at `history/book/src/17-great-revolt-1857.html`, and the H17 claim map already records it as UNSUPPORTED at S5-16. My search of the external corpus finds no document that describes the disposal of her body, so the claim has no source in what I opened |
| 7 | Tantia Tope was captured and the circumstances of his statement at his trial, specifically whether any record shows him refusing to implicate others | NEAR_MISS | Capture and execution are documented, in conflicting circumstances. Spectrum 2020, PDF page 208, printed page 177, "His close associate Tantia Tope escaped into the jungles of central India, but was captured while asleep in April 1859 and put to death." Krishna Reddy, PDF page 1910, printed page NOT_ESTABLISHABLE, "he was betrayed by Man Singh (a feudatory of Sindhia) and was executed by the British on 18th April 1859." Krishna Reddy, PDF page 1907, printed page NOT_ESTABLISHABLE, table cell "Betrayed and executed in 1859 in M.P." Tamil Nadu Board, PDF page 63, printed pages 106 and 107, "Tantia Tope was captured and hanged on charges of rebellion and murder in the massacre of Kanpur." | No opened document mentions a trial, a statement by him at a trial, or any refusal to implicate others. The capture circumstances themselves conflict: taken asleep (Spectrum) against betrayed by Man Singh (Krishna Reddy). On the specific question asked, whether any record shows him refusing to implicate others, the corpus is silent, and a secondary teaching text's silence is not a record that no such record exists |

Counts: FOUND 0, FOUND (partial) 1 (claim 4), NEAR_MISS 3 (claims 3, 5, 7), NOT_FOUND 3 (claims 1, 2, 6).

What changed against the existing claim map, `work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md`. That map records S4-42, S5-02, S5-06, S5-16 and the Kalpi effects as UNSUPPORTED with "None found". After searching the external corpus, claim 4's date now has two independent secondary witnesses (Krishna Reddy and Udaan), claim 3 gains a conflicting dated Kalpi statement (22 April 1858, Ishita) that the chapter's "May 1858" does not match, claim 7 gains documented capture and execution but still no trial record, and claims 1, 2, 5 and 6 remain unsupported by anything I opened. No grade in the claim map is mine to change; this is evidence for the row owners.

---

## 4. Documents that could not be read, and why

| Document | Why |
| --- | --- |
| `economy/resource/exam/State_Service_Syllabus_2020.pdf` | Image only. 0 characters in 37 pages; each page one JPEG 1640 by 2353. Not OCRed; no OCR engine or rasteriser installed |
| `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` | Body is image only. All 616 pages return the same 73-character watermark line, "Join Our Telegram Channel  https://t.me/UPSCMaterials For Instant Updates", and no page exceeds 74 characters. Not one word of Grover's text is present in the text layer, so nothing from this file could be searched or quoted, including anything it may say about Charkhari, the Betwa, Kunch or Kalpi |
| `history/resource/modern/Vision_2021_Modern_History.pdf` | `pypdf` raises `FileNotDecryptedError: File has not been decrypted`. The file is encrypted and I did not attempt to decrypt or guess a password |
| `history/resource/modern/15.tribalandpeasantsrevolt.pdf` | No text layer: 34 characters across 2 pages, no page above 5 characters |
| `history/resource/modern/12.NewspapersandJournals.pdf` | No text layer: 34 characters across 2 pages |
| `history/resource/modern/3.Governors1773-1828infographic.pdf` | Image only: 85 characters across 5 pages |
| `history/resource/modern/4.GGofIndia1833-1856infographics.pdf` | Image only: 68 characters across 4 pages |
| `history/resource/modern/5.Viceroys1856-1948infographics.pdf` | Image only: 171 characters across 10 pages |
| `history/resource/modern/6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` | Image only: 459 characters across 26 pages |
| `history/resource/modern/8.ModernHistory-1905-1918supM.pdf` | Image only: 243 characters across 14 pages |
| `history/resource/modern/9.ModernHistory-1918-27supM.pdf` | Image only: 153 characters across 9 pages |
| `history/resource/modern/10.ModernHistory-1927-35supM.pdf` | Image only: 513 characters across 29 pages |
| `history/resource/modern/11.ModernHistory-1935-47supM.pdf` | Image only: 531 characters across 30 pages |
| `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` | Text layer present but partly garbled: on PDF page 36, 831 of 3208 characters are non-ASCII characters drawn from symbol-font ranges rather than Latin text. Readable English passages sit beside gibberish, and the file returns zero hits for "Jhansi" and "Kanpur", which a Class 12 modern history textbook would not plausibly lack. A negative result from this file is therefore not reliable evidence of absence, and I use it for no claim above. Recorded as PARTIALLY_READ |

Rights and access statements observed in the readable files, recorded because US-07 asks for them:

- `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf`, PDF page 2: "(c) 2017 Reserved by SPECTRUM BOOKS PVT. LTD. No part of this publication may be reproduced in any form or by any means without prior permission of the publishers."
- `Ishita_Banerjee_Dube_History_of_Modern_India.pdf`, PDF page 2: "(c) Ishita Banerjee-Dube. This publication is in copyright. Subject to statutory exception and to the provisions of relevant collective licensing agreements, no reproduction of any part may take place without the written permission of Cambridge University Press".
- `Tamil_Nadu_Board_Class_12_History_Modern.pdf`: every page footer reads "Download From : http://www.iasexamportal.com", so the copy in this repository is an aggregator download of a government textbook, not a government copy.
- `Spectrum_Modern_India_2020_Edition.pdf`, `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` and `Krishna_Reddy_Indian_History_Comprehensive.pdf` carry channel watermarks in the page text (for example "t.me/Ebooks_Encyclopedia27. t.me/Magazines4all" and "https://t.me/PDF4Exams").

Possession of these files is not permission to redistribute them, and no long passage is reproduced here: the longest quotation in this return is one table cell.

---

## 5. What this work does not establish

- It does not establish any claim from a primary source. Every document that supported anything here is a secondary teaching text: a coaching revision series, a commercial textbook, a state board textbook or a Civil Services guide. No gazetteer, despatch, court martial record, trial transcript, contemporary newspaper or archival file was opened, and none is present in the directories I searched.
- It does not establish the MPPSC syllabus. The one file filed as a state service syllabus is a scan I could not read, and the other syllabus file is a UPSC-oriented coaching outline. So there is no syllabus wording in this return about the 1857 revolt or about Madhya Pradesh regional history from an official state service document. The repository request `economy/research/requests/RR-08-syllabus-notification-pattern-lock.md` still reads "Status: NOT_STARTED", which is consistent with that.
- It does not establish any marks weightage, word limit, question count or paper structure for any examination. Neither syllabus states them in anything I read, so each of those fields is NOT_STATED_IN_DOCUMENT or NOT_READ, and none is inferred.
- It does not establish that claims 1, 2, 5 and 6 are false. It establishes that no document I opened states them. Search failure is not evidence of absence, and the corpus is thin: Grover, the most detailed narrative history in the folder, is unreadable here, eleven of the 27 extracted files carry no usable text (ten image-only, and Grover watermark-only), one more, NCERT, is partly garbled, and the state service syllabus is a scan.
- It does not establish that the twenty-day Gwalior duration is false. It establishes that no opened document states a duration at all.
- It does not reconcile the date conflicts it found. The documents disagree on Jhansi (3 April against 4 April), on Gwalior (16 to 21 June, against a bare 20 June), on the Rani's death (17 June in three texts, "June 1858" elsewhere), and on Tantia Tope's capture (asleep against betrayed). Recording a conflict is not resolving it.
- It does not audit the chapter. It does not edit `history/book/src/17-great-revolt-1857.html`, does not alter any claim-map grade, and does not touch the staged chapter. Claims are cited to the chapter only to show that the repository asserts them; that assertion is not source evidence.
- It is not independent review, not peer challenge, not a reviewer verdict and not acceptance. No reviewer, architect or owner decision was observed for any row.
- It says nothing about learner comprehension, teaching quality, layout, accessibility or print behaviour.

---

## 6. Search log

All commands were run from the repository root, `C:/Users/AkshatSinha/Documents/avd/mppsc avd`. Extraction was to temporary files under `scratch/`, deleted afterwards.

1. Page counts, metadata and first-page text of the two Part A documents:
   `python -c "import pypdf; r=pypdf.PdfReader('history/resource/modern/2.ModernHistory-syllabus (1).pdf'); print(len(r.pages), r.metadata); print(r.pages[0].extract_text())"` and the same for `economy/resource/exam/State_Service_Syllabus_2020.pdf`.

2. Text-layer census of the 37-page scan, per page, and object inspection of page 1:
   `python -c "import pypdf; r=pypdf.PdfReader('economy/resource/exam/State_Service_Syllabus_2020.pdf'); [print(i+1,len(p.extract_text() or '')) for i,p in enumerate(r.pages)]"`, then `pg.get('/Resources')['/XObject']` to read subtype, width, height and filter of the single image on each page.

3. Full-page-preserving extraction of every history PDF, with a page marker before each page:
   `python` loop over `glob.glob('history/resource/modern/*.pdf')` and `history/resource/exam/Krishna_Reddy_Indian_History_Comprehensive.pdf`, writing `\n<<<PDFPAGE n>>>\n` plus `page.extract_text()` to `scratch/_txt/<name>.txt`, and printing page count, character count and count of pages with fewer than 5 characters. Result table is in sections 1 and 4. Krishna Reddy needed two passes, 2230 pages, because one pass exceeded the 300-second limit.

4. Keyword census across all extractions, both spellings:
   `python` loop counting `re.findall(kw, text, re.I)` for Charkhari, Charkharee, Churkaree, Betwa, Betwah, Kunch, Koonch, Kalpi, Kalpee, Jabalpur, Jubbulpore, Nerbudda, Narbada, Narmada, Saugor, Sagar. Then `grep -ric "Charkhari" scratch/_txt/` and the same for Betwa, Kunch, Kalpi, Gwalior, cremat, Jabalpur, Nerbudda, Narmada, Tantia, Tatya.

5. Context dump for every hit of Kalpi, Betwa, Kunch, Charkhari:
   `python` re-splitting the extraction on `<<<PDFPAGE (\d+)>>>` and printing 260 characters either side of each match. Kalpi produced hits only in Ishita, PDF pages 136 and 137. Betwa produced hits only in Krishna Reddy, PDF pages 56 and 753, both unrelated. Kunch and Charkhari produced none.

6. Campaign-duration search:
   `python` regex loop over all extractions for `twenty[- ]?days`, `20 days`, `twenty[- ]one days`, `twenty[- ]day`, `Gwalior campaign`. No match in any file.

7. Cremation search:
   `python` regex loop over all extractions for `cremat|pyre|funeral|samadhi`, then reading every hit in context. All hits concern sati, the 1857 Lucknow siege relief, or unrelated funerals.

8. Tantia Tope trial search:
   `python` loop over Ishita, Spectrum 2020, Tamil Nadu Board and Spectrum revision notes, matching `(Tantia|Tatya|Tantiya).{0,300}` and filtering for `trial|statement|implicat|confess|betray|hanged|execut|refus`.

9. Administrative-history search for claim 5:
   `python` loop over Spectrum 2020, Tamil Nadu Board, Ishita and NCERT for `Central Provinces`, `commissioner`, `Saugor`; plus `grep -ric "saugor|nerbudda|sagar and narmada|commissioner at jabalpur" scratch/_txt/*.txt`, which returned no file with a hit.

10. Repository-side search, to separate what the repository asserts from what a source establishes:
    `grep -ril "charkhari" --include=*.md --include=*.html --include=*.txt .` and the same for `betwa`; `grep -n -i "charkhari\|betwa\|kunch\|cremat\|jabalpur\|tantia\|kalpi" work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md`; `grep -rn -i "commissioner at jabalpur\|Commissioner of the Saugor\|Saugor and Nerbudda" --include=*.html --include=*.md .`, which hit only `history/book/src/17-great-revolt-1857.html` line 446 and `polity/01b-crown-rule.html` lines 5538, 5839 and 5872.

11. Hash and environment checks:
    `sha256sum` over the ten files cited in section 1; `python -c "import importlib; [importlib.import_module(m) for m in ('fitz','pymupdf','pdf2image','pytesseract')]"`, which failed for all four, and `which tesseract`, which found nothing, which is why no OCR was run; `git rev-parse HEAD`; `git branch --show-current`.

12. Printed-folio checks. For each page cited, the first and last non-empty lines of that page were printed and the folio read off them, never computed: Spectrum 2020 PDF 206 to 209 give 175 to 178; Spectrum Brief PDF 222 and 223 give 193 and 194; Ishita PDF 127, 135, 136 and 137 give 111, 119, 120 and 121; Udaan PDF 22 gives 18; Tamil Nadu Board PDF 36 gives the two folios 57 and 58 of a spread; `2.ModernHistory-syllabus (1).pdf` gives none on any of its 15 pages; Krishna Reddy's text layer carries no folio on any page checked, and its PDF page labels are the page index 1 to 2230, not printed folios.
