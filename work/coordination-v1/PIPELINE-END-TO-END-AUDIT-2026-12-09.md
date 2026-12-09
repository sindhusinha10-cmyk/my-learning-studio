# Specification: one per-subject view of Steps 1 to 5, and an honest audit of what it can show

Date: 2026-12-09
Written by: freebuff (agent Buffy, Freebuff Desktop), Lane C of
`work/coordination-v1/KILO-OPENCODE-EXECUTION-PLAN-2026-12-09.md`
Branch: `arena/deepai-master-factory`
Status: specification plus measured audit. No screen was built and no gate was accepted.

The Owner's words this answers: "we have to see how the things are going from last to end of pipeline
steps so keep it in mind".

Every number below was measured in this session on this machine, with the commands named next to it.
Where a thing could not be measured it is written as NOT_MEASURED or NOT_RUN, not as a zero.

## 1. What exists, per step, and where its bytes land

The pipeline is one subject at a time. Each step reads the previous step's artifact and writes its own
into `mppsc new nov/runtime/`, which is gitignored, so the bytes live only on the machine that ran the
step.

| Step | Entry point | Artifact it writes | Check that decides it |
| --- | --- | --- | --- |
| 1 | `step1/story_coverage.py` run, screen at `frontend/src/views/Step1View.jsx` | `runtime/step1/<slug>/toc.json`, `skeleton.json`, `story.json`, `coverage.json`, `coverage.md` | `step1/validator_guard.py:460` runs G-STORY-1, G-STORY-2, G-COV-1 to G-COV-4 |
| 2a | `step2/link_stage.py:203` | `runtime/step2/<slug>/link.json` | `step1_gate` at `step2/link_stage.py:81` raises `LinkGateError` when the TOC is not accepted |
| 2 | `step2/service.py:196` build, `:1223` book checks, `:1383` subject checks | `runtime/step2/books/<id>/our_data.json`, `runtime/step2/subject/<slug>/our_data.json` | C2-01 to C2-12 at `step2/service.py:124`, book checks at `:1239` to `:1340`, subject checks at `step0/subject_reports.py:588` to `:682` |
| 3 | `step3/writer.py:1371` | `runtime/step3/subjects/<slug>/chapters/*.html` plus `critique.json` | checkers at `step3/checkers/run_all.py:46`, results in `runtime/step3/checker_results.json` |
| 4 | `step4/assemble.py:291`, `step4/pdf_proof.py:190` | `runtime/step4/book.html`, `runtime/step4/book_proof.pdf` | 12 checks at `step4/assemble.py:154` to `:254` |
| 5 | `step5/acceptance_gate.py:689` | `runtime/step5/verdict.json` | defect codes at `step5/acceptance_gate.py:643` to `:728`, Owner signature read at `:739` and after |

`tools/mirror_reports.py` copies a step report from `runtime/` into the tracked
`work/subjects/<slug>/reports/stepN/<kind>.json`. That copy is the only part of a verdict that a second
machine can read.

## 2. Measured: which verdicts survive a fresh checkout

Command: `for s in polity modern-history economy; do ... wc -c work/subjects/$s/reports/stepN/kind.json; done`

Result on 2026-12-09, byte counts of the tracked copies:

| Subject | step1 validation | step2 validation | step3 validation | step4 validation | step5 validation |
| --- | --- | --- | --- | --- | --- |
| polity | 8535 bytes | 2 bytes | 2 bytes | 2 bytes | 2 bytes |
| modern-history | 16161 bytes | 2 bytes | 2 bytes | 2 bytes | 2 bytes |
| economy | 2094 bytes | 2 bytes | 2 bytes | 2 bytes | 2 bytes |

A 2 byte file holds `{}`. So for all three subjects, Steps 2 to 5 have no verifiable report in the
repository, and only Step 1 has one.

Scope of that table, corrected after a cross check: it counts the `validation` report of each step
only. Modern-history also has one real Step 2 report,
`work/subjects/modern-history/reports/step2/implementation.json`, 1281 bytes, `status` `PASSED`,
"26 of 27 books built (1 encrypted source excluded by design)", dated 2026-12-07. So the honest
sentence is narrower than the table reads on its own: Steps 3 to 5 have no readable report for any
subject, and Step 2 has one readable report, for modern-history only.

The durable ledger `work/subjects/<slug>/pipeline-state.json` still records economy Step 2 to Step 5
with evidence paths inside `mppsc new nov/runtime/reports/subjects/economy/...`, for example
`work/subjects/economy/pipeline-state.json:44` and `:101`. Those paths are gitignored. A reader on
another host or in a new session sees a verdict and cannot open its evidence.

Verdicts that therefore cannot be verified outside this machine today:

