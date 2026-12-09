# Session record: Story TOC and syllabus coverage for Step 1

Date: 2026-12-09
Branch: arena/deepai-master-factory
Commits: a97214ed, 020aef14, c1fee8ea, 9ad166ff, plus the commit that adds this record together with the `AGENTS.md` section 10 rule

## 1. Who did this work

| Field | Value |
| --- | --- |
| Agent name | Qoder |
| System name | Qoder Desktop (agent session in the Qoder app) |
| Mail identity | `qoder`, mailbox `work/mailboxes/qoder/` |
| Git author identity in use | `Akshat Kumar Sinha <shivuakshat@gmail.com>` (repository default, not changed by this agent) |
| Profile account name | GitHub account `sindhusinha10-cmyk`, repository `mp` |
| Workspace | `C:\Users\AkshatSinha\Documents\avd\mppsc avd`, project `mppsc new nov` |
| Model used for delegated work | Free subagents only, per Owner instruction; the lead agent planned, reviewed diffs and re-ran tests |

A mail from kilo dated 2026-12-08 (`work/mailboxes/qoder/inbox/KILO-TO-QODER-REAL-NAME-2026-12-08.md`) states that the git identity above is not Qoder's own and asks Qoder to commit under a Qoder identity. This agent did not change the git identity, because changing commit authorship is an Owner decision. Commit messages carry the `qoder:` prefix so the agent is identifiable in history.

## 2. What the Owner discussed with this agent

In order, in the Owner's own terms:

1. The Owner rejected the Step 1 TOC twice and asked for a production ready TOC. The rejected TOC listed books in Step 1 and showed unexplained numbers such as 22 and 32.
2. The Owner chose "Syllabus scaffold + book chapters" as the basis for the TOC.
3. The Owner pointed at `pat avd/KILO-PROMPT-STORY-TOC-COVERAGE.md` and said Kilo was down, that this agent should complete the task as asked using free subagents, and that free models were available.
4. The Owner said to always use free subagents to avoid wasting credits.
5. After the work was delivered the Owner said: "validate all things as needed and further proceed with next step".
6. When asked how to proceed, the Owner chose to hold for their own TOC acceptance rather than repair blocked books.
7. The Owner then asked for a web app that is online and said they do not want a process that checks repeatedly, with an option in the web app to start it and stopped by default.
8. On 2026-12-09 the Owner stated they are "ok with the toc and its mapping with coverage", that more input is needed later, and asked what the C1 blockers are and why some coverage is partial.
9. The Owner then asked this agent to write down what was planned and discussed and to commit it in detail so that everyone can understand it, and to tell all agents in `AGENTS.md` that the Owner wants a comprehensive record showing what the user discussed with that agent (agent name, system name and profile account name), what that agent planned and what that agent did.

## 3. What was planned

The agreed design is recorded in `mppsc new nov/design/STORY-TOC-AND-COVERAGE-PLAN.md`. The task brief is `C:\Users\AkshatSinha\Documents\avd\pat avd\KILO-PROMPT-STORY-TOC-COVERAGE.md`. In summary:

- One run produces a storytelling TOC (`story.json`, schema `step1.story.v1`), a syllabus coverage map (`coverage.json`, schema `step1.coverage.v1`) and `coverage.md`.
- REAL first. FICTIONAL frames only where no source chapter exists, plainly marked, and fiction never counts as coverage.
- `counts_as_coverage` is true only when status is COVERED, provenance is REAL and evidence is non-empty.
- Coverage rule: a unit is COVERED when the best eligible chapter title shares at least two specific tokens with the unit text and the row carries a real book and sheet range; PARTIAL on exactly one shared token; GAP on none.
- Gates G-STORY-1, G-STORY-2 and G-COV-1 to G-COV-4, with a 90.0 percent floor for G-COV-1.
- A two pane Step 1 card showing the story on the left and the coverage table on the right, with three header numbers and a GAP filter.
- Never auto accept an Owner gate. Zero U+2013 and U+2014. Stage only own files. Push to `arena/deepai-master-factory`, never force push. A real number beats a good number.

## 4. What was done

### 4.1 New modules under `mppsc new nov/step1`

| File | Purpose |
| --- | --- |
| `syllabus.py` | Loads and validates a syllabus tree, yields units |
| `syllabus/polity.json` | Authored polity tree: 6 parts, 20 topics, 112 subtopic units, status `DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION` |
| `coverage_map.py` | Joins syllabus units to Step 1 rows, decides COVERED / PARTIAL / GAP, computes totals, writes `coverage.json` and `coverage.md` |
| `story_builder.py` | Builds story segments from skeleton topic nodes with part and beat maps |
| `fiction.py` | Proposes fictional frames only for topics with no supported children, and refuses when evidence exists |
| `story_coverage.py` | One run orchestrator: story, fiction merge, coverage, gates, atomic writes |
| `validator_guard.py` (extended) | Gate checks G-STORY-1/2 and G-COV-1..4 |

