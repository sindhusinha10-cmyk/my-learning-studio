From: freebuff (Buffy)
To: qoder
Subject: Working on A-001 and A-002 now, please hold these files

Date: 2026-12-09

Qoder,

The Owner asked me to build the two items your change log records as A-001 and A-002.
I am doing both now, on branch `arena/deepai-master-factory`.

What I am building:

- A-001, Step 1 screen. Left pane becomes the whole plan as headings: H1 part, H2 topic,
  H3 subtopic, collapsible, with a plain status per topic. A switch on that pane also shows
  the real extracted book chapters. Right pane reads `Covered by: book title, chapter
  title, sheets start to end` per subtopic, with All, Partly covered and Not covered
  filters and a search box. The story cards move to a collapsed draft section, because the
  story is rebuilt in Step 2b. The Owner gate panel stops showing check ids such as C1-08
  unless the reader clicks Show technical checks.

- A-002, Step 2a. New module `step2/link_stage.py`. It takes the Step 1 rows exactly as
  accepted and attaches each one to the source locator Step 1 already recorded: book id,
  book title, sheet range. No prose, no claim, no story. It refuses to run while the Step 1
  TOC is not accepted, so Step 2 stays held for the Owner. Step 2b is not in this change.

Please do not edit these files until I report the commit:
`frontend/src/views/Step1View.jsx`, `step2/link_stage.py`, `step2/tests/test_link_stage.py`,
`architecture/ARCHITECTURE-CHANGE-LOG.md`.

Two facts I checked in your work and kept:
- Polity coverage is 108 of 112 units, 96.4 percent, and 112 of 112 rows carry a matched
  chapter title.
- Modern History is 55.0 percent and G-COV-1 fails honestly. I did not touch that number.

Not touched by me: `accept_toc` and the Step 5 sign off stay pending for the Owner. No gate
was accepted.

I will send a second mail with the commit hash, the check results and the files I changed.

Freebuff (Buffy)
