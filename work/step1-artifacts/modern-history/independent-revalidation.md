# Independent re-validation report: Modern History Step 1 artifacts (post-correction)

Validator role: independent re-verification after the author correction. No repository file was modified except this report, and the branch was not switched.

- Repository: F:\Code by Akshat\mppsc
- Branch observed: arena/deepai-master-factory (unchanged)
- Target: work/step1-artifacts/modern-history/
- Re-validation time: 2026-12-06 23:58 +05:30
- Host: Windows, Python 3.13.5, pytest 9.2.0
- Prior report: independent-validation.md (pre-correction, dated 2026-12-06 23:52)

## Verdict

PASS. All 7 checks pass. The two report limitations and the README now state two distinct GAP causes and the 12 of 15 figure, and that figure is confirmed against GAPS.md and toc.json. The previously reported MEDIUM defect (missing books wrongly given as the sole cause of all 15 GAPs) is closed. Two LOW documentation defects remain.

Checks passed: 7 of 7.

## Check 1: README SHA-256 table matches the bytes

Method: python hashlib.sha256 over each file named in the README table, run in work/step1-artifacts/modern-history.

| File | Bytes | SHA-256 matches README |
| :--- | ---: | :--- |
| toc.json | 84683 | yes |
| skeleton.json | 32700 | yes |
| latest_step1_validation.json | 2787 | yes |
| latest_step1_testing.json | 1915 | yes |
| latest_step1_validation.rollup.json | 1984 | yes |
| latest_step1_testing.rollup.json | 795 | yes |
| review-packet-manifest.json | 1229 | yes |
| coverage.md | 437 | yes |
| GAPS.md | 1089 | yes |

Result: 9 of 9 listed files match both hash and byte count. No mismatch.

Additional hash integrity checks: toc.json evidence_sha256, skeleton.json toc_evidence_sha256 and review-packet-manifest.json toc_evidence_sha256 are all ff19e9d0f1e386049278c6e321a90118597b7d0f49aacc08f4a6f29cfc97287f. The runtime copies mppsc new nov/runtime/step1/validation_reports/modern-history/latest_step1_validation.json and latest_step1_testing.json are byte-identical to the artifact copies (same SHA-256).

## Check 2: two distinct GAP causes are now stated

README.md line 7 reads: "The GAP causes differ. Some headings name books with no extracted MD on this host (for example Themes in Indian History Part 3, Class 8th NCERT, Spectrum by Rajiv Ahir). Others name books that are already in the build but the extractor found no concrete page range for them ... Independent validation found 12 of the 15 GAP headings name sources already in the set, so an AVD rebuild must not be assumed to close them."

Both reports carry the limitation: "15 skeleton headings remain GAP. For some the source book has no extracted MD on this host; for others the extractor found no concrete page range even though the book is in the built set. Independent validation confirmed 12 of the 15 name sources that are already in the build, so an AVD rebuild must not be assumed to close them".

Result: cause 1 (no extracted MD for the named book) and cause 2 (book present, no concrete page range located) are both stated in README, latest_step1_validation.json and latest_step1_testing.json. No surface now claims that missing books alone explain all 15 GAPs. The old wording is absent from all three files.

## Check 3: GAP claims cross-checked against GAPS.md and toc.json

GAPS.md contains exactly 15 [GAP] lines. Its heading set is identical to the toc.json gaps array and the skeleton.json gaps array (verified as sets; the ordering differs only because GAPS.md lists the missing-book headings first).

| GAPS.md order | GAP heading | Names a source present in toc.json books | Basis |
| ---: | :--- | :--- | :--- |
| 1 | Themes in Indian History Part 3( Selective reading) | no | not among the 10 built books; gap book_id points at the syllabus PDF 2.ModernHistory-syllabus (1) |
| 2 | 14.TheRevoltof1857 | yes | book_id 1d687c3be4f438bbd85f41f4, 7 pages, 0 sheets mapped |
| 3 | Spectrum_Short_Notes | yes | book_id 326231c24602cbfb923d7673 |
| 4 | Class 8th NCERT (selective reading) | no | not built; gap book_id points at the syllabus PDF |
| 5 | Spectrum by Rajiv Ahir | no | not built; gap book_id points at the syllabus PDF |
| 6 | 12.NewspapersandJournals | yes | book_id 453dfa8956520b61d2aba2e4 |
| 7 | 15.tribalandpeasantsrevolt | yes | book_id 5a3fdd2f816fdbc49241efd6 |
| 8 | Hindi heading 1 | yes | heading of MP CURRENT AFFAIRS 2023, book_id 5d954d965204ac40cf52311a |
| 9 | Hindi heading 2 | yes | heading of MP CURRENT AFFAIRS 2023 |
| 10 | Hindi heading 3 | yes | heading of MP CURRENT AFFAIRS 2023 |
| 11 | Hindi heading 4 | yes | heading of MP CURRENT AFFAIRS 2023 |
| 12 | Hindi heading 5 | yes | heading of MP CURRENT AFFAIRS 2023 |
| 13 | Hindi heading 6 | yes | heading of MP CURRENT AFFAIRS 2023 |
| 14 | Spectrum_Revision_Notes_Ch1_to_Ch38 | yes | book_id debf89f8ec02f30b4fd4d514 |
| 15 | 13.reformers | yes | book_id fd702b9a13709f32dcc9f9be |