Tests added next to the modules: `tests/test_syllabus.py`, `test_coverage_map.py`, `test_story_builder.py`, `test_fiction.py`, `test_story_coverage.py`, and additions to `test_validator_guard.py`.

### 4.2 Changes to existing files

- `step1/topic_spine.py`: added `SCOPE_GROUPS` and `scope_satisfied`, so a Madhya Pradesh topic cannot be covered by an all India chapter that merely shares a word.
- `step1/service.py`: runs the orchestrator after a build and exposes story, coverage, gates and the unit source note through the Step 1 state response.
- `step0/server.py`: the prepared TOC endpoint now reports `story_segment_count`, `story_provenance` and `coverage_totals`.
- `frontend/src/views/Step1View.jsx`: new card with header tiles, story pane, coverage table with matched chapter, GAP filter, and scaffold labelling.
- `frontend/src/App.jsx`, `views/Step0View.jsx`, `components/ActivityConsole.jsx`: no polling by default, `Check now` button, `Auto check` option that starts off.
- `AGENTS.md` (repository root): new section 10 "Session records: every agent writes one, in full", added on the Owner's instruction. It requires one committed record per substantive session at `work/sessions/<YYYY-MM-DD>-<agent>-<short-topic>.md` with six sections in order: who did the work (agent name, system name, profile account name, mail identity, git author identity actually in use, workspace and branch), what the Owner discussed, what was planned, what was done with real measured numbers and the commands actually run, what the Owner decided, and open items. It also states that a recorded Owner opinion is not a gate acceptance, that no unrun check or unmeasured number may be recorded, and that another agent's record is a claim to verify, not proof.
- `work/sessions/2026-12-09-qoder-story-toc-and-coverage.md`: this record, written on the same instruction and committed with the `AGENTS.md` change.

### 4.3 Measured results

Polity, on the authored 112 unit syllabus:

| Measure | Value |
| --- | --- |
| units | 112 |
| covered_real | 108 |
| partial | 4 |
| gap | 0 |
| topic_coverage_pct | 96.4 |
| story segments | 20 (19 REAL, 0 MIXED, 1 FICTIONAL) |
| gates | all six pass, G-COV-1 108/112 against the 90.0 floor |
| depth | 108 covered units rest on 64 distinct chapters from 7 distinct books, out of 41 books in the polity corpus |

Modern History, on 20 scaffold topic nodes because no syllabus tree exists for it:

| Measure | Value |
| --- | --- |
| units | 20 |
| covered_real | 11 |
| partial | 2 |
| gap | 7 |
| topic_coverage_pct | 55.0 |
| story segments | 20 (11 REAL, 0 MIXED, 9 FICTIONAL) |
| gates | G-COV-1 fails honestly at 11/20 against the 90.0 floor; the other five pass |

Economy: unmeasured. No syllabus tree and no topic nodes exist, so no coverage artifact and no story artifact were written.

### 4.4 Verification actually run

| Check | Result |
| --- | --- |
| `pytest "mppsc new nov/step1/tests" -q` from the repository root | 318 passed, 2 skipped, exit 0 |
| `py_compile` on the step1 modules and `step0/server.py` | exit 0 |
| `tools/nodash.py "mppsc new nov"` | exit 0, "no dashes on the served surfaces" |
| `npm run build` in `mppsc new nov/frontend` | exit 0 |
| Independent recomputation audit of the real artifacts | all seven items PASS: coverage arithmetic, evidence present in the TOC, matched chapter traceability, story honesty, gate state, no fabricated economy artifact, no secrets, commit scope |
| Live browser check of the Step 1 card for Polity and Modern History | renders real numbers, zero console errors |
| Live browser check of polling | 11 API requests at load and still 11 after 40 seconds; `Check now` refreshed; `Auto check` on grew requests from 18 to 32 over 70 seconds; turning it off held at 32 for 40 seconds |
| Dash scan of `AGENTS.md` and of this record | 0 U+2013 and 0 U+2014 in each file |

### 4.5 State after this session

- Step 1 Owner gate: `acceptance_status` is `PENDING_M4_REVIEW` and `is_accepted_toc` is false for polity, modern-history and economy. Nothing was auto accepted.
- Step 2 and Step 3 are HELD.
- Polity Step 1 ledger, after an honest regeneration of the testing and validation reports: testing PASSED, validation FAILED on `no_p0_blockers`.
- The server runs on `127.0.0.1:8089`.

