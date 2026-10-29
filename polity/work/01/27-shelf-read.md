# The shelf, read: one row per volume

Produced by `python3 tools/shelf.py`, which opens every file in `polity/resource/`
and records what it contains rather than what it might contain. Three things are
measured per volume: the pages it has, the pages that carry a searchable text
layer, and the pages on which each of the chapter's own terms occurs. A volume
whose text layer is empty is recorded as unreadable by machine, which is a fact
about the volume and not an excuse.

The term list is the chapter's own: the fifteen instruments, the four movements
the chapter has to cover, and the eight Madhya Pradesh events. A volume that
carries none of them has nothing for chapter 01, and the row says so.

| Volume | MB | Pages | With text | What it supplied | Coverage | Tier |
|---|---:|---:|---:|---|---|---|
| 22.)  Polity Part-1  (Vision-2021).pdf | 6.3 | 263 | 263 | Constituent Assembly on p. 14, 59, 60, 61 and 13 more; 1935 Act on p. 57, 74, 77, 110 and 2 more; Charter Act on p. 54, 55; 1773 on p. 51, 53, 54; 1861 on p. 56; 1892 on p. 56 | 15 of 32: absent Amending Act 1781, Pitt, diwani, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 2, read, never cited |
| 23.)  Polity Part-2    (VISION-2021).pdf | 4.5 | 241 | 241 | Constituent Assembly on p. 7, 18, 44, 106 and 3 more; 1935 Act on p. 10, 38, 58, 106 and 1 more; 1861 on p. 155, 211; Regulating Act on p. 155; 1773 on p. 155; 1919 Act on p. 106 | 6 of 32: absent Amending Act 1781, Pitt, Charter Act, diwani, 1857, 1858 Act and more | Tier 2, read, never cited |
| 24.)  Polity Part-3   (VISION-2021).pdf | 2.7 | 140 | 140 | Constituent Assembly on p. 28; 1861 on p. 27; Morley on p. 123; 1909 on p. 123; dyarchy on p. 123 | 5 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| 25.)  Polity Part-4   (VISION-2021).pdf | 3.8 | 178 | 178 | 1935 Act on p. 3; Constituent Assembly on p. 7 | 2 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| 7. Polity complete Hand Written.pdf | 10.8 | 96 | 0 | no text layer. OCR extract `work/01/ocr/handwritten.txt`, 0k characters, 0 of 32 term groups | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 3, technique: the model for the sketch card |
| A Complete Solution to Important Judgements and Their Significance for upsc civil services examination (Only IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 1.3 | 61 | 61 | Constituent Assembly on p. 11, 42 | 1 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| Ghatna Chakra Preview Purvavlokan Polity 2026 Indian Polity and Governance (Ghatna Chakra) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 10.5 | 530 | 529 | Constituent Assembly on p. 3, 17, 18, 19 and 30 more; 1935 Act on p. 9, 11, 14, 15 and 10 more; 1919 Act on p. 10, 11, 12, 13 and 5 more; Charter Act on p. 7, 8, 9, 13 and 1 more; 1909 on p. 9, 10, 11, 12 and 5 more; 1892 on p. 9, 10, 11, 12 and 1 more | 15 of 32: absent Amending Act 1781, diwani, 1857, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 1, citable |
| INDIAN POLITY HINDI NOTES BY IAS NETWORK.pdf | 5.0 | 120 | 108 | 1909 on p. 2, 10, 11, 82; 1773 on p. 2, 7; 1861 on p. 2, 9; 1892 on p. 2, 9 | 4 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1857 and more | Tier 2, read, never cited |
| INDIAN POLITY SHORT NOTES BY IAS NETWORK.pdf | 2.0 | 103 | 94 | Charter Act on p. 2, 7, 8; Constituent Assembly on p. 10, 11, 13, 15; 1909 on p. 2, 9, 10, 71; Regulating Act on p. 2, 6; Amending Act 1781 on p. 2, 6; 1773 on p. 2, 6 | 15 of 32: absent Pitt, diwani, 1857, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 2, read, never cited |
| Indian Constitution  Indain Polity For Civil Service Preliminary  Main Examinations (S. G. Subramanian) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 5.0 | 521 | 507 | Constituent Assembly on p. 8, 15, 24, 41 and 10 more; 1861 on p. 28, 34, 35, 37 and 5 more; 1935 Act on p. 30, 34, 35, 37 and 5 more; 1909 on p. 29, 34, 35, 37 and 3 more; Morley on p. 29, 34, 35, 36 and 3 more; 1919 Act on p. 29, 34, 35, 36 and 2 more | 16 of 32: absent Amending Act 1781, Pitt, Shankar Shah, Flag Satyagraha, jungle satyagraha, Charan Paduka and more | Tier 1, citable |
| Indian Polity  8e (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 13.5 | 1198 | 1183 | Constituent Assembly on p. 4, 25, 34, 35 and 66 more; Charter Act on p. 27, 28, 29, 1106 and 4 more; 1861 on p. 29, 520, 745, 787 and 7 more; 1909 on p. 29, 30, 54, 83 and 5 more; 1773 on p. 25, 26, 29, 1150 and 1 more; Regulating Act on p. 25, 26, 29, 1121 and 2 more | 19 of 32: absent 1858 Act, Shankar Shah, Flag Satyagraha, jungle satyagraha, Charan Paduka, Tripuri and more | Tier 1, citable: second Laxmikanth printing, read for differences |
| Indian Polity (M Laxmikanth) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 52.2 | 1646 | 1641 | Constituent Assembly on p. 7, 21, 30, 46 and 74 more; Charter Act on p. 33, 34, 35, 37 and 4 more; 1861 on p. 37, 726, 1046, 1105 and 7 more; 1909 on p. 37, 38, 67, 102 and 5 more; 1773 on p. 30, 31, 37, 1583 and 1 more; Regulating Act on p. 30, 31, 37, 1548 and 2 more | 19 of 32: absent 1858 Act, Shankar Shah, Flag Satyagraha, jungle satyagraha, Charan Paduka, Tripuri and more | Tier 1, citable: fourth Laxmikanth printing, read for differences |
| Indian Polity Quick Revision (for Competitive Exams) (AKS IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 3.8 | 68 | 68 | Constituent Assembly on p. 6, 7, 9; Charter Act on p. 4, 5; 1909 on p. 6, 55; Regulating Act on p. 4; Amending Act 1781 on p. 4; 1773 on p. 4 | 15 of 32: absent Pitt, diwani, 1857, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 2, read, never cited |
| Introduction To The Constitution Of India (Dr. Durga Das Basu) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 96.2 | 513 | 0 | no text layer. OCR extract `work/01/ocr/dd-basu-248.txt`, 61k characters, 8 of 32 term groups | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 1, citable: Basu, earlier printing, read for differences |
| Introduction to the Constitution of India by D D Basu (z-lib.org).pdf | 46.8 | 248 | 0 | no text layer. OCR extract `work/01/ocr/dd-basu-248.txt`, 61k characters, 8 of 32 term groups | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 1, citable: Basu, later printing |
| JN Pandey - constitution (JN Pandey) (Z-Library).pdf | 4.5 | 550 | 543 | Hindi edition in a legacy font encoding, so the text layer is not searchable. OCR extract `work/01/ocr/jn-pandey.txt`, 2k characters, 0 of 32 term groups | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 1, citable |
| Khan sir_Polity.pdf | 10.8 | 96 | 0 | no text layer. OCR extract `work/01/ocr/khan-sir.txt`, 0k characters, 0 of 32 term groups | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| Laxmikant 8th edition (M. Laxmikant) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 17.8 | 1186 | 1182 | Constituent Assembly on p. 6, 12, 21, 22 and 66 more; Charter Act on p. 14, 15, 16, 1093 and 4 more; 1861 on p. 16, 507, 732, 774 and 7 more; 1909 on p. 16, 17, 41, 70 and 5 more; 1773 on p. 12, 13, 16, 1137 and 1 more; Regulating Act on p. 12, 13, 16, 1108 and 2 more | 19 of 32: absent 1858 Act, Shankar Shah, Flag Satyagraha, jungle satyagraha, Charan Paduka, Tripuri and more | Tier 1, citable: the governing printing |
| M.Laxmikant Polity Notes By Raj holkar.pdf | 34.3 | 64 | 0 | no text layer. no OCR extract; read by eye only | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Library).pdf | 79.6 | 98 | 0 | no text layer. no OCR extract; read by eye only | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| Polity (Ufaber, UPSC Pathshala) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 2.7 | 658 | 651 | Constituent Assembly on p. 44, 151, 152, 303 and 3 more; 1935 Act on p. 150, 303, 364, 588; 1773 on p. 363; 1861 on p. 364; Regulating Act on p. 363; 1858 Act on p. 303 | 7 of 32: absent Amending Act 1781, Pitt, Charter Act, diwani, 1857, 1892 and more | Tier 2, read, never cited |
| Polity Notes Manuj Jindal AIR 53.pdf | 29.2 | 250 | 234 | 1935 Act on p. 26, 28, 146, 172 and 1 more; Constituent Assembly on p. 172, 173, 235; Regulating Act on p. 142, 170; Charter Act on p. 142, 143; 1773 on p. 142, 170; Morley on p. 142, 145, 171 | 13 of 32: absent Pitt, diwani, 1857, 1919 Act, 1947 Act, Central Provinces and more | Tier 2, read, never cited |
| Polity Notes.docx | 0.1 | 51 | 51 | dyarchy on p. 33, 37; separate electorate on p. 29, 35, 37; Morley on p. 29; Constituent Assembly on p. 49, 51; 1773 on p. 5; 1861 on p. 24 | 12 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1857 and more | Tier 3, technique: note set |
| Polity short Notes.docx | 0.3 | 137 | 137 | dyarchy on p. 61, 65; separate electorate on p. 57, 63, 65; Morley on p. 57; Constituent Assembly on p. 77, 79; 1773 on p. 31; 1861 on p. 52 | 12 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1857 and more | Tier 3, technique: note set |
| SAMPOORNA INDIAN POLITY AND CONSTITUTION 1 (onlyIAS) (Z-Library).pdf | 71.8 | 322 | 320 | Constituent Assembly on p. 5, 10, 12, 17 and 15 more; Charter Act on p. 13, 14; 1861 on p. 14, 75, 196, 208 and 2 more; 1773 on p. 5, 12; 1935 Act on p. 16, 25, 149, 282; 1947 Act on p. 16, 19, 20, 35 | 14 of 32: absent Pitt, diwani, 1858 Act, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 2, read, never cited |
| SAMPOORNA INDIAN POLITY AND CONSTITUTION 2 (onlyIAS) (Z-Library).pdf | 14.9 | 222 | 218 | Constituent Assembly on p. 16, 29; Regulating Act on p. 14; Charter Act on p. 192; 1773 on p. 14; 1861 on p. 14; 1935 Act on p. 14 | 6 of 32: absent Amending Act 1781, Pitt, diwani, 1857, 1858 Act, 1892 and more | Tier 2, read, never cited |
| The Polity  Governance Compendium for IAS Prelims General Studies CSAT Paper 1, UPSC  State PSC (Disha Experts) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 22.2 | 220 | 218 | Constituent Assembly on p. 7, 8, 9, 12 and 6 more; Charter Act on p. 6, 16, 20, 21 and 1 more; 1861 on p. 6, 16, 21, 149 and 3 more; 1909 on p. 6, 16, 19, 23 and 1 more; 1892 on p. 6, 16, 23, 26; 1935 Act on p. 16, 19, 20, 26 | 16 of 32: absent diwani, 1857, Central Provinces, Shankar Shah, Flag Satyagraha, jungle satyagraha and more | Tier 2, read, never cited |
| UPSC 2026 Udaan 500+ Indian Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 54.7 | 98 | 96 | 1935 Act on p. 14, 46, 93; Constituent Assembly on p. 10, 89; 1919 Act on p. 56 | 3 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| UPSC CSE Smash Mains 2026 X-Factor Notes Indian Polity (CivilsDaily IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 14.2 | 331 | 329 | Constituent Assembly on p. 11, 12, 21; 1935 Act on p. 127, 146; 1861 on p. 61; Morley on p. 129; 1909 on p. 35 | 5 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| UPSC Mindmap Indian Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 96.0 | 134 | 134 | Charter Act on p. 7, 8; 1773 on p. 7, 8; Morley on p. 9, 10; 1909 on p. 9, 10, 89, 90; 1861 on p. 10, 65, 66; 1935 Act on p. 79, 80 | 10 of 32: absent Pitt, diwani, 1857, 1858 Act, dyarchy, 1919 Act and more | Tier 2, read, never cited |
| UPSC Prelims 2026 Magnum CA Yearly Polity and Governance (PMF IAS) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 38.4 | 105 | 104 | Constituent Assembly on p. 88, 104; 1773 on p. 21; 1935 Act on p. 66 | 3 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1857 and more | Tier 2, read, never cited |
| UPSC Udaan 2026 Polity (Physics Wallah) (z-library.sk, 1lib.sk, z-lib.sk).pdf | 33.5 | 158 | 157 | Constituent Assembly on p. 6, 10, 14, 16 and 6 more; 1773 on p. 6, 10, 11, 109; Charter Act on p. 11, 145; 1861 on p. 10, 12, 84, 109; 1892 on p. 10, 12, 92; 1935 Act on p. 13, 71, 136 | 17 of 32: absent Pitt, 1919 Act, Central Provinces, Shankar Shah, Flag Satyagraha, jungle satyagraha and more | Tier 2, read, never cited |
| VISION IAS PT-365 POLITY 2022@UPSC_SUCCESS_TIME1.pdf | 10.7 | 60 | 58 | Constituent Assembly on p. 12; 1947 Act on p. 12 | 2 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| Vision Polity 2021 (1).pdf | 6.3 | 263 | 263 | Constituent Assembly on p. 14, 59, 60, 61 and 13 more; 1935 Act on p. 57, 74, 77, 110 and 2 more; Charter Act on p. 54, 55; 1773 on p. 51, 53, 54; 1861 on p. 56; 1892 on p. 56 | 15 of 32: absent Amending Act 1781, Pitt, diwani, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 2, read, never cited |
| 22.)  Polity Part-1  (Vision-2021).pdf | 6.3 | 263 | 263 | Constituent Assembly on p. 14, 59, 60, 61 and 13 more; 1935 Act on p. 57, 74, 77, 110 and 2 more; Charter Act on p. 54, 55; 1773 on p. 51, 53, 54; 1861 on p. 56; 1892 on p. 56 | 15 of 32: absent Amending Act 1781, Pitt, diwani, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 2, read, never cited |
| 23.)  Polity Part-2    (VISION-2021).pdf | 4.5 | 241 | 241 | Constituent Assembly on p. 7, 18, 44, 106 and 3 more; 1935 Act on p. 10, 38, 58, 106 and 1 more; 1861 on p. 155, 211; Regulating Act on p. 155; 1773 on p. 155; 1919 Act on p. 106 | 6 of 32: absent Amending Act 1781, Pitt, Charter Act, diwani, 1857, 1858 Act and more | Tier 2, read, never cited |
| 24.)  Polity Part-3   (VISION-2021).pdf | 2.7 | 140 | 140 | Constituent Assembly on p. 28; 1861 on p. 27; Morley on p. 123; 1909 on p. 123; dyarchy on p. 123 | 5 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| 25.)  Polity Part-4   (VISION-2021).pdf | 3.8 | 178 | 178 | 1935 Act on p. 3; Constituent Assembly on p. 7 | 2 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Library).pdf | 79.6 | 98 | 0 | no text layer. no OCR extract; read by eye only | 0 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| VISION IAS PT-365 POLITY 2022@UPSC_SUCCESS_TIME1.pdf | 10.7 | 60 | 58 | Constituent Assembly on p. 12; 1947 Act on p. 12 | 2 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |
| Vision Polity 2021 (1).pdf | 6.3 | 263 | 263 | Constituent Assembly on p. 14, 59, 60, 61 and 13 more; 1935 Act on p. 57, 74, 77, 110 and 2 more; Charter Act on p. 54, 55; 1773 on p. 51, 53, 54; 1861 on p. 56; 1892 on p. 56 | 15 of 32: absent Amending Act 1781, Pitt, diwani, Central Provinces, Shankar Shah, Flag Satyagraha and more | Tier 2, read, never cited |
| Vision Polity 2021 (3).pdf | 2.7 | 140 | 140 | Constituent Assembly on p. 28; 1861 on p. 27; Morley on p. 123; 1909 on p. 123; dyarchy on p. 123 | 5 of 32: absent Regulating Act, Amending Act 1781, Pitt, Charter Act, diwani, 1773 and more | Tier 2, read, never cited |