1. economy Step 2 FAIL at 83.0 percent of claims placed (5649 of 6810) against a 90.0 percent bar.
2. economy Step 3 FAIL, 6 of 12 checkers failing on a 16 chapter sample.
3. economy Step 4 PASS (book.html 10693384 bytes, proof PDF 30368358 bytes).
4. economy Step 5 BLOCKED on `prior_steps_passed` and `owner_signoff`.
5. the same four steps for polity and modern-history, which carry no ledger entries at all beyond
   Step 1.

NOT_RUN in this session: opening any of those runtime evidence files. They are on disk, but reading
them would only prove the numbers again on this machine, which is not the question.

## 3. Measured: where a step does not require an accepted Step 1 TOC

Only Step 2 fails closed. The gap is real and visible in the repository:

1. Step 2a: `step2/link_stage.py:81` refuses with `HELD: Step 1 TOC is not accepted`. Proved live
   this session: the command printed `HELD: Step 1 TOC is not accepted (status PENDING_M4_REVIEW)`,
   exit code 2, and wrote no `runtime/step2/polity/link.json`.
2. Step 2 service: `step2/service.py:244` `check_gate` and `:571` raise `GateError('STEP1_NOT_ACCEPTED')`.
3. Step 3 over HTTP: `step0/server.py:3981` to `:3985` requires only that the Step 2 register file
   exists, then writes chapters. It never reads `acceptance_status`.
4. Step 4: `step4/assemble.py` has no Step 1 acceptance read; its 12 checks are page shape checks.
5. Step 5: `step5/acceptance_gate.py:703` loops over `SUBJECT_STEPS` and calls `sr.gate_state`, which
   reads report status, not TOC acceptance. Polity proves the shape: its ledger row
   `work/subjects/polity/pipeline-state.json:93` holds `"verdict": "PASS"` together with
   `"acceptance": "PENDING_M4_REVIEW"`.

So a subject with an unaccepted TOC can reach chapters and a print proof today. For polity and
modern-history that is reachable because nothing upstream stops the Step 3 route; for economy it was
already done on 2026-12-08 and the ledger says so.

The smallest single check that closes it: one function `step1_gate(root, slug)` in Step 1, called at
the top of `step0/server.py` in the Step 3 handler, at the top of `step4/assemble.py`, and inside
`step5/acceptance_gate.evaluate_subject`, that reads
`runtime/step1/<slug>/state.json` and refuses unless `acceptance_status == 'ACCEPTED_M4'` and
`is_accepted_toc is True`. Step 2a already carries exactly that logic in `step2/link_stage.py:81` to
`:89`, so the code should be moved, not copied twice. This is Lane A or Owner work. I did not write it.

## 4. Measured: the Step 1 coverage numbers, and how sound each link is

Command: sample every n-th COVERED row per subject, open the cited sheets in
`mppsc new nov/book_md/<book_id>.md`, read the text, and judge whether the cited pages discuss the
subtopic. 15 rows per subject. The full excerpts are in
`work/coordination-v1/data/COVERAGE-SPOT-AUDIT-2026-12-09.md`, with the book id, chapter title,
sheet range, missing unit words and 600 characters of the cited page for every row; the row ids are
below.

| Subject | COVERED rows | sampled | cited pages genuinely discuss the subtopic | discuss it partly | do not discuss it | pages not readable |
| --- | --- | --- | --- | --- | --- | --- |
| polity | 108 of 112 | 15 | 8 | 1 | 6 | 0 |
| modern-history | 104 of 128 | 15 | 4 | 2 | 7 | 2 |
| economy | 108 of 127 | 15 | 3 | 8 | 4 | 0 |

Row ids by outcome:

- polity discuss: t-2-s5, t-6-s3, t-9-s2, t-10-s4, t-13-s2, t-14-s3, t-15-s4, t-19-s2. Partly:
  t-18-s1. Do not: t-1-s1, t-4-s1, t-5-s2, t-7-s5, t-11-s6, t-16-s6.
- modern-history discuss: t-2-s2, t-9-s4, t-11-s6, t-15-s2. Partly: t-8-s4, t-17-s3. Do not:
  t-1-s1, t-3-s2, t-5-s3, t-10-s5, t-12-s6, t-14-s1, t-16-s2. Not readable: t-4-s3 and t-7-s3, both
  because book `7fe31002d6daa656812c03fc` has no markdown on this host.
- economy discuss: t-1-s1, t-3-s3, t-5-s1. Partly: t-6-s4, t-8-s1, t-11-s3, t-12-s5, t-16-s1,
  t-19-s1, t-21-s5, t-23-s2. Do not: t-2-s2, t-14-s5, t-17-s5, t-20-s3.

