# Test Plan: Crown Rule 1858

Status: PLANNED, NOT EXECUTED

Topic: `history-1858`

No result in this file is a pass. A test becomes real only when it records the exact artifact SHA, command or reviewer, result and limits.

## Source lane

| Test | Method | Pass evidence | Current |
|---|---|---|---|
| S1 Claim support | Independent reviewer opens every cited page | Per-claim verdict at the frozen evidence revision | `RECORDED` in `AUD1-H1858-R1` (Qwen family). Evidence revision `POST_AUDIT_AUD1-H1858-R1`; packet SHA `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183`. 17 claims promoted at TEXTBOOK authority; E15 held as inference. This file does not restate it as a pass. Limits: secondary sources only; primary Act and Proclamation absent. |
| S2 Locator integrity | Recompute hash and page count; check every page pair | Four hashes match; all pages within measured counts; printed labels observed | `RECORDED` in `AUD1-H1858-R1`, review basis semantic SHA `d1ef3efd8508fe10cf91ebb1b0cc46b047159da4315ad0ff971219a771b83d35`. Four source hashes and page counts matched; 10 page pairs matched. Limits: selected pages only, no whole-book census. This file does not restate it as a pass. |
| S3 Calculated page guard | Search for page arithmetic, offsets, multipliers | No calculated page in packet or draft | NOT RUN on draft |
| S4 Primary-source gate | Open official Act and Proclamation | Exact source identity, locator and claim support | BLOCKED, no primary source |
| S5 Section 41 | Open the exact statutory provision | Clause-level support before any rule appears | BLOCKED, absent |
| S6 Rights | Record rights decision per source | Quotation and export permission, or quotation-only limit | BLOCKED |

## Teaching and transfer lane

| Test | Changed fact | Expected transfer behavior | Current |
|---|---|---|---|
| T1 Missing statute | Learner removes the Act | Recognizes that the Proclamation alone does not create the London offices | NOT RUN |
| T2 Reversed order | Proclamation placed before the Act | Restores the textbook-attributed order and names the source limit | NOT RUN |
| T3 Overruled council | Secretary acts without council concurrence | Refuses to state a concurrence rule and says the accounts do not settle the council's financial powers. Do not require the label Section 41 in a learner answer. | NOT RUN |
| T4 1860 petition | Petitioner cites a Proclamation promise | Separates promise from implementation and from enforceable right | NOT RUN |
| T5 1877 newspaper | Writer calls the imperial title an 1858 creation | Rejects the 1858 origin and states that the later instrument is outside this page's evidence. Do not require a later date. | NOT RUN |
| T6 Company in 1862 | A merchant says the Company still governs | Distinguishes the government transfer from the packet's silence about the Company's corporate afterlife. Do not credit a claim that it kept trading. | NOT RUN |
| T7 Governor-General title | Official calls the Viceroy a new statutory office | Separates a customary designation from a statutory title and says later statutory force is not established here | NOT RUN |
| T8 Continuity audit | Learner claims nothing changed | Names authority change and administrative continuity using E01 and E07. E15 is not required. | NOT RUN |

A non-author must administer these probes. An AI answer is not learner evidence. Auditor 2 R1 recommended the following mapping but administered none of them: M1 to T1, M2 to T1, M3 to T6, M4 to T4, M5 to T5. The mapping is a review recommendation, not a result.

## Misconception probes

| ID | Misconception | Probe form | Current |
|---|---|---|---|
| M1 | Act and Proclamation are one instrument | Ask which instrument created the office | NOT RUN |
| M2 | Proclamation created the new offices | Ask what the Proclamation did | NOT RUN |
| M3 | Company legally dissolved in 1858 | Ask what the sources do and do not establish | NOT RUN |
| M4 | 1858 brought self-government or rights | Ask for an enforceable right in 1858 | NOT RUN |
| M5 | Imperial title dates from 1858 | Ask why 1858 cannot supply the later instrument; expected: rejects the 1858 origin and names the evidence limit | NOT RUN |

## Technical lane

