# Audit against the source PDFs in `polity/resource/`

*24 October 2026. The earlier audit measured the chapter against Laxmikanth's text in
`corpus/`. That was the wrong instrument. This one measures it against the books actually
filed in `polity/resource/`.*

---

## 1. What is in the folder, and what could be read

| File | Pages | Text layer | Use for chapter 1 |
|---|---|---|---|
| Indian Polity 8e (M Laxmikanth) | 1198 | yes | the base text, ch. 1 pp. 25–35 |
| Laxmikant 8th edition (second copy) | 1186 | yes | duplicate of the above |
| Vision Polity 2021 (1).pdf | 263 | yes | constitutional development section, pp. 54–58 |
| SAMPOORNA Indian Polity 1 (onlyIAS) | 322 | yes | chapters on Company and Crown rule |
| SAMPOORNA Indian Polity 2 (onlyIAS) | 222 | yes | same, second volume |
| Polity Notes Manuj Jindal AIR 53 | 250 | yes | condensed constitutional history |
| Indian Polity Quick Revision (AKS IAS) | 68 | yes | revision tables |
| Indian Polity Short Notes (IAS Network) | 103 | yes | revision tables |
| INDIAN POLITY HINDI NOTES (IAS Network) | 120 | yes | Hindi equivalents of the terms |
| UPSC Prelims 2026 Magnum CA (PMF IAS) | 105 | yes | current affairs, 2024 to 2026 |
| VISION IAS PT-365 POLITY 2022 | 60 | yes | current affairs, 2021 to 2022 |
| JN Pandey, Constitution | 550 | partial | missions of 1942 to 1946 |
| Introduction to the Constitution, D D Basu | 248 | **no, scanned** | not machine readable in this pass |
| Polity and Governance 2021 (Vision IAS) | 98 | **no, scanned** | not machine readable in this pass |
| Polity Part 1 to 4 (Vision 2021) | 4 vols | **encrypted** | cannot be opened without the key |
| 7. Polity complete Hand Written | 96 | no, images | not machine readable |
| Khan sir_Polity | 96 | no, images | duplicate of the handwritten file |
| M Laxmikanth Notes by Raj Holkar | 64 | no, images | not machine readable |
| Polity Notes.docx | — | 151 characters | content sits in tables or images |
| Polity short Notes.docx | — | 5,111 characters | same |

**Nine of the twenty-three files can be read by machine.** The rest are scans, images or
encrypted. This limits what an automated audit can honestly claim, and the limits are set
out in section 4 below.

---

## 2. Method

For every readable book, the pages that mention the constitutional milestones were
extracted, and the milestones each book actually names were counted: Regulating Act,
Charter Acts, Pitt, Board of Control, Morley, Minto, Montagu, Chelmsford, dyarchy, Simon
Commission, Communal Award, Poona Pact, Government of India Act 1919 and 1935, Federal
Court, Reserve Bank, Lee Commission, White Paper, Objectives Resolution, Cabinet Mission,
Cripps, Wavell, Lucknow Pact, Round Table, Nehru Report, Jinnah's fourteen points. The
same list was then searched in the chapter.

## 3. Result: four topics were missing, and are now added

| Topic | Where the books carry it | Was it in chapter 1 | Action |
|---|---|---|---|
| **Cripps Mission, 1942** | JN Pandey, Manuj Jindal | No | Added to §1.18 |
| **Wavell Plan and the Simla Conference, 1945** | JN Pandey | No | Added to §1.18 |
| **Cabinet Mission, 1946, and its three tier arithmetic** | Manuj Jindal, JN Pandey | Mentioned in passing only | Added to §1.18 with the numbers |
| **Objectives Resolution, 13 December 1946** | OnlyIAS 1 | No | Added to §1.18, with its adoption on 22 January 1947 |

Everything else on the list was already present, including Lee Commission, White Paper,
Chamber of Princes, Federal Court, Reserve Bank, Poona Pact, Communal Award, Nehru Report,
fourteen points, Round Table, and the statutory commission clause of 1919.

**One factual error was found while checking §1.18 against the books.** The chapter said
that Mountbatten "arrived as Viceroy on 21 February 1947". The date of Attlee's declaration
was 20 February 1947; Mountbatten was appointed in March and took office on 24 March 1947.
The sentence now reads that he was appointed Viceroy in March 1947.

---

## 4. What this audit can and cannot say

**It can say** that every milestone named in the readable books is now named in the
chapter, and that four that were missing are present.

**It cannot say** that the chapter matches D D Basu, JN Pandey in full, Vision IAS or the
four Vision volumes, because those files cannot be read by machine here. Three options
exist for them:

1. **OCR.** Install `tesseract` and run the scanned files through it, then audit properly.
2. **Manual page references.** Take the chapter headings from the printed contents pages
   and check them by hand.
3. **Audio or image review.** The handwritten notes cannot be audited except by reading
   them.

Until one of these is done, the claim must be stated precisely: **chapter one covers every
milestone in the nine readable books; the five unreadable books are not covered by this
audit, and no claim is made about them.**

---

## 5. What the readable books do better than the chapter, and what to borrow

| Book | Its strength | What the chapter should take |
|---|---|---|
| Vision IAS, Polity 2021 | A one page timeline of 1773 to 1947 with the governing purpose of each Act in a phrase | Keep the timeline as a single plate, above the detailed sections |
| OnlyIAS, Sampoorna 1 | Short numbered answer frameworks after each Act | Convert the fourteen distinctions into answer skeletons |
| Manuj Jindal | The shortest accurate statement of each Act, useful for revision | Use as the model for the lexicon |
| AKS, Quick Revision | Tables that fit on one screen | The Company grid already follows this discipline |
| JN Pandey | The political narrative of 1942 to 1946 | Now borrowed for §1.18 |
| PMF IAS, Magnum CA 2026 | Dated current affairs, item by item | The format for current affairs window 2 |
| PT-365 Polity 2022 | Current affairs as question and answer | Format for the PSC drill |

---

## 6. Outstanding against the folder

1. **Current affairs from the two CA books is not yet mined.** PMF IAS 2026 and PT-365
   2022 are in the folder and readable, and window 2 of §1.24 has three items. This is the
   single largest unexploited source in the folder.
2. **Vision IAS Part 1 to 4 remain unopened** because of encryption. If the password is
   known, they should be added to the audit.
3. **D D Basu and the handwritten notes** need OCR before any claim can be made.
4. **The two .docx files** hold their content in tables or images; they need a different
   extraction route.
