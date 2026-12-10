# Session record: Modern History Step 1 testing/validation report repair plus TOC, coverage and mapping review

## 1. Who did this work

- Agent: the interactive coding agent in the Trae IDE (TraeCode), one chat session.
- System or app: Trae IDE. The runtime reports model `DeepSeek-V4.1-Flash`.
- Profile account name: not stated in this session and not read from the host.
- Mail identity: none used. This session sent no mailbox message, no ACK and no
  claim, and it did not run a waiter.
- Git author identity in use: `Akshat Kumar Sinha <shivuakshat@gmail.com>`. This
  is the repository default identity, not an identity of the agent. It was not
  changed.
- Workspace: `C:\Users\AkshatSinha\Documents\avd\learning-studio`.
- Branch: `arena/deepai-master-factory`, already checked out when the work
  started. No branch was created, switched or pushed.

## 2. What the Owner discussed with this agent

The Owner gave one instruction in the first message:

> modern history testing validation report is very less fix the bugs and also see
> the quality of toc and topic coverage and there proper mapping

Read plainly, the Owner asked for three things:

1. The Modern History testing and validation report is too thin ("very less").
   Make it substantial and correct.
2. Fix the bugs that the testing and validation reports expose.
3. Judge the quality of the table of contents, the topic coverage and how the
   topics map to the syllabus.

