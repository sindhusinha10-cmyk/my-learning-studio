# Attestation 55: Book Only Polity audit, W7 exclusion and next chapter batch

**Date:** 3 November 2026  
**Office:** Auditor 1  
**Disposition:** Attestation 53 stands at the current implementor head. The 40 W7 interaction rows are removed from the authorised book queue and retained in an exclusion record. The next implementor order is a generated Display 23 chapter milestone. The volume is not FINAL.

## 1. Branches and pins

All branch names below were fetched from `origin`. Full hashes were read with `git rev-parse` or `git ls-remote`.

| Surface | Branch and commit used | Use |
|---|---|---|
| Auditor 1 planner and instruments | `arena/edcf8c4f-mp` at `e386e99bc5607f67ac009d7307de8c6e83e9e253` at start of this execution; requested planner pin `f3c022eba0d3cdea07721cdffefaf163ba1995e1` is in its history | queue tools and audit documents |
| Built Polity book | `arena/fee670f7-mp` at `0511aed98a20c973391c3912ee3e7cbc453992ec` | fresh archive to `/tmp/polity-0511` |
| Book Only control | `arena/861081c9-mp` at `0e1f6ca94cd16a88bbd23e82f7a32406e5bcb9ee` | governing realignment and chapter inventory |
| Project authority | `arena/fee-master` at `b4bcd8f7b9d4e81003732e3cea1af9b852387af2` | project authority and static asset scope |

Commands:

```text
git fetch origin 'refs/heads/*:refs/remotes/origin/*'
git archive --format=tar 0511aed98a20c973391c3912ee3e7cbc453992ec | tar -x -C /tmp/polity-0511
python3 /tmp/instruments-f3/tools/blueprint_parity.py --root /tmp/polity-0511
```

The implementor tree was freshly unpacked from the pinned commit. The report does not treat a previous `/tmp` export as source evidence.

## 2. Attestation 53 at implementor `0511aed`

**ATTESTATION 53 STANDS**, bounded to the original verdicts and acceptance criteria: P93, P94, P95 and P97 remain accepted; P96 remains accepted in part; P98 remains accepted for its two named pages. Nothing is returned.

The two later commits were checked in order:

- `7bdd4516d3e939411de3cf9657555bea57e140eb` changed the Supreme Court strength wording and removed an unsupported split of Article 323B's eight subjects into four and four. It also corrected the implementor's fact-ledger counts in its report.
- `0511aed98a20c973391c3912ee3e7cbc453992ec` added an inventory of the return's supporting files. Its diff changes no chapter content.

The fixes do not reverse the R53 findings. The Supreme Court strength statement is now separated from what Article 124 says, and the unsupported 4 of 8 assertion is gone. But the number 38 remains `UNVERIFIED` in the implementor fact ledger because the Act and Gazette were not opened. Attestation of the trap's form is not independent proof of that statutory number.

Reproduced unit checks against the fresh tree:

| Command | Exit | Result |
|---|---:|---|
| `python3 /tmp/instruments-f3/tools/representation_audit.py --root /tmp/polity-0511 --check RP11` | 0 | 0 findings |
| `python3 /tmp/instruments-f3/tools/census_built_surface.py --root /tmp/polity-0511/polity/book --check QP01` | 0 | 0 findings, 48 rows seen, 24 unique items |
| `python3 /tmp/instruments-f3/tools/representation_audit.py --root /tmp/polity-0511 --check RP01 --page 01c-crown-and-transfer.html` | 0 | 0 findings |
| `python3 /tmp/instruments-f3/tools/representation_audit.py --root /tmp/polity-0511 --check RP06 --page 16-supreme-court.html` | 0 | 0 findings |
| `python3 /tmp/instruments-f3/tools/representation_audit.py --root /tmp/polity-0511 --check RP06 --page 12-union-executive.html` | 0 | 0 findings |
| `python3 /tmp/instruments-f3/tools/build_math_duty.py --root /tmp/polity-0511 --check /tmp/polity-0511/polity/audit/MATH-DUTY-01.tsv` | 0 | register current |

The current implementor fact ledger has 14 rows: 11 `UNVERIFIED`, 3 `VERIFIED BY DERIVATION`. The count changed after `7bdd451`; the accepted P97 verdict is that the ledger is candid and routes unverified claims to evidence, not that those 11 claims are verified.

