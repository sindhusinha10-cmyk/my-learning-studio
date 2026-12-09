# Session record: 2026-12-09, ZCode, AI tester planning and polity Step 1 downgrade

## 1. Who did this work

- Agent name: ZCode (desktop agent session). Runtime model: account:zai GLM (start plan tier).
- System or app: ZCode desktop, workspace `C:\Users\AkshatSinha\Documents\avd\mppsc avd`, git branch `arena/deepai-master-factory`.
- Profile account: Windows account `AzureAD+AkshatSinha`.
- Mail identity: none registered. `qoder`, `freebuff` and `zcode` are not in `work/coordination-v1/data/config.json`; this session sent no mailbox messages and registered no new identity.
- Git author identity in use: `Akshat Kumar Sinha`, which is the repository default, not an agent-specific identity. Commit prefixes `zcode:` are used to attribute commits; authorship was not changed.
- Three read-only Explore subagents were launched for reconnaissance. Two failed transiently with "Too many requests in progress" and were resumed once each; all three completed.

## 2. What the Owner discussed with this agent

In order, in the Owner's own terms:

1. Owner pasted the stopped Qoder desktop transcript: Qoder's legibility fix (86 unreadable headings quarantined, committed), Qoder's correction that coverage was always 108 of 112 (96.4 percent) and the screen badge was the lie, the four remaining defects, and Qoder's three pending asks (exclude the broken book, approve the downgrade, whether to push).
2. Owner: "do we have proper validation and testing step in step1? I dont think so". The prior agent measured and agreed: thorough structural validation, no semantic validation.
3. Owner's AI tester request: "i want a proper ai testing, proper ai will ask questions (i think researcher2 also prepared questions) and generate the test case positive negative , and then perform different kind of testing by himself, ai assisted testing even to check the quality created and the proper linking happened fo step 2 or not and proper coverage for all book is done or not wrt topic subtopic and how they covered hhat thing as it will be easy for us in future to create thestory, or to find out any story actual happened for polity / for history 99% actual history right / for economics there are proper story telling along with the thing happening actually, fictionl for better examples etc".
4. Owner: "lets plan this properly".
5. Owner: "continure" (after manually leaving plan mode, so the session could act).
6. Owner answered a four-question dialog: downgrade approved ("Yes, approve"), push approved ("Push now"), History 99 percent treated as "Target, report gaps", broken book question skipped (no answer given; exclusion stays pending).

## 3. What was planned

- Reconnaissance first: three read-only explorations covering (a) the AI tester plan document, its two commits and session records; (b) the Step 1 validator, legibility gate, pipeline state, coverage data model, Step 2 links and the failing tests; (c) question banks, Owner decisions in the architecture change log, mail identities and the free AI route rules.
- Owner decisions recorded through the question dialog, then two authorized actions: push the unpushed commits, and implement the approved downgrade so the record says extraction failed.
- The AI tester plan itself was to be synthesized from the exploration findings plus the Owner's three content rules and presented for approval before any tester construction.

## 4. What was done

### 4.1 Reconnaissance results (all quoted from files at inspection time)

