# Task Packets

Status: DESIGN RECORD. Dispatch state is stated per packet.
Date: 2026-11-18 (IST)
Parent: `00-CHARTER.md`

## 1. Dispatch state legend

| State | Meaning |
|---|---|
| `DISPATCHED` | A real delegation was made. The task ID is recorded in `records/delegation-attempts-2026-11-18.md` |
| `UNSENT` | The packet is written. No delegation was made. Not a completed dispatch |
| `BLOCKED` | The packet cannot be dispatched until its dependency resolves |

No packet below is marked `DISPATCHED` except where a task ID exists in the delegation record. Nothing in this file is evidence that work happened.

## 2. Packet index

| id | Seat | Purpose | Dispatch state |
|---|---|---|---|
| `PKT-GIT-01` | Git operator | Canonical placement commit plan, no execution | `BLOCKED` on owner decision 1 |
| `PKT-GIT-02` | Git operator | Divergence watch and conflict report refresh | `UNSENT` |
| `PKT-VAL-01` | Validator developer | Add the calculated page rejection and its fixture | `UNSENT` |
| `PKT-VAL-02` | Validator developer | Add the twin six column contract check | `UNSENT` |
| `PKT-BUILD-01` | Build verifier | Print render and build record for the frozen pair | `UNSENT` |
| `PKT-QA-01` | QA | Independent QA run of the frozen pair against A4 | `UNSENT` |
| `PKT-REG-01` | Regression tester | Baseline and cross revision regression record | `UNSENT` |
| `PKT-A11Y-01` | Accessibility tester | Human assistive technology protocol | `BLOCKED` on availability of a human operator |

## 3. PKT-GIT-01: canonical placement plan

```text
id:            PKT-GIT-01
seat:          Git operator (Team Lead: Release and Git)
dispatch:      BLOCKED on owner decision 1, the canonical r4 line
```

Inputs:

1. `03-BRANCH-DECISION-MEMO.md`, owner-annotated with the chosen option.
2. `records/git-recon-2026-11-18.txt`.
3. `work/factory/FROZEN-ARTIFACT-REGISTER.md`.
4. `work/factory/PILOT-GATE-REVIEW-2026-11-18.md`, next action 8.

Work to produce, as a document only, no execution:

1. The exact tree contents the placement commit must hold, path by path.
2. The parent commit and why.
3. The exact `.gitattributes` text to carry, taken from the owner's decision.
4. The exact commit message, zero dashes, naming both expected SHA-256 values.
5. The exact command sequence from `02-GIT-PLAYBOOK.md` section 3.2, with the real hashes substituted.
6. The verification commands and their expected output, including all six byte numbers.
7. A statement of what the commit deliberately does not include, such as the Article 136 resource file if the owner excluded it.

Outputs:

1. `work/factory/subarchitect-engineering/records/placement-plan-<canonical>.md`
2. A one screen summary for the owner.

Acceptance test, administered by a seat other than the operator:

1. The plan names the correct parent for the chosen line.
2. The plan's expected byte numbers match `records/frozen-hash-check-2026-11-18.txt` exactly.
3. The plan contains no mutating command that the owner has not authorised.
4. The commit message contains no U+2014 and no U+2013.
5. A dry read of the plan by the reviewer finds no step that would re-normalise line endings.

Forbidden: executing any step of the plan, pushing, merging, resetting, checking out.

## 4. PKT-GIT-02: divergence watch

```text
id:            PKT-GIT-02
seat:          Git operator
dispatch:      UNSENT
```

Purpose: keep the branch map current without mutating anything, so a future decision is made on current facts rather than on a stale record.

Work:

1. Re-run the read only reconnaissance of `02-GIT-PLAYBOOK.md` section 2.
2. Diff the new result against `records/git-recon-2026-11-18.txt`.
3. Report any tip that moved, any new ref, any new merge base.
4. Re-run `git merge-tree` for the two candidates and report any change in the conflict set.
5. Re-verify the frozen pair at every ref that carried it previously, and report any ref that lost it.

Output: `records/git-recon-<date>.txt` plus a three line delta summary.

Acceptance test: the delta summary names only observed changes, with command output for each. A summary that says "no change" must be supported by the re-run output.

Forbidden: any write, any fetch that would update a ref without the owner's instruction, any conclusion about which line is canonical.

Note on fetching: `git fetch` writes remote tracking refs. It is a ref write. It requires an explicit owner instruction and is not part of the standing read only set.

## 5. PKT-VAL-01: calculated page rejection

```text
id:            PKT-VAL-01
seat:          Validator developer (Team Lead: Platform Quality)
dispatch:      UNSENT
blocker:       none. This is the highest priority engineering gap, GAP-ENG-01
```

