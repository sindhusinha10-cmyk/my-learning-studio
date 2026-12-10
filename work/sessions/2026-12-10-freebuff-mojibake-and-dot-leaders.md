# Session record: reject legacy font headings and strip dot leaders

## 1. Who did this work

- Agent: Buffy, the coding agent in Freebuff.
- App: Freebuff Desktop, reached through the Freebuff client.
- Profile account: the Owner's local Windows account, `AkshatSinha`.
- Mail identity: none. This session did not use the mailbox.
- Git author in use: the repository default, `Akshat Kumar Sinha <shivuakshat@gmail.com>`. It is not this agent's own identity, and it was not changed.
- Workspace: `C:\Users\AkshatSinha\Documents\avd\mppsc avd`.
- Branch: `arena/deepai-master-factory`. `git pull --rebase --autostash origin arena/deepai-master-factory` reported "Already up to date".

## 2. What the Owner discussed with this agent

- The Owner said the books being built now are English, so a KrutiDev to Unicode converter is not wanted. The Owner asked for three things instead: reject or quarantine the garbled mojibake lines, strip trailing `____` dot leaders, and fail validation if any unreadable mojibake enters `toc.json` or `skeleton.json`.
- The Owner named the observed junk: `¬⁄U ÷Ê⁄UÃ ∑§Ê...`, `•¬ÁˇÊÃ Ÿ „UÙ,`, `vvz. (v) ÿÁŒ`, and titles such as `9. MISCELLANEOUS __________________` and `9.1. Gambling ________________________`.
- The Owner asked for regression tests, a rebuild of polity with a check of modern-history and economy, zero duplicate (parent, title) pairs, `pytest`, `tools/nodash.py`, a timestamped UTC entry in `architecture/ARCHITECTURE-LOG.md`, and a commit and push to `origin/arena/deepai-master-factory`.
- The Owner repeated that Step 1 `accept_toc` and Step 5 sign-off must never be accepted automatically.

## 3. What was planned

- Extend the one legibility detector in `step1/legibility.py` with the legacy Devanagari font signature. Do not convert or re-decode anything.
- Add one dot leader rule in `step1/topic_dedup.py` and call it from every place that stores or compares a title.
- Refuse an unreadable heading at admission in `toc_extractor.build_toc`, and keep the evidence as codepoints and counts without the junk text.
- Re-check the stored artifacts in `validator_guard.py`, wire that check into `service._validate_deterministic`, and measure the same rules in `ai_tester.py`.
- Rebuild polity and economy with the existing `tools/run_step1_subject.py`, which rebuilds from the books already recorded in each TOC and never accepts a gate.

## 4. What was done

- `step1/legibility.py`: added `LEGACY_FONT_CODEPOINTS` (32 codepoints of the legacy font family) and made `is_offending` read it. The rule shape is unchanged: two or more offending characters refuse a heading.
- `step1/topic_dedup.py`: added `DOT_LEADER_RE` and `strip_dot_leader`, and used them in `_clean` and `norm_title`.
- `step1/toc_extractor.py`: `_title` strips the leader first; `build_toc` refuses unreadable rows into `output['refused']` and counts them per book.
- `step1/skeleton_builder.py`, `step1/contents_parser.py`, `step1/front_matter.py`: their title cleaners call the one leader rule.
- `step1/validator_guard.py`: added `check_title_hygiene` and `title_hygiene_row`.
- `step1/service.py`: check 8b `title_hygiene` in `_validate_deterministic`, which fails the report.
- `step1/ai_tester.py`: added `measure_title_hygiene`, put it in the evidence, and added question Q09 with a positive and a negative fixture.
- `step1/tests/test_mojibake_and_dot_leaders.py`: 13 tests, all pass.
- Measured numbers, before and after, from the stored artifacts:
  - polity: 2122 rows, 148 legacy font headings, 57 leaders, 1837 nodes with 84 and 47, coverage 55/112 (49.1%) before; 1973 rows, 0 and 0, 1754 nodes with 0 and 0, 281 headings refused, coverage 108/112 (96.4%) after.
  - economy: 1412 rows, 130 leaders, 1391 nodes with 129 leaders, coverage 92/127 (72.4%) before; 1547 rows, 0 leaders, 1504 nodes with 0 leaders, 1 heading refused, coverage 92/127 (72.4%) after.
  - modern-history: 1509 rows and 1530 nodes, 0 legacy font headings and 0 leaders, before and after. It was checked, not rebuilt.
  - duplicates under the pipeline dedupe key: 0 in all three subjects. Same (parent, title) pairs across different books remain by design: polity 443, economy 112, modern-history 1.
- Commands and results:
  - `pytest "mppsc new nov/step1/tests" -q`: 448 passed, 2 skipped, 1 failed. The failure is the pre-existing `test_story_builder.py::test_real_modern_history_skeleton_builds_one_segment_per_supported_topic` part label "Further topics".
  - `python tools/nodash.py "mppsc new nov"`: "no dashes on the served surfaces", exit 0.
  - `python tools/run_step1_subject.py --subject polity`: exit 0, 41 books, 1973 rows, 1754 nodes, 0 unlegible rows, 0 unlegible nodes, coverage 96.4%, all six story and coverage gates pass.
  - `python tools/run_step1_subject.py --subject economy`: exit 0, 136 books, 1547 rows, 1504 nodes, coverage 72.4%, G-COV-1 fails against the 90% floor.
- A defect found and fixed during the work: the first leader pattern grouped a repeated run and backtracked exponentially on one long underscore run. It froze the polity rebuild for 15 minutes on the book that prints them. The pattern is now a single greedy character class, and a test feeds it 200 underscores and 120 dots.
- Owner gates afterwards: Step 1 `accept_toc` PENDING, Step 5 sign-off PENDING. Nothing was accepted.

## 5. What the Owner decided in this session

- Build English books only, so no KrutiDev converter. This is a scope decision and it was followed.
- Reject or quarantine the garbled lines, strip the leaders, and fail validation on either. This is a gate decision and it was implemented.
- The Owner did not accept any step gate in this session. No statement of approval was made.

## 6. Open items

- Economy G-COV-1 is at 72.4% (92 of 127 units) against the 90% floor. It was 72.4% before this change, so it is a coverage task, not a title task.
- The 281 refused polity headings come from one quarantined Hindi book, `1307f2201fea6637d62961de`. They are counted, not converted. An English replacement for that subject area is the only way to recover them.
- Same (parent, title) pairs across different books are kept on purpose. Merging them needs an Owner decision, because it would collapse two different chapters into one.
- The working tree still holds another lane's changes: `step0/check_toc.py`, `step0/check_toc_final.py`, `step0/server.py`, several untracked `analyze_*.py` scripts, and deleted `work/subjects/*/reports/step1/toc.json` and `skeleton.json`. None of them were staged or changed here.
