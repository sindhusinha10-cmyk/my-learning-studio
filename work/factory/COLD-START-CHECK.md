# Cold-Start Comprehension and Resume Check (Section 21.4)

Status: RECORD OF A FRESH CONTROLLER SESSION. IT CERTIFIES NO ACCEPTANCE, NO RELEASE AND NO TEST PASS.

Session label: `S2-2026-11-18`

Recorded at: `2026-11-18T15:10Z`

Controller role: DeepAI Main Architect for the Book Factory and Factory Studio.

This file is the observable startup check required before a fresh controller dispatches workers or
changes production files. Every value below was reproduced in this session by a command or a file
read, not copied from an earlier checkpoint. Where a value could not be reproduced, it is marked
`NOT_REPRODUCIBLE` with the reason.

## 1. Workspace, branch and HEAD

| Item | Observed value | Method |
|---|---|---|
| Repository root | `C:/Users/AkshatSinha/Documents/avd/mppsc avd` | `git rev-parse --show-toplevel` |
| Branch | `arena/deepai-master-factory` | `git branch --show-current` |
| HEAD | `f87d584f0f924b4e294d2959d533c0578796473a` | `git rev-parse HEAD` |
| Origin sync | `0` ahead, `0` behind `origin/arena/deepai-master-factory` | `git rev-list --left-right --count` |
| Expected baseline | `01232f8c2a0ddc38e184e54ba04321877fc61666` | owner launch instruction |
| Baseline relation | baseline is an **ancestor** of HEAD | `git merge-base --is-ancestor` |
| Merge base of baseline and HEAD | `01232f8c...` (the baseline itself) | `git merge-base 01232f8 HEAD` |
| Remote | `origin  https://github.com/sindhusinha10-cmyk/mp.git` | `git remote -v` |
| Dirty status | 6 untracked paths, no tracked modifications | `git status --short` |

Branch verdict: **NO BRANCH MISMATCH.** The expected execution branch is current, and the verified
baseline commit is a genuine ancestor of HEAD rather than a missing or diverged object. No reset,
merge, switch, cherry-pick or cleanup was performed.

Untracked paths present at session start, left untouched:

- `kilo.json`
- `work/topics/history-modern/audits/A-source-fidelity.txt`
- `work/topics/history-modern/audits/A2-source-fidelity.txt`
- `work/topics/history-modern/audits/C-upsc-alignment.txt`
- `work/topics/history-modern/audits/C2-upsc.txt`
- `work/topics/history-modern/audits/SOURCE-SPECTRUM.txt`

These belong to other lanes. They were preserved, not adopted, not staged and not reverted.

## 2. Governing prompt version

| Item | Observed value |
|---|---|
| Path | `work/researcher-2/knowledge-base/deepai-prompt-design/FINAL-DEEPAI-MASTER-PROMPT.md` |
| Lines | 609 |
| Sections | 1 to 21 present, matching the owner-stated structure |
| Raw SHA-256 on disk | `a6fd2a56d216866c8a3174825abaf3036be74f3bcb79be157c02743d383ac41a` |
| SHA-256 at `01232f8` | `c486ddeea04bed6804be5229be0dbbbdb047f4f562110c2a059b96e23b287b65` |
| SHA-256 with CRLF normalised | `c486ddeea04bed6804be5229be0dbbbdb047f4f562110c2a059b96e23b287b65` |

The on-disk hash differs from the committed hash by exactly 609 bytes, one carriage return per line.
Normalising line endings reproduces the committed hash bit for bit. The local content is therefore
**identical in substance** to the verified version. It was not overwritten. This is a line-ending
difference, not a content edit.

Read status: the whole file was read in this session across four sequential reads covering lines
1 to 609. No section was skipped.

## 3. Current queue item and first authorized action

| Item | Value |
|---|---|
| Queue item | `history-1858`, charter `G1-1858`, "Crown Rule 1858" proving slice |
| Recorded stage | `REVIEWED_R4_COMMITTED`; `TEACHING_AND_TECHNICAL_CLOSED`; release `HELD` |
| Frozen artifact | `work/topics/history-1858/content/draft-r4.html` |
| Artifact SHA-256 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` (reproduced) |
| Claim map SHA-256 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` (reproduced) |
| Both hashes match the committed blobs at HEAD | yes, via `git show HEAD:<path> | sha256sum` |

First authorized action taken after this check: build the Factory Studio vertical slice that projects
these real records, because that is the only 1858 deliverable not gated on an unavailable external
input. See `decisions/DR-1858-003-STUDIO-VERTICAL-SLICE.md`.

## 4. What remains unverified

- **Section 41 of the Government of India Act 1858 is UNVERIFIED.** No primary text was opened in this
  session and none was opened before it. The committed packet contains no Section 41 claim. Learner
  copy must not present any Section 41 financial rule in either direction.
- **Gate `G1-1858-A1` is BLOCKED.** No official Act and no provenance-bearing Proclamation are present.
- **Gate `G1-1858-A2` is NOT_RUN.** No probe has been administered to any learner.
- **Gate `G1-1858-A3` is BLOCKED.** The charter seven-row visual requirement is unmet; three rows are
  carried as a labelled evidence-boundary table instead of verified matrix rows.
- **Gate `G1-1858-A4` is PARTIAL.** Executable technical and print checks passed at r4; a real
  assistive-technology screen-reader proof was never run.