| Test | Method | Pass evidence | Current |
|---|---|---|---|
| X1 Zero dash | Python count of U+2014 and U+2013 | Both counts zero | `RECORDED` at r4 HTML SHA `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`: 0 and 0. Source: `auditor-3-technical-r4.md`. |
| X2 No JavaScript | Scan for `<script`, `onclick`, JS URLs | Zero teaching dependencies | `RECORDED` at r4: 0 script tags, 0 handlers, 0 JS URLs, 0 network references. Source: `auditor-3-technical-r4.md`. |
| X3 Static reading | Disable JavaScript; open page | Full lesson readable | `RECORDED` at r4 by zero-script scan and network-isolated load. No separate JavaScript-disabled browser toggle was recorded; the page has no scripts to disable. |
| X4 SVG structure | XML parse; check viewBox, title, desc IDs | All valid and unique | `RECORDED` at r4: parses; viewBox `0 0 960 726`; title and desc IDs resolve; 5 rows; 2 triangles total. |
| X5 Visual twin | DOM inspection | Equivalent adjacent `sr-only visual-twin` | `RECORDED` at r4: one adjacent twin, 6 headers, 5 rows, required qualifiers present. |
| X6 Claim mapping | Check every `data-claim` against packet IDs | No orphan or unknown claim | `RECORDED` at r4: 118 attributes, 18/18 IDs, 0 orphan, 0 unknown. |
| X7 Print | Actual A4 PDF, page by page | No clipped text, figure or table; captions and sources visible | `RECORDED` at r4: 8 pages, Chromium 143, no margin ink, tables and figure whole, recap item 8 fully visible. Source: `auditor-3-technical-r4.md`. |
| X8 Greyscale | Actual monochrome print | Pattern, line and shape preserve meaning | `RECORDED` at r4: 120 dpi matrix raster; hatch, dashed, light cell, two bars and triangle distinguishable with text labels. |
| X9 Screen reader | Person or recorded assistive-technology test | Reading order and twin work | `NOT RUN` at r4. DOM order and twin inspected only; no AT proof. A4 stays PARTIAL. |
| X10 Keyboard | Tab through controls | No control is required for reading; any control is reachable | `NOT RUN / NOT APPLICABLE` at r4. The page has no interactive controls; no keyboard pass is claimed. |
| X11 Offline | Network isolation | Page opens without network | `RECORDED` at r4: network-isolated file load succeeded; only the file request fired; 0 failed requests. |
| X12 Build | Existing webapp build if integrated | Build completes at exact revision | `NOT RUN` for the static page or an integrated reader. The separate baseline webapp build record is not a substitute. |

## Print proof boundary

A CSS review is not a print test. A browser preview is not an exported PDF inspection. Record both separately.

All X1 to X12 entries above that name r4 are bound to HTML SHA
`dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` and claim-map SHA
`fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`, with the full method and limits in
`work/topics/history-1858/reviews/auditor-3-technical-r4.md`. This plan file does not certify a pass.

## Release lane

| Test | Requirement | Current |
|---|---|---|
| R1 Matched revisions | Code, content, evidence and report SHAs recorded | `PARTIAL`: r4 artifact and review SHAs match; no commit yet. |
| R2 Primary sources | Act and Proclamation opened | BLOCKED |
| R3 Rights | All four textbook rights resolved | BLOCKED |
| R4 Independent lanes | Source, teaching, technical verdicts | Source `HOLD_PRIMARY_SOURCE`; teaching `ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE` at r4; technical checks `PASS` at r4 with screen reader `NOT RUN`. No lane is averaged. |
| R5 Owner approval | Explicit release decision | NOT RUN |
| R6 Rollback | Previous accepted build restorable | NOT RUN |

## Stop conditions

Stop the affected claim or release if:

- a page is calculated;
- a secondary summary is used as statutory text;
- a Section 41 rule appears;
- a visual row is presented as verified without a claim;
- a learner page depends on JavaScript;
- an SVG lacks a twin;
- a review is reused after the artifact changes;
- the author accepts their own work.