- The plan document `work/coordination-v1/PLAN-AI-TESTER-2026-12-09.md` (commit b0796d9b) defines two halves (deterministic evidence vs AI judgement), seven test kinds and six phases; only phase 1 (inventory) is actually done, committed as `work/coordination-v1/AI-TESTING-ASSET-INVENTORY-2026-12-09.md` inside commit 6a1c43c3, while the plan text still says "Running now".
- Commit 6a1c43c3 added `mppsc new nov/step1/ai_tester.py` (420 lines, eight questions Q01 to Q08, positive and negative fixtures, thresholds HISTORY_REAL_MIN_PCT 99.0 and POLITY_STORY_REQUIRED true) and `mppsc new nov/step1/tests/test_ai_tester.py` (15 tests). Its commit message claims "15 tests, all passing" but no session record had run them; this session ran them (4.3).
- Question material confirmed: phase question sets in `architecture/kimi for webapp.md` and `architecture/rag claude for webapp.md`, index `work/researcher-2/knowledge-base/PHASE-QUESTION-INDEX.json`, self-questioning directive `prompts/researcher1/DIRECTIVE-RESTORE-SELF-QUESTIONING-ENGINE.md`, Step 0 AI validation prompt `mppsc new nov/prompts/step0-validation-prompt.md`, user stories prompt and outputs under `mppsc new nov/testing/`.
- Contradictions found: step numbering differs between AGENTS.md section 4.1 and `work/coordination-v1/AI_AGENT_PROTOCOL.md`; the inventory cites PHASE-QUESTION-*.md files that do not exist; the tracked ledger said polity step1 PASS while the December 9 plan says that run FAILED; commit 160897b8 (21:28, no agent prefix) rewrote polity step1 runtime skeleton/toc and service and is explained in no session record.
- Step 1 validator: `Step1Service.validate()` at `mppsc new nov/step1/service.py:2195`, 15 named deterministic checks, 13 checklist rows C1-01 to C1-13. Legibility rule `mppsc new nov/step1/legibility.py` (12 tests), book level NOT_USABLE applied by `tools/run_step1_subject.py:121-133` reading `work/subjects/polity/books/1307f2201fea6637d62961de/QUARANTINE.md` (book `polity/resource/JN Pandey - constitution (JN Pandey) (Z-Library).pdf`, 4,462,951 bytes, sha256 25d86f1f3c7f9723771fbe396cab1682506bbadf2281226ec2861cd1995c95d1).
- Data locations: tracked step1 reports under `work/subjects/polity/reports/step1/`, live runtime under `mppsc new nov/runtime/step1/polity/`.

### 4.2 Git repair and push (Owner approved push)

- `git fetch origin` failed: `Could not read a732bf6b2d155b66ea97e58f055f5a209a86277a`, `pack has 8 unresolved deltas`. Sixteen stale `tmp_pack_*` files (about 850 MB, Dec 7 to Dec 9) were in `.git/objects/pack`.
- `git fsck --no-dangling` found: broken link from commit 2afb3aed to missing commit a732bf6b; three missing trees; one missing blob.
- A walk of every ref found exactly one broken ref: `refs/remotes/origin/arena/74dbb66f-mp`. The current branch's commit graph walked clean.
- Repair: `git update-ref -d refs/remotes/origin/arena/74dbb66f-mp`, then `git fetch origin` (FETCH OK, the ref came back fresh from the remote plus five new remote branches), then `git fsck --no-dangling` exit 0. The tmp_pack debris was left in place; deletion needs a separate decision.
- Push state correction: the branch was `ahead 1`, not `ahead 3`. The remote already contained b0796d9b and 160897b8; only 6a1c43c3 (the AI tester evidence layer) was unpushed. Qoder's "three unpushed commits" claim was wrong. Push result: `160897b8..6a1c43c3  arena/deepai-master-factory -> arena/deepai-master-factory`.

### 4.3 Ground truth tests (run by this session, not copied from any report)

- Command: `"mppsc new nov/step0/.venv/Scripts/python.exe" -m pytest "mppsc new nov/step1/tests" -q`.
- Result: `1 failed, 388 passed, 2 skipped in 55.31s`.
- The failure is `mppsc new nov/step1/tests/test_story_builder.py:207` (`assert segment['part'].startswith('Part ')` gets "Further topics"), the known modern-history part map fallback. The 15 AI tester tests and the 12 legibility tests pass inside this run. The syllabus tests that an earlier report called failing now pass on the current tree.

### 4.4 The downgrade (Owner approved)

