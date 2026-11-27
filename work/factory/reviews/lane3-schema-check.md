# Lane 3 records schema and honesty check (MH-09 to MH-12)

Reviewed: origin/arena/deepai-squad3-mh09-12 at commit fcec2602bd528188757cd3c0f1ab523b1bdc42c9
Files: data/modern-history/v2/mh-09..mh-12/c1-source-map.json and step1-validation.json (8 files)
Method: git show of each blob into .tmp_review/ (raw bytes), parsed with Python json, dash counts on raw UTF-8 bytes, key-walk for stage fields. Nothing under data/ was edited and no commit, push or branch switch was made.

## 1. JSON parse

All 8 files parse as UTF-8 JSON without error. No BOM. Byte sizes: mh-09 map 4550, validation 700; mh-10 map 4549, validation 733; mh-11 map 4437, validation 741; mh-12 map 4777, validation 769.

## 2. Dash scan (raw committed bytes)

| File | U+2014 | U+2013 |
|---|---|---|
| mh-09 c1-source-map.json | 0 | 0 |
| mh-09 step1-validation.json | 0 | 0 |
| mh-10 c1-source-map.json | 0 | 0 |
| mh-10 step1-validation.json | 0 | 0 |
| mh-11 c1-source-map.json | 0 | 0 |
| mh-11 step1-validation.json | 0 | 0 |
| mh-12 c1-source-map.json | 0 | 0 |
| mh-12 step1-validation.json | 0 | 0 |

No offending lines. Zero dash defects in the committed bytes.

## 3. Required stage fields (top level)

| Field | mh-09 map | mh-09 valid. | mh-10 map | mh-10 valid. | mh-11 map | mh-11 valid. | mh-12 map | mh-12 valid. |
|---|---|---|---|---|---|---|---|---|
| step2_started | missing | missing | missing | missing | missing | missing | missing | missing |
| zero_dash | missing | present only nested (validator_checks.zero_dash = true) | missing | present only nested (validator_checks.zero_dash = true) | missing | present only nested (validator_checks.zero_dash = true) | missing | present only nested (validator_checks.zero_dash = true) |
| independent_acceptance | missing | present (top level, "PENDING") | missing | present (top level, "PENDING") | missing | present (top level, "PENDING") | missing | present (top level, "PENDING") |
| not_searched | missing | missing | missing | missing | missing | missing | missing | missing |

Note: the same fields do appear as top-level keys in the lane4 mh-13 and mh-14 step1-validation.json files on this worktree's HEAD (for example "not_searched" and "step2_started"), so the repo convention is visible. The Lane 3 validation records do not follow it for step2_started or not_searched. None of the four c1-source-map.json files carries any of the four fields.

## 4. Status consistency

c1_status (all four maps): "C1_PREPARED_NOT_ACCEPTED".
validation status (all four): "RESULT_READY"; independent_acceptance: "PENDING".

No direct contradiction: both fields say the chapter is not accepted. However, the two files use different vocabularies and no rule in these records maps one to the other, so agreement cannot be tested mechanically.

Contradictions between open_notes or notes and status labels:

- mh-09 map open_notes: "All other books still unmapped for this chapter, so this is not a complete C1." This conflicts with EXTRACTED entries for banerjee_dube (chapters [5]), tn_class12 (chapters [14]) and short_notes in the same file, and with validation books_mapped = 4.
- mh-10 map open_notes: "Other books unmapped for this chapter." This conflicts with EXTRACTED entries for banerjee_dube (chapters [5, 6]), tn_class12 (chapters [15]) and short_notes in the same file.
- mh-09 map, book short_notes: status "EXTRACTED", physical_pdf_pages [], printed_pages []; its note reads "Block not located; the two located blocks start at sheets 8 and 37." The label EXTRACTED contradicts the note.
- mh-12 map, book udaán: status "PRINTED_ONLY", physical_pdf_pages [], printed_pages []; note: "Gandhi era chapters; contents table not read for these." PRINTED_ONLY is stated, but no printed page is recorded and the note says no contents table was read.
- mh-12 map, book spectrum_2020: status "EXTRACTED", chapters [15, 16, 17]; note: "Chapter 15 at sheet 336 and 16 at 359 read; chapter 17 starts before 388 but its opening sheet was not read." Chapter 17 is listed under an EXTRACTED entry with no located sheet for it.

