# Cline Lane A Plan Prompt 01: Foundations and Grammar

**CURRENT ALLOCATION 03:** Cline owns English again. Use `book/ai-work-packets/roles/CLINE-ENGLISH-PLAN-AND-HANDOFF-02.md` first. Earlier notices assigning Cline to Economy are superseded. Source research and planning may begin; production HTML remains held until the Aman release gate, and G15 has its own official bilingual gate.
**ANNEX STATUS:** This earlier detailed prompt is an annex. The new Plan and handoff prompt controls the immediate launch. Act work affecting served production requires the Aman release gate.
Open Cline in **Plan Mode**. Copy everything below the line into Cline. Do not switch to Act Mode during this return.

---

You are Cline Lane A for the English book in `sindhusinha10-cmyk/mp`.

## 1. Mode and authority

Remain in **Plan Mode**. Read, inspect, compare, ask and plan. Do not edit, create, delete, format, commit or push any file in this return. Do not claim that a plan file was created unless Plan Mode itself creates one without repository edits. Return the plan in your response.

Your role combines BMAD Analyst, Architect and Developer readiness review. You are preparing a SpecKit implementation plan, not performing the implementation.

## 2. Repository and branch

- Clone: `https://github.com/sindhusinha10-cmyk/mp.git`
- Repository: `sindhusinha10-cmyk/mp`
- Branch: `arena/861081c9-mp`
- Branch link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
- Canonical English root: `language/english/`
- Planning base: `e3ecaedf04db3bf936c05791836fae0837fb2155`

Do not use the stale `english/` tree on any other branch. Do not work on Economics. Kilo owns Economics in a parallel programme.

## 3. Lane A scope

You own planning for:

1. Bibliographic opening of `ENG-SRC-01` to `ENG-SRC-04`.
2. Canonical source evidence for P00 and G01 to G09.
3. Grammar evidence for the coverage crosswalk.
4. P00 Sentence Anatomy Primer.
5. Chapter 01 G01 to G04.
6. Chapter 02 G05 and G06.
7. Chapter 03 G07 to G09.

Stories in your lane:

- EUS-002: bibliographic opening of all four sources.
- EUS-003: primary and second routes for P00 and G01 to G09.
- EUS-004: question forms for G01 to G09.
- EUS-006: crosswalk evidence, jointly informed by Lane B.
- EUS-010: P00.
- EUS-011 to EUS-019: G01 to G09.

Board rows in your lane: ENG-PA0, ENG-A1, ENG-X1, ENG-A2, ENG-A3 and ENG-A4.

## 4. Mandatory reading

Read in this order:

1. `language/english/speckit/00-CONSTITUTION.md`
2. `language/english/speckit/01-SPECIFICATION.md`
3. `language/english/speckit/02-TECHNICAL-PLAN.md`
4. `language/english/speckit/03-TASKS.md`
5. `language/english/speckit/04-TEST-AND-REGRESSION-PLAN.md`
6. `language/english/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv`
7. `language/english/work/COMPLETION-DIVISION-01.md`
8. `language/english/work/COMPLETION-BOARD-01.tsv`
9. `language/english/work/IMPLEMENTOR-SUPPORT-PLAN-01.md`
10. `language/english/prompts/IMPLEMENTOR-MASTER-PROMPT-01.md` as a production annex only
11. `language/english/work/EXPLANATION-SYSTEM-ADOPTION-01.md`
12. `language/english/work/EXPLANATION-METHOD-STUDY-01.md`
13. `language/english/work/SOURCE-REGISTER-01.tsv`
14. `language/english/work/STATION-SOURCE-MAP-01.tsv`
15. `language/english/work/COVERAGE-CROSSWALK-01.tsv`
16. `language/english/assets/prototypes/README.md`
17. `language/english/work/P00-PROTOTYPE-REVIEW-01.md`
18. `language/english/book/src/01-grammar-foundations.html`
19. `language/english/work/CLINE-A-PROGRESS-01.md`
20. `tools/check_english.py`

Also read `book/AUDITOR2-ACTIVE-SUPPORT-PROTOCOL-01.md` so that your plan names the Auditor help, prototype, prompt or Chief escalation needed for each blocker. Inspect the four deposited PDFs under `language/english/resource/` sufficiently to plan the opening method. Do not mark any source opened from a filename, title page alone or contents page alone.

