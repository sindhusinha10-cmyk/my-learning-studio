# Wave 3 Coverage Auditor Brief

Date: 2026-11-18 (IST)
Status: PREPARED, NOT DISPATCHED
Task ID to use: `factory-wave3-coverage-auditor-20261118-d1`
Model target: `deepai/qwen-3.8-flash`
Dispatch condition: one delegated slot free

## Purpose

Audit the frozen 1858 visual against the charter's seven-row requirement and the committed claim packet. This is a coverage audit, not a redesign and not an approval.

## Inputs

Read only:

- `work/topics/history-1858/charter.yaml`
- `work/topics/history-1858/content/draft-r4.html`
- `work/topics/history-1858/content/draft-r4-claims.yaml`
- `work/topics/history-1858/evidence/evidence-packet.yaml`
- `work/topics/history-1858/evidence/gaps.yaml`
- `work/topics/history-1858/evidence/source-register.yaml`
- `work/topics/history-1858/visuals/README.md`
- `decisions/DR-1858-001-AUTHORITY-AND-DEVIATIONS.md`
- `decisions/DR-1858-002-PROGRESSION-R4.md`
- `work/factory/FROZEN-ARTIFACT-REGISTER.md`

Do not use the Polity vector store. It is quarantined.

## Known current state

- One figure: `fig-1858-matrix`.
- One SVG with `viewBox="0 0 960 726"`.
- Five matrix rows in the SVG.
- A separate three-row evidence-boundary table exists elsewhere in the page.
- The adjacent text twin exists and uses six columns.
- The charter requires seven matrix rows.
- The visual gate is BLOCKED.
- `DR-1858-001` records the five-plus-three deviation.
- The frozen artifact hashes are:
  - HTML `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`
  - claims `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`

## Required output

### 1. `work/topics/history-1858/visuals/visual-coverage-audit-r4.md`

A bounded report with:

- frozen artifact hashes observed
- a seven-row coverage table
- current SVG coverage
- current twin coverage
- current boundary-table coverage
- claim-to-row mapping
- missing, partial, duplicate, or misleading coverage
- marker and greyscale findings
- text-twin parity findings
- acceptance-test gaps
- exact repair requirements for an r5
- verdict

### 2. `work/topics/history-1858/visuals/visual-coverage-matrix-r4.yaml`

One record per charter-required row:

```yaml
row_id:
row_label:
charter_requirement:
svg_present:
twin_present:
boundary_table_present:
claim_ids:
source_status:
coverage_status:
defect:
required_repair:
acceptance_test:
```

Coverage status values: `COVERED`, `PARTIAL`, `UNSUPPORTED`, `ABSENT`, or `TEXT_ONLY`.

## Audit checks

1. Does every charter-required row appear in the SVG, the twin, or a deliberate boundary table?
2. Is the row represented as change, continuity, or boundary, and is that representation honest?
3. Does the SVG claim a before-state that the packet does not assert?
4. Does the twin carry the same qualifiers as the SVG?
5. Does the twin carry source IDs and the exact qualifier text?
6. Is the London Council distinguished from the Governor-General's council in India?
7. Is any Section 41 financial rule or edge drawn or implied?
8. Are hatching, dashed borders, triangles, and two bars explained in text and readable in greyscale?
9. Does any row rely on colour alone?
10. Does the SVG or twin introduce a fact not in the committed packet?
11. Does the unsupported row look like a verified row?
12. Does each row have an acceptance test a non-author could run?
13. Is the figure's `title` and `desc` accurate to the current five-row form?
14. Does the page's surrounding prose correct the visual's limits?

## Hard rules

- ASCII hyphens only. Zero em dashes (U+2014) and zero en dashes (U+2013).
- Do not edit `draft-r4.html`, `draft-r4-claims.yaml`, the charter, or any review record.
- Do not generate SVG, images, or prompts.
- Do not commit or push.
- Use `COVERED`, `PARTIAL`, `UNSUPPORTED`, `ABSENT`, `TEXT_ONLY`, `NOT_RUN`, or `BLOCKED`.
- Never use `PASS` for an unadministered check.
- Verdict must be `COVERAGE_HOLD`, `COVERAGE_PARTIAL`, or `COVERAGE_MET`. Do not approve release.
- Report the two output paths and the seven-row table in the final message.

## Expected likely finding

The frozen page has five matrix rows plus a three-row boundary table, not the seven-row matrix required by the charter. Even if all seven relationships are represented across the page, the charter requires one static matrix with seven rows. The auditor must decide whether the split form satisfies the obligation, fails it, or requires an owner charter amendment. The auditor must not silently redefine the requirement.
