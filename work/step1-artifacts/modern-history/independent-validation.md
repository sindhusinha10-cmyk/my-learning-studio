# Independent validation report: Modern History Step 1 artifacts

Validator role: independent check only. No artifact was modified except this report.

- Repository: F:\Code by Akshat\mppsc
- Branch observed: arena/deepai-master-factory (not switched)
- Target: work/step1-artifacts/modern-history/
- Validation time: 2026-12-06 23:52 +05:30
- Host: Windows, Python 3.13.5, pytest 9.2.0

## Verdict

PASS. All seven mechanical checks pass, and the eighth judgment finds the PENDING_M4_REVIEW label truthful for a pending review packet, subject to the defects and limitations below. One medium defect and one low defect were found. Neither defect changes the acceptance status, but the medium defect misstates why 12 of the 15 gaps exist.

Mechanical checks passed: 7 of 7.
Judgment check: truthful as PENDING_M4_REVIEW, with overstatement risk noted in Check 8.

## Evidence per check

### Check 1: Every SHA-256 in README.md matches the file bytes

Command (from repository root, Python hashlib):

```
python -c "import hashlib,os,json; d=r'F:\Code by Akshat\mppsc\work\step1-artifacts\modern-history'; ns=sorted(os.listdir(d)); print(json.dumps({n:[os.path.getsize(os.path.join(d,n)), hashlib.sha256(open(os.path.join(d,n),'rb').read()).hexdigest()] for n in ns if n!='independent-validation.md'}, indent=1))"
```

Observed result: 9 of 9 listed files match both the README SHA-256 and the README byte count.

| File | Bytes observed | SHA-256 match |
| :--- | ---: | :--- |
| toc.json | 84683 | yes |
| skeleton.json | 32700 | yes |
| latest_step1_validation.json | 1760 | yes |
| latest_step1_testing.json | 6912 | yes |
| latest_step1_validation.rollup.json | 1966 | yes |
| latest_step1_testing.rollup.json | 701 | yes |
| review-packet-manifest.json | 1229 | yes |
| coverage.md | 437 | yes |
| GAPS.md | 1089 | yes |

Observed hashes:

```
toc.json 16ac5f4f68ce1e10fc79bb04999779d3aa2a3dfbfb805c77e99f7f9028d9870d
skeleton.json 9000b8f9c1a07a138b6f8eca70a8f0f3a80b5c21213c2bb2c75bbac08e2f2915
latest_step1_validation.json 930306f3a29a5d70d1b75362778ab9515af9b87e28982bf071c3f43e7a6bfab4
latest_step1_testing.json a86b08eb254557706aa88bf46e3ec99996e9c10078ffef4d96833b8a095807a8
latest_step1_validation.rollup.json b9983e0f07ce92a91a5c990cec3ddb5d9d0f1be0d34478550d99bc38edf43cde
latest_step1_testing.rollup.json 3e4b26f9162de91d24bd04c6f390c2295b3394ddfa14032f40f6dbdeef654196
review-packet-manifest.json db5eb24fbaa9df0df2cc36da15a293e84946bdf23bcfbc344db0cf04632ffc90
coverage.md 2c763ce16328ae840b778a73d32ab014f707c462876fff7464bf9d0fd438f796
GAPS.md eb02d75def44b7f72a7218b5f083bdcfeedb4645c4c2b8134ca126ed6884c36a
```

Additional evidence: the three file records inside review-packet-manifest.json also match bytes and hashes (checked with the same hashlib routine; result true).

### Check 2: skeleton.json acceptance status

Command:

```
python -c "import json; s=json.load(open('work/step1-artifacts/modern-history/skeleton.json',encoding='utf-8')); print(s['acceptance_status'], s['is_accepted_toc'], len(s['nodes']))"
```

Observed output:

```
PENDING_M4_REVIEW False 60
```

Node status spread: COVERED 25, LEGACY_REFERENCE 20, GAP 15.

### Check 3: no acceptance artifact for this build

Command:

```
Get-ChildItem -Recurse -Force 'F:\Code by Akshat\mppsc\mppsc new nov\runtime\step1' | Where-Object { $_.Name -eq 'acceptance.json' -or $_.Name -like '*accepted*' -or $_.FullName -match '\\accepted(\\|$)' }
```

Observed result: no matching file or directory.

Directories present under runtime/step1:

```
runtime/step1/export
runtime/step1/validation_reports
runtime/step1/validation_reports/modern-history
```

