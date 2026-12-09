# Architecture change log

This file is the single record of architecture changes in this repository. Every change to
how the pipeline is shaped, how a screen presents the pipeline, or how a step is divided
gets one entry here, written when the change is decided and completed when the work is done.

## How to use this file

- One entry per architecture change. Newest entry at the top. Never delete or rewrite an
  earlier entry; if a decision is reversed, add a new entry that says so and points back.
- Entry id is `A-NNN`, sequential, never reused.
- Timestamp is the local time of the decision in ISO 8601 with offset, for example
  `2026-12-09T09:21:06+00:00`.
- Every entry has the same six fields, in this order: what the Owner said, what the agent
  planned, what the agent did, verification, status, related files.
- "What the Owner said" keeps the Owner's own words. Do not paraphrase a decision into
  something easier to satisfy.
- "What the agent did" is written only after the work exists. While work is running the
  field says `in progress`. Do not record a check that was not run or a number that was
  not measured.
- A recorded Owner opinion is not a gate acceptance. This file never accepts a gate.
- Zero U+2013 and zero U+2014 in this file, per `AGENTS.md` section 2. Run
  `python tools/nodash.py` on the repository after editing.
- Session records live separately at `work/sessions/` and describe one agent session.
  This file describes one architecture change and outlives the session that made it.

## Entry template

```
### A-NNN: <short title>

- Timestamp: <ISO 8601 with offset>
- Area: <pipeline step, screen, data contract or process>
- Status: DECIDED | IN_PROGRESS | DONE | REVERTED

**What the Owner said**
<the Owner's request or decision in the Owner's own terms>

**What the agent planned**
<the design, the rules and the thresholds>

**What the agent did**
<files created or changed, real measured numbers, commands run with results, or `in progress`>

**Verification**
<the command and its result, or `not run yet`>

**Related files**
<paths>
```

---

### A-002: Step 2 split into a deterministic link part and a detail part

- Timestamp: 2026-12-09T09:21:06+00:00
- Area: pipeline step 2
- Status: DECIDED

**What the Owner said**

The Owner suggested that Step 2 be done in two parts: "one deterministic to link the step1
things then more detail coverage and how story will be based after step2 a is done". The
Owner also said that right now "we dont have the detail of the thing which is there".

**What the agent planned**

- Step 2a, deterministic link: take the Step 1 rows and coverage rows exactly as they are
  and attach each one to its real source passages. No new prose, no new judgement. The
  output is a link record that can be checked mechanically.
- Step 2b, detail and story: only after Step 2a exists, produce the detailed coverage and
  the story, so the story is built from headings that are already linked to sources.
- The story cards currently shown on the Step 1 screen are therefore a draft. The Step 1
  screen stops presenting them as the main left pane and keeps them reachable as a draft.
- Nothing in Step 2 runs yet. Step 2 stays held until the Owner accepts the Step 1 TOC.

**What the agent did**

in progress

**Verification**

not run yet

**Related files**

- `mppsc new nov/frontend/src/views/Step1View.jsx`
- `mppsc new nov/design/STORY-TOC-AND-COVERAGE-PLAN.md`

---

### A-001: Step 1 screen shows the plan as headings and coverage in plain words

- Timestamp: 2026-12-09T09:21:06+00:00
- Area: Factory Studio Step 1 screen
- Status: IN_PROGRESS

**What the Owner said**

The Owner said the current two pane view is complicated and asked for a better design:
"in left side we can see all toc", "we can put like in story based on what we have not only
toc, but header1 header2 header3 we can plan not in detail as right now w edont have the
detail of the thing which is there", "in step1 in coverage all topics will be put down and
subtopic in that topic and in our and then how the text of those topics and subtopics will
go to actual toc", and "I dont want such thing like c108 is nto done what is this toally
non understandable thing". When offered three layout choices the Owner answered "tell
better design" for both panes.

**What the agent planned**

- Left pane becomes the whole plan as headings: H1 part, H2 topic, H3 subtopic, every
  topic and every subtopic, collapsible, with a small plain status per topic. A mode
  switch on that pane also shows the real extracted book chapters as headings, so the
  actual source TOC can be read in the same place.
- Right pane becomes "how each topic is covered": grouped by topic, one line per subtopic,
  reading `Covered by: <book title>, <chapter title>, pages <start>-<end>` with a plain
  status word, Covered, Partly covered or Not covered. The book hash id is replaced by the
  real book title, joined client side from `books[]`, so no backend contract changes.
- Filters become All, Partly covered, Not covered, plus a search box.
- The three header numbers stay, in plain words.
- The Owner facing gate panel stops showing internal check ids and verdicts such as
  `C1-08 NOT_RUN`. It shows the question in plain words and a plain state, and the raw
  ids and verdicts move behind a "Show technical checks" switch.
- The story cards leave the main view and stay reachable as a draft, because the story is
  rebuilt in Step 2b under A-002.
- No gate behaviour changes. Acceptance still requires the Owner or Kilo to click it.

**What the agent did**

in progress

**Verification**

not run yet

**Related files**

- `mppsc new nov/frontend/src/views/Step1View.jsx`
- `mppsc new nov/step1/service.py`
- `mppsc new nov/step1/coverage_map.py`
