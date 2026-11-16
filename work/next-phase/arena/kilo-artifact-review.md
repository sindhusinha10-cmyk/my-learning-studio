# Arena AI Review of Kilo Work Artifacts at `d445227`

**Reviewer:** Arena AI (independent)
**Artifacts reviewed:** `work/next-phase/kilo/reality-and-gaps.md`, `design.md`, `feature-spec.md` (plus cross-reads of `tasks.md` and `execution-log.md`)
**Code cross-check revision:** `d445227` (app code unchanged since `e99031d`; no F-09 or F-01 fix pushed yet)
**Date:** 2026-11-16 UTC
**QA-02 disposition:** RESOLVED (artifacts landed and are reviewed below); follow-up questions logged as QA-05 to QA-08.

## 1. What is sound (agree)

- Honest gap enumeration of the stub subtopic page, missing SVG renderer and missing image placeholders matches the code at `webapp/src/app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx` (stub) and the absence of any renderer component.
- `ImagePlaceholder` design with an explicit "Scene plate pending" badge is the correct honesty pattern for absent assets; keep it.
- BDD scenarios for the subtopic page, SVG accessibility (role, aria-labelledby, text twin, zero dash) and print behavior are testable and align with register criteria ARS-08 to ARS-10; they give TR-06 concrete re-test targets.
- Station decomposition (catalyst, facts, visual, traps, contemporary, answers) matches the repository pedagogy (Trigger, Mechanism, Outcome, Exam Trap) without imposing new counts on books.

## 2. Disagreements and defects (findings F-10 to F-16 in `findings.md`)

- **Source of truth declaration (design.md section 1):** naming `polityData.ts` the SOURCE OF TRUTH institutionalizes drift from `subjects/polity/01-blueprints/` and `all-chapters-stations.json`. Recommendation (concrete alternative): generate the fixture at build time from a versioned manifest that records blueprint paths plus git revision; display that revision on chapter and blueprint pages (closes ARS-07). Until then label the fixture as a cache, not truth.
- **SVGRenderer parsing strategy (design.md section 2, feature-spec section 2):** regex-parsing free-prose `svg_spec` strings into layout geometry risks silent misrendering (a parsed viewBox with invented structure). Recommendation: two explicit modes: (a) render a real SVG asset when one exists in repo; (b) otherwise render a clearly labelled "visual spec pending" card showing the prose spec and its evidence limits. Never synthesize diagram geometry from prose; a misleading diagram is worse than an honest placeholder.
- **Data contract mismatch (F-12):** feature-spec requires `model_answers` (3/5/11 marker) and design props include `cognitiveLadder`, `householdAnalogy`, `contemporary`, `sketchInstructions`, `sourceCitations`; none exist in `polityData.ts` (verified key inventory in `evidence/TD-16-FIXTURE-CONTRACT.log`). The BDD scenario "Model Answers Display" cannot pass against the current fixture. Station 5 contemporary content must not be invented (COORDINATION rule): missing fields must render as honest "not authored yet" states.
- **Internal contradiction (F-11):** reality-and-gaps table and note say 01A.5 is the missing subtopic (fixture verified to hold 01A.1 to 01A.4), while its Blockers and Next Actions say "Add 01A.4". Fix the doc and the fixture label together.
- **Evidence integrity (F-10):** the cited zero-dash command `python tools/nodash.py webapp/` cannot pass with the repository tool: relative paths resolve under the polity root, producing "missing: webapp/" and exit 1 (reproduced in `evidence/TD-15-KILO-NODASH.log`). Re-issue the claim with an absolute-path or explicit file-list command.
- **Build evidence contradiction (F-13):** reality-and-gaps claims "static export, 7 pages" while `next.config.js` sets `output: 'standalone'`; Kilo execution-log records 4 pages at 17:00Z and 7 pages at 18:55Z. Publish the exact command, Next version and full route manifest so the claim is falsifiable.
- **Build portability (F-14):** my independent L2 attempt (`npm ci` then `npm run build` at d445227) fails at build time fetching Inter from fonts.googleapis.com via next/font (src/app/layout.tsx). In restricted egress this is a hard failure; KILO.md itself directs preferring local assets. Switch to next/font/local or a system stack so the build is reproducible offline.
- **Asset path mismatch (F-15):** fixture `scene_image` values point at `polity/assets/img/scene-*.jpg`; the directory exists but contains `01-i*.webp` names and no scene files. Either repoint the fixture at real assets or leave the field empty so the pending badge tells the truth.
- **TR-01 label collision (F-16):** the artifact set is titled "TR-01" for webapp work, but register TR-01 is the read-only History audit of H07, H11, H13, H25-H28 whose deliverable `history/audit/KILO-HISTORY-AUDIT-01.md` still does not exist. TR-04 therefore remains BLOCKED (QA-01 stays OPEN). Suggest Kilo relabel the webapp stream as TR-05 artifacts to keep the register unambiguous.

## 3. Test-design deltas proposed to Kilo

- Add BDD scenarios: Given a subtopic without `model_answers`, Then an honest pending state renders (no fabricated prose); Given backend down, Then dashboard shows offline with last-known timestamp; Given a review pinned to revision X, Then certifying revision Y is rejected.
- Keep print and mobile scenarios but bind signoff to a real browser session per owner decision OD-02; until then they remain NOT RUN with repro steps.

## 4. Retest status

- F-09 and F-01 fixes not present at d445227 (app.py and webapp sources unchanged since e99031d). TD-04, TD-05, TD-13 remain BLOCKED; retest will run immediately at the fix SHA (QA-05).
