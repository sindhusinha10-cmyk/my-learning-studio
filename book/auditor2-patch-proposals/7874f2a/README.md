# Owner-reviewed patch proposals for baseline 7874f2a

These are nonproduction patch prototypes by Auditor 2, not implemented fixes, `DEV_DONE` or acceptance. Auditor 2 has not edited production HTML. Kilo and Cline must review and apply their own patches, verify sources and complete the remaining work.

## Kilo: Economy proposal

`KILO-STRUCTURAL-AND-E01-PROPOSAL.patch` proposes targeted source fixes for malformed `<h2>` and question-header endings across existing Economy files, escapes two raw ampersands in D08 SVG, and repairs the E01 GVA basic-price bridge after commit `4e0314e` reintroduced `GVA at Market Prices + Net Product Taxes`. It replaces the prior unverifiable source paragraph with a pending-source notice, retains the NDP, GNP and NNP rows and the hypothetical example, and avoids calling the latter a real statistic.

Not covered: current effective RBI NPA rules and scope, other E01 facts, visual quality, mobile/print, full source mapping, official deposits and missing displays. Kilo must independently verify the applicable MoSPI release and a valid source locator, restore any required additional content and validate the built page.

## Cline: English proposal

`CLINE-ANSWER-REPAIR-PROPOSAL.patch` fixes the known European choice and explains the separate EU pronunciation; removes duplicated correct options in the mutual-friend item; repairs the double-sign stem; qualifies the number-only between/among rule; and removes task-instruction leakage from the targeted question passages.

Not covered: unfinished placeholder traps, missing G06 SVG and text twin, inaccurate Hindi analogy, actual G07-G09 topic mapping, visible practice labels, full answer audit, all Aman pages, bilingual gate and remaining units. Cline must address these and independently verify every answer and source.

## How an owner can use a patch without multiline editor writes

1. Fetch the latest branch and preserve all local modified and untracked files. Check that your owned production paths do not overlap another agent's current work.
2. Read your patch; verify it matches your file version. The patch was prepared against `7874f2a`. From the repo root run the corresponding check, for example:

```text
git apply --check book/auditor2-patch-proposals/7874f2a/CLINE-ANSWER-REPAIR-PROPOSAL.patch
```

3. If the check passes and the owner agrees with the changes, use the same command without `--check`. For Kilo use `KILO-STRUCTURAL-AND-E01-PROPOSAL.patch`. A failed check means stop and reconcile deliberately, not force-apply or overwrite local work.
4. Inspect `git diff`, finish the outstanding scope, run tests and browser/A4 checks, stage only owned files, commit and push to `arena/861081c9-mp`. Supply exact commit and output for independent review.

## Test evidence and limitations

Both proposals passed `git apply --check` against baseline `7874f2a`. They were then applied to an isolated temporary copy, not to production. On that temporary copy `python3 tools/check_english.py` exited 0 and `python3 book/auditor2-regression/scan_retest_399a52a.py` reported 2 remaining findings: missing G06 SVG and unresolved trap placeholders. The scanner is narrow; 2 findings does not mean only 2 issues exist. No browser, print, screen reader, full Economy audit, current RBI source, source fidelity or human proof was performed for the isolated patch. The implementation owners must test again on their actual integrated commit.