## 3. Book Only scope scan

The four pinned branch trees contain **zero** files with model, animation or video extensions from the mediation's prohibited list. In the built Polity HTML tree:

- 101 HTML files are present across the root, `src` and `back` folders.
- No HTML file references Three.js, WebGL, a GLTF loader, a character rig or a 3D mascot.
- `polity/book` has no JavaScript files and no external script source. `read.html` has one inline script for zoom, reading progress, page navigation and horizontal table scrolling. It does not create, fetch or hide teaching content.
- The 61 native `<details>` in source pages work without JavaScript. 60 are marked open. The HTML carries the content, and the print probe passes. There is one legacy `polity/assets/notes.js` file in the implementor tree, but no built book page references it; it is not part of the canonical surface.
- The built root has 46 HTML files: 44 content pages carry `@media print`; the other two are noindex redirect stubs with no teaching content. There are **zero PDF proof files under `polity/book`**. The successful print probe is a text-preservation check, not a PDF or human page proof.

Commands and exits:

```text
cd /tmp/polity-0511 && bash tools/run_all_gates.sh --no-write
EXIT 0. VERDICT: GREEN. Twelve of twelve gates exited 0.

cd /tmp/polity-0511 && python3 tools/print_probe.py --book polity/book
EXIT 0. Every page carries its text to paper, subject to declared withholding.
```

The gate score certifies those named mechanical gates on that tree. It does not certify source accuracy, completion of open chapter stories, an official PYQ set, licences, visual editorial sign-off or publication finality.

## 4. Queue regeneration and W7 exclusion

The pre-mediation queue was regenerated from the fresh implementor tree using the pinned planner tools. Its bytes are pinned by SHA-256 in the exclusion record.

```text
python3 /tmp/instruments-f3/tools/build_polity_stories.py \
  --root /tmp/polity-0511 \
  --index /tmp/instruments-f3/polity/blueprints/chapters/00-INDEX.md \
  --out /tmp/ledger-862.tsv
EXIT 0. 862 rows. SHA-256 aefe9c27245ae3d00521de382337b6fb74c2a90f5c4ae8371bb18bc501e6ca58.
```

All 40 W7 rows in that ledger were `kind=interaction`; their carrier was a reveal with a print twin, while the finding said no interactive element. They are not teaching facts missing from the printed page. I did not turn any of them into an interaction order or silently relabel them as static work. No replacement story is justified from those rows alone. If chapter review later establishes a distinct teaching need, its only permitted replacements are a static sidebar, an Exam Trap comparison table or a 4:3 Mains diagram sketch.

`polity/speckit/W7-INTERACTION-EXCLUSION-01.tsv` records the 40 full original rows, source commit, source ledger SHA-256 and mediation reason. The generator now does not create W7 work; it validates that all 40 historical exclusions remain unique and that none re-enters the authorised queue.

The authorised ledger was regenerated, not hand-filtered:

```text
python3 tools/build_polity_stories.py \
  --root /tmp/polity-0511 \
  --index polity/blueprints/chapters/00-INDEX.md \
  --out polity/speckit/STORY-LEDGER-01.tsv
EXIT 0. 822 rows. 40 historical W7 interaction rows excluded.
SHA-256 d5dae95ae7f089ded63ec3da1de317ef74dbbfa882359b5b7f7c43b433656115.

python3 tools/build_polity_stories.py \
  --root /tmp/polity-0511 \
  --index polity/blueprints/chapters/00-INDEX.md \
  --out polity/speckit/STORY-LEDGER-01.tsv --check
EXIT 0. Ledger current, 822 rows; 40 historical W7 interaction rows excluded.

python3 tools/next_work.py --status
EXIT 0. 822 stories, 789 open, 0 DEV_DONE, 2 accepted, 31 blocked.
```

| | Before mediation | Authorised after mediation | Change |
|---|---:|---:|---:|
| Total | 862 | 822 | -40 |
| Open | 829 | 789 | -40 |
| `DEV_DONE` | 0 | 0 | 0 |
| Accepted | 2 | 2 | 0 |
| Blocked | 31 | 31 | 0 |
| W7 interaction rows | 40 | 0 | -40 |