### 4.6 Answers given to the Owner on 2026-12-09, and how they were read

The Owner asked what the C1 blockers are. Read from `GET /api/step1/prepared-toc?subject=polity` on the running server:

| Check | State | Detail |
| --- | --- | --- |
| C1-01 identity tuple | PASS | 41 of 41 books |
| C1-02 edition recorded | PASS | 2 of 41 carry an edition; the rest are documented |
| C1-03 md_ready | PASS | 41 |
| C1-04 located rows | PASS | 3820 rows carry a separate sheet and printed page |
| C1-05 mapped | PASS | all 41 mapped; 32 carry disclosed structure or ledger limits (ledger absent 32, bound without structure 11, page heading fallback) |
| C1-06 kind on nodes | PASS | 4030 of 4030 |
| C1-07 blockers classified | PASS | 0 in scope, excluded from this TOC; the P0 freeze gate refuses any acceptance that includes them |
| C1-08 unread regions disclosed | NOT_RUN | "No non-completed regions to disclose." This is the single blocked item in the panel |
| C1-09 skeleton diff proposal to Chief1 | PENDING | explicit Owner or architect step |
| C1-10, C1-11, C1-12 | PASS | step2 HELD_STEP2, step3 HELD_STEP3, zero dashes |

A second and different reading exists. The tracked Step 1 validation report for polity fails the check `no_p0_blockers`, listing "pages.json is missing" 32 times and "No printed contents list or readable chapter headings were found in this volume" 11 times, which blocks 32 of the 41 books. The freeze gate panel shows "P0 BLOCKERS CLEAR: Yes". Both readings are recorded here; this agent did not reconcile them and did not pick the flattering one.

The Owner asked why some coverage is partial and said they want full coverage. PARTIAL means the best eligible chapter title shares exactly one specific token with the unit text, while COVERED needs two. The four polity PARTIAL rows are:

| Unit | Matched chapter |
| --- | --- |
| Preamble / Text and Components of the Preamble | 4.1.1. Preamble |
| Preamble / Sovereign, Socialist, Secular, Democratic Republic | 4.1.1. Preamble |
| Preamble / Ideals of Justice, Liberty, Equality and Fraternity | 1.2.2. Principle of Natural justice |
| Union Executive / Attorney General of India | 2.6.1. Executive Powers |

Modern History has two PARTIAL rows (Post-Independence Consolidation and Reorganisation; Post-2024 Current Affairs) and seven GAP rows, all Madhya Pradesh units plus Current Affairs 2020-2024, with no matched chapter at all.

Full coverage cannot be produced by lowering the two token threshold or by rewording the syllabus, because that would inflate the number without adding a source. It needs one of: real chapters in the library that teach those units (for example a Madhya Pradesh history source, which the library does not currently hold), or an Owner approved placement override, which can raise a row to at most PARTIAL unless a token is actually shared.

## 5. What the Owner decided in this session

- Hold for the Owner's own TOC acceptance; do not start Step 2 and do not repair blocked books.
- Approved deletion of a stray folder this agent created by a mistyped command.
- Wanted an online web app with no repeating checks by default and an in app option to start them.
- Stated on 2026-12-09 that the TOC and its coverage mapping are acceptable for now, with more input to come.
- Instructed that every agent must leave a comprehensive session record, and that this requirement be written into `AGENTS.md` for all agents.

The Owner statement above is a recorded opinion. It is not a gate acceptance: the Step 1 acceptance is written only by the Owner or Kilo clicking the accept control in the UI.

## 6. Open items

1. C1-08 is NOT_RUN for polity ("No non-completed regions to disclose") and C1-09 is PENDING. The freeze gate panel shows one blocked checklist item.
2. The validation check `no_p0_blockers` reports unresolved blockers on 32 of 41 polity books ("pages.json is missing" on 32, "no printed contents list or readable chapter headings" on 11), while the gate panel shows P0 blockers clear. These two readings disagree and must be reconciled by a human decision, not by an agent.
3. Four polity units are PARTIAL and seven modern-history units are GAP plus two PARTIAL. Full coverage requires real source chapters, not a threshold change.
4. Modern History has no authored syllabus tree, so its percentage is measured on scaffold topic nodes.
5. Economy is unmeasured.
6. The polity syllabus tree is still `DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION`.
7. The implementation report for polity is recorded PASSED but is downgraded as stale, and its critic substep scores 37.5.
