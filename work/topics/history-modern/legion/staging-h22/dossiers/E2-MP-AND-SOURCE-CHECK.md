# H22 E2: Madhya Pradesh record and in-repo source check

Charter: `P0-CHARTER.md` (sha256 `68c34484a12a27a0a781a7c578c3d9697a84586f1bf81bbb4a32e90082836f06`).
Prepared by: DeepAI Legion, Stream B, current deepai-legion session.
Date: 2026-11-20.
Status: BOUNDED AUDIT COMPLETE. NOT a page-level verification of canonical history texts. NOT chapter acceptance.

## 1. Scope

This check answers three questions that the H22 charter leaves open before blueprint authoring:

1. What Madhya Pradesh source material actually exists in this checkout, and which pages carry a text layer that can be searched?
2. Which H22 topics have any in-repo textual support, and which have none?
3. Where does the current canonical H22 draft overlap H20 and H21 in a way the blueprint must resolve?

It does not author chapter prose, does not assign confidence to historical claims beyond what the located text supports, and does not substitute exam compilations for canonical authorities.

## 2. Corpus and method

Corpus: the 12 PDFs under `history/resource/mp_gk/`.
Method: PyMuPDF 1.27.2.3 extracted text per page. Each page was searched for these terms: kisan, peasant, tribal, Bhil, Gond, Korku, trade union, AITUC, Tebhaga, Telangana, Meerut, forest, jungle, 1926, 1928, 1930, 1942, 1946. Case-insensitive, literal match.
Machine record: `dossiers/E2-PDF-TERM-AUDIT.json`.

Totals:
- PDFs: 12.
- Pages: 1,369.
- Pages with a text layer: 1,012.
- Pages with no text layer: 357, of which 353 are the three image-only PDFs and 4 are single pages inside mixed PDFs.
- PDFs with no text layer at all: F01 (28 pages), F07 (53 pages), F10 (272 pages).

| ID | File | Pages | Text pages | Term hit pages |
|---|---|---|---|---|
| F01 | 002_UNESCO_WORLD_HERITAGE_SITES_IN_MP | 28 | 0 | 0 |
| F02 | 12_PART_1_NCERT_MANAGEMENT | 245 | 244 | 2 |
| F03 | MP CURRENT AFFAIRS 2023 | 8 | 8 | 0 |
| F04 | MP Current Affairs 23-24 Kautliya | 24 | 24 | 0 |
| F05 | MP Current Affairs Compilation English Magazine | 233 | 233 | 61 |
| F06 | MP GK 05 Class Notes | 21 | 20 | 0 |
| F07 | MP tribes unit 10 | 53 | 0 | 0 |
| F08 | MP Economy Notes Kautliya | 16 | 16 | 0 |
| F09 | MP Janjati Mind Maps | 33 | 32 | 2 |
| F10 | MP Janjatiya Sanskriti | 272 | 0 | 0 |
| F11 | Madhya Pradesh ki Pramukh Janjatiyan | 70 | 69 | 0 |
| F12 | Sirf MP Test Series Unit 2,4,5,6,10 | 366 | 366 | 50 |

## 3. Term hit counts across the text-layer pages

| Term | Pages with a hit |
|---|---|
| forest | 37 |
| tribal | 31 |
| Gond | 18 |
| Telangana | 16 |
| Bhil | 16 |
| Korku | 10 |
| kisan | 9 |
| 1930 | 3 |
| 1928 | 3 |
| 1946 | 3 |
| 1926 | 2 |
| jungle | 2 |
| 1942 | 2 |
| peasant | 0 |
| trade union | 0 |
| AITUC | 0 |
| Tebhaga | 0 |
| Meerut | 0 |

## 4. What the located pages actually support

These are page locations, not verified historical claims.

Tribal names and classification:
- F12 pages 105, 106, 118: Bhil, Gond and Korku appear together in Madhya Pradesh tribal material.
- F12 pages 107, 108, 111: Gond material.
- F12 page 117: Bhil material.
- F09 pages 13 and 14: Gond entries in a mind-map compilation.

Forest, jungle and tribal overlap:
- F12 pages 107, 120, 122: jungle, forest and tribal material in the same pages.
- F05 pages 4, 6, 23, 25, 35, 37 and later: forest references in a current affairs compilation.

