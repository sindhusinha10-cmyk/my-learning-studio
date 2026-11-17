# Auditor 1 source-forward review of pilot-v2

## Decision and exact reviewed revision

**Review scope complete with limits. Batch disposition: CHANGES_REQUESTED.** I rendered and visually inspected every one of the fifteen selected PDF pages from the five pinned source byte objects, then identified meaningful source units from the pages before comparing them to producer claims. A 42-item, bounded source-forward sample records what is represented, partial, omitted or unsupported by the inspected pages. This denominator is based on reviewer-identified units, not the producer's fifteen evidence statements. It is not a census of every fact or visual on the pages, and it is not whole-book or whole-library review.

The pilot-v2 batch was read from the immutable intake snapshot at input commit `dfa026611fc952ed8eb6daa2b09fd6559ce8e681`, fetched from `origin/arena/0bc8aeb1-mp` without switching the assigned branch. The exact batch artifacts are in the separate writable run copy:

`work/knowledge-base/auditor-1/runs/baseline-dfa026611fc9/prepared/pilot-v2/`

- `BATCH-MANIFEST.json`: `e8cd6c05ef7977bdfe6330ed160dcbf39187075d25b865c9e6748e5a88e11c2b`
- `sources.jsonl`: `5ba4ebe9ed3cdb47d4833ec926848508c73b726d351c8bc19d9c563ab4847e89`
- `pages.jsonl`: `a02eed9d88218c3cdd7fca16c76c72eefd72a3994d8533e0e1409765f91c17e6`
- `evidence.jsonl`: `9179d2f0cf9259d37a11f4431df11b2d6213c5d4eb865769df755a5a85be3b97`
- `claims.jsonl`: `062803a2de3404ed7a73878439ed3658b6e2e6e50c24dbbdaeafee7d3086ff18`
- `coverage.jsonl`: `6c704e1caf89e8d60b825ebf7ac9351e895b13fb159e8e77d528485465c17020`
- `slice.json`: `8fac95b3acb3759c05825591f4b6ecd12c8ed95f3f5e138ad2e0459ab98c31a0`

The fetched revision is a descendant of the stated repair baseline `ad9c9f7659a4a8da6b06cee4bf601619516e4168`, through closure updates `9210925aff7d16247a061fbe55ffde6bc735c7ee` and `dfa026611fc952ed8eb6daa2b09fd6559ce8e681`. The pilot-v2 producer manifest itself declares input ref `0f1add97bcaaf56ffe5a38c96f335e110d9ddfb3`. The completion ledger and fetched commit timestamps say November 2026, which is future-dated relative to this session's date of 25 October 2026. I used the exact Git object identities and contents, but do not treat those future timestamps as verified chronology.

## What changed from pilot-v1 and what did not

The v2 manifest is a separately versioned batch. The source rows now include one explicit alias each. The batch manifest and slice hashes changed. The source byte hashes remain identical. The claims, evidence, pages and coverage files have identical hashes to pilot-v1. The History title field still says "2020 edition as named by local file". No source identity correction, extraction repair, evidence-statement change or source-forward coverage change is present in v2. All fifteen page rows remain `PARTIAL`; all five topic manifests remain producer drafts with independent review pending. The producer's local structural and retrieval test reports are attributed to Researcher 2 and are not evidence of source fidelity or omission completeness.

Because the factual rows did not change, I carried forward the earlier claim-by-claim review only after rechecking the current source bytes, exact batch hashes and all fifteen rendered selected pages. The v2 source-forward file contains the earlier 31 sample units with corrections where needed, plus 11 additional reviewer-identified units or qualifications. The current review result is 42 units, not a claim that each page contains only those units.

## Actual pages opened and direct findings

All page numbers below are 1-based PDF page numbers. Printed labels are shown only where confirmed visually.

