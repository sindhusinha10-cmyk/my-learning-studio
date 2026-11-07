# Readiness register: all books, one pass

> **AMENDED 2026-11-08 at `c382168`. The scope in this file is closed.**
> Implementor 1 is assigned **Polity only**. The operative order is
> `polity/work/ORDER-IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-01.md`, which supersedes the
> all-books order described below. Economy and English are referred to **Auditor 2**
> and are no implementor's assignment. The measurements and the B1 to B9 register in
> this file remain the record of what was true on its date; its scope does not.
> The third absence (B1) has now been answered the only way that works: the order was
> written, verified dash clean, and committed, so it can be opened. See
> `polity/work/VERIFY-ORDER-IMPLEMENTOR1-POLITY-ONLY-01.md`.

**Branch:** `arena/fee670f7-mp`, verified tip `f5333d9` at writing, `c382168` at amendment.
**Date:** 2026-11-07.
**Supersedes:** `HANDOFF-IMPLEMENTOR1-ECONOMY-ENGLISH-01.md` and `VERIFY-RESEARCH-PACKET-01.md`, both kept
as the record of what was known on their dates. Where they disagree with this file, this file is the
later measurement.
**Nature:** read-only verification plus one register. No production file on any other branch was edited,
no branch switched, nothing marked accepted.

---

## 1. The order file is absent, for the third time in three handoffs

    book/ai-work-packets/roles/IMPLEMENTOR1-UNIFIED-ALL-BOOKS-ONE-PASS-ORDER-01.md

Searched with `git ls-tree -r --name-only` against **nine** refs after
`git fetch origin 'refs/heads/*:refs/remotes/origin/*' --prune`, for the exact filename and for the
strings `UNIFIED`, `ONE-PASS` and `ALL-BOOKS`:

| Ref | Head | Exact file | Any `UNIFIED` / `ONE-PASS` |
|---|---|---|---|
| `origin/arena/edcf8c4f-mp` | `9f8e55c` | no | none |
| `origin/arena/457a4487-mp` | `2f3bf26` | no | none |
| `origin/arena/861081c9-mp` | `a749ce3` | no | none |
| `origin/arena/fee670f7-mp` | `f5333d9` | no | none |
| `origin/arena/fee-master` | `9352248` | no | none |
| `origin/main` | `9bb93b6` | no | none |
| `origin/feature/01-historical-background-research` | `61422e9` | no | none |
| `origin/feature/ch02-making-audit` | `dc1eb9f` | no | none |
| `origin/feature/ch03-preamble` | `655fe2d` | no | none |

`ai-work-packets/roles/` holds nine packets on `861081c9` and `457a4487`, and `edcf8c4f` holds the
`external/` directory only. **The unified order is not one of them and has never been committed.**

**Why this keeps happening, stated as a pattern rather than three separate accidents.** Three named
orders have now been issued in conversation and none has been committed before being cited:

    IMPLEMENTOR1-ECONOMY-ENGLISH-FORENSIC-REMEDIATION-ORDER-01.md   absent
    EXTERNAL-RESEARCHER-REQUEST-ECON-ENGLISH-01.md                  absent at first check, landed later
    IMPLEMENTOR1-UNIFIED-ALL-BOOKS-ONE-PASS-ORDER-01.md             absent

The second one is the useful case: it was absent when checked and was **pushed afterwards** at
`9f8e55c`. So the pipeline does work when the commit is actually made. The fix is procedural, not
technical: commit the order, then cite it.

**What I have not done.** I have not written a stand-in under that filename. A substitute bearing the
real name would hide the absence and could later be read as the authority's text.

## 2. Correction to my previous report: the research packet is real, and it is good

The previous register said `EXTERNAL-RESEARCHER-REQUEST-ECON-ENGLISH-01.md` was absent. It was, at
that moment. It has since been committed at `9f8e55c` "docs: add external Economics and English
research packet", path
`book/ai-work-packets/external/EXTERNAL-RESEARCHER-REQUEST-ECON-ENGLISH-01.md`.

