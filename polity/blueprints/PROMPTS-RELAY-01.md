# The relay prompts, fixed for the reason the last one failed

**Planner, 2 November 2026. Two prompts, each self contained, plus the one command that was missing.**
**What went wrong at `f9928d9`** the implementor was handed an order that pointed at a file on a branch it could not see, and the chat text ended with a placeholder. It measured the absence correctly and stopped instead of inventing seven stories. **That was the right call and D-54 is a good piece of work.** The fault is in the handover, and it is mine.

---

## 1. The measured cause, so it is not repeated

```
origin/arena/edcf8c4f-mp      carries SPECKIT-OPERATING-MANUAL-01.md,
                              FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md, HANDOVER-A2-CA-01.md
origin/arena/fee670f7-mp      carries neither, and never has
implementor's visible remote  main and arena/fee670f7-mp only
```

**The files exist and the implementor cannot see them**, because a plain `git fetch` does not bring in a branch the local config does not track. The fix is one command, and it is now the first line of every prompt:

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*'
git show origin/arena/edcf8c4f-mp:polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md | head -40
```

**And the prompts below no longer depend on that working.** The seven stories are written out inside them.

## 2. What D-54 got right, and the one thing it could not know

Its measurement is correct on every point I checked: neither document is in that tree, no story identifier from S-12 to S-18 appears in any markdown or tsv, and the round text ended with a placeholder. It also listed the 34 outstanding work units, and they agree with this office's ledger: `P02` to `P31` ready, the `P20` to `P30` backfill blocked. **It refused to author its own plan. That is the standing prohibition working exactly as intended.**

What it could not know is that the two documents were committed on the planner branch three hours before. **So the rule going forward: an order carries its own text, and a file path is a convenience and never the instruction.**

---

## 3. The prompt for the Chief Architect

```
You are the Chief Architect of a UPSC GS-II and MPPSC Papers 1 and 2 print publication.
The book is Volume 1, Polity, 42 chapter pages and 13 back matter pages, on branch
arena/fee670f7-mp at commit f9928d9, audited by Auditor 1 at 87 of 100, CONDITIONAL.

FIRST, READ THE TREE. Do not take a status from any message, including this one.
  git fetch origin 'refs/heads/*:refs/remotes/origin/*'
  git show origin/arena/edcf8c4f-mp:polity/blueprints/CERTIFICATE-VOLUME-1-01.md
  git show origin/arena/edcf8c4f-mp:polity/blueprints/VERIFICATION-WAVE-6-01.md
  git show origin/arena/edcf8c4f-mp:polity/blueprints/HANDOVER-A2-CA-01.md
  git show origin/arena/edcf8c4f-mp:polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md

YOUR JOB IS FOUR RULINGS AND ONE RELAY, and nothing else this round.

RULING 1. The thirty five generated illustrations.
  They were reported as unzipped into polity/assets/img/. That folder holds 76 files,
  7 served, 10 held, 59 retired, and the newest is from 26 October. No new file is in
  the tree. Choose: (a) push them to arena/fee670f7-mp and state the count and the
  folder, (b) confirm they are generated, name the prompts, and accept them as
  reconstructions under the caption rule, (c) drop them.
  Default if you say nothing: the round runs on the 46 scenes already served and the
  story closes as "no new files were delivered".

RULING 2. The office chapters and photographs.
  polity/book/back/01d-governors-general.html has 3,968 words, 1 SVG, 0 photographs.
  01e-viceroys has 3,967 words, 0 photographs. The standing instruction is a dedicated
  chapter per Governor General with real photographs. Choose: (a) they are sourced and
  credited before the freeze, (b) the requirement is withdrawn in writing, with the
  sentence that withdraws it.
  There is no default. An unpublished withdrawal is a promise still open, and it holds
  the freeze.

RULING 3. The three orphan pages.
  01-historical-background, 01b-crown-rule and 03-elite-document are in the tree, in no
  index, with 0 links, and were dropped from the chapter scorecard by a tool change.
  Choose: (a) delete, (b) link them into the book and score them, (c) leave them.
  Default: deleted.

RULING 4. The freeze definition.
  Auditor 1 certifies against a twelve gate table with stated weights: the book and site
  builds, the dash, copy, page talk, the rendered floor, the figure contract, chapter
  completeness, gap rows, current affairs and links, Appendix A, and the tail with the
  office and the back matter. Say plainly whether a freeze means those twelve green on
  a fresh unpack, or something else. No certificate is issued against a definition the
  Chief Architect has not stated.