This is 15 rows per subject, not a rate for the whole subject. It says the COVERED word does not mean
"the chapter teaches this subtopic". It never did: COVERED means the chapter title shares two specific
words with the unit and a real sheet range stands behind it.

Three causes are visible and all are measured, not guessed:

1. Locator precision, corrected after a cross check. My first reading was wrong and I keep the
   measurement with the correction. The first number printed on a cited sheet equals the cited sheet
   minus one in 107 of 108 polity COVERED rows. I first called that a locator defect. It is not one:
   that number is the book's printed page label, `sheet_start` is the PDF sheet index, and `AGENTS.md`
   section 1 says never to calculate one from the other. `step1/contents_parser.py` stores
   `printed_label` on every row for exactly this reason. Row `t-1-s1` holds `sheet_start` 224 and
   `printed_label` 223, and the footer on physical sheet 224 reads 223: one page, two names.
   A smaller effect remains after the correction. I searched the normalized chapter title on the
   cited sheet, one sheet before and two sheets after it, for every COVERED row. This is token
   overlap, so it shows where a heading probably sits, not an exact heading match. Result: polity 72
   of 108 on the cited sheet, 26 on the next sheet, 8 on the previous sheet, 2 two sheets later.
   Economy 91 of 108 on the cited sheet, 9 one early, 8 with no heading in the neighbourhood.
   Modern-history 73 of 104 on the cited sheet, 7 one early, 5 one late, 1 two late, 5 with no heading
   near, 13 unreadable because that book has no markdown here. So roughly a quarter of polity rows
   point one sheet late. That is imprecision from computed offsets, not the main defect below.
2. Many sampled economy rows land on a contents page or a scanned page with no text: t-2-s2 reads
   `[No extractable text - scanned/image page; OCR unavailable in this environment]`, and t-6-s4,
   t-12-s5, t-17-s5 land on chapter contents lists.

3. The larger defect, which the page label confusion hid: no TOC row carries a parent or section
   path, and most locators are computed from the contents list, never observed at a body heading.
   - Field check: the rows in `runtime/step1/polity/toc.json` carry `book_id`, `id`, `level`,
     `location_method`, `location_score`, `printed_label`, `sheet_end`, `sheet_start`, `source`,
     `source_comment`, `status`, `title`, `whole_book`. There is no section or parent field on any of
     the 4231 rows. The same holds for modern-history (2667 rows) and economy (3254 rows).
   - Method check: polity `location_method` counts are `contents_offset` 3820, `markdown_heading`
     316, `contents_block_and_body_heading` 56, `unlocated` 24, `full_volume_binding` 11,
     `body_text_match` 4. `contents_parser.py` in `locate_entries` computes `contents_offset` as the
     printed page plus the median offset of its unit, so about 90 percent of polity locators are an
     estimate from the contents list, not a heading seen on that page.
   - Consequence 1, a wrong chapter. Numbered headings repeat across books. Row
     `toc-2c940c5896ea3d5b` is titled `7.1. Historical background` at sheet 224 of book
     `1ac7b5ef63d41cf38914f195`, and all six units `t-1-s1` to `t-1-s6` (Regulating Act, Government of
     India Acts, Cabinet Mission, Objectives Resolution, committees, enactment) are credited to it.
     On that sheet the heading sits under `7. All India Judicial Service (AIJS)` (lines 11994 to 11995
     of `book_md/1ac7b5ef63d41cf38914f195.md`), and the page text is about courts, recruitment of
     judges and arbitration. So six constitutional history subtopics cite a passage about the
     judiciary. The same shape repeats on Fundamental Rights: all six `t-4-s*` subtopics point at
     `3.8. Fundamental Rights` at sheet 19 of book `393955fe70ad39bd73997f30`, and sheet 19 of that
     book is Separation of Powers text.
   - Consequence 2, reuse. Polity's 108 COVERED units point at only 64 different TOC rows across 7
     books. Economy's 108 point at 65 rows, and one row serves 10 units. Modern-history's 104 point at
     72 rows. A row that serves 6 or 10 subtopics cannot be teaching each of them.
   Neither consequence inflates the coverage percentage, because the link audit can only lower a
   number; polity still measures 96.4 percent with these links in place. The repair is to give every
   TOC row its section path and to prefer an observed body heading over a computed offset. It
   rebuilds all three coverage artifacts, so it needs the Owner's word, and nobody started it.

## 5. The view that exists today, and what it hides

1. `GET /api/pipeline/gates` at `step0/server.py:2141` and `/api/pipeline/reports` at `:2157`, built by
   `step0/subject_pipeline.py:571` and `:529`.