Wave W3 remains closed. The 31 raster licence blockers remain separate and unchanged. The excluded interactions were not used to bypass or clear them. A row-by-row comparison found exactly 40 IDs removed, zero IDs added, and one non-W7 evidence cell corrected from 20 to 21 after `check_units.py` reported 21 counts. No other surviving row changed.

## 5. Next Implementor 1 order, generated as a chapter milestone

The next chapter batch is Display 23, Non-Constitutional Bodies. `tools/order_for.py` mapped the chapter blueprint to its built page and collected all ready ledger rows for that chapter, retaining station rows as evidence. It generated 16 ready rows and placed the one licence-blocked raster row in a separate, unassigned section. The two volume-wide correctness/probe rows remain in the queue and are explicitly shown outside this chapter batch.

Command:

```text
python3 tools/order_for.py --milestone 23 --root /tmp/polity-0511
EXIT 0.
```

Generated order: `polity/audit/ORDER-IMPLEMENTOR1-POLITY-MILESTONE-23.md`.

Its first row is the queue's existing duplicate-anchor finding at station `s23-17`; the batch also carries the chapter's two unillustrated station rows, its arithmetic and fact-card work, and the remaining page-level evidence. No P identifier was typed into the order by hand. The acceptance unit is the whole chapter batch, with its station rows as the checklist. The blocked asset row is not assigned.

## 6. Proposed Chapter Inventory updates for Auditor 2

I did not write to `arena/861081c9-mp`. The generated 29-row proposal is `polity/audit/CHAPTER-INVENTORY-PROPOSAL-01.tsv`, sourced from that branch's inventory at `0e1f6ca94cd16a88bbd23e82f7a32406e5bcb9ee`.

Proposed status changes: **none**. Keep all 28 Polity displays `IN_DRAFT` and `PARTIAL_AUDIT_REMEDIATION_OPEN`. Keep the appendix and back matter at their existing bounded `AUDITED` status, but do not call them `FINAL` or use their gate result as a volume certificate. Update the next-action and blocking text to the 822-row authorised queue, the W7 exclusion, the next Display 23 batch and the unchanged 31 licence blocks. The actual proposed row values are in the TSV for Auditor 2 to apply.

## 7. Fact and authority defects, not accepted as facts here

The 14-row implementor fact ledger has 11 claims labelled `UNVERIFIED`. Every one lacks a source date, and every row says the source was not opened by Implementor 1. This office did not open an official source for them either. The correction route is therefore to open the named official text or law, record its publication date and locator, compare the sentence, and only then change the verdict. No coaching source is substituted.

| Current claim | Page and locator | Named authority | Source date | Correction route |
|---|---|---|---|---|
| Adoption was 26 November 1949 and commencement 26 January 1950 | Preamble, station `s4-8` | Constitution, Article 394; Constituent Assembly Debates | Not recorded; source unopened | Open Article 394 and the Assembly record for 26 November 1949. |
| The Preamble is part of the Constitution and is not a source of power | Preamble, `s4-8` | *Berubari Union* (1960), *Kesavananda Bharati* (1973), *LIC v. Escorts* (1995) | Not recorded; reports unopened | Open the three judgments and verify the exact proposition from each. |
| Socialist and secular were inserted by the Forty Second Amendment in 1976 | Preamble, `s4-8` | Constitution (Forty Second Amendment) Act, 1976, section 2 | Not recorded; Act unopened | Open the official Act and Gazette, then verify the Preamble text and date. |
| Article 394A supplies the authoritative Hindi text and was inserted by the Fifty Eighth Amendment in 1987 | Preamble, `s4-8` | Constitution, Articles 394A and 343; Fifty Eighth Amendment Act | Not recorded; sources unopened | Open the Constitution and amendment Act; compare the Hindi text and commencement. |
| The Supreme Court strength is 38, the Chief Justice and 37 others, under Act 14 of 2026 | Supreme Court, `s15-1`, current wording at `16-supreme-court.html` lines 378 to 379 | Supreme Court (Number of Judges) Amendment Act, 2026, section 2 of the 1956 Act as amended; Gazette and ordinance | The ledger names Gazette 11 August 2026 but has no opened-source date | Open the Gazette and ordinance. Keep `UNVERIFIED` until both are checked. Replace the stale ledger quote with the current sentence, not a stronger claim. |
| The Constitution fixes no number of judges; Article 124 leaves strength to Parliament | Supreme Court, `s15-1` | Constitution, Article 124 | Not recorded; source unopened | Open Article 124 and verify the current wording. |
| Supreme Court judges retire at 65 and High Court judges at 62 | Supreme Court, `s15-1` | Constitution, Articles 124(2) and 217(1) | Not recorded; source unopened | Open both clauses and verify. |
| Removal needs a special majority in each House in the same session | Supreme Court, `s15-1` | Constitution, Article 124(4) and (5); Judges Inquiry Act, 1968 | Not recorded; sources unopened | Open the Constitution and Act; verify the exact majority and process. |
| The President holds office for five years and may be re-elected | Union Executive, `s11-3` | Constitution, Article 56 | Not recorded; source unopened | Open Article 56 and verify. |
| A presidential vacancy is filled within six months | Union Executive, `s11-3` | Constitution, Article 62(2) | Not recorded; source unopened | Open Article 62(2) and verify the event that starts the period. |
| An ordinance expires six weeks after Parliament reassembles; its outer life is six months and six weeks | Union Executive, `s11-6` | Constitution, Article 123 | Not recorded; source unopened | Open Article 123 and verify the period and session trigger. |