## The volumes that cannot be searched, and what was done about them

No text layer, so the volume is pictures of paper: `7. Polity complete Hand Written.pdf`; `Introduction To The Constitution Of India (Dr. Durga Das Basu) (z-library.sk, 1lib.sk, z-lib.sk).pdf`; `Introduction to the Constitution of India by D D Basu (z-lib.org).pdf`; `Khan sir_Polity.pdf`; `M.Laxmikant Polity Notes By Raj holkar.pdf`; `Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Library).pdf`; `Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Library).pdf`.
Where an OCR extract exists in `polity/work/01/ocr/` it is named in the
row, and the extract, not the volume, is what was searched. Where none
exists the volume was read by eye and contributes nothing that is
printed as fact.

Hindi edition in a legacy font encoding, so the extracted text is not
the words on the page: `JN Pandey - constitution (JN Pandey) (Z-Library).pdf`.
The Hindi text is there and a human can read the page; a machine cannot
search it. Nothing is cited from these copies that cannot be found in an
English volume or in the statute.


**Volumes on the shelf: 42.** Tier 1, citable: 8. Tier 2, read and never cited: 31. Tier 3, technique: 3.

## How the tiers were applied

The brief fixes the tiers by title, not by usefulness. Laxmikanth in its four
printings, Basu in two, J.N. Pandey, S.G. Subramanian and Ghatna Chakra are
citable. The revision compendia, the mindmaps, the current affairs annuals and
the coaching note sets are read to find out what a fact is, and every fact taken
from them is traced to a statute or to a Tier 1 volume before it is printed. The
handwritten volume and the two note sets are technique, and only the sketch card
may follow them.

## What the shelf cannot do

Nothing here is a primary source for a statute. The Acts are quoted from the
statute as printed, the Assembly from the Debates, and the constitutional text
from the Constitution. A volume that agrees with the chapter is corroboration,
never authority, which is why a Tier 2 hit is only ever used to prompt a search
in Tier 1.