**Verified on the file itself, not on the description of it:**

| Claim in the acknowledgment | Measured |
|---|---|
| 270 lines | **270 lines**, 23,612 characters |
| exactly 5 numbered parts | **yes**: Part 1 macro and accounting, Part 2 fiscal federalism and reserve money and bank recognition, Part 3 historical and Madhya Pradesh cases, Part 4 General English and accessible visuals, Part 5 official syllabus and MPPSC evidence and the register |
| self contained, no repo access assumed | **yes**: every part states its evidence, its calculation and the exact locator wanted, and the source leads are given in full URLs |
| zero dash | **yes**: codepoint scan of U+2012, U+2013, U+2014, U+2015 and U+2212 returns an empty set |
| the unauthenticated 2020 syllabus scan is labelled unverified | **yes**: Part 5 item 1 says "The owner scope pasted above is not a substitute for the official syllabus" |
| delivery gate | present, and it is strict: citations beside each claim, the zero-dash byte-check result, and no claim that anything was accepted |

This is a well built request. It also asks the researcher to mark `BLOCKED_SOURCE` where a record
cannot be obtained, which is the correct instruction and, as section 3 shows, the one that matters.

## 3. The 5-part response exists, and it does not meet the delivery gate

`origin/arena/457a4487-mp`, `economy/research/03-official-validation-5-parts.md`, 99 lines, added by
`2f3bf26` "Add official economics validation brief".

**It is not the return the packet asks for.** Measured against the packet's own gate:

| Packet requirement | Present in the response |
|---|---|
| exactly five numbered parts | five headings, **but a different five** |
| Part 4, General English, teaching moves, accessible visuals, Wren and Swan cross-check | **absent** |
| Part 5, official MPPSC syllabus, official papers and keys, source register, verification matrix | **absent** |
| the status vocabulary `PASS`, `FAIL`, `PARTIAL`, `BLOCKED_SOURCE`, `NOT_FOUND_AFTER_SEARCH` | **0 occurrences of any of the five** |
| "include the zero-dash byte-check result" | **absent**, though the file is itself dash clean on a codepoint scan |
| a verification matrix separating verified fact, unresolved inference and design recommendation | **absent** |

What it does contain is sound as far as it goes: the MoSPI bridge from GDP at market prices to GVA at
basic prices, the reserve money definition, Article 280 and Article 281 with a report link, the 1991
and IL&FS cases, Bhavantar Bhugtan, and NPA norms. It cites a MoSPI press note, the india code
constitution URL, and a Finance Commission report.

**So the pipeline claim in the acknowledgment does not hold yet.** "Once your 5 part Economics
research request is executed by the Researcher, we will have 100 per cent verified material" is not
satisfied by this file: two of the five parts are missing, and the status matrix that would tell a
reader what is verified and what is not was never produced. Recorded as **B9** below.

## 4. Readiness, measured per book

### 4.1 Polity, `arena/fee670f7-mp`, tip `f5333d9`: ready, and verified again this turn

The local tree in this session had been reset to the initial commit and was stale. It was restored to
the published tip before anything was read:

    git reset --hard origin/arena/fee670f7-mp     -> f5333d9
    python3 tools/build_book.py                   -> exit 0, no tracked file changed
    GATE_DATE=2026-11-07 run_all_gates.sh --no-write -> exit 0, GREEN 12 of 12
    python3 tools/check_transcripts.py --book polity/book -> 854 figures, 0 problems
    python3 tools/check_render.py                -> 420 figures, 0 below the 11 px floor

The build reproducing byte identical output is the useful part: the committed pages match their
sources, so the published surface is not ahead of or behind the tree.

**Open on Polity, unchanged and not this register's to close:** RP02 27, RP04 25, RP05 76, RP07 39,
RP08 38, RP09 40 from the Auditor's own instrument; the 650 word station ceiling unmet book wide;
and the four blockers recorded in `RETURN-CH09-CH13-CORRECTION-01.md` section 6. SV01 is 0, RP01 is 0.