Consistent examples (for reference): mh-11 open_notes "Spectrum chapters 13 and 14 located at sheets 313 and 325" fits physical range 313-335. mh-09 open_notes "sheets 270 and 278" fits range 270-287. mh-12 open_notes "MP material for this chapter is not yet sourced" fits mp_gk GAP_PENDING_MP_SOURCE.

## 5. Book key consistency

Keys used (same list in all four map files, 10 keys each): spectrum_2020, spectrum_2017, banerjee_dube, tn_class12, short_notes, udaán, ncert_part3, grover, mp_gk, slides_notes.

- Non-plain-ASCII key: "udaán" (contains U+00E1, UTF-8 bytes C3 A1). It is identical in all four files, so it is a convention defect (key should be plain ASCII), not a mismatch.
- Keys differing between files: none.
- Keys present in one file but absent from another: none.

## 6. EXTRACTED entries with empty physical_pdf_pages

| File | Book key | status | physical_pdf_pages | Count |
|---|---|---|---|---|
| mh-09 c1-source-map.json | short_notes | EXTRACTED | [] | 1 |
| mh-10 c1-source-map.json | - | - | - | 0 |
| mh-11 c1-source-map.json | - | - | - | 0 |
| mh-12 c1-source-map.json | - | - | - | 0 |

Total: 1 (mh-09 short_notes, the same entry that contradicts its own note in section 4).

## Other observations (not in the six requested checks)

- physical_pdf_pages mixes types: some entries are integers (mh-09 tn_class12 [79]; mh-10 tn_class12 [85], short_notes [37]; mh-11 short_notes [37], spectrum_2017 [341, 354]; mh-12 spectrum_2017 [366, 391, 404], tn_class12 [90], short_notes [8]) while range entries are strings ("270-287"). Low.
- Validation pages_inspected_ranges exceed the map: mh-11 "Spectrum 2017 sheets 341 to 361" (map records up to 354); mh-12 "Spectrum 2017 sheets 366 to 414" (map records up to 404). This may be inspection scope rather than an error, but the map does not record these sheets. Low.
- books_mapped counts agree with EXTRACTED counts: mh-09 4, mh-10 4, mh-11 5, mh-12 5.

## Defect list

| Severity | Defect |
|---|---|
| High | Stage fields missing: step2_started and not_searched are absent from all 8 files. The four c1-source-map.json files carry none of the four fields. |
| High | mh-09 short_notes is EXTRACTED with empty physical_pdf_pages while its note says "Block not located". Status contradicts the note. |
| High | mh-09 and mh-10 open_notes say other books are unmapped ("All other books still unmapped...", "Other books unmapped...") while EXTRACTED entries exist in those maps. |
| Medium | zero_dash and independent_acceptance are only nested (zero_dash) or only in the validation file (independent_acceptance); not in the maps. Brief expects them in the stage record. |
| Medium | mh-12 udaán is PRINTED_ONLY with no printed or physical page, and its note says no contents table was read. |
| Medium | mh-12 spectrum_2020 lists chapter 17 under EXTRACTED while its note says the opening sheet was not read. |
| Low | Non-ASCII book key "udaán" in all four maps. |
| Low | Mixed integer and string types in physical_pdf_pages and printed_pages. |
| Low | Validation pages_inspected ranges (mh-11 to 361, mh-12 to 414) extend beyond the sheets recorded in the maps. |
| Low | c1_status and validation status use different vocabularies with no mapping, so agreement cannot be checked mechanically. |

## Scope

This is a mechanical records check, not a source or teaching review. It did not verify any page number, sheet, printed-page offset, or historical claim against the PDFs, and it did not judge content. Dash counts are on the raw committed bytes of the eight blobs.
