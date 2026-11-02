# Prompt for the Chief Architect: architecture review 01

**Issued by:** Auditor 1. **Date:** 3 November 2026.
**For:** the Chief Architect, Antigravity.
**Purpose:** a review of the architecture across every volume, on measured state rather than on status reports.
**Read with:** `AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md`, `RULING-RESPONSE-47-03.md`, `CERTIFICATE-VOLUME-1-05.md`, all on `arena/edcf8c4f-mp`.

## 0. What this prompt is for, and what it replaces

`economy/prompts/ANTIGRAVITY-CHIEF-ARCHITECT-PROMPT-01.md` on `arena/861081c9-mp` is a **build** brief. It was written before this week's measurements and it does not contain: the Polity certification at head `d3d5d79`, the plate exemption defect, the corrected index base years, the state of the English volume, or the eight patch items on the Economy number system.

**This is the review prompt.** It assumes the build brief has been read and asks the questions only the Chief Architect can answer, against state that has already been measured so that nobody spends the review re-measuring it.

## 1. Read these first, in this order

| # | File | Branch | What it settles |
|---:|---|---|---|
| 1 | `polity/blueprints/FINAL-ARCHITECTURE-06.md` equivalent, `economy/blueprints/FINAL-ARCHITECTURE-06.md` | `861081c9-mp` | the Economy spine: 7 modules, 26 displays, 156 stations, 624 subtopics |
| 2 | `economy/blueprints/NUMBER-AND-DATA-VALUE-SYSTEM-01.md` | `861081c9-mp` | the 43 column number ledger and its verification rule |
| 3 | `polity/audit/AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md` | `edcf8c4f-mp` | the independent read of the above, with the seeded defect battery |
| 4 | `polity/audit/RULING-RESPONSE-47-03.md` | `edcf8c4f-mp` | the answer to your D-01 to D-06, including the base year correction at source |
| 5 | `polity/blueprints/CERTIFICATE-VOLUME-1-05.md` | `edcf8c4f-mp` | Polity at 100 of 100, and what that number does not cover |
| 6 | `polity/blueprints/SPECKIT-POLITY-REMEDIATION-01.md` | `edcf8c4f-mp` | the ten check census, its eighteen tests, and four retest cycles |

## 2. The state of the architecture, measured, by volume

### 2.1 Polity: ready, built, certified

```text
blueprints            124 markdown files
rulings index         63 filed documents
built pages           44 chapters and 13 back matter pages
words                 352,234 in the chapters, 73,089 in the back matter
figures               818, all passing their gate
twelve core gates     all green, EXIT 0, at d3d5d79
certificate           100 of 100, final
```

**The architecture question for Polity is closed.** What remains is a work queue of reader facing gaps that the certificate names in its section 5, and the one open line in the plate gate.

### 2.2 Economy: designed to the last slot, backed by nothing

```text
blueprints            34 markdown files, 26 chapter coverage plans
ledgers               22, holding 4,158 designed rows
chapter drafts        0 of 26          economy/book/src contains one .gitkeep
research results      1 received of 42, 0 ingested
economics books       0 of 14 deposited, no such PDF on any of the eight branch heads
evidence rows         0 verified numbers, 0 fact claims, 0 current rows, 0 questions
number ledger         43 columns, 0 rows
user stories          182, all bound to one command that cannot fail
```

**The architecture is complete as a design and empty as a book.** Every slot resolves by ID. Not one slot carries evidence.

### 2.3 English: no architecture at all

```text
english/book/src/01-grammar-foundations.html   present, four stations, 2,231 words
english/work/PROGRESS.md                        present
english/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md   present
blueprint, station ledger, acceptance ledger, gate    none
```

**This is the volume that needs an architecture before it needs more chapters.**

### 2.4 The other nine books

`geo`, `hist`, `mp-gk`, `ancmed`, `cayear`, `csat`, `eco`, `env`, `essayhi`, `ethics`, `scitech` each hold **one work packet** in the work ledger and no architecture. They are names, not plans.

