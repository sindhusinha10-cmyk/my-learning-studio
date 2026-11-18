# Pilot Gate Review Record

Date: 2026-11-18 (IST)
Task: `factory-wave2-pilot-gate-20261118-d1`
Model: `deepai/deepseek-v4.1-flash`
Mode: read-only
Verdict: `HOLD`

## Frozen bytes

Both frozen hashes match at `6f9aeda`:

| File | Bytes | SHA-256 |
|---|---:|---|
| `draft-r4.html` | 53,257 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` |
| `draft-r4-claims.yaml` | 25,399 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` |

No review names `6f9aeda`. Byte binding is valid; commit-level review provenance is not.

## Gate state

A1 `BLOCKED`, A2 `NOT_RUN`, A3 `BLOCKED`, A4 `PARTIAL`, A5 `NOT_RUN`.

## New findings

### A1 revision defect

Auditor 1 reviewed packet `640972e799b6b60d51c1f241daa572a90bbb054d73054d46e122c11f87e1be70` with semantic SHA `d1ef3efd8508fe10cf91ebb1b0cc46b047159da4315ad0ff971219a771b83d35`.

The current packet is `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183` with semantic SHA `cd5b7215923df7fbd1625ac9fb5a26782f64b74ca37c26bf02415b7abc96e950`.

A1 cannot close by adding a primary source alone. The source verdict must be re-issued at the current revision, or a diff must show that only statuses changed.

### A2 probe key defects

The inherited T1 to T8 key contains statements beyond the page and evidence boundary:

1. T3 expects a council spending rule, which is the Section 41-type rule the charter forbids.
2. T4 expects a London competitive examination route absent from the page and claims.
3. T5 expects 1876 and 1877 dates that DR-001 D9 forbids requiring.
4. T6 expects a legal end date of 1874 that the page does not establish.
5. T2 expects an Act commencement provision that the page does not establish.

Falsification disposition:

| Item | Disposition at r4 |
|---|---|
| F1 | SUPERSEDED |
| F2 | APPLICABLE learner probe |
| F3 | RE-BASED learner probe |
| F4 | REASSIGNED to source lane |
| F5 | INSPECTION ONLY |
| F6 | RE-BASED learner probe |
| F7 | REVIEW ONLY |
| F8 | AT TEST |

Only F2, F3, and F6 are learner-administrable at r4. The owner must approve the disposition of the other five.

### A3 visual

Still blocked by the seven-row contract. Five matrix rows plus a three-row boundary table are not the required seven-row matrix.

The visual planner produced `work/topics/history-1858/visuals/visual-plan-r5-proposal.yaml` and `.md`. Its coverage is:

| Row | Coverage |
|---|---|
| R1 territories | UNSUPPORTED |
| R2 London policy authority | COVERED |
| R3 checking council | COVERED, qualified |
| R4 parliamentary accountability | COVERED, after-state only |
| R5 European troops | UNSUPPORTED |
| R6 Governor-General in Council | PARTIAL, office only |
| R7 payment from Indian revenues | COVERED, after-state only |

A3 remains blocked. The unsupported rows and R6 composition need new claims at a new evidence revision, or an owner-approved charter amendment.

### A4 technical

Print, greyscale, offline, dash, and JavaScript checks have evidence. Screen reader and human keyboard confirmation remain `NOT RUN`.

Structural observations:

1. No `main` landmark.
2. Footer is inside `article`, so no `contentinfo` landmark.
3. Ten named `region` landmarks exist.
4. The twin may be announced twice with the SVG description.

### A5 release and provenance

Rights and owner approval are absent. The review also found:

1. `350bdf3` does not contain the reviewed artifact tree.
2. `6f9aeda` is not in workspace HEAD ancestry.
3. `524885b` carried LF copies; `6f9aeda` is a post-review byte reconciliation commit.
4. `DR-1858-002` at `6f9aeda` points to `305fb84`, not its ancestor.
5. The freeze register is untracked and absent at `6f9aeda`.
6. `AUD3-H1858-R4` still says `ACCEPT_FOR_RELEASE_CANDIDATE`, which conflicts with downstream scope.
7. Governing records are LF in the commit and CRLF in the checkout.
8. The charter at `6f9aeda` still says `BOUNDED_DRAFT_R2_UNDER_REPAIR`.
9. Auditor 1 is bound to a superseded evidence revision.
10. `DR-1858-002` describes `.gitattributes` as broader than it is at `6f9aeda`.

## Highest honest state

`TEACHING_AND_TECHNICAL_CLOSED` at the frozen pair, with A4 partial on assistive technology.

Not `ACCEPTED`. Not `RELEASE_CANDIDATE`. Not `RELEASED`.

## Next actions

1. Annotate the stale release-candidate label in `AUD3-H1858-R4`.
2. Re-issue Auditor 1 at the current evidence revision or record a status-only diff.
3. Re-key T1 to T8 and freeze the probe instrument.
4. Obtain owner dispositions for F1, F4, F5, F7, and F8.
5. Resolve the seven-row visual contract or amend the charter.
6. Run the AT matrix and human keyboard confirmation at the frozen revision.
7. Decide rights and owner release terms.
8. Put artifact, reviews, decisions, checkpoint, gaps, and freeze register into one canonical commit after the owner chooses the r4 line.