A wider name search for 'accept' under mppsc new nov/runtime also returned no match. runtime/step1/export/manifest.json reports acceptance_status PENDING_M4_REVIEW and is_accepted_toc false. No accepted TOC or owner acceptance artifact exists for this build on this host.

### Check 4: validation and testing reports

Command:

```
python -c "import json; v=json.load(open('work/step1-artifacts/modern-history/latest_step1_validation.json',encoding='utf-8')); t=json.load(open('work/step1-artifacts/modern-history/latest_step1_testing.json',encoding='utf-8')); print(v['status'], v['ok'], len(v['checks']), all(c['ok'] is True for c in v['checks'])); print(t['status'], t['ok'], len(t['tests']), all(x['ok'] is True for x in t['tests']), t['counts'])"
```

Observed output:

```
PASSED True 7 True
PASSED True 5 True {'failed_files': 0, 'test_files': 5}
```

All seven validation checks are ok true: toc_nodes_complete, skeleton_nodes_complete, duplicate_node_ids, p0_blockers, gap_coverage, coverage_map, forbidden_dashes. The two rollup files also report status PASSED with passed 1 and failed 0.

### Check 5: coverage numbers agree

Command:

```
python -c "import json; t=json.load(open('work/step1-artifacts/modern-history/toc.json',encoding='utf-8')); print('books',len(t['books']),'rows',len(t['toc']),'gaps',len(t['gaps']),'sheets',len(t['sheets'])); print('gap bullets',sum(1 for l in open('work/step1-artifacts/modern-history/GAPS.md',encoding='utf-8') if l.startswith('- [GAP]')))"
```

Observed output:

```
books 10 rows 40 gaps 15 sheets 313
gap bullets 15
```

README says 10 of 26 books, 40 TOC rows, 60 skeleton nodes (25 covered, 15 GAP, 20 other), 15 gaps. These agree with toc.json (10 books, 40 rows, 15 gaps, 313 sheets), skeleton.json (60 nodes; 25 COVERED, 15 GAP, 20 LEGACY_REFERENCE), GAPS.md (15 GAP bullets), and coverage.md (25 covered, 15 gap, 20 legacy, 110 of 313 sheets mapped). The 26-book denominator appears only in the validation and testing counts (books_in_subject 26); it was not independently recomputed from a source catalog. README's 10 books and 15 gaps are consistent with the artifacts.

Coverage arithmetic: 25/60 nodes = 41.7 percent; 110/313 sheets = 35.1 percent.

### Check 6: no U+2013 or U+2014

Command:

```
python -c "
import os
base='F:/Code by Akshat/mppsc/work/step1-artifacts'
tot=0
files=0
hits=[]
for root,dirs,fs in os.walk(base):
    for f in fs:
        p=os.path.join(root,f)
        files+=1
        try: t=open(p,encoding='utf-8').read()
        except Exception as e:
            hits.append((p,'read-error',str(e))); continue
        c=t.count('\\u2013')+t.count('\\u2014')
        if c:
            hits.append((os.path.relpath(p,base),c))
        tot+=c
print('files_scanned',files)
print('dash_occurrences',tot)
print('hits',hits)
"
```

The scan walks every file under work/step1-artifacts and counts both characters in each UTF-8 text file.

Observed output:

```
files_scanned 13
dash_occurrences 0
hits []
```

Scope: 10 files in modern-history plus tools/build.py, tools/persist.py and tools/publish.py. The count is zero across all 13 files. A post-write rescan that also included this report found 14 files and 0 occurrences.

### Check 7: step1 test suite

Command:

```
$env:PYTHONPATH='F:\Code by Akshat\mppsc\mppsc new nov'; cd 'F:\Code by Akshat\mppsc'; python -m pytest 'mppsc new nov/step1/tests' -q
```

Observed output:

```
............................................................             [100%]
60 passed in 7.88s
EXIT=0
```

Exact pass count: 60 passed, 0 failed, exit code 0.

Note: this run collected 9 test files. The stored latest_step1_testing.json covers 5 files. See the low defect below.

### Check 8: truthfulness of publishing as PENDING_M4_REVIEW

Judgment: the status is truthful as a pending review packet, not as accepted content. Evidence: acceptance_status is PENDING_M4_REVIEW in skeleton.json, review-packet-manifest.json, both reports and the export manifest; is_accepted_toc is false in skeleton.json and the manifest; no acceptance artifact exists under runtime/step1; every surface that states coverage says 10 of 26 books and 15 GAP nodes; and the validation limitations explicitly say 10 of 26 books and 15 gaps.

