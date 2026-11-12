# Handoff: Implementor 1, Economy and English forensic remediation

**Issued by:** implementing agent acting as coordinator for this handoff.
**Date:** 2026-11-07.
**Status:** handoff memo, not the order. **No production file was edited in writing this memo.**

This memo exists because one of the four things asked for could not be done as asked. It records
what was verified, what is missing, and what Implementor 1 may start on. It is not a substitute for
`IMPLEMENTOR1-ECONOMY-ENGLISH-FORENSIC-REMEDIATION-ORDER-01.md`, and Implementor 1 must not treat it
as authority for scope.

---

## 1. The order file does not exist in this repository

The named file is:

    book/ai-work-packets/roles/IMPLEMENTOR1-ECONOMY-ENGLISH-FORENSIC-REMEDIATION-ORDER-01.md

It is **absent from every branch reachable in this session**. Searched by `git ls-tree -r
--name-only` against each ref, for the exact filename and for the strings `ECONOMY-ENGLISH`,
`FORENSIC-REMEDIATION` and `IMPLEMENTOR1`:

| Ref | Head | Result |
|---|---|---|
| `origin/arena/861081c9-mp` | `a749ce3` | `book/ai-work-packets/` exists; the order is **not** in it |
| `origin/arena/fee670f7-mp` | `f5333d9` | no `book/ai-work-packets/` at all |
| `origin/arena/edcf8c4f-mp` | `89174e4` | no `book/ai-work-packets/`; `polity/audit/` and `polity/blueprints/` only |
| `origin/arena/fee-master` | `9352248` | no `book/ai-work-packets/` |
| `origin/main` | `9bb93b6` | no `book/ai-work-packets/` |

The roles directory on `861081c9` holds nine packets, and the order is not one of them:

    AUDITOR1-POLITY-AND-AMAN-02.md
    AUDITOR2-CHIEF-FORENSIC-AUDIT-MASTER-PROMPT-03.md
    AUDITOR2-INDEPENDENT-SUPPORT-02.md
    CHIEF-ALLOCATION-AND-SUPPORT-06.md
    CLINE-AMAN-PAGE-BY-PAGE-SVG-COMPLETION-04.md
    CLINE-ENGLISH-FULL-IMPLEMENTATION-03.md
    CLINE-ENGLISH-PLAN-AND-HANDOFF-02.md
    KILO-ECONOMY-ALL-DISPLAYS-07.md
    KILO-ECONOMY-COMPLETION-AND-ILLUSTRATED-CASES-08.md

**This is a blocker, and it is the first one.** Handing over an order that cannot be opened is not a
handover. Two ways forward, and the choice is the authority's, not this memo's:

1. **Supply the file.** Commit it to `arena/861081c9-mp` under `book/ai-work-packets/roles/`, and
   Implementor 1 opens it as the order, with this memo demoted to covering note.
2. **Authorise the nearest existing packets as the order.** `KILO-ECONOMY-ALL-DISPLAYS-07.md` and
   `KILO-ECONOMY-COMPLETION-AND-ILLUSTRATED-CASES-08.md` cover Economy displays and the illustrated
   cases; `CLINE-ENGLISH-FULL-IMPLEMENTATION-03.md` covers the English unit. They are older and they
   are not a forensic remediation order, so this is a weaker substitute and must be authorised
   explicitly rather than assumed.

Until one of those happens, Implementor 1 may do **Phase A only** (section 3), and may read the
source-access register in section 4, but must not invent scope. I have deliberately not written a
stand-in document under the order's filename: a fabricated order bearing the real name would hide
the absence and could later be mistaken for the authority's text.

## 2. Branch assignment, and a conflict in the brief that must be resolved

The brief says the checkout "remains on `arena/edcf8c4f-mp`". **That is not the checkout this session
is on**, and the session's own rule forbids switching. Reported rather than reconciled by force:

| Thing | State measured this session |
|---|---|
| This session's branch | `arena/fee670f7-mp`, head `f5333d9`, status `pr_open` |
| The branch named in the brief | `arena/edcf8c4f-mp`, head `89174e4` : the **planner and auditor** branch (`polity/audit/`, `polity/blueprints/`) |
| Where Economy lives | `arena/861081c9-mp`, head `a749ce3` : `economy/`, `english/`, `language/english/` |
| Where English lives | the same branch, `861081c9` |

**Recommended assignment: `arena/861081c9-mp`.** It is the only branch that carries the Economy and
English production trees, and the brief's own instruction is that Implementor 1 works where those
units are. The `edcf8c4f` checkout the brief describes is the planner's, and an Implementor must not
commit production into it.

**If the missing order names a different branch, the order wins and this recommendation is void**  - 
which is a second reason to supply it.

Rules that travel with the assignment, from the brief and standing practice:

* scoped commits only, on the assigned branch, **not pushed**;
* no `ACCEPTED`, `FINAL` or certification language anywhere in a return;
* no edit to `polity/audit/**`, `polity/blueprints/**`, the story ledger, or any Auditor instrument;
* a refused station is repaired in full before resubmission;
* no fact whose source cannot be opened; report the dependency instead.

## 3. Phase A, as completed for this memo

Verified by read-only inspection of `861081c9`. **No branch was switched and no file in the
implementor's trees was edited.**