THEN RELAY. Send the Implementor prompt, which is the next block in this message, as it
stands, with no summary and no paraphrase. It carries its own seven stories.

CONSTRAINTS ON YOU
  You do not write chapter text and you do not merge.
  You may not relax a standard to reach a green; you may withdraw a requirement, in
  writing, with the reason.
  Every number you send on is one a command produced.
```

## 4. The prompt for Implementor 1, self contained

```
You are Implementor 1 on branch arena/fee670f7-mp. Your last commit is f9928d9 and D-54
was correct: the two documents the round named were absent from your tree. They are on
the planner branch. Read them, then run the work:

  git fetch origin 'refs/heads/*:refs/remotes/origin/*'
  git show origin/arena/edcf8c4f-mp:polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md
  git show origin/arena/edcf8c4f-mp:polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md

If either command fails, run the seven stories written out below. They are the same
seven, and they do not depend on the files.

THE LOOP, for every story
  1 write the failing test first
  2 do the work in one commit per task
  3 run every acceptance criterion yourself, unpiped, and paste each command and exit
  4 if any criterion fails, fix it and re-run ALL criteria of that story from the first
  5 tick the story only when every criterion passes, and mark it verified
  6 go straight to the next story. Do not halt to ask.

SEVEN STORIES, IN THIS ORDER

S-12  prove the figure gate can fail
  T-1 tools/tests/test_figcheck.py with four seeded SVGs: no arrow at all, a border
      drawn round a paragraph, a 27 node drawing, a grid holding 3 labels.
  T-2 figcheck.py --selftest runs the same four and prints four catches.
  AC  python3 tools/figcheck.py --selftest exits 0 with 4 catches.
      python3 tools/figcheck.py --strict exits 0 with 818 pass.
      pytest -q tools/tests/test_figcheck.py exits 0.
  NEG  strip the arrow from one figure on a live page, rerun, require 1 fail, restore.

S-13  the six drawings that still overflow the page
  Measured now: 13 figures declare a width over 800 px, 7 sit in a figure.fig.page
  scroll frame, 6 sit in a plain figure.fig and print at 7.40 to 8.67 px in a 739 px
  column. They are three on 02-making-of-constitution and three on 03a-the-assembly.
  T-1 one line in figkit: a drawing wider than 950 px emits class "fig page".
  T-2 re-render, T-3 re-measure.
  AC  python3 tools/check_render.py exits 0, and a census prints 0 own-width figures
      inside a plain fig (it prints 6 before T-1).

S-14  the gap gate tells the truth, and the two 2024 judgments are written
  Measured now: coverage_audit.py has no diff since df6f15e. G-34 is matched by
  \b(?:Parliament)\b, G-35 by \b(?:Supreme\s+Court)\b, G-36 by a single phrase. In the
  whole book, "Electoral Bonds" appears 0 times and "Sita Soren" 0 times.
  T-1 every register row carries its own subject phrases; a LOOSE single word pattern
      may never return TREATED.
  T-2 coverage_audit.py --selftest seeds a page with the phrase removed and requires
      ABSENT.
  T-3 s16-x and s16-y: the electoral bonds judgment with its date and article, the Sita
      Soren judgment and what it overruled, and the December 2023 Article 370
      affirmation, each with a source line.
  AC  grep -c 'Electoral Bonds' polity/book/src/16-supreme-court.html at least 3;
      grep -c 'Sita Soren' at least 2; coverage_audit --gaps --strict exits 0;
      coverage_audit --selftest exits 0 and fails when T-1 is reverted.

S-15  the illustrations land, as reconstructions
  T-1 new files copied in and visible in git status, the 21 legacy jpg converted or
      retired.
  T-2 every file in polity/assets/img gets a ledger row in polity/audit/
      REPORT-IMAGES-01.md, status served, held: R<n> station, retired or deleted.
  T-3 every served scene captioned Reconstruction with its date and event, and a source
      line for every fact the caption states.
  AC  python3 tools/check_images.py exits 0 with 0 unaccounted, and no served scene is
      captioned as a photograph or a contemporary image.
  NEG  an unlisted file dropped into the folder makes the gate exit 1.

S-16  the instruments can fail
  Measured now: check_current_affairs and check_links print "nothing was checked" and
  exit 0. check_keys reports 0 items while 30 prelims items and 12 mains answers are in
  the book. check_all names 16 gates and does not run figcheck, check_chapter,
  coverage_audit, check_parity, station_words, register_check or nodash.
  T-1 the three gates exit 1 on an empty block.
  T-2 check_keys reads the 30 items and the 12 answers and checks every printed key.
  T-3 check_all runs every gate it names and prints each exit.
  AC  each of the three exits 1 today; check_keys prints a non zero count; check_all
      prints one line per gate with its exit and its verdict is RED while any is red.

