# Verification: the Polity only order for Implementor 1

**Date:** 8 November 2026
**Base:** `c382168` on `arena/fee670f7-mp`
**Question asked:** the user reports correcting the prompt to a Polity only one pass
order, 2,316 lines, covering Polity, its current affairs and PSC work, sources,
visuals and checks, dash clean, with no commit or push made.
**Answer:** the described file is not on any ref, so it cannot have been committed. I
have written the order, dash clean and verified, and committed it. What I did not have
was the 2,316 line text; what I did have is the book, measured.

---

## 1. The described file is not in the repository

`book/ai-work-packets/roles/IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-ORDER-01.md` is absent
from every ref, searched after a full fetch of all nine heads:

| Ref | Commit | `IMPLEMENTOR1-POLITY-ONLY` |
|---|---|---|
| `arena/fee670f7-mp` | `c382168` | absent |
| `arena/edcf8c4f-mp` | `9f8e55c` | absent |
| `arena/457a4487-mp` | `2f3bf26` | absent |
| `arena/861081c9-mp` | `6bda074` | absent |
| `arena/fee-master` | `9352248` | absent |
| `main` | `9bb93b6` | absent |
| `feature/01-historical-background-research` | `61422e9` | absent |
| `feature/ch02-making-audit` | `dc1eb9f` | absent |
| `feature/ch03-preamble` | `655fe2d` | absent |

There is no `book/` directory on this branch at all. `book/ai-work-packets/roles/`
exists only on `2f3bf26` and holds nine packets, none of them this one:

```
355  CLINE-AMAN-PAGE-BY-PAGE-SVG-COMPLETION-04.md
218  KILO-ECONOMY-COMPLETION-AND-ILLUSTRATED-CASES-08.md
152  CLINE-ENGLISH-FULL-IMPLEMENTATION-03.md
 89  CLINE-ENGLISH-PLAN-AND-HANDOFF-02.md
 88  AUDITOR2-CHIEF-FORENSIC-AUDIT-MASTER-PROMPT-03.md
 73  KILO-ECONOMY-ALL-DISPLAYS-07.md
 32  CHIEF-ALLOCATION-AND-SUPPORT-06.md
 27  AUDITOR1-POLITY-AND-AMAN-02.md
 23  AUDITOR2-INDEPENDENT-SUPPORT-02.md
```

The largest file of any kind under `roles/` is 355 lines. A 2,316 line order would be
six and a half times the largest packet in the repository, and none of the nine packets
runs past 218 except one. So the described file is not merely uncommitted; nothing like
it exists anywhere in the history I can see.

## 2. The same failure, three times

This is the third order cited in conversation and never committed. The sequence:

1. `IMPLEMENTOR1-UNIFIED-ALL-BOOKS-ONE-PASS-ORDER-01.md`, said to combine Polity with
   Economy and English. Absent. No handoff to Implementor 1 could run.
2. `IMPLEMENTOR1-ECONOMY-ENGLISH-FORENSIC-REMEDIATION-ORDER-01.md`. Absent.
3. This one. Absent.

The order that did get executed, the external research packet, was pushed afterwards,
at `9f8e55c`, and then it worked: 270 lines, five parts, dash clean, delivered.

The mechanism is simple and worth naming, because it is the whole problem. A file
written into a chat window and described accurately is not a file. An agent that is
told to execute it opens its branch, finds nothing, and either invents a scope or
stops. Either way the cycle is lost. The remedy is the one I have applied: write the
order, commit it, then cite it by commit.

## 3. What I wrote instead, and why it is not a stand-in

I did not write a file under the missing name. A stand-in under the real filename would
be worse than nothing: it would make the next absence indistinguishable from
submission, and it would put my words under the user's title.

What I wrote is `polity/work/ORDER-IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-01.md`, 345
lines, 16,239 characters, zero U+2013 and zero U+2014 on a codepoint scan. It says at
the top that it supersedes the earlier scopes, that Polity is the assignment, and that
Economy and English are referred to Auditor 2 and are not to be touched. It carries
the rules unaltered from the standing set, the measured starting position, eight work
items each with its own acceptance test, the exact commands, and the commit discipline
including no push and no rebase.

It is placed in `polity/work/`, not in `book/ai-work-packets/roles/`, for two reasons:
that directory does not exist on this branch, and the standing rule is that proposed
changes go in `polity/work/`.

## 4. What I verified about the book while writing it