### 4.2 Economy and English, `arena/861081c9-mp`, tip `a749ce3`: not ready

Measured by Auditor 1, quoted from `polity/audit/AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md` and not
re-run by me this turn:

    python3 -m unittest discover -s economy/work/tests      exit 0, 21 tests
    python3 economy/work/audit_economy.py                   exit 1, 12 gate failures
    resource intake                                         0 of 14 rows DEPOSITED
    chapter drafts                                          economy/book/src holds 16 pages
    visual and asset build                                  0 of 624 representations, 0 of 936 assets

Two structural facts found by inspection and unchanged since the last register:

* **`tools/run_all_gates.sh` does not exist on that branch.** Only `check_chapter.py`,
  `check_english.py` and `check_polity.py` are there, so the twelve gate routine that Polity runs
  cannot be run on the branch that carries Economy and English.
* **The English harness cannot execute.** `english/work/validate.ps1` is PowerShell and hardcodes
  `f:\Code by Akshat\mppsc\english\book\src\...`, a path on a machine that is not this one.

## 5. The blocker register, consolidated

| # | Blocker | Bites | State |
|---|---|---|---|
| B1 | `IMPLEMENTOR1-UNIFIED-ALL-BOOKS-ONE-PASS-ORDER-01.md` absent from all nine refs | the whole unified scope | open |
| B2 | `IMPLEMENTOR1-ECONOMY-ENGLISH-FORENSIC-REMEDIATION-ORDER-01.md` absent from all nine refs | the forensic scope it names | open |
| B3 | Wren and Martin absent from every ref | every usage judgement grounded on it | open |
| B4 | Swan, *Practical English Usage*, absent from every ref | the same | open |
| B5 | Official MPPSC papers and keys absent; `economy/reference/official/` holds a README and no deposit; `RR-10` and `RR-12` read `NOT_STARTED` | every MPPSC anchored item, Display 27C, packet Part 5 | open |
| B6 | Aman page log stops at physical page 88 of 292 | any claim of full teaching sequence coverage | open |
| B7 | Aman file identity against the source of record unverified; the file is a scan and its text layer is the watermark | any statement that the book follows *the* notes | open |
| B8 | English validation harness is PowerShell with an absolute Windows path | testing the English unit at all | open |
| B9 | The 5-part research response omits packet Parts 4 and 5 and carries none of the five status labels | the "100 per cent verified" handover to Kilo and Cline | **open, new this turn** |

Nothing in the researcher's two branches closes B3 to B6. The English brief is Original work built
from general grammar, and says so: it is "not official MPPSC examination questions or a verbatim
reproduction of any named instructor's method". That is honest, and it means the Aman anchored part
of the audit is still unexecuted.

## 6. What can start today, and on which branch

**On `861081c9`, which this session may not switch to:**

1. Port `english/work/validate.ps1` to a Python gate with seeded negatives, and add the twelve gate
   routine to that branch so Economy and English have a routine to fail against.
2. Continue the Aman page log from physical page 89, in the form logs 03 to 06 already use.
3. Ask the researcher for the missing Part 4 and Part 5 of the validation brief, with the status
   matrix, before any of it is called verified.
4. Treat the two research briefs as dossier input and verify each figure against the official
   document their ledger names, before it enters a station.

**On `arena/fee670f7-mp`, this session's branch:** the Polity surface is ready and green, the PR is
open at `f5333d9`, and the remaining Polity work is the ceiling and the finding classes in section
4.1. None of that needs the missing order.

## 7. Acceptance

No acceptance is recorded here and none can be. Implementor 1 does not accept its own work, Auditor 1
records acceptance, and **with B1 to B9 open there is no whole-book certification.** The Economy and
English units are not complete, the 5-part research return is not complete, and the order that would
define "all ready work" has not been committed.
