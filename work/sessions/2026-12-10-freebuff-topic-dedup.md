# Session record: duplicate Step 1 topics and subtopics

## 1. Who did this work

- Agent: Freebuff, running in Freebuff Desktop.
- Git identity in use: the repository default, `Akshat Kumar Sinha <shivuakshat@gmail.com>`. This is not the agent's own identity and it was not changed.
- Workspace: `C:\Users\AkshatSinha\Documents\avd\mppsc avd`, branch `arena/deepai-master-factory`.
- Mail identity: not registered in this session. Work went directly into the repository.

## 2. What the Owner discussed with this agent

- Owner sent "Mytest", which named no file, test or folder in this project. The agent searched and found nothing.
- Owner then sent a ready prompt to fix the duplicate TOC topics and subtopics in Polity: inspect commit `f4d19fa5`, find why the duplicates remain, normalize topics and subtopics and merge them into one canonical entry per (subject, parent topic, normalized title) with every locator kept, rebuild Polity Step 1 and check the other two subjects, add a regression test for zero duplicate pairs, run pytest and nodash, append an entry to `architecture/ARCHITECTURE-LOG.md`, never accept a gate, commit and push to `origin/arena/deepai-master-factory`.
- An earlier response was stopped by the Owner during the first `git pull` attempt. Local state was inspected before any further step.

## 3. What was planned

- One shared merge rule in `mppsc new nov/step1/topic_dedup.py`, called by the TOC builder and the skeleton builder, so a rebuild cannot re-emit copies.
- A repair tool `tools/dedupe_toc.py` for artifacts already on disk.
- A regression test that reads the Polity artifacts and asserts zero duplicate (topic, subtopic) pairs.
- Keep the pinned rule `test_same_title_in_two_books_stays_separate`: the same title in two different books is two chapters with two different page ranges.

## 4. What was done

- Diagnosis: `f4d19fa5` changed only `runtime/step1/*/toc.json` and `skeleton.json` and added no code, so the next rebuild returned the duplicates. It merged on title alone, which the pinned two-book test forbids.
- Added `step1/topic_dedup.py`: `norm_title`, `row_key`, `dedupe_rows`, `dedupe_nodes`. Titles compare after case, whitespace, punctuation and leading numbering are removed. A number followed by a preposition keeps its place, so "Chapter 1 of Modern One" and "Chapter 2 of Modern One" stay two chapters. Rows keep every merged book and sheet range in `sources`; nodes union their `source_map` and children of a merged copy move to the canonical node.
- Wired into `toc_extractor.build_toc` (counts recorded in the `dedupe` field of the artifact) and `skeleton_builder.build_skeleton`. `coverage_map.normalise_toc_rows` now matches each stored locator separately.
- Added `tests/test_topic_dedup.py` (7 tests, including the artifact regression test) and `tools/dedupe_toc.py`.
- Measured:
  - Polity rebuild (`tools/run_step1_subject.py --subject polity`, exit 0): TOC 4231 rows to 2122, skeleton 1837 nodes, coverage 108/112 units (96.4 percent), all four coverage gates pass.
  - Repair tool on the other two subjects: Modern History TOC 1525 to 1509, skeleton 1530 nodes; Economy TOC 1455 to 1412, skeleton 1391 nodes.
  - `pytest "mppsc new nov/step1/tests"`: 435 passed, 2 skipped, 1 failed. The failure is `test_story_builder.py::test_real_modern_history_skeleton_builds_one_segment_per_supported_topic` (a part label reads "Further topics"); it also fails on the committed tree without this work, checked by stashing the changes.
  - `python tools/nodash.py "mppsc new nov"`: no dashes on the served surfaces.
- Gate state: nothing accepted. `accept_toc` stays `PENDING_M4_REVIEW`; no verdict was reset.

## 5. What the Owner decided in this session

- The Owner asked for the merge to key on (subject, parent topic, normalized title). No statement of approval of the result was given, and no gate was accepted.

## 6. Open items

- A top level chapter title that appears in several books is still one entry per book (15 `Introduction` rows in Polity). Merging those contradicts the pinned two-book rule, so it needs an Owner decision.
- One pre-existing test failure in `test_story_builder` is reported, not fixed.
- The Owner's first message, "Mytest", named nothing that exists in this project and remains unexplained.