Finding that motivates this packet, observed 2026-11-18:

```text
case                  expect  actual  verdict
baseline-valid             0       0  OK
case-calculated-page       1       0  MISMATCH
case-missing-twin          1       1  OK
case-script-tag            1       1  OK
case-em-dash               1       1  OK
```

`tools/validate_static_topic.py` has no check that can reject a page number asserted by arithmetic. The knowledge transfer master forbids calculated pages as a top tier rule. The tool does not enforce it.

Work:

1. Add the marker convention to the tool's documented contract. A page citation carries `data-page` and `data-page-kind`. Permitted kinds are `observed`, `derived-from-printed`, and `none`. `calculated` is a failure.
2. Add a check that fails when any element carries `data-page-kind="calculated"`.
3. Add a check that fails when an element carries `data-page` with no `data-page-kind` at all, because an unlabelled page number cannot be distinguished from a calculated one.
4. Do not add a check that requires `data-page` everywhere. Revision 4 of the frozen page may not use the marker at all, and a new mandatory attribute would fail the frozen artifact retroactively. Verify this by running the tool on the frozen pair before and after.
5. Extend `fixtures/cases.py` and `validate-topic-test.py` only if a new case is needed. The existing `case-calculated-page` must flip from `MISMATCH` to `OK` with no change to the harness.

Outputs:

1. Patched `tools/validate_static_topic.py`.
2. A before and after run on `work/topics/history-1858/content/draft-r4.html` showing the frozen pair still passes structurally.
3. A harness run showing 5 of 5 cases `OK`.

Acceptance test, administered by a different seat:

1. `python work/factory/subarchitect-engineering/validate-topic-test.py` exits 0 with 5 of 5 `OK`.
2. `python tools/validate_static_topic.py work/topics/history-1858/content/draft-r4.html --packet work/topics/history-1858/evidence/evidence-packet.yaml` still exits 0 with identical output to `records/validator-frozen-r4.stdout.txt`.
3. The frozen pair hashes are unchanged after the work.
4. The new check has no false positive on r1, r2, r3.

Forbidden: editing the frozen pair, editing `fixtures/packet.yaml` to make a case pass, weakening an existing check to make the new one fit.

## 6. PKT-VAL-02: twin six column contract

```text
id:            PKT-VAL-02
seat:          Validator developer
dispatch:      UNSENT
blocker:       PKT-VAL-01 should land first, to avoid two patches to the same file
```

The visual system requires the adjacent `sr-only visual-twin` to carry six columns: Question, Before, After, Changed or carried over, Source IDs, Qualifier. No tool checks this. The validator only checks that a `visual-twin` element exists near the closing SVG tag.

Work:

1. Specify a machine readable header convention, for example a `data-twin-columns` attribute listing the six column keys in order.
2. Add a check for six columns with the six required keys.
3. Add a fixture case where the twin has four columns and must be rejected.
4. Add a fixture case where the twin has six columns in the wrong order and must be rejected.

Outputs: patched validator, two new fixture cases, harness at 7 of 7.

Acceptance test: a different seat confirms the frozen pair still passes, or that the frozen pair fails for a stated and accepted reason recorded as a deviation rather than silently relaxed.

Note: the frozen pair's twin may not satisfy the six column contract. If it does not, the correct action is to record the deviation in `decisions/`, not to weaken the check. A validator that is relaxed to accept a known deviation stops being a gate.

## 7. PKT-BUILD-01: print render and build record

```text
id:            PKT-BUILD-01
seat:          Build verifier
dispatch:      UNSENT
blocker:       none for the standalone static page. The webapp build is separately blocked
```

Work, part A, standalone static page:

1. Open `work/topics/history-1858/content/draft-r4.html` in a browser with the network disabled and JavaScript disabled.
2. Confirm the page is complete with no script.
3. Print to PDF at A4.
4. Save the PDF under `records/build/`.
5. Record the PDF's page count, the browser name and version, and the printer settings.
6. Print the same PDF in greyscale and record whether every row of the matrix remains distinguishable without colour.
7. Record whether the visual twin appears in print, and whether `body.print-text-twin` changes that.

Work, part B, webapp build, only if authorised:

1. `cd webapp && npm run build`.
2. Record the exact output.
3. Record `webapp/package-lock.json` SHA-256.
4. State which revision was built.

Outputs:

1. `records/build/print-render-2026-11-18.pdf`
2. `records/build/build-record-2026-11-18.txt`

Acceptance test: a different seat opens the PDF and confirms the page count and the greyscale finding independently. A build record without the lockfile hash is rejected.

Forbidden: editing the page to make printing work, installing packages, editing `webapp/src/`.

## 8. PKT-QA-01: independent QA of the frozen pair