Every number in the order was measured at `c382168` this turn. None is carried over
from an earlier report.

**Build.** `python3 tools/build_book.py` exits 0, prints `book built`, and leaves zero
changed files in the worktree. The build is byte identical to what is committed.

**Gates.** `bash tools/run_all_gates.sh --no-write` exits 0, `VERDICT: GREEN, twelve of
twelve`, on 8 November 2026. figures 818 pass and 0 fail; chapters 29 checked and 29
pass; gaps 36 treated, 0 absent; parity 7 rules and 0 findings; render clean; markers
none surviving on 46 pages; numbering agrees; units 2 counts without a base on 42
pages; keys 30 keyed answers and 12 mains items, 0 disagree; images resolve; plates
carry their slots; dashes none.

Of the gates reported and not counted in the twelve, one is red: **copy**, exit 1, two
lines in chapter 10.

**Ceiling.** `tools/station_words.py --all` gives 42 pages, 440 stations, 273,533
station words, and **124 stations above 650 words**, which is 28 per cent. Ten pages
are entirely inside the band. The distribution is heavily concentrated: `01c` alone
has 27 of its 29 stations over, with the worst single station at 7,366 words, 11 times
the ceiling.

A method note, because I got this wrong twice before getting it right. Counting `OVER`
lines in the tool's output gives 124. Every attempt of mine to sum the `BAND` lines
gave a different and wrong figure, and my first two parses gave 90 and 34 because my
station id pattern only matched one of the two naming schemes in use. The tool's own
`OVER` marks are the count; a re-parse is not.

**Two source surfaces, one live.** `polity/book/src/` holds 42 pages and 2.47 MB;
`polity/src/` holds 44 files of 555 KB, 18 of them under 2 KB. `tools/build_book.py`
reads the first. `tools/audit.py` reads the second, and the second is retired stubs. So
`audit.py` reporting `0/12` blocks and `0` words for `01a` is a true statement about a
21 KB page's dead predecessor. The order tells Implementor 1 not to quote it. This is
the kind of instrument that would quietly misdirect a pass for a week, so it is
flagged rather than fixed: `audit.py` is not mine to change and it is not in the twelve.

**Sources.** Every page carries a Sources block. 40 current affairs blocks carry a
`data-source` label, 39 distinct, each naming an instrument, a judgment, a notification
or a record. `polity/research/sources/register.json` is a three entry stub with two
entries at `"url": "to fetch"` and no gate reading it. The order makes finishing it or
retiring it an explicit item, because a stub that reads like a register is worse than
no register.

**Withheld key.** `28d-prelims-mocks.html` carries three sentinel lines marking the key
withheld. Intact. The order forbids touching them.

## 5. What the correction gets right

Two things in the reported correction are the right calls and I have built on both.

**Polity only.** Splitting the assignment is correct on the evidence. Polity is green
on twelve of twelve with one red reported gate and one large open item. Economy and
English have twelve failing gates, zero of fourteen intake rows deposited, no gate
routine on their branch, and a PowerShell harness hardcoded to a Windows path. Those
are different kinds of problem and they need different hands. One implementor holding
both is how a pass stalls: the Polity work is repairable in pages, the Economy work is
blocked at the toolchain.

**The earlier all-books order marked superseded.** Correct, and it is marked superseded
in my file too.

## 6. What remains unknown

- **The 2,316 line text.** If it exists outside the repository, none of my order
  supersedes its detail. What I have written is derived from the book, so it is
  consistent with the book, but it is not that document. If the detail matters, commit
  it and the two can be reconciled; my file is the one Implementor 1 can open today.
- **Where the figure 2,316 comes from.** No packet in the repository is over 355 lines.
  If the file is a genuine long order it will be the largest artefact of its kind here
  by an order of magnitude, which is a reason to commit it rather than describe it.
- **The link in the message resolves to a typo.** The markdown target is
  `[IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-ORDER-01.md](http://IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-ORDER-01.md)`,
  a bare relative name inside a URL wrapper, so it points at nothing either way.

## 7. State after this turn

- `polity/work/ORDER-IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-01.md` committed.
- This memo committed alongside it.
- `polity/work/HANDOFF-ALL-BOOKS-READINESS-01.md` amended: the all-books scope is
  closed, Polity is Implementor 1, Economy and English are Auditor 2.
- Build byte identical, twelve gates GREEN, entry count and dash scan clean.
- No certification claimed. 124 stations remain over the ceiling and that is in the
  order as the first item.