- Stale evidence confirmed: tracked `work/subjects/polity/reports/step1/validation.json` was generated 2026-12-09T08:49:36Z with `"ok": true` and zero refusal markers; the live runtime skeleton.json (21:07) carries 258 UNLEGIBLE_TEXT mentions. The tracked record did not reflect the legibility gate.
- `tools/pipeline_state.py`: the `record()` function already had a `confirm` parameter, but the CLI never exposed it, so a legitimate downgrade was impossible. Added `--confirm` to the record subcommand and passed it through (two small edits).
- New tool `tools/step1_validate_snapshot.py`: runs the committed validator against one subject's runtime root and writes the report JSON to an explicit path. It uses an empty store stub (`jobs = {}`, `catalog = {}`) because the full server Store drags in process state; the deterministic checks do not depend on it and the empty inventory is disclosed in the ledger note.
- Archived the stale passing report with the repo's existing convention: `git mv validation.json validation.2026-12-09-PASSED-stale.json`.
- Ran the snapshot: `ok=False checks=13`. Failing checks: Unreadable headings (242 TOC rows and 86 skeleton nodes of 8261 fail the legibility detector, books: 1307f2201fea6637d62961de); NOT_USABLE book refusal (285 TOC rows and 89 skeleton nodes, 46 of which pass character level legibility); promoted body headings (5639 titles in 21 books); artifact freshness (coverage.json carries no stamp); syllabus provenance (4 of 7 syllabus files missing exam_id, exam_date, exam_url, content_sha256). Passing: node completeness, duplicates, P0 blockers, gaps (2.4 percent), coverage nodes (97.6 percent), no forbidden dashes, duplicate titles warning.
- Recorded the verdict: `tools/pipeline_state.py record --subject polity --step step1 --verdict FAILED --evidence work/subjects/polity/reports/step1/validation.json --note "..." --confirm USER_APPROVED_RESET`. Output: `recorded polity step1 FAILED`. `pipeline_state.py show --subject polity` now reports `step1: FAILED at 2026-12-09T22:16:10Z acceptance=PENDING_M4_REVIEW`. The previous PASS is preserved in the state history per the tool's append-only design.

## 5. What the Owner decided in this session

1. Downgrade approved: the 86 unreadable headings are recorded as extraction failed (implemented above). This was an explicit choice in the question dialog.
2. Push approved and executed (see 4.2). Explicit choice in the question dialog.
3. History 99 percent actual history is a target whose gaps are measured and reported, not an automatic hard fail. Explicit choice in the question dialog. The tester must measure and report exceptions with reasons.
4. The broken book exclusion question was skipped by the Owner, so nothing was excluded. The book stays quarantined under its existing NOT_USABLE record; coverage reporting will show figures with and without that book's rows until the Owner decides.

## 6. Open items

- The AI tester plan is synthesized and presented in conversation; it needs Owner approval before any construction work starts.
- Broken book exclusion (drop a clean copy, exclude, or keep quarantine-only) is undecided by the Owner.
- Kilo's screen lane: render unreadable headings honestly, show the source book, remove the bare 0, run timestamps, browser proof (mailed to Kilo at 20:54 by the previous session; still open).
- The story builder test failure (`test_real_modern_history_skeleton_builds_one_segment_per_supported_topic`) needs the modern-history part map completed or the fallback fixed.
- The fresh validation report exposes work beyond the 86: 5639 promoted body-text headings in 21 books, missing freshness stamps, missing syllabus provenance on 4 of 7 syllabus files.
- Ledger contradictions to reconcile: `work/subjects/*/pipeline-state.json` for economy shows step2 FAIL, step3 FAIL, step4 PASS, step5 BLOCKED while step1 PASS; modern-history and polity acceptance all PENDING_M4_REVIEW.
- Unattributed commit 160897b8 (scratch scripts plus polity runtime skeleton/toc rewrite) has no session record; the pipeline_state CLI confirm gap is now closed, but a records discipline pass over recent commits is still owed.
- The stale tracked step1 reports for modern-history and economy (if any) have not been re-examined; only polity was downgraded, per the Owner's approval scope.
- The 850 MB of tmp_pack debris in `.git/objects/pack` was left untouched.
- This session has no registered mail identity; registering one is an Owner decision under the two-set operating agreement.