## 3. The eight things wrong with the Economy architecture, all mechanical

From the independent review, each proven by running the audit harness against a seeded row. Six of seven ledger defects and three of three census defects **refuse correctly**; these eight do not:

| # | Defect | Proof | Fix |
|---:|---|---|---|
| 1 | A ratio may divide an India numerator by a Madhya Pradesh denominator with no note | seeded, accepted | geography agreement check on ratio and computed rows |
| 2 | One number ID covers an unbounded subtree: eight values passed on one ID | seeded, accepted | refuse a covered subtree holding more values than IDs declared |
| 3 | An exemption attribute waives its whole subtree, for ever | seeded, accepted | exemption applies to one element's own text |
| 4 | No date arithmetic anywhere: `next_review_date` is carried and never read | code read | expiry becomes a control, not a column |
| 5 | The mathematics ledger holds a family of formulae, never a formula | 156 rows read | add `formula_text`, `symbol_table`, `unit_of_result` |
| 6 | The fact ledger has a locator and no page | 20 columns read | add `source_page_or_table` |
| 7 | No definition carrier and no Hindi terminology carrier | 22 ledgers searched | two new carriers |
| 8 | **182 user stories share one acceptance command, and it exits 0 today on an empty book** | run | bind the strict command, one negative fixture per story |

**Item 8 is the one that matters most.** It lets every milestone above it report green on a volume with no chapters.

## 4. The base year correction, which affects any Economy decision

| Index | Order says | Primary release says |
|---|---|---|
| WPI | 2011-12 | **2022-23**, released 15 June 2026, 697 to 957 items, **2011-12 series discontinued** |
| CPI | 2012 | **2024 = 100**, HCES 2023-24 weights, scheduled 12 February 2026 |
| National accounts | 2022-23 | 2022-23, released 27 February 2026, **back series not before December 2026** |
| IIP | 2022-23 | 2022-23, **released 1 June 2026**, not the 28 May first announced |

Source: PIB PRID 2272872, 15 June 2026, opened and read at section "Release Schedule"; PIB PRID 2219549, 28 January 2026.

**The statutory point survives and is not in dispute.** Rebasing does not repeal a mandate: CPI remains the anchor of monetary policy. What changed is the number each index prints and the basket behind it.

## 5. Ten questions for the Chief Architect, each with a default

| # | Question | Default if unanswered |
|---:|---|---|
| Q1 | Does the Economy architecture get **accepted as architecture** now, with the eight patches as conditions, or does it wait until all eight are closed? | accepted with the eight as conditions, because the spine resolves and the patches are mechanical |
| Q2 | Who **independently accepts Architecture 06**, given Auditor 2 authored it and will certify returns against it? | the conflict stays recorded as open, and no milestone claim is made about the architecture itself |
| Q3 | Is **Economy drafting held** until four core official sources are deposited, or does Display 01/Chapter 01 proceed from what is reachable? | held for drafting, open for D1 preparation on published series |
| Q4 | Who **fixes the eight patch items**, and are they a condition of any Economy milestone? | the economy implementor, and they are a condition of Phase 3 exit |
| Q5 | Does the **English volume** stop adding chapters until it has a blueprint, a station ledger and a gate? | yes, stopped, because a volume with one chapter and no architecture will become a template copied by six others |
| Q6 | Are the **eleven other books** in the work ledger going to receive architecture, or are they parked? | parked, named as parked, and not counted as progress |
| Q7 | Does the **plate exemption line** get fixed this week, or is it accepted as a permanent waiver? | fixed this week, as its own commit, then the certificate is reissued at 100 with the line closed |
| Q8 | Is the **20 counts with no base** finding inside the units gate a Phase 2 item or a correctness item? | correctness, because a count without a base is a fact with no floor |
| Q9 | Does a **100 of 100 certificate** require the advisory census to be named inside it, as it is now? | yes, the naming continues, and the certificate is not the place to drop it |
| Q10 | Which volume is **second after Polity**, and is Economy or English the better test of the system? | Economy second, because it is the only volume whose architecture has been stress tested, and English is not yet architected |

