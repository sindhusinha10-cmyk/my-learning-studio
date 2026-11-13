# Questions for R4, three of them, one blocking

Written at the end of R4, per `QUESTION-PROTOCOL-01.md`, in the branch the work is in. The `sha` field
names the parent `3e25bbb` and says plainly that the questions travel in the commit that carries this
file, because a commit cannot contain its own hash. Every question has a default, and each default was
applied where the answer was needed to finish the round.

---

## Q-R4-01

| field | value |
|---|---|
| `id` | Q-R4-01 |
| `sha` | the commit that carries this file, on top of `3e25bbb` |
| `question` | Does R4's acceptance 1, "the proof renders at three widths and is legible at 360", count as answered by a computed proof when this environment has no renderer at all? |
| `evidence` | No browser binary is installed (`chromium`, `chromium-browser`, `google-chrome` and `firefox` are all absent), and `weasyprint` installs into a virtual environment but fails to import for want of the Pango system library, so no PDF or pixel render can be produced here. What the round did instead: `python3 tools/check_facsimile.py` reads the base handwriting size from `.facsimile` and the narrow size from the `@media (max-width:420px)` rule, prints `SELFTEST proof: 206 word(s), 7 mark(s), 16px at 360, 0 finding(s)` and fails the page if the narrow size falls below 16px. The 26px pitch and the 1px rules are checked from the same block. What is not measured is how the page actually looks at 360, 768 and 1200. |
| `options` | **(a) the computed proof stands, the screenshots are owed:** R4's acceptance is met by the arithmetic and the page, the three renders are produced by the audit machine or by R6 when the page enters the book, and the report says so. **(b) the round is not closed:** acceptance 1 stays open until three screenshots exist, which means R4 does not close in this container at all. **(c) a renderer is added to the environment** and the three renders are taken here, which is a change to the build environment and not to the book. |
| `default` | **(a)**: the round is a proof sheet and a set of gates, the page itself is the artefact a screenshot would only describe, and a computed check that fails a 15px type is stronger than a screenshot nobody measures. The gap is stated in `REPORT-R4-01.md` section 1 item 3 rather than papered over. |
| `blocking` | **blocking**: it decides whether R4 has closed, and R5, R6 and half of R8 depend on R4. |
| `needed by` | R6, which puts a facsimile into the served book and will render it in a browser |

## Q-R4-02

| field | value |
|---|---|
| `id` | Q-R4-02 |
| `sha` | the commit that carries this file, on top of `3e25bbb` |
| `question` | Where does the time in the page's corner come from, when the book states a word budget for a 10 mark answer and states no pace in words a minute? |
| `evidence` | The corner prints `206 words, 8 minutes`. The 206 is measured by `python3 tools/check_facsimile.py` from the answer's own text. The 8 is arithmetic at 25 words a minute, and no page of the book states a pace: `grep -ro "words a minute\\|words per minute\\|wpm" polity/book/src/*.html` returns nothing, and chapter 01 uses minutes only for drawings ("six sketches, forty five seconds each", "draw all six from memory in six minutes"). The mark panel on the proof says the pace is an assumption rather than a book fact. |
| `options` | **(a) the pace is declared where it is used:** the proof keeps 25 words a minute and prints it as an assumption; the round that writes the first real model page states the pace once, in chapter 28's rule, and every later page inherits it. **(b) the book sets a pace now:** chapter 28's rule gains a line fixing words a minute, which is a chapter edit and belongs to the round that may edit prose. **(c) the minutes come off the page:** the corner keeps the word count only, and mark 7 loses half of itself, because the rule asks for the word count **and** the time. |
| `default` | **(a)**: nothing invented, nothing dropped, and the assumption is printed on the page and in the report where a reader can see it. |
| `blocking` | **not blocking**: the page is right either way and only the corner's second number moves. |
| `needed by` | R6, and chapter 28's rule when it is next edited |

## Q-R4-03

| field | value |
|---|---|
| `id` | Q-R4-03 |
| `sha` | the commit that carries this file, on top of `3e25bbb` |
| `question` | Does a round whose subject is the facsimile page rebuild the site, when rebuilding it would import 36 files of drift that predate the round? |
| `evidence` | `python3 tools/build_polity.py` exits 1 at this commit with `03-elite-document.html: no manifest entry` and would rewrite 36 files (`git diff --stat` after a trial run: 7,552 insertions and 5,160 deletions), because the site pages are behind their own sources. R4 wires the font prefix into that build's template and proves the substitution on a page the template produced (`check_fonts.py` exit 0 against a page written to `polity/`, with `url(assets/fonts/...)`), but does not write the site, so the drift stays where it was and is named in `REPORT-R4-01.md` section 4. |
| `options` | **(a) the drift is a separate round:** the site is rebuilt in the round that owns the drift, and this round wires and proves the prefix only. **(b) rebuild now, in this commit:** R4 carries 36 rewritten site pages and a facsimile proof in one commit, which breaks one round one subject. **(c) rebuild now, in a second commit of this round:** the drift lands with a report of its own, which makes R4 two rounds. |
| `default` | **(a)**: one round, one subject, and a named finding rather than an unreported side effect. |
| `blocking` | **not blocking**: no served page changes, and the prefix is proved on a generated page. |
| `needed by` | the round that reconciles the site with `polity/src/` |