Kisan and Telangana:
- F05 page 9 and page 36: kisan mentions.
- F05 page 21 and 15 other pages: Telangana mentions.

Chronology markers:
- F12 page 119: 1930.
- F12 page 120: 1926, 1930, jungle and tribal on one page.
- F12 page 104 and 116: 1946.
- F02 pages 3 and 87: 1930 and 1926, but F02 is an NCERT management text and these are almost certainly unrelated matches.

## 5. What the corpus does not support

1. No text-layer page in this corpus contains peasant, trade union, AITUC, Tebhaga or Meerut. The national peasant and labour narrative in E1 therefore has no local MP GK textual backing. It must rest on the canonical external authorities named in the charter, which are not present as searchable files in this checkout.
2. F12 is an exam test-series compilation, not a canonical history text. Its Bhil, Gond, Korku, 1926, 1930 and forest pages can nominate a check target; they cannot establish a fact at HIGH confidence.
3. F05 is a current affairs compilation. Its forest, kisan and Telangana pages are contemporary context, not a 1920s to 1940s historical record.
4. F01, F07 and F10 are image-only in this checkout. Their 353 pages are unread until OCR runs. No claim from them is used here.
5. No page-level locator for the Trade Unions Act 1926, the AITUC founding, the 1928 Bombay textile strike, or the Meerut conspiracy case exists in this corpus.

## 6. Canonical draft overlap that the blueprint must resolve

Current canonical draft: `history/book/src/22-peasant-tribal-trade-union.html`, 28,312 bytes. Its h2 headings are:

1. Early Agrarian Revolts: Indigo, Pabna, and Deccan Riots
2. Twentieth-Century Peasant Agitations: Kisan Sabhas to Tebhaga
3. Tribal Resistance in Eastern India: Santhal Hul and Munda Ulgulan
4. Tribal Resistance in Central India and MP: Bhil and Gond Revolts
5. Forest Satyagrahas of Madhya Pradesh: Turia and Ghoda-Dongri (1930)
6. Rise of the Working Class and Trade Unionism (AITUC)

Two overlap findings:

1. Heading 5 re-teaches the 1930 forest satyagrahas, including Turia and Ghoda Dongri. The H22 charter assigns the Gandhian forest and jungle satyagrahas to H20 and allows only a cross-reference sentence. The blueprint must remove the re-teaching or demote it to a forward and backward reference, and it must not duplicate H20 reader copy.
2. Heading 2 and heading 6 carry the national peasant and labour material that E1 covers. The canonical draft is a short survey. The H22 build should replace it only if the integrator selects the staged chapter as the target; the blueprint should record the replacement decision explicitly rather than silently overwrite.

Cross-lane source material already in the repository:
- H20 `dossiers/D2-MP-PARTICIPATION.md` contains 26 Korku, 10 Bhil, 6 Gond and 5 kisan mentions. It is the strongest in-repo MP overlap and should be cited by the H22 blueprint as a cross-reference, not copied into reader prose.
- H20 `dossiers/D1-NATIONAL-NARRATIVE.md` contains 20 peasant and 5 tribal mentions.
- H21 `dossiers/E2-MP-AND-SOURCE-CHECK.md` contains a Meerut mention and 3 kisan mentions.

## 7. Resume cursor and next bounded step

- Source-audit cursor: all 12 MP GK PDFs opened. Text extraction complete for the 9 PDFs with a text layer. OCR remains unread for F01, F07 and F10 (353 pages).
- E1 cursor: 159 claim rows in `dossiers/E1-CLAIM-TABLE.tsv`.
- Next bounded step: reconcile E1 claim rows against this audit, mark each row as supported in-repo, external-only, or LEAD, and then write the H22 ledger. Do not start blueprint authoring until the ledger disposition is recorded.
- Open decision: whether to OCR the 353 image-only pages before the ledger freeze. Recommended: no, unless a specific claim depends on them, because OCR without page verification adds a second unverified layer.
- Open decision for the integrator: canonical H22 replacement and the heading 5 boundary conflict.

## 8. Limits

- No canonical external history text was present as searchable text in this checkout, so no page-level locator was verified against Spectrum, Grover, Basu or any standard modern history edition.
- No Hindi OCR was run.
- No independent reviewer has checked this audit.
- This dossier is NOT chapter acceptance and does NOT close any H22 source gate.