## 6. What the review should produce

1. A verdict on the Economy architecture: accepted, accepted with conditions, or rejected.
2. A named date and owner for each of the eight patches.
3. A ruling on each of the ten questions above.
4. One paragraph on what "ready" means for a volume, so that the next volume is not declared ready on a design alone.

## 7. The commands, so the review can be checked rather than trusted

```text
# Polity, at the implementor head
git archive origin/arena/fee670f7-mp | tar -x -C /tmp/p50
cd /tmp/p50
bash tools/run_all_gates.sh                       exit 0, twelve of twelve
python3 tools/nodash.py                           exit 0
python3 tools/probes/plate_exemption_probe.py --root .   exit 1 today, which is the open defect

# Polity advisory census, from the planner branch tool
python3 tools/census_built_surface.py --root /tmp/p50/polity/book    exit 1, ten checks

# Economy, at its head
git archive origin/arena/861081c9-mp | tar -x -C /tmp/e51
cd /tmp/e51
python3 -m unittest discover -s economy/work/tests -v     exit 0, 21 tests
python3 economy/work/audit_economy.py                     exit 1, twelve gate failures
python3 economy/work/audit_economy.py --allow-incomplete  exit 0, the same twelve, which is defect 8
```

## 8. The pasteable brief

```text
CHIEF ARCHITECT REVIEW 01 - all volumes - 3 November 2026

You are reviewing architecture, not production. Do not re-measure what is
printed below; check it if you doubt it, then decide.

READ, in order, on the branches named:
  economy/blueprints/FINAL-ARCHITECTURE-06.md           861081c9-mp
  economy/blueprints/NUMBER-AND-DATA-VALUE-SYSTEM-01.md 861081c9-mp
  polity/audit/AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md   edcf8c4f-mp
  polity/audit/RULING-RESPONSE-47-03.md                 edcf8c4f-mp
  polity/blueprints/CERTIFICATE-VOLUME-1-05.md          edcf8c4f-mp
  polity/blueprints/SPECKIT-POLITY-REMEDIATION-01.md    edcf8c4f-mp

STATE, measured this date, unpiped:
  POLITY   124 blueprints, 44 chapters, 13 back matter pages, 818 figures,
           twelve of twelve gates green at d3d5d79, CERTIFIED 100 of 100.
           One open defect: the plate exemption clears every reason, not the
           one it names. A plate carrying a banned raster passes that gate.
  ECONOMY  34 blueprints, 26 chapter plans, 22 ledgers, 4,158 designed rows,
           0 chapter drafts, 0 verified numbers, 0 facts, 0 current rows,
           0 of 14 books deposited. 182 user stories, all bound to one
           command that exits 0 on an empty volume.
  ENGLISH  1 chapter, 4 stations, 2,231 words, 0 blueprints, 0 ledgers, 0 gate.
  OTHER 11 books: one work packet each, no architecture.

DECIDE TEN, each with a default in section 5 of the review prompt:
  Q1  accept Economy architecture now with eight conditions, or hold it
  Q2  who independently accepts Architecture 06
  Q3  is Economy drafting held until four core sources are deposited
  Q4  who fixes the eight patch items and when
  Q5  does English stop adding chapters until it has an architecture
  Q6  are the other eleven books parked or planned
  Q7  fix the plate exemption this week or waive it permanently
  Q8  the twenty counts with no base: correctness or Phase 2
  Q9  must a 100 certificate name the advisory census inside it
  Q10 which volume is second after Polity

PRODUCE
  1. a verdict on the Economy architecture
  2. a date and an owner per patch
  3. a ruling on each question
  4. one paragraph defining what "ready" means for a volume

CONSTRAINT
  Do not declare a volume ready on a design alone. Economy has 4,158 designed
  rows and no evidence. A design is not a book, and the eight patch items exist
  precisely so that a design cannot be mistaken for one.
```