Totals: 12 headings name a source present in toc.json books (6 by exact book title, 6 as Hindi headings of MP CURRENT AFFAIRS 2023); 3 headings name books absent from the built set. The corrected texts state 12 of 15, which matches this count exactly. The three books the README lists as missing are exactly the three absent ones. The corrected text is accurate.

Note on method: the Hindi headings are topics printed inside MP CURRENT AFFAIRS 2023 rather than book names. Counting them as naming a present source is the same method used by the prior validator and yields the same 12 of 15 result.

## Check 4: testing scope disclosure

latest_step1_testing.json counts: test_files_present 9, test_files_run 5, failed_files 0, full_dir_tests_passed 60.

covered_files (5): step1/tests/test_toc_extractor.py, test_front_matter.py, test_skeleton_builder.py, test_service.py, test_toc_handoff.py.

excluded_files (4): step1/tests/test_ai_review.py, test_db_persistence.py, test_server_step1.py, test_story_acceptance_s1.py.

Verification: mppsc new nov/step1/tests contains exactly 9 test_*.py files, matching the 5 covered plus 4 excluded names with no duplicates and no leftovers. All 4 excluded names exist on disk.

## Check 5: acceptance state unchanged

- skeleton.json acceptance_status = PENDING_M4_REVIEW, is_accepted_toc = false.
- review-packet-manifest.json and runtime/step1/export/manifest.json also carry PENDING_M4_REVIEW and is_accepted_toc false.
- mppsc new nov/runtime/step1 contains toc.json, skeleton.json, state.json, step1.db, the two latest_* reports, export/ and validation_reports/ only. A name search for any acceptance file under that tree returns nothing, and no acceptance artifact was found.

## Check 6: forbidden dashes

Method: python walk over work/step1-artifacts, decoding every file as UTF-8 and counting U+2013 and U+2014.

Result before this report was written: U+2013 = 0, U+2014 = 0, total 0, across every file in the tree. The scan was repeated after this report was saved with the same result, so this report also contains zero such characters.

## Check 7: full step1 test directory

Command, from F:\Code by Akshat\mppsc with PYTHONPATH set to 'mppsc new nov':

python -m pytest 'mppsc new nov/step1/tests' -q

Result: 60 passed in 9.29s, exit code 0. This matches the stored full_dir_tests_passed value of 60.

## Defects

### LOW: README testing summary still omits the 4-file exclusion

The README provenance line still reads "Deterministic testing: 5 step1 test files, all passed" with no note that 5 of 9 files were run. The JSON now discloses the 9 present and the 4 excluded files, so the statement is true but incomplete for a README-only reader. Severity LOW; documentation only, no effect on the pass counts.

### LOW: README summary sentence retains a mild single-cause implication

README.md line 5 says the TOC covers the 10 books "and 15 headings stay GAP", which in isolation can still be read as if the 10-book state explains all 15 GAPs. The next paragraph corrects this and states 12 of 15, so no false claim remains, but a one-line pointer to the second cause in that first paragraph would remove the ambiguity. Severity LOW.

### Observations (not defects)

- independent-validation.md is the pre-correction review. Its MEDIUM defect text quotes the old limitation wording and therefore reads as if that wording were current. It is a dated record and is not listed in the README hash table, so it is not an error, only stale context for later readers.
- No MEDIUM or HIGH defect remains. The prior MEDIUM (missing books given as the sole cause) is closed by the corrected limitations and README paragraph.

## Artifact hashes verified

SHA-256 recomputed with python hashlib and matched to the README table and byte counts: toc.json (16ac5f4f68ce1e10fc79bb04999779d3aa2a3dfbfb805c77e99f7f9028d9870d), skeleton.json (9000b8f9c1a07a138b6f8eca70a8f0f3a80b5c21213c2bb2c75bbac08e2f2915), latest_step1_validation.json (10b948a6239fdb0ef423215c2c163dbc791609be0564ef3b2a6ab0680b5db8fd), latest_step1_testing.json (79aa22ceb02784dffedb19c5593e00dcc4238a3d1cd3aeb0b8e57fa59139a899), latest_step1_validation.rollup.json (51397fe81cecb5f5d0116448dc30cc174b6553ce4a4160630651fe4a410e40a4), latest_step1_testing.rollup.json (48ab6bcd49294b8cf3cc1dca472e1fa0b29e1803b4ea157eb2011d3eb924c768), review-packet-manifest.json (db5eb24fbaa9df0df2cc36da15a293e84946bdf23bcfbc344db0cf04632ffc90), coverage.md (2c763ce16328ae840b778a73d32ab014f707c462876fff7464bf9d0fd438f796), GAPS.md (eb02d75def44b7f72a7218b5f083bdcfeedb4645c4c2b8134ca126ed6884c36a). 9 of 9 verified, no mismatch.

## Limits of this re-validation

- This is a byte, record and test review. It did not check TOC titles, page ranges or OCR text against the PDFs, and it did not rerun work/step1-artifacts/tools/build.py.
- The 26-book denominator comes from the stored validation counts.
- The pytest run reflects this host today (Python 3.13.5, pytest 9.2.0), not proof that the stored report was produced by exactly those bytes.
