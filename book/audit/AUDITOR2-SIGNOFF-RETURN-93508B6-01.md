# Auditor 2 signoff return: 93508b6 and fetched successor

## Decision

The generator metadata regression has been reproduced successfully, but full Economy and SVG signoff is withheld. The requested commit `93508b6863038a0a12b2c3ae56d443a667db66bf` is not the latest fetched tip: `c08637c48dc17d835d2a1abf3f8c016c1174be0b` follows it and changes many Economy HTML pages. Both commits were tested in detached worktrees. The active checkout remains at `9bb93b6` because 46 untracked paths would overlap a fast-forward. No production files were changed.

## Generator and standalone SVG evidence at 93508b6

I ran `python /home/user/mp-review-93508b6/economy/assets/source/generate_story_infographics.py` with a separate scratch directory as the working directory. All 16 outputs were generated, parsed, and byte-for-byte identical to the corresponding committed SVGs at 93508b6. Each has the required `0 0 1200 675` viewBox, role `img`, nonempty title and description, and two ordered `aria-labelledby` references resolving to its own title and description. There were no duplicate IDs within any individual SVG.

The six previously generic standalone descriptions now describe subject matter, and the six templates contain their metadata directly. This verifies the reported generator persistence defect for the current templates. It is not a permanent guarantee against future edits, nor proof that the descriptions are factually sound, that inline copies match, or that complete adjacent text twins exist.

## Direct regression results

| Revision | Narrow scanner | Economy unittest | English checker |
|---|---|---|---|
| `93508b6` | Exit 1, one SVG XML finding | Exit 0, 37 tests passed | Exit 0, 7 pages, 16 stations, 0 findings |
| `c08637c` | Exit 1, one SVG XML finding | Exit 0, 37 tests passed | Exit 0, 7 pages, 16 stations, 0 findings |

Commands were `python book/auditor2-regression/scan_retest_399a52a.py`, `python -m unittest discover -s economy/work/tests`, and `python tools/check_english.py`. The scanner finding is the third SVG in `economy/book/src/21-mp-tribal-rural-economy.html`: a `tspan` is closed by `</td>` instead of `</tspan>` at file line 230. The reported SVG-relative location is line 72 column 144 at 93508b6 and column 146 at c08637c. The existing inline E21 title and description at lines 159 to 161 are still the older generic version; standalone generator repair did not correct the inline copy.

## Material blockers beyond the metadata fix

1. The standalone E01-P01 still states `GDP at MP = Total GVA` without net product taxes. E05-P01 still classifies disinvestment as non-tax revenue. E07-P01 still sends the statutory inflation-target failure explanation to Parliament rather than the Central Government. E13-P01 teaches 2020 MSME limits without clearly marking them historical. E16-P01 still names the Bank of Japan as a gold pledge recipient. E21-P01 still states blanket mandatory consent for land acquisition and mining. These are examples, not an exhaustive current fact check.
2. The previous ten-gate review recorded unresolved station mapping, official-source and quantitative verification, incomplete text twins, and pending A4, grayscale, screen-reader and human proof. The MP Economic Survey 2024-25 could not be opened at the official location during that review. Passing 37 tests does not close these gates.
3. The successor `c08637c` enlarged font sizes across HTML and SVGs. In D21, body font size changed from 16px to 42.2px, print body from 13px to 34.3px, and SVG font sizes increased without a corresponding demonstrated re-layout of coordinates. This is a print and overlap risk, not a proof of clipping. Independently render and inspect each affected station at mobile, A4 and intended book trim before accepting.
4. The generator check did not verify screen-reader behavior, inter-SVG ID collisions after inline embedding, complete text twins, responsive print layouts, text clipping, or whether all matrix placements are correct.

## Return to Kilo

Correct malformed D21 XML and invalid embedded captions, synchronize or deliberately reconcile all inline SVG metadata with the generator, and correct factual claims in both generator output and served copies with dated primary references. Repair the broad font scaling through deliberate layout and typography, not font-size substitution alone. Supply print, grayscale, mobile and accessibility evidence, complete adjacent text twins, and station mapping evidence. Add regression fixtures for malformed `tspan`, metadata regeneration, and the factual and layout failures. Run the three commands directly and provide the wider Economy gate results. Only after independent review can Auditor 2 consider `ACCEPTED`.

## Primary source references for examples

- NSO national accounts base and revision: https://www.mospi.gov.in/uploads/latestreleasesfiles/1772189988424-Press%20Note%20on%20New%20Series%20of%20GDP%20Estimates%20with%20Base%20Year%202022-23_27022026.pdf
- Ministry of MSME annual report 2025-26, section 1.2.4, revised limits effective 1 April 2025: https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf
- RBI history, chapter 12: https://rbidocs.rbi.org.in/rdocs/content/PDFs/Chapter12_04122018.pdf
- RBI on inflation-target failure report: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=20202
- PESA 1996 sections 4(i), 4(k), 4(l) and 4(m): https://tribal.nic.in/actRules/PESA.pdf
- Union Budget document classifications: https://www.indiabudget.gov.in/doc/Key_to_Budget_Document_2026.pdf