The Owner did not state a new standing rule in this session. The repository
rules that already applied were followed: zero U+2013 and U+2014 in authored
text, never accept `Step 1 accept_toc` or `Step 5 sign-off`, no `C:\tmp\`
script droppers, no port-8089 polling, no invented results.

## 3. What was planned

- Find why the tracked report looked thin before changing anything. The tracked
  tree is `work/subjects/<slug>/reports/stepN/`; the live canonical tree is
  `paper new nov/runtime/reports/subjects/<slug>/stepN/`. A tracked report can be
  a stale copy of an older run.
- Read the live Step 1 artifacts (`toc.json`, `skeleton.json`, `coverage.json`)
  to learn the true current state instead of trusting either report.
- Fix the writer that produces the reports, then regenerate, then confirm the two
  trees agree. Do not paste a PASS label onto a stale file.
- Judge TOC, coverage and mapping from the measured artifact fields, and report
  disagreements between readings rather than picking the flattering one.
- Never accept a gate. KNOWN ONGOING: `Step 1 accept_toc` stays
  `PENDING_M4_REVIEW` by instruction.

## 4. What was done

### 4.1 Root cause found

The tracked `work/subjects/modern-history/reports/step1/testing.json` was a stale
copy of a run from `2026-12-07T22:18:14Z` on another host root
(`F:\Code by Akshat\mppsc\mppsc new nov`). It carried only 5 test files and two
entries whose body was `{"error": "timeout"}`. That is the "very less" report the
Owner saw. The live canonical runtime report of the same date was already
`PASSED` with 14 test files, so the thin tracked copy was a stale mirror, not a
live test failure.

Two real bugs caused and kept the stale copy:

1. `paper new nov/tools/mirror_reports.py` read its source from a directory that
   does not exist in this checkout. The source was `REPO / "mppsc new nov" /
   "runtime" / "reports" / "subjects"`. The real directory is `paper new nov`.
   Because the source never resolved, the mirror could not refresh the tracked
   tree and the old `2026-12-07` copy stayed in place.
2. `paper new nov/step0/subject_reports.py`, in `run_testing`, for `step ==
   "step1"` read the UNSCOPED shared root `runtime/step1/{state,toc,skeleton}.json`
   instead of the per subject directory `runtime/step1/<slug>/`. For a subject
   scoped report that hashed one subject's `toc` and `skeleton` against the state
   of a different subject.

### 4.2 Code changes

- `paper new nov/tools/mirror_reports.py`: `SRC = REPO / "mppsc new nov" /
  "runtime" / "reports" / "subjects"` became `SRC = REPO / "paper new nov" /
  "runtime" / "reports" / "subjects"`.
- `paper new nov/step0/subject_reports.py`: the `run_testing` `step1` branch now
  reads `base = Path(root) / "runtime" / "step1"`, then `own_dir = base / slug`
  and `step1_dir = own_dir if own_dir.is_dir() else base`, so the per subject
  directory wins when it exists and the shared root is only a fallback. This is
  the same rule `load_toc` (`_toc_books_for`) already applied.
- `paper new nov/step0/subject_reports.py`: docstring and CLI help strings that
  said `"mppsc new nov"` were corrected to `"paper new nov"`.

### 4.3 Regeneration and mirror

- Regenerated the canonical reports by calling `Step1Service.validate()` and
  `Step1Service.test()` with `paper new nov`, `paper new nov/step0` and
  `paper new nov/step1` on `sys.path` (the `step1` entry is required because
  `story_coverage_state()` does `import story_coverage`), then `subject_reports.
  write_report(NOV, "step1", "validation"|"testing", "modern-history", report)`.
  Printed result: `VALIDATION PASSED checks 14` and `TESTING PASSED tests 14`.
- Ran `py -3.14 "paper new nov/tools/mirror_reports.py" modern-history`, which
  printed `mirrored 10 report files into work/subjects/`.
- The mirror also touched out of scope step0 and step2 tracked reports and the
  `implementation.json`. Those were reverted with `git checkout --` so only the
  step1 testing and validation refresh remained. A temporary validation snapshot
  written to `work/state/.tmp-mh-validation-fresh.json` was deleted.

### 4.4 Measured results

Tracked reports after the repair:

- `work/subjects/modern-history/reports/step1/testing.json`: `status=PASSED`,
  `ok=true`, `generated_at=2026-12-10T18:48:51Z`, report id
  `20261210T184851Z_step1_testing_d5f6dceb`, file size about 23831 bytes, 14 test
  files all `ok=true`: test_toc_extractor (23 passed), test_front_matter (9),
  test_skeleton_builder (13), test_service (6), test_toc_handoff (4),
  test_ai_tester (15), test_ai_question_registry (8), test_ai_judge (4),
  test_coverage_completeness (7), test_step2_link_integrity (12),
  test_story_readiness (8), test_topic_dedup (8), test_heading_recovery (39
  passed, 2 skipped), test_validator_guard (19).
- `work/subjects/modern-history/reports/step1/validation.json`: `status=PASSED`,
  `ok=true`, `generated_at=2026-12-10T18:47:45Z`, report id
  `20261210T184745Z_step1_validation_8fb9bae2`, file size about 17739 bytes, 14
  checks all true (toc_nodes_complete, skeleton_nodes_complete,
  duplicate_node_ids, p0_blockers, gap_coverage, coverage_map, forbidden_dashes,
  unreadable_headings, title_hygiene, not_usable_book_rows, promoted_body_headings,
  artifact_freshness, syllabus_provenance, duplicate_titles as a warn), plus a 13
  item C1 checklist and 2 limitation notes.

Live artifact numbers read this session (read only):

- `toc.json`: schema `step1.toc.v1`, `generated_at=2026-12-10T10:54:58.850921Z`,
  26 books, 4123 sheets, 1668 rows. Dedupe: 2383 input rows merged to 1668 output
  rows, 715 rows merged across 684 groups. Refused books: 0. Status counts:
  COVERED 1164, UNCONFIRMED_LOCATOR 276, AMBIGUOUS_HEADING 215, GAP 13. Level
  counts: level 3 = 1226, level 1 = 411, level 2 = 31. location_method:
  observed_body_heading 744, body_text_match 541, ambiguous_body_heading 212,
  contents_block_and_body_heading 132, unlocated 31, full_volume_binding 8. TOC
  gaps list length 26: 13 BLOCKER (whole volumes bound as one region with no
  readable chapter heading) and 13 GAP (headings with no concrete page range).
- `skeleton.json`: schema `step1.skeleton.v1`, same `generated_at`, 1599 nodes,
  `acceptance_status=PENDING_M4_REVIEW`, `is_accepted_toc=false`,
  `holds=["HELD_STEP2","HELD_STEP3"]`. Coverage: nodes_total 1599, nodes_covered
  1562, nodes_gap 37, source_maps 1804, sheets_mapped 3601, pages_total 4123,
  sheets coverage 3601/4123.
- `coverage.json`: 128 syllabus units. Totals: covered_real 93, partial 23,
  gap 12, `topic_coverage_pct=72.7`, fiction_segments 5, segments 23,
  link_locator_missing 12, text_checked_units 116, word_complete_units 15,
  word_absent_units 0. Row status: COVERED 93, PARTIAL 23, GAP 12. Row link
  locator: PRESENT 116, MISSING 12. Row text verdict: FULL 15, PARTLY 101,
  NONE 12. Syllabus: file `step1/syllabus/modern-history.json`, status
  `DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION`, exam_id `mppsc-2026`, exam_date
  `2026-01-05`, content_sha256 `d07818...c4086c`.

### 4.5 Assessment the Owner asked for

Quality of the TOC:

- Strengths. All 1668 rows carry an id and a title, and all 1599 skeleton nodes
  carry id, title and level. 0 unreadable headings and 0 legacy font signatures
  in 3267 stored headings. 0 rows or nodes come from a quarantined (NOT_USABLE)
  book. 0 forbidden dashes. Identity tuples exist for 26 of 26 books, and edition
  evidence is recorded for 4 of 26 with a documented inspection result for the
  rest. Dedupe is active: 715 of 2383 raw rows were merged, which is why 1668
  unique rows remain.
- Weaknesses. The tree is top heavy. Level 3 holds 1226 of 1599 nodes (about 77
  percent) while level 2 holds only 31. A 1599 node tree with 31 mid level nodes
  is close to flat: most leaves hang directly off a part. 491 of 1668 rows (about
  29 percent) are not cleanly located: 276 UNCONFIRMED_LOCATOR plus 215
  AMBIGUOUS_HEADING. 31 rows have no locator at all. 26 TOC gaps remain: 13
  volumes are bound as a single region because no chapter heading survived, and
  13 printed headings carry no concrete page range (for example a Governor
  General list and two NCERT selective reading rows). Some page heading fallback
  titles read as page furniture ("summary" 29 times, "rajesh nayak" 6,
  "evaluation" 5). Those are disclosed as a declared fallback, not hidden, but a
  better page heading filter is open work.

Quality of topic coverage and mapping:

- Skeleton coverage is high: 1562 of 1599 nodes (97.7 percent) map to at least
  one source region, 37 nodes (2.3 percent) are honest gaps. Sheet coverage is
  3601 of 4123 (87.3 percent).
- Syllabus mapping is the weaker number: 93 of 128 units are COVERED (72.7
  percent), 23 are PARTIAL, 12 are GAP. The 12 gaps are exactly two MPPSC state
  specific topics, each split into six subtopics: t-21 "Madhya Pradesh in the
  Freedom Struggle" (t-21-s1..s6) and t-22 "Formation, Reorganisation and
  Cultural Heritage of Madhya Pradesh" (t-22-s1..s6). Every one of the 12 carries
  `link.locator = MISSING`. These are required by the MPPSC syllabus but the
  modern history corpus holds no Madhya Pradesh regional book, so the gap is a
  real source gap in the corpus, not a pipeline defect.
- Even where a locator is present, text depth is mixed: only 15 of 116 located
  units reach a FULL text verdict; 101 are PARTLY (some unit words are missing
  from the matched region). A PARTIAL unit such as t-1-s1 matches 2 shared tokens
  and 66.7 percent of the unit words, and is missing "arrival", "ocean" and
  "trade". This is the honest shape of the mapping and is disclosed per row.
- Mapping is proper in the sense that matters for the pipeline: the syllabus is
  the spine, each unit records its own evidence locators, and the gaps are
  disclosed rather than relabelled. The two MP specific topics are the single
  clear coverage decision the Owner has to make.

Disagreement recorded, not hidden: the tracked validation report read
`checked_at=2026-12-10T17:27:09Z` (PASSED) while the canonical runtime validation
read `2026-12-10T14:36:57Z` (FAILED, 1509 TOC / 1530 skeleton). The live
artifacts stamp `2026-12-10T10:54:58.850921Z` with 1668 TOC / 1599 skeleton,
which matches the tracked PASSED reading, so the older canonical FAILED reading
was itself stale. Both trees now agree on PASSED after regeneration.

### 4.6 Commands actually run, with their results

- `git status --short`: before the repair the four modified files were the two
  code files and the two step1 reports; four unrelated pre-existing untracked
  files were already present.
- `py -3.14 -c "<inline probe of toc.json, skeleton.json, coverage.json>"`:
  printed the numbers recorded in 4.4.
- `py -3.14 tools/step1_validate_snapshot.py --subject modern-history --out
  work/state/.tmp-mh-validation-fresh.json`: `state=PASS subject=modern-history
  ok=True checks=14`.
- `py -3.14 -c "<inline regenerate validate and test, then write_report>"`:
  `VALIDATION PASSED checks 14`, `TESTING PASSED tests 14`.
- `py -3.14 "paper new nov/tools/mirror_reports.py" modern-history`: `mirrored 10
  report files into work/subjects/`.
- `git config user.name`, `git config user.email`: `Akshat Kumar Sinha`,
  `shivuakshat@gmail.com`.

Owner gates afterwards: `Step 1 accept_toc` is still `PENDING_M4_REVIEW` for
modern-history. `Step 5 sign-off` was not touched. No gate was accepted.
`HELD_STEP2` and `HELD_STEP3` are still set.

## 5. What the Owner decided in this session

The Owner gave the one instruction quoted in section 2 and no further decision in
this session. No statement in this record is an Owner gate acceptance. The
instruction that the report is "very less" and the bugs should be fixed is a work
request, not a gate acceptance.

## 6. Open items

- `Step 1 accept_toc` for modern-history is still `PENDING_M4_REVIEW`. Steps 2 and
  3 stay `HELD`. Only the Owner can accept.
- The 12 syllabus GAP units (t-21-s1..s6, t-22-s1..s6) need an Owner decision:
  add a Madhya Pradesh regional history source book, accept the gap, or re-scope
  the modern-history syllabus tree.
- 491 of 1668 TOC rows are not cleanly located (276 UNCONFIRMED_LOCATOR, 215
  AMBIGUOUS_HEADING) and 31 rows are unlocated. Improving locator confirmation is
  open work and would raise the confidence of the mapping.
- The page heading fallback titles that read as page furniture need a better
  filter.
- The runtime artifacts are gitignored. A fresh clone must rebuild them before
  the reports can be regenerated; the committed evidence is the tracked per
  subject reports.
- The unrelated pre-existing untracked files in the working tree
  (`analyze_skel.py`, `debug_e2e_checker.py`, `freebuff-account-switch.ps1`,
  `freebuff-account-switch.ps1.md`, `webapp/AGENTS.md`, and four `work/*_now.json`
  or `*_before.json` snapshots) were left untouched.
