# Auditor 1 source identity and fidelity review

## Decision

**Changes requested for the exact Researcher 2 pilot-v1 batch.** The fifteen selected page scopes were visually checked against the locally available pinned bytes and all fifteen producer claim statements are supported at the level and with the qualifications recorded below. This is not acceptance of the batch for downstream release: the History edition assertion needs correction, the Geography extraction is not text-faithful, and the batch remains a selected partial-page sample. No producer repair or retest was observed. Correction to this report's first draft: the Son sentence on Geography PDF 28 continues from the left column into the right column on that same page; it does not cross a PDF page boundary. The Narmada sentence does cross from PDF 29 to PDF 30.

This review is independent of Researcher 2's self-check in the limited sense that I opened the source files and inspected rendered pages and did not rely only on their extraction or citations. The source identities remain partly unauthenticated, and no independent second reviewer or owner release approval is represented here.

## Exact batch and methods

- Intake commit: `0f1add97bcaaf56ffe5a38c96f335e110d9ddfb3`.
- Batch: `work/knowledge-base/auditor-1/runs/baseline-0f1add97bcaa/prepared/pilot-v1/`.
- `BATCH-MANIFEST.json` SHA256: `bb8e484537cb7622571b460ae5b136fccb4aec5bc8a545031ea1c7bc2d0c3c8e`.
- `sources.jsonl`: `3b4e0e0e3aaa0bf96a5cbe5d21879703e715257ace4f52289c8ec35867737b94`.
- `pages.jsonl`: `a02eed9d88218c3cdd7fca16c76c72eefd72a3994d8533e0e1409765f91c17e6`.
- `evidence.jsonl`: `9179d2f0cf9259d37a11f4431df11b2d6213c5d4eb865769df755a5a85be3b97`.
- `claims.jsonl`: `062803a2de3404ed7a73878439ed3658b6e2e6e50c24dbbdaeafee7d3086ff18`.
- `coverage.jsonl`: `6c704e1caf89e8d60b825ebf7ac9351e895b13fb159e8e77d528485465c17020`.
- `slice.json`: `e9d57d8c5a95056088fa7445c07707d770ccff55bba833d099d4a1a14ea99a97`.

Used PyMuPDF from a local `--target` installation to inspect metadata and extract/render pages. Visually examined all fifteen selected PDF pages, adjoining context pages to resolve continuations, and available title/front matter. Also read the pilot manifests, claims, evidence, page rows, preparation checks and sampled extracted text. Checked five candidate EPUB/DOCX archive hashes and embedded metadata via Python `zipfile` and XML. No book was uploaded and no system-wide package installation was made. Extracted text was used as a diagnostic, not as the authority for visually checked page meaning.

## Source identity and limitations