| Topic and source | Visually checked PDF pages | Reviewer result |
|---|---|---|
| Polity, Constitution reproduction, source SHA256 `819ba7adc5e5ae4063f26c82472283ba682ddb662e5a7f864cf26984d99b26ed` | 32 | C001-C003 are supported as bounded descriptions of the reproduced Preamble and its footnotes. The same page also has the adoption clause/date and the "We, the People" opening, not captured by the three claims. |
| History, Spectrum, source SHA256 `c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416` | 206 (printed 175), 207 (176), 213 (182), 214 (183) | C004-C006 are supported as bounded statements of this secondary account. PDF 206 includes other leaders and an attributed evaluative view; PDF 207 has a substantial Shah Mal narrative and suppression account. PDF 213 prints several contrasting interpretations of 1857; PDF 214 adds promise detail and army reorganization. These omissions are not evidence that the pilot claims are false, but they matter if the pilot is treated as a full account. |
| Economy, Ramesh Singh, source SHA256 `b54b7e76decd629db8773cde9beff09c638d355aaaddbf9971a0cf322acc8f32` | 181, 189, 357 | C007-C009 are supported with the producer's dated-source qualifications. PDF 181 includes several definitions/footnotes, a rate formula, weighted-index explanation and reference-period convention. PDF 189 includes a GDP deflator formula and base-effect explanation/table. PDF 357 says SDF was proposed in a Budget 2018-19 discussion and describes other older operating tools/Base Rate. None establishes current RBI policy. |
| Geography, NCERT Class XI reproduction, source SHA256 `533fa32423008b93a0afd10981fdd4e3ce5c53d5921cc85ec6414ae3092af033` | 18 (printed 16), 28 (26), 29 (27), 30 (28) | C010-C012 are visually supported as bounded descriptions. Text extraction on these pages is severely garbled. PDF 18 contains prose plus figures, including a plateau image. PDF 28's Son paragraph goes from the bottom of the left column to the top of the right column on the same PDF page, and a Brahmaputra section follows. The Narmada passage starts at the foot of PDF 29 and continues at the top of PDF 30. PDF 30 also contains Narmada measurements, other river descriptions, boxed prompts and catchment tables. There is no north-south section diagram on PDF 29-30, contrary to the producer qualifier attached to E012. |
| Language, Arihant / S.P. Bakshi, source SHA256 `2cffc6ec3e9d14c31edfb58c8d0a7488ab86791892ae93686c582ffa450e69c4` | 25, 26 (printed 18), 29 (printed 21) | C013-C015 are supported as source descriptions with the producer's limits retained. The source itself is simplified. PDF 29 also discusses several other passive constructions, including indefinite/negative actors, noun-clause objects, two-object verbs and retained prepositions. A repeated added overlay contaminates extraction and is excluded from evidence. |

### Claim-level decision

All fifteen claim texts, `R2-PILOT-C001` through `R2-PILOT-C015`, are supported as bounded descriptions of the specified source material. This does not certify the independent truth of an older historical narrative, current law, current RBI policy, or a complete grammatical rule. The `north-south section` phrase in the E012 qualifier is not supported by its cited pages and must be removed or supplied with a separate exact source locator. The main Narmada relationship is supported in the source prose across PDF 29-30.

Corrections to my earlier reviewer record are included here and in the amended v1 records: the Son paragraph is a same-page, two-column continuation, not a cross-page continuation. The Narmada paragraph alone crosses from PDF 29 to PDF 30. A prior note calling both cross-page has been corrected rather than carried forward.

## Source identity, authority and edition

- **Constitution:** the cover and prefatory pages identify *The Constitution of India*, internally dated as on 1 May 2024, 2024, Ministry of Law and Justice, Legislative Department. Its preface says the text incorporates amendments through the 106th Amendment Act, 2023. The pinned PDF is a third-party mirror with weak/stripped document metadata. The title/date are visible in this file, but its bytes have not been authenticated against the official-host copy. This is a reproduced legal text, not proof of the exact current official text in October 2026.
- **History:** the title page identifies *A Brief History of Modern India*, Rajiv Ahir, Spectrum Books, Revised and Enlarged Edition 2019. The local filename and the v2 source title assert 2020. The title-page evidence contradicts that assertion. Correct the source title/edition record to the inspected 2019 title-page statement, retaining external bibliographic verification as not performed. The pages provide a secondary account; no primary-source corroboration was performed here.
- **Economy:** PDF metadata says Ramesh Singh and *Indian Economy for Civil Services, Universities and Other Examinations*, 12th edition. The cover says 12th Edition 2020-21; publication/copyright page names McGraw Hill Education India and copyright 2020. This identifies the local copy's stated edition, not the authenticity of the publisher's bytes. Treat the chapter's rates and proposals as dated textbook statements, not as current policy.
- **Geography:** cover visibly identifies *India: Physical Environment*, Geography textbook for Class XI. Internal PDF processing metadata is from 2016 but does not establish publication edition. The acquired file is a third-party mirror, not official-host authenticated. On the selected pages, visual reading is possible but text extraction is not reliable.
- **Language:** cover identifies *Objective General English*, S.P. Bakshi, Arihant. The document metadata names processing and watermark tools and an apparent file-conversion title, not a trustworthy edition. The imprint/copyright page is dated only by its copyright notice without a usable edition date in the material reviewed. The cover identity is confirmed, but edition, year and scan lineage remain unresolved. The added promotional overlay is not treated as authored source content.

