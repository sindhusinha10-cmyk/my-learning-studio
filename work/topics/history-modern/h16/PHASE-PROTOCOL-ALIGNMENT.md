# H16 phase-protocol alignment

Checks H16 against the two architecture documents the owner holds: architecture/kimi for webapp.md
(Parts 1 to 5) and architecture/rag claude for webapp.md (Parts 1 to 3). Written by the outgoing
CTO so the incoming architect does not rebuild the process from guesswork.

## 1. Two corrections to the brief itself

**The count is 21 stops, not 16.** Kimi Part A says so in its own words: Track A (A1, A2, A3) plus
P0 to P16 plus the gates P1.5, P2.5, P7.5 and P10.5. The sixteen numbered phases leave out the
four half-phase gates and the parallel knowledge-base track, which are precisely the stops that
catch what H16 has been catching by hand.

**The Claude architecture is incomplete.** architecture/rag claude for webapp.md ends inside
Part 3 of 4. Part 4 was never delivered to the repo. Kimi's Part 5 covers the same execution
layer, so nothing is blocked, but do not assume the Claude document is whole.

## 2. The engine H16 never ran

Both documents put five question flows at the centre. H16 produced artifacts without them.

| Flow | What it requires | State in H16 |
|---|---|---|
| G, goal questions | Every phase opens by writing 3 to 8 verifiable goal statements with a goal_id and a verification method, before any work | NOT RUN. No goal ids exist anywhere in h16. |
| S, self-inquiry | Free, unlimited, logged questioning including adversarial and learner-simulation angles | NOT RUN as records. Authors wrote prose; no question log survives. |
| C, confusion protocol | On any conflict: at least two options, own recommendation, a free peer consult, then a logged choice with reason | VIOLATED. The CTO ruled D1 to D4 unilaterally. D2 was later superseded, which is exactly the case the flow exists to prevent. |
| T, phase tests | Auditors ask deliberately different, falsifying questions, each with one observation that would prove the claim wrong | PARTIAL. Independent reviews ran on free lanes, which is the right independence, but no record carries a falsification field, and P3, P5, P8, P9, P11, P13 and P16 never ran a gate at all. |
| B, betterment sweep | Every gate runs a standing improvement list; each accepted improvement names learner benefit, evidence and test; capped at about three sweeps | NOT RUN. The eleven banked polish residuals are an unrun B sweep. |

## 3. The three status axes are blended

The architecture requires artifact (draft, consolidated, validated, approved, assembled, released),
claim (verified, pending, conflicted, stale, removed-with-reason) and test (PASS, FAIL, NOT RUN,
BLOCKED) to be tracked separately and never blended.

H16 has been saying "S1 is ACCEPTED", which merges all three. The correct statement today is:
artifact draft, claims partly verified and partly pending, tests PASS on two lanes for S1 and S2
and NOT RUN for everything else. Split the language before the next report.

## 4. The single biggest structural gap: Track A does not exist

Kimi Part 5.1 defines the claim record as the atomic unit of a knowledge base. There is no
knowledge base here. There is no ledger/ directory, no context-ledger.yaml, and no claim-level
store anywhere in the repository.

work/topics/history-modern/h16/audits/H16-CLAIM-EVIDENCE-TABLE.md holds 231 rows, but they are
rows in four station tables, not claims with stable ids and status. Consequences, stated plainly:

1. Gate F3, knowledge-base completeness, cannot be run, because there is nothing to run it against.
2. The promise that no fact was missed is currently unprovable for H16.
3. Gate F2, full re-verification of every pivotal claim, has no claim list to walk.
4. Cross-station duplication, the S3 and S4 overlap on Plassey, cannot be detected mechanically.

This is the first thing to build. Everything else is cheap by comparison.

## 5. Roles were collapsed

The matrix separates R1 (schemas, ledger, continuity), R2 (research, drafts, visual specs), A1
(source and chronology), A2 (misconception, pedagogy, falsification, betterment) and A3 (schemas,
ids, SVG validity, accessibility, print).

H16 ran with one model family authoring and reviewing, and with the controller also acting as
schema keeper, technical auditor and arbiter. There was no A2 at all. That absence explains the
pattern of defects: every surviving S2 defect across four review rounds was a hand-counted number,
which is exactly what an A2 net and a printed derivation catch.

## 6. Return routes were not implemented

The architecture routes a P10 source failure back to P1.5, not to the author. H16 sent every
finding straight back to the author as a repair, which works but loses the information that the
source layer, not the prose, was at fault. Adopt the route table as written.

## 7. Two things the architecture already answers, which H16 treated as open questions

1. **Where the chapter lives.** P13 binds the artifact to the distribution path book/src/*.html.
   So the canonical chapter stays in history/book/src/ and the webapp resolves that path. The
   mount is not a free design choice.
2. **What P14 requires.** Rendering in the Next.js app, no 404s, same-origin, and a green
   npm run build. A dev server that renders is not P14. Run the production build.

## 8. Tooling that already exists and was not used

tools/nodash.py exists and is executable. The zero dash rule is a codified P13 lint, not a manual
check. Run it in CI style over every station rather than re-deriving the check each time.

## 9. Remediation order, cheapest first

1. Split the three status axes in every status report and in the registry.
2. Build Track A: a claim-level KB for H16 seeded from the 231 existing rows, with stable ids,
   status and locators. This unblocks F2 and F3 and makes duplication detectable.
3. Write the goal statements (Flow G) for the six stations. Retrospective goals are acceptable and
   better than none, but mark them retrospective.
4. Convert the prose decision record into the ledger schema. Seed it with the eleven standing
   rulings and the five Chief 2 rulings, with supersedes links, so ruling D2 keeps its history.
5. Run a real B sweep over S1 and S2 and close or decline the eleven banked residuals with a named
   learner benefit and test.
6. Run the unrun gates in order: P3, P5, P7 for S5 and S6, then P7.5, P8, P9, P10-B, P10.5, P11,
   P13, P12 full, P14, P15, P16, then gate F with its seven sweeps.
7. Only then report a release state, and never render NOT RUN as PASS.

## 10. What is genuinely good and should not be rebuilt

The independent review lanes are real and they work. S1 and S2 each passed a source lane and a
teaching lane, with repairs verified by hash and by re-derived counts. The hedge assertions in the
station map survived mechanical testing against the PDFs. The claim evidence table, once given ids,
becomes the seed of Track A. Keep all of it.
