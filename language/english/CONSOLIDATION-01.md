# English Consolidation 01

## Ruling implemented

The canonical English root on `arena/861081c9-mp` is now
`language/english/`. The former branch split is closed: this branch previously
held only the four reference PDFs under `english/resource/`, while
`arena/fee670f7-mp` held the drafted chapter, the implementor work records and
the English gate.

## Provenance

The following three files were imported byte for byte from implementor commit
`0511aed98a20c973391c3912ee3e7cbc453992ec`:

| Imported path | Git blob |
| --- | --- |
| `language/english/book/src/01-grammar-foundations.html` | `dbc7176c318b38e965fbaa00a2a728f17bb24807` |
| `language/english/work/PROGRESS.md` | `f9cf5f9e3cd84f900c7ea9cc4b3542dfd9c7d931` |
| `language/english/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` | `5d8cb6e4d7950782762e85f1e22d3b2e2260f50f` |

The four reference PDFs already held on this branch were moved, not copied,
from `english/resource/` to `language/english/resource/`:

| File | SHA-256 |
| --- | --- |
| `DISHA SSC ENGLISH .pdf` | `1c6216a7d2b81c49d1da810b8bd222adbcd89dab500b25b86044ff34fe4581d3` |
| `Kiran's_SSC_English_Language_.pdf` | `0a112700ca09143a2333ee2b2059e576b6f56fc09366ffa0c855f2246a417a1d` |
| `sc gupta english.pdf` | `13501c3433d7c7799c234cfb6598834f6d00a3d12bc27e173becd61c09c3e15a` |
| `sp bakshi english.pdf` | `2cffc6ec3e9d14c31edfb58c8d0a7488ab86791892ae93686c582ffa450e69c4` |

`tools/check_english.py` was imported from the same implementor commit and
then changed only to read `language/english/book/src/` by default.

## Verification

```text
python3 tools/check_english.py
exit 0; 1 page; 4 stations; 0 findings
G01 547 words, longest sentence 27
G02 488 words, longest sentence 28
G03 498 words, longest sentence 28
G04 457 words, longest sentence 25

python3 tools/check_english.py --selftest
exit 0; the clean control held and every seeded defect was caught
```

## Present status

G01 to G04 are drafted and mechanically clean. G05 to G15 are not started.
The imported chapter and work records retain pre consolidation references to
`english/resource/` as historical text. The resources are physically held at
`language/english/resource/`; the producing role must correct the chapter
footer in its next English return. Auditor 2 has not rewritten the production
chapter while consolidating it.