2. `HomeView.jsx:23` lists all six steps for every subject, from that endpoint.
3. `StepGateBar.jsx:93` puts three report badges and, in Step 3, six pillar scores at the top of
   Step 0, 1, 2, 3 and 4 screens. `Step5View.jsx` does not import it.
4. `tools/pipeline_state.py` is a command line tool only. The HTTP ledger reads
   `subject_reports.read_report` instead (`step0/subject_pipeline.py:490`).

What that view hides:

1. A 2 byte `{}` report prints as a status, not as "no evidence in the repository". A reader cannot
   tell "this step failed" from "this step has no verifiable record".
2. Step 1 acceptance is not a column. Polity reads as a passing Step 1 while its TOC is unaccepted.
3. Link quality per subtopic is not shown anywhere above Step 1: the API already returns it under
   `coverage_map.rows[].link` and `coverage_map.totals`, and no view reads it.
4. The subject level story/coverage gate result (`story_coverage_gates`) is returned by
   `/api/step1/state` and is read by no file in `frontend/src`.
5. `sample` evidence paths under `runtime/` are shown as if a reader could open them.

## 6. Specification: one screen, one subject, Steps 1 to 5

One page. One subject. Five rows, one per step. No other page repeats this.

For each step row, these fields, in this order:

1. Step name in plain words: "Contents list", "Passage links", "Facts and passages", "Chapters",
   "Book and print proof", "Release".
2. Verdict, in plain words plus one sentence: "Passed on 2026-12-08", "Failed: 83 of 100 claims could
   not be placed on a topic, the bar is 90", "Blocked: waits for the Owner signature".
3. Evidence state, one of three honest words: `READABLE HERE` (the tracked report exists and was hashed
   this session), `ON THIS MACHINE ONLY` (the evidence path is under `runtime/`), `NO EVIDENCE`
   (no report at all). This field is the one that today's screens do not have. It must be computed from
   a byte count and a file existence test, never from a verdict string.
4. Acceptance state for Step 1 only: "You have not accepted this contents list yet. Step 2 waits for
   you." with the id `PENDING_M4_REVIEW` behind the technical toggle.
5. The one Owner action for that step, or "nothing for you".
6. Raw ids, check names and paths behind "Show technical checks", using
   `frontend/src/lib/checkPlainEnglish.js`.

Below the five rows, one block per subject: "Why coverage is 96.4 percent but only 8 of 15 sampled
subtopics were really in the cited pages" with the sampled tally and the three causes from section 4,
and the sentence "15 rows sampled per subject, not a rate for the whole subject".

Rules the screen must follow:

1. A step never borrows another subject's verdict. If a subject has no report, the row says
   `NO EVIDENCE`.
2. A `{}` report is `NO EVIDENCE`, not a pass and not a fail.
3. An acceptance is never computed. It is read from `runtime/step1/<slug>/state.json` and shown as it
   is, even when every check passes.
4. No raw enum and no internal path is printed outside the technical toggle.

## 7. The smallest set of changes to close the gap

1. `step0/subject_pipeline.py`: add `evidence_state` and `evidence_reason` to each step row, computed
   from the tracked report file size and the `pipeline-state.json` evidence path prefix. This is the
   one change that makes a foreign checkout honest.
2. `step0/subject_pipeline.py`: add `toc_accepted` and `toc_acceptance_status` per subject, read from
   `runtime/step1/<slug>/state.json`.
3. One view, as specified in section 6. It needs no new Python beyond items 1 and 2.
4. `Step5View.jsx`: import `StepGateBar.jsx`, the one screen that has no header today.
5. Step 1 acceptance check in Steps 3, 4 and 5, as specified in section 3. Owner or Lane A decision.

Items 1 and 2 are Python. I did not write them: `step0/**` is not Lane C territory. They are the
smallest change that turns "the tests say it passed" into "here is the evidence, or here is the absence
of it".

## 8. What this document must not be read as

1. Not a pass for any step. No gate was accepted, and `accept_toc` was not touched.
2. Not a rate for the whole subject. Section 4 is 15 rows per subject.
3. Not a claim that the pipeline is broken. Every artifact in section 1 was read in code, and the
   Step 2a refusal was seen live.
4. Not a claim that the economy book is wrong. Its Step 4 numbers are unverifiable here, which is a
   statement about the repository, not about the book.

## 9. Open items for the Owner

1. Do Steps 3, 4 and 5 refuse to run while the Step 1 TOC is unaccepted, or not? Today they do not.
2. Does a subject with a 2 byte report count as "not run", and may the ledger keep a verdict for it?
3. Does the section path and observed heading repair in section 4.3 come before any further coverage
   claim, and who owns it?
4. Does the one page imprecision in section 4.1 need a separate repair, or does the section path fix
   remove it?