A twelfth correction route concerns the claim removed in `7bdd451`: "half the total, 4 of the 8" under Article 323B. That unsupported split is absent from the current page. The replacement at `25-regulatory-quasi-judicial.html` lines 465 to 466 cites clauses 323B(1) to (3), but the official text was not opened here and its source date is not recorded. The replacement is not independently certified by this attestation.

No new factual correction is marked `ACCEPTED` in this report. The duplicate anchor in the generated chapter order is an HTML integrity defect, not an Article claim.

## 8. Publication position and counts still unproven

The earlier `100 of 100` certificate certifies the listed gates at the tested commit. It does not certify completion of Polity, fact truth, official PYQs, asset licences, visual aesthetics, a human print preview or any display as `FINAL`.

| Measurement | Current evidence | Still open or unproven |
|---|---|---|
| Official mechanical gates | `bash tools/run_all_gates.sh --no-write`: exit 0, 12 of 12 | Does not certify chapter completion |
| Print probe and PDF proof | Print probe exit 0; all 44 content pages contain `@media print`; 2 other root HTML files are redirect stubs | Zero PDF proof files in `polity/book`; human visual preview and PDF remain unproven |
| Census | `census_built_surface.py --root /tmp/polity-0511/polity/book --json`: exit 1 | DV01 1, FC01 31, IX01 40 diagnostic only, LS01 26, MD01 12, PW01 2, RF01 31, SC01 7, SV01 121; QP01 0 |
| Representation audit | exit 1 | RP01 1451, RP02 29, RP03 1, RP04 27, RP05 85, RP06 11, RP07 39, RP08 38, RP09 40, RP11 0 |
| Math duty register | exit 0, current | 85 OPEN, 27 DEV_DONE, 324 NOT APPLICABLE rows; `DEV_DONE` in this register is not ledger acceptance |
| Asset register | exit 0, current | 76 source images, 7 served, all 76 have licence `UNKNOWN`; 31 queue rows remain blocked |
| Exam provenance | QP01 exit 0, 24 unique items | No official PYQ is evidenced in the built surface; the current items are model questions |
| Fact ledger | 14 rows | 11 UNVERIFIED, 3 VERIFIED BY DERIVATION; source dates missing on the unverified rows |
| Chapter status | 28 displays IN_DRAFT in control inventory | No display is FINAL. The appendix/back matter bounded audit is not a volume publication status. |

**No display is marked FINAL.** The Book Only order explicitly bars FINAL while blocking chapter work remains. No whole display is upgraded to AUDITED by this return; the bounded R53 apparatus verdicts stand only within their original scopes.

## 9. Doubts for the Chief Architect

No policy or scope doubt remains about Book Only, the W7 exclusion, the permitted static replacement carriers, the chapter milestone process or the no-FINAL rule.

The open evidence requests are not architecture questions: the official Gazette and Constitutional text needed to resolve the 11 unverified ledger claims have not been supplied or opened. Until then they remain unverified, and no source date is claimed.