Risk of overstatement:

1. The word PASSED is a technical validation result, not coverage adequacy. A reader skimming the README can read '7 checks, all passed' and 'testing PASSED' as content completeness, while only 25 of 60 skeleton nodes (41.7 percent) and 110 of 313 pages (35.1 percent) are mapped. The README does state the 10-book limitation, which mitigates but does not remove this risk.
2. The stated cause of the gaps is inaccurate for most gaps. Both report limitations state that the 15 nodes remain GAP because their source books are not in the built set, and the README implies the same cause. Evidence shows 12 of the 15 gaps name a source that is in the built set: 6 by exact book title and 6 as Hindi headings from MP CURRENT AFFAIRS 2023 (see medium defect). A rebuild on the AVD host may therefore not close those gaps, so the sentence 'a rebuild there will widen coverage' is optimistic for 12 of 15 gaps.
3. The '10 books' count includes a syllabus PDF and a 2023 current affairs compilation, and at least one built history book produced zero mapped sheets. Book count alone therefore overstates substantive history coverage. The page-level figure (110 of 313) and node-level figure (25 of 60) are the more honest measures.

None of these makes PENDING_M4_REVIEW false. They do mean the packet should not be promoted beyond PENDING_M4_REVIEW without correcting the gap-cause statement and reviewing the 12 gaps that sit inside built books.

## Defects

### MEDIUM: gap root cause is misstated

Evidence: the limitations in latest_step1_validation.json and latest_step1_testing.json state that the 15 GAP nodes remain GAP because their source books are not in the built set, and the README implies the same cause. In skeleton.json, 12 of the 15 gaps name a source that is in the built set:

- 14.TheRevoltof1857: book_id 1d687c3be4f438bbd85f41f4 (built; book.md exists; pages_total 7, sheets_mapped 0).
- Spectrum_Short_Notes: book_id 326231c24602cbfb923d7673 (built).
- 12.NewspapersandJournals: book_id 453dfa8956520b61d2aba2e4 (built).
- 15.tribalandpeasantsrevolt: book_id 5a3fdd2f816fdbc49241efd6 (built).
- Six Hindi-titled nodes: book_id 5d954d965204ac40cf52311a (MP CURRENT AFFAIRS 2023, built).
- Spectrum_Revision_Notes_Ch1_to_Ch38: book_id debf89f8ec02f30b4fd4d514 (built).
- 13.reformers: book_id fd702b9a13709f32dcc9f9be (built).

The remaining 3 gaps (Themes in Indian History Part 3, Class 8th NCERT, Spectrum by Rajiv Ahir) name books outside the built set, although their book_id field points at the syllabus PDF. The dominant cause is failure to locate concrete sheet ranges in books already present, not absence of the books. Impact: the packet can mislead reviewers about extraction quality and about what an AVD-host rebuild would fix. Severity: medium, because it is a factual statement in the disclosed limitations and it affects the rebuild plan.

### LOW: testing scope is a subset and is not disclosed as such

latest_step1_testing.json reports 5 test files: test_toc_extractor.py, test_front_matter.py, test_skeleton_builder.py, test_service.py, test_toc_handoff.py. The step1/tests directory contains 9 files. The other four are test_ai_review.py, test_db_persistence.py, test_server_step1.py and test_story_acceptance_s1.py. They are not listed as not-run in the limitations, and the README says '5 step1 test files, all passed' without saying that four files in the same directory were outside the recorded run. The independent full-suite run passed all 60 tests, so there is no current failure, but the recorded PASSED is scoped to a subset. Severity: low, because the independent full suite passes today.

## Limitations of this validation

- This is a technical and record-consistency review. It did not verify the factual accuracy of TOC titles, page ranges, OCR text, edition claims or source rights against the PDFs.
- The 26-book denominator was taken from the validation counts and not recomputed from a source catalog.
- The build scripts (work/step1-artifacts/tools/build.py, persist.py, publish.py) were not rerun, so byte reproducibility from source was not tested. Only the resulting bytes, hashes and tests were checked.
- The independent pytest run used the host's current Python and package versions. The stored test logs name Python 3.13.5 and pytest 9.2.0, which match this host.
- The full-suite pass (60 tests) is current behavior, not proof that the stored artifact was produced by exactly those tests.
- Coverage remains partial: 10 of 26 books, 25 of 60 nodes, 110 of 313 sheets. This validation does not make the TOC complete or accepted.
- Only this report file was written. Existing artifacts were left byte-identical; the README-listed hashes still match after the validation run.