## Authority, rights and export limits

No permission, license, rights clearance or external redistribution approval was supplied or independently checked for any of the five source objects. The Constitution and Geography files are mirrors, which does not establish permission to redistribute their bytes. For the Economy and Language books, the inspected publication/copyright pages contain express restrictions against reproduction/storage or distribution without publisher permission; the Economy page also restricts export from India to the publisher. This is a source notice, not a legal opinion. Spectrum rights were not established from the inspected pages. Keep raw pages and source text out of external packets unless the owner obtains and records appropriate permission. The current producer context packets do not include raw source passages and explicitly warn that the recipient cannot independently verify the withheld source text; no external-AI call or upload was performed in this review.

The package's `metadata_only`/`NO_RAW_TEXT_EXTERNAL_EXPORT` declarations are prudent export limits, but do not themselves establish that all local extraction, indexing or storage is authorized. Obtain a rights determination before any broader full-text database use, transfer or distribution. This review created paraphrased findings and did not reproduce extended copyrighted passages.

## Currentness limits

- Constitution page 32 describes a reproduction dated 1 May 2024 and does not certify amendments/current legal status after that date.
- Economy page 357's "proposed" SDF language is explicitly historical in the producer claim. No dated RBI primary authority was checked for the 2026 framework, rates, corridor or instruments. The Ramesh Singh book is a 2020-21 edition.
- The 2019 Spectrum account is secondary historical material and its interpretations need attribution/corroboration; no whole-topic historical consensus is inferred.
- The Geography textbook is a reproduced Class XI text. No current hydrological, administrative, district-boundary or river-data authority was checked.
- The Language text is an exam-preparation textbook with simplified rules, not a complete linguistic authority. Its publication edition/year is unresolved.

## Open findings and required producer action

1. **History identity remains incorrect in v2.** Correct the title/edition assertion and recheck the source row against the exact source hash and page 1. The alias added in v2 does not resolve the mismatch.
2. **Geography extraction remains unusable as text.** Use a checked visual transcription or permitted extraction repair, never remembered wording. Keep the Son locator on PDF 28 and the Narmada locator on PDF 29-30. Retest all four selected Geography pages against visual sources.
3. **E012 qualifier references a section not present on PDF 29-30.** Remove/rephrase the unsupported section reference, or cite the actual section if a different source/page is intended. Retest the Narmada relationship against both pages.
4. **Language overlay and edition metadata remain unresolved.** Preserve overlay exclusion and record contamination. Do not infer the edition/year from metadata. Retest the three selected page extracts against their visual pages.
5. **Source-forward units remain absent from producer coverage.** v2 `coverage.jsonl` is byte-identical to v1. Give each identified unit a valid included/merged/deferred/excluded disposition and a destination or bounded reason if the five topic dossiers claim to preserve this material.
6. **Rights and currentness remain open limits.** No evidence establishes permission for local full-text database storage or redistribution. Keep raw material excluded from external packets and do not promote dated text to current authority.

No producer repair, revised evidence row, source authentication, rights decision or independent retest of producer corrections was observed. The v2 manifest and source rows are improved in alias traceability only. The technical structural tests and producer retrieval results remain attributed to Researcher 2; they do not close these source findings. Whole-book coverage, downstream pedagogy, technical review and owner release approval remain separate.

## Reproducible local methods

- `git fetch origin arena/0bc8aeb1-mp`; safe bootstrap dry-run and materialization from `FETCH_HEAD`. Immutable input snapshot left unchanged; tools used the separate `R2_KB_ROOT` run copy.
- Pinned third-party mirror retrieval with `restore_pilot_sources.py --fetch`; both returned `HASH_MATCH` against the origin manifest. This is not official-host authentication.
- `git show FETCH_HEAD:<source path>` for the three tracked pilot PDFs; each byte hash matched its v2 `source_id`/SHA256.
- PyMuPDF installed to `.cache/knowledge-base/auditor-1/dfa026611fc9/packages`, not system-wide. Inspected metadata/text and rendered the 15 selected pages and available cover/front-matter pages; all 15 selected renders were then visually opened and reviewed. No whole-book OCR or automated semantic test was used as a substitute for page review.
- Read all five producer external context packets. They contain authored paraphrases and limits, no raw passages; no external-AI call was made.
- No credentials were inspected, no paid tool used, no source uploaded. Candidate EPUB/DOCX metadata checks from the prior v1 review are not evidence of their contents or rights and are not relied on here.