```text
id:            PKT-QA-01
seat:          QA
dispatch:      UNSENT
blocker:       PKT-BUILD-01 part A for the print items
```

Purpose: independently confirm the A4 evidence in `05-RELEASE-CHECKLIST.md` section 3.4, without producing any of it.

Work:

1. Re-run every command cited in A4.1 to A4.6 and compare output to the record.
2. For each item, state `CONFIRMED`, `CONTRADICTED`, or `NOT_RUN`.
3. Check that the frozen pair still hashes to `dfb01b45...` and `fa0f6569...`.
4. Check that no learner copy in the page contains a Section 41 label or rule.
5. Check that no learner copy names a coaching channel or YouTube handle.
6. Check that the page makes no claim that the Company was legally dissolved in 1858.

Output: `records/qa/qa-a4-2026-11-18.md`, one line per item, with the command and the observed output.

Acceptance test: the QA record is complete for all A4 items, including the ones it could not run. An item it did not run is `NOT_RUN`, never blank.

Forbidden: fixing anything it finds, marking A4 as passed, or accepting a citation without opening the file.

## 9. PKT-REG-01: regression record

```text
id:            PKT-REG-01
seat:          Regression tester
dispatch:      UNSENT
blocker:       a build baseline newer than `350bdf3b`
```

The only recorded build baseline is `work/factory/BASELINE-BUILD-OBSERVATION.md`, bound to `350bdf3b` and to lockfile hash `8263131d...`. That observation says explicitly that it must not be reused for another revision.

Work:

1. Confirm whether `350bdf3b` is still reachable and whether the recorded lockfile hash still matches.
2. State plainly that the baseline does not transfer to the current revision.
3. Build a regression checklist from the artifacts that changed between the baseline revision and the current one.
4. For each changed path, state whether it can affect a test in `04-TEST-MATRIX.md`.
5. Record the two candidate tips' content equivalence for the 1858 tree, with the normalisation method stated.

Output: `records/regression/regression-baseline-2026-11-18.md`.

Acceptance test: the record names every changed path group and either links it to a matrix row or states that it has no test impact with a reason.

Forbidden: claiming a regression pass on the current revision by inheritance from `350bdf3b`.

## 10. PKT-A11Y-01: human assistive technology protocol

```text
id:            PKT-A11Y-01
seat:          Accessibility tester, with a human operator
dispatch:      BLOCKED on a human operator and a screen reader
```

This packet is deliberately not automatable. A script that claims to have run a screen reader without a screen reader is the exact fabrication the factory forbids.

Protocol the human operator runs:

1. Environment: record OS version, screen reader name and version, browser name and version.
2. Open the frozen pair. Confirm the SHA-256 on screen matches the freeze register before starting.
3. Read the page from the top with the screen reader, no visual assistance, no skipping.
4. Record verbatim what is announced at the SVG, and whether the visual twin is announced twice.
5. Record whether the reading order matches the visual order.
6. Record whether any landmark list includes `main` and `contentinfo`, and state what is present instead.
7. Navigate headings only and record the heading outline.
8. Navigate the table in the twin and record the column headers announced.
9. Attempt keyboard only navigation and record what is focusable. If nothing is focusable, record that as a finding, not as a pass.
10. Zoom to 200 percent and record whether any content is lost.

Output: `records/a11y/at-run-<date>.md`, with the verbatim announcement log.

Acceptance test: the record contains an environment block, a verbatim log, and a per item verdict. A record without verbatim announcements is rejected as unadministered.

Forbidden: substituting a heuristic, an HTML audit, or a validator pass for a screen reader run. Do not mark A4.9 or A4.12 closed on the basis of any tool.

## 11. Dispatch record

| Packet | Delegated | Task ID | Model | Terminal state |
|---|---|---|---|---|
| Cline coding probe, rung 1 | yes | `node:delegated-task:command%3Amcp%3A5aa93fe1-24e7-4a23-8719-53ad222320ef%3Adelegate-task%3Asubarch-eng-cline-probe-20261118-r1` | `cohere/north-mini-code:free` | failed, provider billing error |
| Cline coding probe, rung 2 | yes | `node:delegated-task:command%3Amcp%3A5aa93fe1-24e7-4a23-8719-53ad222320ef%3Adelegate-task%3Asubarch-eng-cline-probe-20261118-r2-flint` | `recursive/flint-v1.0:free` | completed with no assistant result and no files written |
| DeepAI coding probe, rung 3 | attempted 4 times, refused | none returned | `deepai/deepseek-v4.1-flash` | refused by the orchestrator concurrency cap on all 4 attempts |

All six packets above remain `UNSENT` or `BLOCKED`. No lead was dispatched for them.