| Pilot source | Directly observed | Identity and authority decision |
|---|---|---|
| Constitution, source SHA256 `819ba7adc5e5ae4063f26c82472283ba682ddb662e5a7f864cf26984d99b26ed` | Cover/front matter identifies *The Constitution of India*, text as on 1 May 2024, Ministry of Law and Justice. PDF metadata is stripped/weak. PDF page 32 visibly contains the Preamble and two amendment footnotes. | The bytes are a third-party mirror, not authenticated against the official-host bytes. Date and printed content are visually confirmed as assertions in this file only. No post-1-May-2024 currency check. Appropriate as a reproduction for this bounded comparison, not an authenticated official text or current-law certificate. No raw text exported. |
| Spectrum history, source SHA256 `c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416` | Title page identifies *A Brief History of Modern India*, Rajiv Ahir, contributions listed, revised and enlarged edition 2019, Spectrum Books. Selected pages are from that PDF. | The local candidate name says 2020 edition, but the inspected title page says 2019. Resolve the inventory/source manifest to the visible title-page assertion; do not silently call it a 2020 edition. A secondary narrative, not primary corroboration. |
| Ramesh Singh economy, source SHA256 `b54b7e76decd629db8773cde9beff09c638d355aaaddbf9971a0cf322acc8f32` | Metadata identifies *Indian Economy for Civil Services, Universities and Other Examinations*, 12th edition, Ramesh Singh. Front matter identifies McGraw Hill Education India and 2020 copyright/publication content. PDF page 357 is dated in its text, including references to Budget 2018-19 and March 2020 rates. | Bibliographic identity is substantially corroborated by embedded metadata and front matter, not by an external publisher record. Secondary, dated reference material. Do not use its rates, baskets, base years or proposed-framework descriptions as current RBI guidance. Copyright notice restricts copying; no raw text exported. |
| NCERT geography, source SHA256 `533fa32423008b93a0afd10981fdd4e3ce5c53d5921cc85ec6414ae3092af033` | Cover visually identifies *India: Physical Environment*, Geography textbook for Class XI. Selected printed labels 16, 26, 27 and 28 were visible on the checked pages. | Third-party GitHub mirror, not an official-host download. Text extraction is corrupt on the selected pages. The source can be used for visual, bounded comparison only; figures, maps and any not-checked text cannot be represented as faithfully indexed. No raw text exported. |
| Language, source SHA256 `2cffc6ec3e9d14c31edfb58c8d0a7488ab86791892ae93686c582ffa450e69c4` | Cover identifies *Objective General English*, S.P. Bakshi, Arihant. The pages contain a repeated added watermark/overlay. PDF metadata names a production tool and watermark software, not a reliable edition. | The title/author assertion is visually supported by the cover, but edition, date and scan provenance are not authenticated. Treat as a reproduced exam-preparation source, not a complete grammar authority. Overlay text contaminates extraction. It was not used as evidence. No raw text exported. |

Separate archive metadata checks found embedded identifiers for three candidate EPUBs and two DOCX files, with bytes matching their inventory hashes. These checks establish embedded metadata only. They do not establish authority, publication authenticity, edition relationships, ownership or rights. The candidate aliases and details belong in the producer inventory, not as confirmed authoritative sources in this review.

## Claim support review

The fifteen claims `R2-PILOT-C001` through `R2-PILOT-C015` were checked against their cited pages. **All fifteen are supported as bounded descriptions of what these pages say.** None is upgraded to independent confirmation of external historical, legal, economic-currentness or linguistic truth.

- Polity C001-C003: the reproduced Preamble includes the listed terms and values. C002 accurately distinguishes the amendment Act year from its cited commencement date and preserves the word Democratic. The Preamble page also contains the adoption clause and its date, which are not captured by these three selected statements. A Preamble is not a full account of operative rights or remedies.
- History C004-C006: the specified passages support the adoption/succession account, the differentiated Gwalior account, and the legislative transfer versus later proclamation distinction. These are Spectrum's secondary narrative. Its pages also contain other leaders, further outcomes, and a panel of conflicting interpretations of the 1857 revolt; do not turn these three selected claims into an exhaustive account or a consensus history.
- Economy C007-C009: the pages support the general-index distinction, the stated WPI/CPI coverage distinction, and the statement that this edition describes SDF as proposed. The source itself uses simplified definitions and includes formulas, a base-effect numerical example, a GDP-deflator explanation and other dated monetary tools. C009 is correctly bounded as historical and does not imply SDF remains merely proposed today.
- Geography C010-C012: direct visual review supports Malwa as one of the smaller plateaus, the Son relationship, and the Narmada/rift-valley relationship across the continuation from PDF page 29 to 30. The combined Narmada statement is supported by the visible passage across both pages. Machine text is not reliable for this source.
- Language C013-C015: the pages support the source's transitive/intransitive contrast, its ordinary be plus past-participle pattern, and its note that an understood actor can be omitted. Retain the producer's qualifiers: these are source descriptions, not a complete grammar. In particular, do not repeat the source's pedagogic shorthand that a passive sentence "begins with an object" as if the element remains a grammatical object in the passive.

Detailed, claim-linked records are in `findings.jsonl`. Direct-page omission sampling is in `SOURCE-FORWARD-SAMPLE.jsonl`.