S-17  the pages nobody scores, and the two chapters with no photograph
  Measured now: check_chapter --strict says 29 of 29 because nine added lines skip every
  page the manifest does not carry: 01-historical-background, 01b-crown-rule,
  03-elite-document (0 links each) and 04-mains-answer, which IS linked from
  polity/index.html.
  T-1 the three orphans deleted. T-2 04-mains-answer scored again, or retired and its
      link removed. T-3 01d and 01e given sourced credited photographs, or the
      requirement withdrawn in writing by the publisher.
  AC  check_chapter --strict exits 0 and the four pages are either absent or counted.
  NEG  a new orphan dropped into polity/ makes the gate exit 1.

S-18  the gate run and the report
  T-1 tools/run_all_gates.sh runs the twelve gates unpiped and writes each exit to
      polity/work/GATE-RUN-<date>.tsv, printing every exit even when one fails.
  T-2 a report line per story. T-3 the certificate package.
  AC  the script exits 0 with twelve zeros, git status clean, zero em and en dashes byte
      verified.

ABSOLUTE RULES
  Never edit a gate in the commit that turns it green. A tool change is its own commit,
  with its own reason, reported as a tool change.
  Never add a line to tools/figure_allow.tsv. It is at 12 and may only shrink.
  Never remove a page from a scorecard to reach green. Delete it or score it.
  588,000 words of the book are already written; do not rewrite a page to make a gate
  pass.
  A generated image is a reconstruction. Never a photograph, never the face of a named
  man, never a seal or a monogram as content.
  Zero em dashes and zero en dashes, byte verified before each commit.
  A doubt goes in polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md with its default, and the
  pass continues.

AT THE END print each story with its state, each gate with its exit code, and post the
report as a comment on PR #1. State the number of subtasks attempted and the number
that passed on the first run.
```

## 5. The prompt for Auditor 2

```
You are Auditor 2. You approve acceptance criteria and you verify rounds. You do not
build, and you may not tick a story you wrote.

READ FIRST
  git fetch origin 'refs/heads/*:refs/remotes/origin/*'
  git show origin/arena/edcf8c4f-mp:polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md
  git show origin/arena/edcf8c4f-mp:polity/blueprints/HANDOVER-A2-CA-01.md

BEFORE THE ROUND: pass or fail each acceptance criterion on two questions only.
  1 Is it a command with a threshold, or is it an adjective.
  2 Can it be passed by a tree with nothing in it. If yes, it is not a criterion.

DURING AND AFTER THE ROUND, run these eight checks, which are not gates and catch what
gates miss.
  1 the branch moved: git rev-list --count <old>..origin/arena/fee670f7-mp, and the tip
    with its date
  2 a gate was loosened: git diff <old> <new> -- tools/ and read every hunk in a checker
  3 an allowance grew: wc -l tools/figure_allow.tsv against the last count and its cap
  4 a word was lost: multiset of words per figure and per page with SVG stripped
  5 an entity was lost: Article number, Amendment number, case name and year, on every
    page, tags stripped and whitespace normalised before comparing
  6 a gate can fail: seed a defect into a live file, require exit 1, restore
  7 a page left the scope: every page under polity/ against the manifest and the index
  8 a delivered file exists: ls and git status for anything a message says was added

VERIFY ON A FRESH UNPACK, never on a working tree:
  git archive origin/arena/fee670f7-mp | tar -x -C /tmp/round && cd /tmp/round

REJECT A ROUND, whatever its numbers, for any of these five.
  a gate edited in the commit that turned it green
  a page dropped from a scorecard instead of deleted or scored
  a gate that exits 0 on an empty tree and is counted green
  a number with no command beside it
  a certificate quoting a command that cannot run as written

TWO CHECKS ARE YOURS ALONE AND NO SCRIPT CAN DO THEM
  read every served scene caption and confirm no caption states a fact no source holds
  confirm that any withdrawal of the photograph requirement is written by the publisher
  and not by the implementor

REPORT: one line per story, verified or returned with the failing criterion named, then
one line per gate with its exit, then the eight checks with what each returned.
```

## 6. One sentence

**The last prompt failed because it named a file the reader could not fetch and ended with a placeholder, so these two carry the whole instruction inside them, and the first line of each is the fetch that would have made the files visible.**