- **Gate `G1-1858-A5` is NOT_RUN.** Rights are `UNRESOLVED` on all four textbooks; no owner release
  decision exists.

Authority ceiling remains `TEXTBOOK`. 17 claims are `SOURCE_VERIFIED` at that ceiling, 1 (`H1858-E15`)
is inference only.

## 5. Required review and approval chain

Recorded chain, each element tied to an exact revision:

1. Independent source review `AUD1-H1858-R1` -> `HOLD_PRIMARY_SOURCE`.
2. Independent teaching lane `AUD2-H1858-R4` -> accepted for source and technical close at r4.
3. Independent technical lane `AUD3-H1858-R4` -> executable technical and print checks pass at r4;
   screen reader `NOT RUN`.
4. Phase architect `PA-H1858-R4` -> `RECOMMEND_APPROVAL` of the progression step only.
5. Main Architect decision `DR-1858-002` -> progression recorded; acceptance and release explicitly
   refused.

The Main Architect may not author an artifact and then serve as its independent reviewer. Reviewers
must not edit reviewed files. Progression approval is not release approval.

## 6. Admitted free routes and failure behaviour

Admitted, per `work/factory/FREE-MODEL-ADMISSION-MATRIX.md`:

| Route | Family | Roles |
|---|---|---|
| `deepai/deepseek-v4.1-flash` | DeepSeek | Main Architect, authoring, integration |
| `deepai/qwen-3.8-flash` | Qwen | independent source, teaching and technical review |

The live catalogue in this session confirms the `deepai` provider is enabled with
`deepai/deepseek-v4.1-flash` inherited, and that app-owned subagents and cross-provider child tasks
are available. Router, Claude, Codex, Cursor, Grok, OpenCode, Muse and Pi provider instances are
disabled or unauthenticated in this session and were not used.

Failure behaviour: on 429, timeout, outage, retired route or context overflow, freeze the job, preserve
files, record the trigger, and switch only to another admitted free route. Never pay, never remove a
`:free` suffix, never use a hidden router as a reviewer substitute. If no admitted route remains, mark
`FREE_CAPACITY_UNAVAILABLE` and continue local work.

**Environment limit discovered this session:** outbound network is unavailable. Requests to
`legislation.gov.uk`, `archive.org` and `www.google.com` all failed (timeouts, and a TLS revocation
check failure), so no external source could be acquired and no package could be installed.

## 7. Source-disclosure limits

- Heavy external disclosure of textbook material is **not authorised beyond excerpt level**, and
  rights on all four sources are `UNRESOLVED`.
- No source PDF, scan, OCR dump or long excerpt may be sent to an external worker.
- This session sent no source material to any provider. The Studio work below consumes only project
  metadata records and hash values, which contain no source text.

## 8. Checkpoint location and in-flight ownership

- Rolling checkpoint: `work/topics/history-1858/checkpoint.json`
- Decisions: `decisions/DR-1858-001`, `-002`, `-003`
- In-flight writers at session start: `NONE`. No delegated task was running.

### 8.1 Portability defect found in the inherited checkpoint

`checkpoint.json` records `local_head` `305fb84b075960902e86f411d8e36d63281a8b36` and
`factory_commit.sha` `305fb84b...` with parent `350bdf3b...`. **Neither object exists in this
repository.** `git cat-file -t` reports them absent.

`studio-record.json` likewise records `reviewed_tree_commit: 305fb84b...`.

This is a cross-clone reference. The reviewed tree was committed in a different working copy
(`checkpoint.workspace` names `F:/Code by Akshat/mppsc deepai`). In this clone the same frozen bytes
are carried by local commit `6f9aedad1808b218cd609968e646167db520bd7d`, whose blob for
`draft-r4.html` reproduces `dfb01b45...` exactly.

Consequence: artifact integrity is intact and reproducible here. Commit identity is **not** portable
between the two copies and must not be quoted as if it were. The Studio slice displays this
discrepancy instead of hiding it.

### 8.2 Missing referenced artifact

`checkpoint.artifacts_created` lists `work/factory/COLD-START-CHECK.md`. That file did not exist in
this clone. This document creates it so the reference becomes true.

All 28 other listed artifacts are present on disk. Verified by enumerating the list.

## 9. How comprehensive coverage and the revision companion will be evidenced

- Coverage: `work/researcher-2/knowledge-base/topics/history-1858/coverage.json` plus the gap register
  `work/topics/history-1858/evidence/gaps.yaml`. Coverage is a coverage matrix keyed to curriculum and
  learner questions, not a claim of "every page of every PDF". Page rows stay
  `PARTIAL_TOPIC_SELECTION` and say so.
- Revision companion: the `Quick Recap` section with DOM id `recap` inside the r4 artifact. It is
  derived only from verified claim IDs used on the page, adds no new fact, keeps the `H1858-E05`
  single-secondary qualifier and contains no Section 41 rule. Its independent acceptance is still
  outstanding, so it is a draft companion, not an accepted one.

## 10. Honest statement of this check

This check reproduces file hashes, commit ancestry, prompt identity, queue state, gate states and
route admission. It does not verify any historical fact, does not administer any probe, does not open
any primary statute and does not replace any review lane. Absence of evidence above is recorded as an
explicit unknown, not as compliance.