## Extraction and source-forward assessment

The producer correctly marks every one of the fifteen selected page rows `PARTIAL`, and all five topic manifests say `PRODUCER_DRAFT_PARTIAL_PAGES` with independent review pending. That is an appropriate limitation. It does not cure the Geography text corruption or mean that every meaningful element on those pages is represented.

- Geography: extracted characters are visibly garbled across the checked pages. The selected claims can be visually supported, but the extracted text cannot safely serve as a searchable verbatim evidence layer. The Son statement continues across columns on PDF page 28, and the Narmada statement is a cross-page passage from PDF 29 to PDF 30. Preserve the correct locators and repair the evidence representation with checked visual transcription or another permitted extraction method before relying on text retrieval. No exact transcription was created in this review.
- Language: extraction includes a repeated watermark not part of the authored grammar content. The producer's evidence excludes it, which is correct. Filter or label overlay material in any repaired extraction and retain this exclusion. The scan's source/edition lineage remains uncertain.
- Economy: page 181 also contains definitions, a price-index/rate formula and point-to-point timing; page 189 contains a base-effect table and GDP-deflator material; page 357 contains other historical instruments and Base Rate discussion. Those items are outside the three selected claims, but should receive explicit deferred/excluded dispositions if the topic dossier claims broader coverage.
- History: PDF pages 206-207 contain additional leaders and a Shah Mal account. PDF page 213 includes differing named interpretations of 1857 alongside consequences, and page 214 continues the list of promised protections and army changes. These are not represented by the three selected claims. Preserve the interpretation panel as contested secondary-source evidence if the topic later teaches the meaning/nature of the revolt.
- Polity: PDF page 32 includes the adoption date and clause in addition to the selected Preamble propositions. The pilot makes no completeness claim, but the omitted clause should not be lost if the Preamble evidence dossier is expanded.

The source-forward sample records dispositions for the directly selected items found on inspected pages, not a census of those books. Its denominator is 31 directly identified units drawn from the fifteen cited pages, with related topics sometimes grouped as one unit. It is not a percentage-based book audit.

## Required repairs and retests

1. Correct the Spectrum source record from a filename-based 2020 assertion to the title-page-supported 2019 revised and enlarged edition assertion. Retest: compare updated source manifest, inventory and batch/source identity linkage to PDF first page and immutable SHA256. Repair owner: Researcher 2 or source-manifest owner.
2. Repair or explicitly preserve the Geography selected evidence as visual-only/garbled. Do not fill text by memory. Retest the full Narmada PDF 29-30 continuation and Son PDF 28 continuation against both page images and the updated evidence locators. Repair owner: Researcher 2 / extraction producer.
3. Keep the Language overlay excluded and mark the extraction contamination. Retest the three selected page extracts against visual pages 25, 26 and 29; confirm the overlay is not emitted as authored content. Source edition/provenance limitation remains unless independently verified.
4. Ensure omitted units in the source-forward sample are either retained in a dossier or deliberately deferred/excluded with the bounded pilot rationale. Do not promote them to learner claims automatically.

No repairs, revised batch, or retests were observed by this review. Findings remain open. No source or topic receives global acceptance. Whole-book coverage, currentness, copyright clearance, downstream synthesis, pedagogy, retrieval quality, browser rendering and owner release approval are outside this review.

## Tools and limits

- `python -m pip install --target .cache/r2-intake/packages pymupdf`: local cache only.
- `PYTHONPATH=.cache/r2-intake/packages python ...`: PyMuPDF metadata, extraction and page rendering.
- Python `zipfile` and XML readers over bytes obtained from `git show FETCH_HEAD:<path>`: candidate archive hash and embedded metadata inspection only.
- Visual review of rendered pages was the controlling check for Geography and for the overlay-contaminated Language pages.
- Producer preparation checks are inherited evidence, not Auditor 1 execution. They record structural checks passing, retrieval 14/15 producer probes, an omission blind spot, and no independent source review. Structural tests do not resolve the semantic findings here.
