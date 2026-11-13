# Auditor 2 Independent Review: Economy Display 03

**Branch:** `arena/861081c9-mp`.
**Audited content commit:** `9be675baa11de2491d29a44cf1d56589bad568f0`.
**Files:** `economy/book/src/03-growth-planning-structural-change.html`, `economy/research/research-result/RR-19-ch03-d1-research.md`, and Kilo's `economy/work/PROGRESS-REPORT.md` return.
**Verdict:** `PATCH REQUIRED`. Display 03 is not accepted. This is a bounded source and code inspection, not full station, source, visual, syllabus or human print proof.

## Reproduced checks

| Command | Exit | Observation |
|---|---|---|
| `python3 economy/work/speckit_unit_check.py --unit SKU-CH03 --mode implementation` | 1 | 12 findings: no built representations or assets, researched maths or facts, closed current duties, or DEV_DONE display and station stories. |
| `python3 economy/work/research_result_check.py economy/research/research-result/RR-19-ch03-d1-research.md` | 0 | Zero routing errors and warnings. Routing is not source verification or evidence of completed D1. |
| `python3 -m unittest discover -s economy/work/tests -v` | 1 | 37 tests, two preexisting fixture failures. |
| `python3 economy/work/audit_economy.py` | 1 | Seven programme gates remain. |
| `python3 economy/work/speckit_unit_check.py --mode design` | 0 | 44 units and 199 unit stories pass design shape. |
| `python3 tools/nodash.py` | 0 | 20 configured files scanned. Scope must not be assumed to include every new file. |

## Findings and exact owner directives

### D03-01: Unopened textbooks are reported as absent

RR-19's summary, conflicts and gaps say no economics textbook is deposited. This is false as a repository presence claim. We opened two existing texts:

- `economy/resource/Indian Economy (Vivek Singh) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, SHA-256 `cf918e7e600789cac608601927509c5975148341220a95cfcd72046fabc54d34`, title page identifies seventh edition 2023 to 2024. Physical PDF pages 32 and 33, printed pages 20 and 21, discuss productivity, capital output ratio and ICOR. This is a dated conceptual lead, not current official data.
- `economy/resource/Indian Economy Principles, Policies and Progress by Srirangam Sri Ram (z-lib.org).pdf`, SHA-256 `97852e94962370d686eab66a877b708ae4bf7eaf1b6dcc143cc7d22723d654fd`. Physical page 6 has the 2020 copyright; physical page 33 starts Chapter 2, Economic Growth and its Measures. The presence of a chapter does not verify every claim in the draft.

**Kilo:** Amend RR-19 with opened page references, edition, limitations and topic by topic gaps. Open the other relevant deposited books rather than assuming a missing match from the manifest. Distinguish an unopened book from an unavailable official release. Do not copy examples or text into the reader, and do not present these textbooks as current official statistical releases. Obtain official sources for current and institutional claims.

### D03-02: Growth rate and absolute change are conflated

In `e03-s1`, the SVG line near 83 presents output growth as `Y2 minus Y1`, an absolute change in output. The description instead discusses growth rates weighted by factor shares. These are not dimensionally interchangeable. In the same illustration, arrows appear as a sequence from output to capital to labour, rather than a clearly defined decomposition.

**Kilo:** Specify the correct growth accounting identity, define all variables, rates, factor shares, units, time interval and assumptions, show an independently checked original worked calculation, and align text, SVG and data twin. Separate an absolute difference from a growth rate. Review ICOR convention and relevant assumptions with opened sources. Add a negative fixture for a rate labelled as a difference.

### D03-03: Scatter plot has contradictory quadrants and no data provenance

In `e03-s5` near lines 240 to 251, the horizontal arrow points right and the vertical arrow points up. The point labelled high growth and low jobs is on the left and above the axes. The point labelled low growth and high jobs is on the right and below. The description calls this a State scatter, but no observed data, source, scale, period or illustrative qualification is provided.

**Kilo:** Rebuild as a clearly labelled conceptual quadrant with correct coordinates and a text twin, or use verified data with source, dimensions and meaningful axes. Do not imply that synthetic points are actual State observations. Test all four quadrants and human review at mobile and print sizes. Scope any claims about migration and jobs to supporting evidence.

### D03-04: HTML and accessibility defects

The question headers at lines 283 and 285 open `div` elements but close `h3`. Caution panels near lines 123 and 276 nest paragraphs inside paragraphs. Browser repair can alter the intended structure. The SVG uses 20 units in a 1200 unit viewBox, which scales to approximately 10.67 CSS pixels at a 640 pixel render width. At that width the result falls below the 11 pixel rendered text floor. The first SVG uses white text on several pale fill backgrounds, creating an obvious contrast risk.

**Kilo:** Fix semantic tags and nesting, add a parser based negative fixture, test accessible names and actual SVG dimensions at the built page width, and check contrast in the rendered output. Report measured sizes and contrast, desktop and mobile screenshots, grayscale and A4 PDF proof. A 20 unit source attribute is not evidence of an 11 pixel rendered floor. Human print proof remains missing.

### D03-05: Unverified claims and answer evidence

Each station names missing institutional or statistical sources. The contents nevertheless make factual claims about institutional roles, sector trajectories, reforms and state targets. A pending numerical marker does not verify the surrounding factual assertions. At lines 263 to 273, the target table needs official India and Madhya Pradesh source locators for its proposed targets and missions. At line 284, the response gives causal reasons for sector employment patterns without linked evidence.

**Kilo:** Open primary institutional and statistical sources and attach exact dated locators. Separate illustrative teaching scenarios from claims. Qualify causal statements and numerical comparisons to the evidence. Track official exam anchor, original model status and required genuine Mains work. Verify Hindi terms independently; do not assume a literal transliteration is a validated official translation.

## Return and retest contract

Return each defect ID with changed paths, before and after evidence, exact source page or official URL, synthetic fixture outputs, built asset mapping, human proof and the exact pushed content commit. First rerun the relevant negative test and positive control, then scoped CH03 implementation, the full Economy suite and strict audit. The scoped checker does not currently detect all defects listed above, so add independent tests without weakening existing checks. Auditor 2 will reopen sources and rerun before considering acceptance.

## Auditor 2 nonproduction prototype

`economy/assets/source/auditor2-prototypes/d03-s5-conceptual-quadrants.svg` is an editable conceptual alternative to the misleading scatter. It contains no observed points or numerical thresholds. Relative directions and the four cells were independently checked from the SVG and a PyMuPDF raster render. XML parsing, title and description checks pass. The minimum declared font scales to 13.33 CSS pixels at a 640 pixel SVG width; a narrower actual rendering must be measured separately. This is an audit prototype, not a Kilo production asset, served figure, final source or human proof. Kilo may adapt it after confirming the teaching task and meeting the normal built asset, text twin and proof requirements.