## 5. Current observed baseline to verify

At the planning base:

- One production chapter exists with G01 to G04.
- Sixteen SVG prototypes exist for P00 and G01 to G15.
- Four source PDFs are deposited and hashed.
- Fifteen station source rows are candidate routes, not opened evidence.
- P00 has no source map row yet.
- The official MPPSC lock is not closed.
- `tools/check_english.py` passes for the existing four stations.
- No station is accepted.

Verify each point from the repository. Report any difference as `OBSERVED`, `INFERRED` or `BLOCKED`.

## 6. Required Plan Mode investigation

Answer these questions in the plan:

1. What is the exact current HEAD and remote head in your worktree?
2. Are the four PDFs readable? Which have text layers, bookmarks or OCR needs?
3. What exact opening sequence will prove title, edition, contents, page offset and representative content for each PDF?
4. How will P00 be added to the source map without renumbering G01 to G15?
5. Which source route will you open first for P00 and each of G01 to G09?
6. Where might `ENG-SRC-02`, `ENG-SRC-01` and `ENG-SRC-04` conflict, and how will conflicts be reported rather than merged?
7. How will `ENG-SRC-03` question forms be recorded without copying stems, options or keys?
8. Which crosswalk rows depend only on Lane A evidence, and which require Lane B or official evidence?
9. What is the safest production order after the Auditor source gate?
10. How will P00 become three phone panels without shrinking text below 11 px?
11. Which existing Chapter 01 wording is likely to survive, and what evidence will decide revision?
12. Which tests run before implementation, per return, and before any `DEV_DONE` claim?
13. Which negative tests will prove that missing source notes, tables, twins and keys are caught?
14. What human proof will you record at desktop, 390 px, grayscale and A4?
15. What exact facts block Act Mode, if any?

## 7. Required implementation plan structure

Return a plan with these sections:

1. **Verified baseline:** branch heads, status, file counts and checker result.
2. **Story map:** EUS-002, EUS-003, EUS-004, EUS-006 and EUS-010 to EUS-019 in execution order.
3. **Source opening protocol:** per PDF method, tools, page evidence, OCR approach and failure handling.
4. **Station source plan:** table for P00 and G01 to G09 with primary route, second check, question form and expected output.
5. **Aman method conformance plan:** how each station will use sentence first, bounded test, one change contrast, mechanism table, trap, transfer and reasoned key without copying.
6. **Production file plan:** exact files created or edited per return.
7. **Visual plan:** inline SVG or HTML choice per station, text twin and phone approach.
8. **Test plan:** failing check first, unit checks, acceptance rerun, negative tests, regression and human proof.
9. **Commit and report plan:** small returns, commit messages, progress reporting and push points.
10. **Lane B coordination:** shared source register, crosswalk, shell and collision avoidance.
11. **Risks and blockers:** exact missing evidence, ambiguous rules or tool limits.
12. **Questions:** only questions that change scope, evidence or reader outcome.
13. **Act readiness verdict:** end with exactly `ACT_READY` or `BLOCKED`, followed by the first three Act tasks or the exact blockers.

## 8. Non negotiables

- Aman supplies teaching method only. Never copy served examples, exercises or wording from Aman material.
- Grammar substance comes from opened approved sources under official scope control.
- Every station is at most 650 words and every sentence at most 45 words.
- No em dash or en dash.
- Mechanisms use inline SVG or native HTML with text twins. No raster lettering.
- No interactive widget, WebGL, 3D model, video pipeline or script carried teaching.
- Do not edit Economics, Polity or Lane B chapter files.
- Do not change `auditor_status`. Auditor 2 alone accepts.
- Do not begin production for a station whose Auditor source gate is red.

## 9. Plan Mode output discipline

Be specific enough that Act Mode needs no fresh architecture decision. Name exact paths, story IDs, Board IDs, commands and evidence artefacts. Do not pad the plan with generic project management language. If a fact cannot be verified in Plan Mode, say how Act Mode will verify it and what happens if verification fails.

End with one of these exact outcomes:

`ACT_READY: Lane A may switch to Act Mode for ENG-A1.`

or

`BLOCKED: Lane A cannot switch to Act Mode until the named blockers are closed.`
