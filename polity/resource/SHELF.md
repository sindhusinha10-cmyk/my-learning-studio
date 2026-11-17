# The shelf, measured

Every volume in `polity/resource/`, opened on 29 October 2026 and measured, rather than described from memory. This file replaces the grouped table in `README.md`, which had three rows that were wrong.

**How the numbers were taken.** `pymupdf` was installed, every PDF was opened, and text was read from a sample of about 12 pages spread across each volume; the characters per page in the table is the mean of that sample. A volume with fewer than 5 characters a page has no text layer at all and needs OCR. A volume with fewer than 100 has a text layer that is a scan of a scan. The full measurement is reproducible: the same library reads any volume on demand.

**Why this matters for the book.** Six volumes are authorities a block may cite: Laxmikanth (the spine), Basu, J.N. Pandey, S.G. Subramanian, the Constitution and the law reports. The rest are finders: they point at a fact, they never become the source of a sentence, and no coaching name, channel or topper's notes may appear in the book. A finder with no text layer is worthless, so the OCR queue at the bottom is not housekeeping: it is the difference between a volume being readable and being a paperweight.

## 1. The thirty volumes, measured

Forty six files, thirty unique volumes: ten files are byte identical copies of another file on the same shelf.

| Volume | Pages | MB | Characters a page | Text layer | Role | Verdict |
|---|---:|---:|---:|---|---|---|
| 22.)  Polity Part-1  (Vision-2021).pdf | 263 | 6 | 2846 | yes | contemporary | Vision 2021 Part 1, Mains framing and governance. Usable as a finder; never quoted by name. |
| 23.)  Polity Part-2    (VISION-2021).pdf | 241 | 4 | 2996 | yes | contemporary | Vision 2021 Part 2, the same role. |
| 24.)  Polity Part-3   (VISION-2021).pdf | 140 | 3 | 3604 | yes | contemporary | Vision 2021 Part 3; byte identical to `Vision Polity 2021 (3).pdf`. |
| 25.)  Polity Part-4   (VISION-2021).pdf | 178 | 4 | 3426 | yes | contemporary | Vision 2021 Part 4, the same role. |
| 7. Polity complete Hand Written.pdf | 96 | 11 | 15 | image only, no usable text | unusable | Handwriting, 15 characters a page. Identical file to Khan sir below. No OCR value. |
| A Complete Solution to Important Judgements and Their Significance for | 61 | 1 | 2093 | yes | finder | Judgment summaries, 61 pages. A finder for the case list; the judgment itself is the authority. |
| Ghatna Chakra Preview Purvavlokan Polity 2026 Indian Polity and Govern | 530 | 10 | 3465 | yes | finder | 530 pages of MPPSC style questions. The best single volume for the State paper’s phrasing; no fact is taken from it. |
| INDIAN POLITY HINDI NOTES BY IAS NETWORK.pdf | 120 | 5 | 2046 | yes | finder | Hindi terminology only. |
| INDIAN POLITY SHORT NOTES BY IAS NETWORK.pdf | 103 | 2 | 2076 | yes | finder | Short notes, uncorroborated. Skim only. |
| Indian Constitution  Indain Polity For Civil Service Preliminary  Main | 521 | 5 | 2904 | yes | authority-2 | S.G. Subramanian, 521 pages. Doctrine and case detail; citable as a standard text. |
| Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 1198 | 14 | 2296 | yes | spine-2 | Laxmikanth, second scan of the 8th edition. Use when the spine has a bad page. |
| Indian Polity (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 1646 | 52 | 1309 | yes | spine-old | A different and earlier edition of the same book, 1,646 pages, McGraw Hill. Page numbers do not transfer to the spine. |
| Indian Polity Quick Revision (for Competitive Exams) (AKS IAS) (z-libr | 68 | 4 | 3389 | yes | finder | Revision lists only. |
| Introduction To The Constitution Of India (Dr. Durga Das Basu) (z-libr | 513 | 96 | 1 | no, image only | doctrine-ocr | Basu, 513 pages, image only. The fuller of the two copies and the one to OCR after the short one. |
| Introduction to the Constitution of India by D D Basu (z-lib.org).pdf | 248 | 47 | 0 | no, image only | doctrine-ocr | Basu, 248 pages, image only. OCR in progress on this copy. |
| JN Pandey - constitution (JN Pandey) (Z-Library).pdf | 550 | 4 | 1793 | yes | authority-2 | J.N. Pandey, 550 pages. Doctrine and case detail; citable. |
| Laxmikant 8th edition (M. Laxmikant) (z-library.sk, 1lib.sk, z-lib.sk) | 1186 | 18 | 2203 | yes | spine | The spine: Laxmikanth, 8th edition, 1,186 pages, `laxmikanth-index.md` gives the chapter map. |
| M.Laxmikant Polity Notes By Raj holkar.pdf | 64 | 34 | 21 | image only, no usable text | unusable | Handwriting, 21 characters a page. No OCR value. |
| Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Librar | 98 | 80 | 0 | no, image only | contemporary-ocr | 98 pages, image only, the only Vision volume with no text layer. OCR queued. |
| Polity (Ufaber, UPSC Pathshala) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 658 | 3 | 956 | yes | finder | 658 pages, 956 characters a page: a slide deck rather than prose. Low value per page. |
| Polity Notes Manuj Jindal AIR 53.pdf | 250 | 29 | 1148 | yes | finder | Answer structure and register. 29 MB for 250 pages, mostly headings. |
| SAMPOORNA INDIAN POLITY AND CONSTITUTION 1 (onlyIAS) (Z-Library).pdf | 322 | 72 | 3589 | yes | finder | Tables and cross-checks. |
| SAMPOORNA INDIAN POLITY AND CONSTITUTION 2 (onlyIAS) (Z-Library).pdf | 222 | 15 | 3064 | yes | finder | Tables and cross-checks, second volume. |
| The Polity  Governance Compendium for IAS Prelims General Studies CSAT | 220 | 22 | 4651 | yes | finder | 4,651 characters a page, the densest volume on the shelf. Prelims trap patterns. |
| UPSC 2026 Udaan 500+ Indian Polity (Physics Wallah) (z-library.sk, 1li | 98 | 55 | 2746 | yes | finder | Question bank, 98 pages. |
| UPSC CSE Smash Mains 2026 X-Factor Notes Indian Polity (CivilsDaily IA | 331 | 14 | 3275 | yes | finder | Mains framing, 331 pages. |
| UPSC Mindmap Indian Polity (Physics Wallah) (z-library.sk, 1lib.sk, z- | 134 | 96 | 2866 | yes | finder | Mindmaps, 96 MB for 134 pages. Diagrams only, no prose to quote. |
| UPSC Prelims 2026 Magnum CA Yearly Polity and Governance (PMF IAS) (z- | 105 | 38 | 2608 | yes | freshest | The freshest volume: 105 pages, 2026 current affairs. On 29 October it supplied the 16th Finance Commission lead that corrected chapter 18. |
| UPSC Udaan 2026 Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib. | 158 | 34 | 3473 | yes | finder | 158 pages, 3,473 characters a page. Course notes. |
| VISION IAS PT-365 POLITY 2022@UPSC_SUCCESS_TIME1.pdf | 60 | 11 | 2235 | yes | finder | 60 pages, the `why in the news` idiom and Prelims trap patterns. |

## 2. The three rows in `README.md` that were wrong

1. **The four Vision 2021 parts are not encrypted.** The README said "encrypted, locked, ask for an unlocked copy". All four open without a password and carry 2,846 to 3,604 characters a page: 822 pages of the contemporary layer were declared unusable while being perfectly readable. This is the largest single error on the shelf.
2. **There are two Basu copies and both are image only.** The README listed the 248 page copy as image only and did not mention the 513 page copy, which is the fuller of the two and equally unsearchable.
3. **`Khan sir_Polity.pdf` and `7. Polity complete Hand Written.pdf` are the same file**, byte for byte. The README counts them as two volumes of handwriting; there is one, and it is unreadable at 15 characters a page.

Two further entries were missing altogether: `Polity Governance 2021 in English (Vision IAS)`, 98 pages, image only; and `Indian Polity (M Laxmikanth)`, 1,646 pages, a different and earlier edition whose page numbers do not transfer to the spine.

## 3. The ten copies, and which one is canonical

| Copy | Of | Note |
|---|---|---|
| `vision/22.) Polity Part-1 ...`, `vision/Vision Polity 2021 (1).pdf` | `22.)  Polity Part-1 (Vision-2021).pdf` | three identical files of one volume |
| `vision/23.) Polity Part-2 ...` | `23.)  Polity Part-2 (VISION-2021).pdf` | |
| `vision/24.) ...`, `vision/Vision Polity 2021 (3).pdf` | `24.)  Polity Part-3 (Vision-2021).pdf` | |
| `vision/25.) Polity Part-4 ...` | `25.)  Polity Part-4 (VISION-2021).pdf` | |
| `vision/VISION IAS PT-365 ...`, `vision/Polity Governance 2021 ...` | the two at the top level | |
| `Khan sir_Polity.pdf` | `7. Polity complete Hand Written.pdf` | one file, two names |

## 4. OCR: what is image only, what is running, and what is refused

`tools/ocr_volume.py` renders each page and reads it with an OCR model, writing `=== page N ===` markers and flushing after every page, so a run cut short still leaves usable text. It resumes where it stopped.

| Volume | Pages | State | Where the text goes |
|---|---:|---|---|
| `Introduction to the Constitution of India by D D Basu` (248) | 248 | **running on 29 October 2026**, page by page | `polity/corpus/ocr-basu.txt` |
| `Introduction To The Constitution Of India (D D Basu)` (513) | 513 | queued: the fuller copy, to be OCR'd after the short one | `polity/corpus/ocr-basu-513.txt` |
| `Polity Governance 2021 in English (Vision IAS)` (98) | 98 | queued | `polity/corpus/ocr-vision-governance.txt` |
| `7. Polity complete Hand Written` (96), `Khan sir_Polity` (same file), `Raj holkar` (64) | 96 and 64 | **refused**, with the reason written here: handwriting at 15 to 21 characters a page defeats the model, and no block rests on these volumes | none |

**The rule for OCR text.** OCR misreads letters: the sample from Basu reads `OUTSTANDINGFEATURESOFOURCONSTTTUTION` and drops spaces between words. The OCR text is a page finder and a search index. A verbatim block must still be read off the page image, and every block that rests on an OCR'd volume says so.

## 5. What the shelf settled on the day it was measured

Two open numbers in the pack were closed, and both closures came from reading a volume that the README had mislabelled.

| Open item | Where it stood | What the shelf did |
|---|---|---|
| The 16th Finance Commission's share | chapter 18, part 22, printed as "to verify" because its report was said to be unheld | the PMF 2026 volume carries a section headed `16th Finance Commission Report`, which led to the report itself: tabled 1 February 2026, 41 percent, the same as the 15th, with the criteria weights moved. Part 22 now carries the figure twice, adds a block on the weights, and records the correction as `X-004` |
| The number of entries in the Ninth Schedule | marked to verify across the pack | 284, from 13 in 1951, added by 11 amendment Acts. Filed in part 08 at `s7c-4` as a fact with the count marked medium, because the amended Schedule is the authority and counting it is the test |

## 6. What is still open, and which volume would close it

| Open number | The volume to pull | How to pull it |
|---|---|---|
| Madhya Pradesh's share in the 16th award | the 16th Finance Commission report, annexure, not on this shelf | web, from the report itself; not in any volume here |
| The States that have withdrawn general consent to the CBI | `UPSC Prelims 2026 Magnum` (PMF) and the Vision parts | `python3 tools/pull_source.py pmf --find "general consent"` |
| The Madhya Pradesh High Court sanctioned strength and the bench notifications | none on this shelf; the High Court's annual statement is the source | not a book problem |
| The Charan Paduka toll, 21 or 23 | none: the Chhatarpur records are the source | not a book problem |
| The first Central Provinces ministry of January 1921 | none: the Central Provinces Administration Report 1920 to 1921 at the Nagpur State Archives | not a book problem |
| The reported citation of any judgment | `A Complete Solution to Important Judgements` is a finder; the citation itself must come from the report | the law reports |

## 7. How to use a volume without quoting it

```
python3 tools/pull_source.py --list
python3 tools/pull_source.py laxmikanth --pages 113-125
python3 tools/pull_source.py pmf --find "Finance Commission"
```

`pull_source.py` reads the volume's text layer directly and prints the pages, so a finder is read at the page and never at the sentence: the block cites the Constitution, the judgment or the report, and the finder is the reason the page was opened, not the reason the sentence is true.

## 8. What the other volumes settled, 29 October 2026, second pass

Every text-layer volume was extracted in full (21 volumes, about 13 million characters) and searched for the pack's open items. Four results, and one of them is a defect in a published key.

| Item | What the shelf gave | What the pack now says |
|---|---|---|
| Ninth Schedule entries | a Madhya Pradesh question bank prints "originally 13 but presently 284", the third independent volume to give 284 | part 08, `s7c-4`, raised from medium to high, with the count still to verify by counting the amended Schedule |
| MPPSC question years | **189 polity questions from 1990 to 2025, with years and keys**, extracted into `polity/research/PACK-01/00-MPPSC-PYQ-REGISTER.md` | every PYQ block in the pack that named no year can now be searched for, because the register supplies the years |
| The 1919 Act's last election | the 2020 paper keys 1945 for the last election under the 1919 Act | **the key is wrong**: 1945 was held under the Act of 1935, the last election under the 1919 Act was 1934. Recorded as `X-008` in part 23 and as a PYQ block that prints both keys, labelled |
| The State's first woman Governor | the 2022 paper asks for her, key Sarla Grewal, 1989 to 1990, the 9th Governor, second woman IAS officer in 1952 | new fact and new PYQ block in part 20, and the trap is named: Nandini Satpathy was the Chief Minister, not the Governor |
| The Madhya Pradesh High Court's seats | Jabalpur principal seat, benches at Indore and Gwalior | new fact in part 15 at `s16-0`, with the notification creating each bench still to verify |
| The States that have withdrawn CBI consent | a 2026 question bank names 8, the pack's secondary list names 9, and they agree on 4 | the ambiguity is now written into part 18's gaps: the page prints the 4 certain States, every State named by either list as claimed, and the total as to verify |

**What the other 20 volumes gave: nothing that closed an item.** They are finders, they were searched for all 42 open numbers in the pack, and they are silent on the Madhya Pradesh commissions, the bench notifications, the Charan Paduka toll, the Central Provinces ministry of 1921 and the reported citations. That silence is the finding: **those numbers are not in any book on this shelf, and no amount of reading these volumes will close them.** They need the Nagpur State Archives, the High Court's establishment list and the law reports, which is what the pack's gaps already say.

**One volume is now worth more than it was.** `Ghatna Chakra` was filed as "MPPSC style questions, the best single volume for the State paper's phrasing". It turned out to carry the years and the keys, which turned 189 annual questions from unusable into a register. It stays a finder: the paper at `mppsc.mp.gov.in` is the authority, and the register says so on its first page.

## 9. What the OCR added, as it ran

`polity/corpus/ocr-basu.txt` reached **page 248 of 248 on 29 October 2026** and the volume is now fully searchable, roughly 2 seconds a page, and the text is already usable as a finder even though it is not a quotation.

| Found in Basu's OCR | Where it went |
|---|---|
| "by 1995 as many as 284 Acts, Central and State, have been shielded from judicial review" | a fourth corroboration of the Ninth Schedule count, and it carries the date the other sources leave implicit: part 08, `s7c-4` |
| the Seventh Schedule's counts given as about 99, 61 and 52, against the 97, 66 and 47 of 1950 | a new fact in part 22 at `s18-2`: the three lists have all changed since 1950, so a page printing 97, 66 and 47 as the present counts is printing the Schedule as it stood on 26 January 1950 |
| "99 items in the Union List, 61 in the State List and 52 in the Concurrent List" in the federalism chapter, with Wheare's Federal Government in the footnote | the same block, and it is the sort of cross-reference that only an OCR pass can find, because the page cannot be searched any other way |

**What OCR cannot do, and does not pretend to.** The text reads `OUTSTANDINGFEATURESOFOURCONSTTTUTION` and joins words across spaces, so no verbatim block can rest on it. Every use above is a finder that sent me to the page, and each block says the page is to verify for the exact wording.

### The completed pass, and what the last 80 pages were worth

| Found in the completed OCR | Where it went |
|---|---|
| Article 131 described as vesting the Supreme Court with "original and exclusive jurisdiction" over justiciable disputes between the Union and the States | corroborates `F-035` in part 16, the first block of chapter 19, which has no page yet |
| the Zonal Councils described as advisory bodies established under statutory authority, the States Reorganisation Act 1956, to advise on matters of common interest | corroborates `F-048`, and it is the sentence that kills the common error that a Zonal Council can decide anything |
| Article 261(1) quoted in full, with the reason for it: a judgment has to be recognised in another State and without a provision to compel recognition a litigant would be stranded | corroborates `V-007`, which is the verbatim block at `s19-3` |
| the All India Judicial Service: the Court has directed the Union and the States to constitute one, and "concrete steps in this direction are yet to be taken by the Government" | corroborates the 3 blocks at `s16-15` that the served chapter 16 page does not carry at all, which is finding F-06 of `AUDIT-CH16-01.md` |
| the Inter-State Council listed among the bodies the President may establish | corroborates `F-043` |

**The honest sum of the whole OCR pass.** 686,575 characters of a 248 page authority, fully searchable, and it produced **1 new fact** (the Seventh Schedule's 99, 61 and 52 against the 97, 66 and 47 of 1950), **2 corroborations that changed a confidence** (the 284 entries and their date; the AIJS direction) and **4 corroborations that changed nothing** because the blocks were already right. That is the correct yield from a text that overlaps a shelf already read: a volume is worth OCR when it is the only copy of something, and Basu's distinct value is doctrine in the author's own words, not numbers.