| Check | Result |
|---|---|
| Head resolved | `a749ce3` "Prepare Cline Aman page study and SVG implementation prompt" |
| `economy/` present | yes, 16 chapter drafts under `economy/book/src/` |
| `english/` present | yes, 2 pages under `english/book/src/` (`01-grammar-foundations`, `01-tenses-and-aspect`) |
| `language/english/` present | yes, the Aman forensic logs and analyses |
| Economy test suite | `economy/work/tests/`, 5 test modules; Auditor 1 measured **21 tests, exit 0**, and `audit_economy.py` **exit 1 with 12 gate failures** |
| English validation harness | `english/work/validate.ps1`, `check_dashes.ps1`, `check_sentences.ps1` : **PowerShell, and `validate.ps1` hardcodes `f:\Code by Akshat\mppsc\english\book\src\...`** |
| Shared gates | **`tools/run_all_gates.sh` does not exist on `861081c9`**; only `check_chapter.py`, `check_english.py`, `check_polity.py` are there. The twelve-gate routine lives on `fee670f7` |

**Finding: the English unit's acceptance harness cannot run as it stands.** It is Windows-written,
it names an absolute path on a machine that is not this one, and it is a script per rule rather than
a gate in a routine. Implementor 1 must port it to a Python gate or the English work cannot be
tested at all. This is a real blocker and is listed as such in section 4.

## 4. Source access: what the audit called missing, and what is actually here

The four source families the brief names, checked against `861081c9` by filename, by commit and by
reading the logs' own headers.

| Family | State | Evidence |
|---|---|---|
| **Aman Vashishth notes** | **PRESENT, complete file** | `english/reference/aman-vashishth-english-grammar-class-notes.pdf`, 18,108,982 bytes, **292 pages**, SHA-256 `3b2c0b52a0793f74f2b7625fd0294dfb68287b385c9b5293e6a6bc823144311d`, deposited by `0bbf9e4`. Metadata title `New Doc 2018-03-12`, scanner producer, diagonal watermark |
| **Aman page log** | **PARTIAL, 88 of 292 pages** | Logs 02 to 06 cover physical pages **1 to 88**. `LOG-02` covers 1 to 8; `LOG-03` 9 to 32; `LOG-04` 33 to 56; `LOG-05` 57 to 80; `LOG-06` 81 to 88. **Pages 89 to 292 are unread** |
| **Wren & Martin** | **ABSENT** | zero filename hits on any ref |
| **Swan, *Practical English Usage*** | **ABSENT** | zero filename hits on any ref |
| **Official MPPSC papers and keys** | **ABSENT** | `economy/reference/official/` holds one `README.md` and no deposit. The intended root `examinations/mppsc/` has no files. `RR-10-mppsc-prelims-official-papers.md` and `RR-12-mppsc-mains-official-papers.md` both read **`Status: NOT_STARTED`** |

Three further qualifications that matter more than the presence column:

1. **The notes file's identity is unconfirmed.** The logs say the SHA-256 above is of the repository
   copy and that **comparison against the user's Drive original was never performed**. A plausible
   candidate is not the same document as the one the audit was written against.
2. **The notes are a scan.** Text extraction returns the watermark, not the teaching content. Every
   reading is a visual render, and the log itself says: "Record the source's position separately from
   the validity of its claims. Do not copy errors into the book merely for fidelity."
3. **The log is a research record, not a licence.** `LOG-03` states in terms: "This is a research
   record, not permission to copy source examples into a book." Aman is the pedagogy, not the text.

**So the honest answer to "provide access" is: one family of four is here in full, one is a third
logged, two are absent, and the MPPSC papers are a form nobody has filled in yet.** Implementor 1 may
start on Aman-anchored English work today, on pages 1 to 88, and must open pages 89 to 292 before
claiming sequence coverage. Economy's case sourcing and every MPPSC-anchored item are blocked.

### Blockers, in the order they bite

| # | Blocker | Bites |
|---|---|---|
| B1 | The order file `IMPLEMENTOR1-ECONOMY-ENGLISH-FORENSIC-REMEDIATION-ORDER-01.md` is absent from every branch | All scope |
| B2 | Wren & Martin and Swan are absent | Every usage judgement the audit grounded on them |
| B3 | Official MPPSC papers and keys are absent; `RR-10` and `RR-12` are `NOT_STARTED` | Every MPPSC-anchored item, and Display 27C |
| B4 | Aman page log stops at physical page 88 of 292 | Any claim of full teaching-sequence coverage |
| B5 | Aman file identity against the source of record is unverified | Any statement that the book follows *the* notes |
| B6 | English validation harness is PowerShell with an absolute Windows path | Testing the English unit at all |
| B7 | `economy/reference/official/` has no deposit at all; 0 of 14 intake rows are `DEPOSITED` | Official-source numbers |
| B8 | The research packet `EXTERNAL-RESEARCHER-REQUEST-ECON-ENGLISH-01.md` named in the Chief's acknowledgment is absent from all five branches | The 5-part Economics request, and any step that waits on it. See `VERIFY-RESEARCH-PACKET-01.md` |

## 5. What Implementor 1 may start now, and what it may not

**May start, without the order:**

* Phase A as in section 3, on `861081c9`, recorded as a return of its own.
* Port `english/work/validate.ps1` into a Python gate that runs in `tools/run_all_gates.sh`, and prove
  it with seeded negatives the way `check_transcripts.py --selftest` proves its four.
* Page log continuation, physical pages 89 onward, in the form logs 03 to 06 already use.
* Read the researcher's two briefs on `arena/457a4487-mp` (`english/research/01-...`, `economy/research/02-...`) as dossier input, verifying every figure against the ledgers' own named official sources before it enters a station.
* Reconcile the SHA-256 against the source of record if the authority can supply it.

**May not start until B1 is resolved:** the forensic remediation of the Economy and English units,
the case sourcing the audit specified, the visual and asset-format work, and any station-level
evidence return that depends on them.

## 6. Acceptance, unchanged

Implementor 1 does not accept its own work. Auditor 1 reruns the checks independently and records any
acceptance; this memo records none. **With B1 to B7 open there is no whole-book certification**, and
no document produced under this handoff may say otherwise.
