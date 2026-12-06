# Step 1 artifacts: Modern History (deterministic, no AI)

Status: PENDING_M4_REVIEW. The Owner Accept TOC gate was not touched and no acceptance was recorded.

Built on 2026-12-06 from the Step 0 extraction runs present on this host. Only 10 of the 26 Modern History books carry book.md and pages.json here, so the TOC covers those 10 and 15 headings stay GAP.

The GAP causes differ. Some headings name books with no extracted MD on this host (for example Themes in Indian History Part 3, Class 8th NCERT, Spectrum by Rajiv Ahir). Others name books that are already in the build but the extractor found no concrete page range for them (for example 14.TheRevoltof1857, 12.NewspapersandJournals, 13.reformers, Spectrum_Short_Notes, and the Hindi headings from MP CURRENT AFFAIRS 2023). Independent validation found 12 of the 15 GAP headings name sources already in the set, so an AVD rebuild must not be assumed to close them.

## Provenance

- Books included: 10
- TOC rows: 40
- Skeleton nodes: 60 (25 covered, 15 GAP, 20 other)
- Export packet files: manifest.json, skeleton.json, coverage.md, GAPS.md
- Deterministic validation: 7 checks, all passed
- Deterministic testing: 5 step1 test files, all passed

## Books

- 1d687c3be4f438bbd85f41f4 : 14.TheRevoltof1857
- 2ff3f979e3e0871ee2871f0c : 7.ModeratePhase1858-1905
- 326231c24602cbfb923d7673 : Spectrum_Short_Notes
- 42ac944848cdfc9267480053 : 2.ModernHistory-syllabus (1)
- 453dfa8956520b61d2aba2e4 : 12.NewspapersandJournals
- 5a3fdd2f816fdbc49241efd6 : 15.tribalandpeasantsrevolt
- 5d954d965204ac40cf52311a : MP CURRENT AFFAIRS 2023
- debf89f8ec02f30b4fd4d514 : Spectrum_Revision_Notes_Ch1_to_Ch38
- fd702b9a13709f32dcc9f9be : 13.reformers
- ff0a8b380827efbed6d2ef71 : MP GK 05 _ Class Notes

## Files and SHA-256

| File | SHA-256 | Bytes |
| :--- | :--- | :--- |
| toc.json | 16ac5f4f68ce1e10fc79bb04999779d3aa2a3dfbfb805c77e99f7f9028d9870d | 84683 |
| skeleton.json | 9000b8f9c1a07a138b6f8eca70a8f0f3a80b5c21213c2bb2c75bbac08e2f2915 | 32700 |
| latest_step1_validation.json | f21d1fbfc58d08f1c890a4c0119c2782384fa26ddf5b3803c8512e0f15508038 | 2009 |
| latest_step1_testing.json | 03ad99280dca2a19dfaa136d9bfe1a702a1f7db74bd5d056c6372127e5e97189 | 7658 |
| latest_step1_validation.rollup.json | 822a7951a3f6159b0aa485b2757a43345569789bd11beb6a8ee0737fb1b2d162 | 1966 |
| latest_step1_testing.rollup.json | 9b971ced695e76369057abf657bec78494d9c790cf6307c5a4676910960a8199 | 777 |
| review-packet-manifest.json | db5eb24fbaa9df0df2cc36da15a293e84946bdf23bcfbc344db0cf04632ffc90 | 1229 |
| coverage.md | 2c763ce16328ae840b778a73d32ab014f707c462876fff7464bf9d0fd438f796 | 437 |
| GAPS.md | eb02d75def44b7f72a7218b5f083bdcfeedb4645c4c2b8134ca126ed6884c36a | 1089 |

## Reproduce

From the repository root on a host that holds the Step 0 runs:

```
python mppsc new nov/runtime/testing/_step1_build.py
python work/step1-artifacts/tools/finalize.py
```

The scripts call step1/service.py build, export, validate and test with include_ai=False.

