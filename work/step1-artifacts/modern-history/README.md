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
| toc.json | 90b89c40a83e46cf1d47edba943979cfbeb1001563d01f5574859ace8645335f | 84683 |
| skeleton.json | b2630b4963253dd8a941d0cc96132a03e4da498bcc96ad3c587665a3211d6e02 | 32682 |
| latest_step1_validation.json | 454eeb1aa973a6899184ea406f0ff0a75a4bbe1e9bb76e64195a6da4dd8659bf | 3801 |
| latest_step1_testing.json | 3c6e0fc4e35927e508750bc5c01917742f7aae8d706172b63f39bc5d24c3fefa | 8735 |
| latest_step1_validation.rollup.json | 31930450212e92c9a33d8b55d6a3f755e049986e97e08f2ec326b3d9c1a61de1 | 1910 |
| latest_step1_testing.rollup.json | 9f0fbcbe1ecfde16839157bbdd3a2d8e7d61ff1ea755bf953ded843f1e1ee192 | 724 |
| review-packet-manifest.json | e7988d400906dd708e118a9130aa0e5fb20e112aa8872cd7739a1c75ed54919d | 1229 |
| coverage.md | 2c763ce16328ae840b778a73d32ab014f707c462876fff7464bf9d0fd438f796 | 437 |
| GAPS.md | eb02d75def44b7f72a7218b5f083bdcfeedb4645c4c2b8134ca126ed6884c36a | 1089 |

## Reproduce

From the repository root on a host that holds the Step 0 runs:

```
python mppsc new nov/runtime/testing/_step1_build.py
python mppsc new nov/runtime/testing/_step1_persist.py
```

The scripts call step1/service.py build, export, validate and test with include_ai=False.
