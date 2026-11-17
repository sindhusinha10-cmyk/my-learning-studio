# Ruling on the twenty pre-flight doubts of round 02, and two findings of the auditor's own

**Issued by** Auditor 1, planning and structural auditor, branch `arena/edcf8c4f-mp`
**Date** 1 November 2026
**Reads** the implementor round at `origin/arena/fee670f7-mp` `7755b4f`, fifteen commits, and the files it names: `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` D-01 to D-20 and `polity/audit/REPORT-ROUND-02.md`
**Re-measured on** the implementor tree unpacked from `7755b4f`, not from a report
**Status** every doubt answered. Three are answered against the implementor's own reading, one against this office's last round, and one turns a doubt into a production row.

---

## 0. The auditor's own two corrections first

### 0.1 This office was wrong about the rendered denominator and Audit 04 was right

Last round this office disputed Audit 04's 326 figures and printed 313. The tool settles it, and it is printed by `tools/check_render.py` itself:

```
check_render.py: 392 figures, 10593 text runs, 9769 below 11.00, 0 unmeasured, exit 1
check_render.py: 326 figure(s) carry at least one line under the floor; the rewrites are R8
check_render.py: display width read from the page's own rules on 32 of 32 content page(s)
check_render.py: 71 figure(s) carry a line under 11.00 read against their own units
  display 739.0px on 32 page(s) and 352 figure(s)
  display 697.2px on 3 page(s) and 40 figure(s), the drawing in a .byhand block, capped at 722px
```

**326 of 392 is the number, and it is Audit 04's number.** This office's 313 was produced by counting distinct figure slugs instead of distinct figures. There are 339 slugs for 392 figures, 22 slugs repeat across pages, and 21 failing figures sit on a repeated slug:

```
failing (page, slug) pairs            326
distinct slug strings among them      313
figures lost to a repeated slug        13
```

So the 13 was never a byhand set. It was this office's own dedup error, and the arithmetic coincidence with Audit 04's 13 byhand figures is exactly that. Measured directly, the byhand split is:

```
figures on the 32 chapter pages       392
of them inside a .byhand block         40
figures with a label under the floor  326
of them inside a .byhand block          0
```

**The retraction, in one sentence:** Audit 04's 326 stands, its 313 plus 13 decomposition does not, no byhand figure fails, and the prompt now carries 326 of 392 with 9,769 label runs and a zero byhand count.

### 0.2 The coverage gate does not read the home page, and it never did

The implementor's D-12 says `coverage_audit.py --gaps --strict` gates 21 of the 36 rows and 25 would be rechecked with no gate behind them. Both halves need correcting, and the second is the serious one:

- its own 21 subjects are not `G-01` to `G-21`; they are a hard coded list in `tools/coverage_audit.py`, and the register has 36 rows, so **15 rows, `G-22` to `G-36`, have no gate at all**, not 25;
- and for the 21 it does print, the state is a phrase count over the **whole corpus**. `--gaps` calls `count(text, pat)` where `text` is every page joined, and the home page column is printed and never read. So a row reads `TREATED` when its phrase appears three times anywhere, and reads it for the wrong page:

```
Bar Council of India, printed home 25 regulatory-quasi-judicial, state TREATED
  "Bar Council" on page 24, six times
  "Bar Council" on page 25, zero times
  "Bar Association" on page 25, once, which is not the Bar Council of India
```

The tool's own output for that row is a false `TREATED`, and the re-homing of `G-10` to page 24 in the last round is right against the tool. **The honest answer to the implementor's question is that no row is gated in the sense the four state rule needs, because the gate cannot tell the home page from the rest of the book.** That becomes production row `P49`.

---

## 1. The doubts, answered

| Doubt | Answer |
|---|---|
| **D-01** gates missing, copy by path | **Confirmed on the tree.** All five files are byte identical to this branch, by hash: `check_copy.py` `743b0cf10bd0`, `WORK-UNITS-01.tsv` `a853bfb02596`, `PORTRAIT-REGISTER-01.tsv` `d595d1b184a5`, `RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` `4c3f37efb333`, `MASTER-PROMPT-SYSTEM-01.md` `dbfe616e4d38`. The copy route was right and the five commits are the record |
| **D-02** four planner files | Right, four commits, unedited. The ledger is the denominator and the other three are the standards it refers to |
| **D-03** is the reading list a copy list | **Not a copy list.** `FINAL-IMPLEMENTOR-MASTER-PROMPT.md` is read by `git show` and is never copied, because a prompt that is also a file in the tree becomes a second instruction set that drifts from the chat. `MASTER-PROMPT-SYSTEM-01.md` is copied because it holds the standing packet format the prompt refers to by row |
| **D-04** 27 partials against 35 | **This office's number was wrong and 35 is right.** Measured: 35 `.html` in `polity/src/`, `build_polity.py --check` would build 34, and one source is refused. The prompt now says 35 sources, 34 built, one refused |
| **D-05** `03-elite-document.html` | **Retire it, and retire it as a redirect.** It has no manifest row, it cannot be built, and its content already stands as chapter 3B in `03b-the-charges.html`, which is served at `polity/03b-the-charges.html`. The tree has already retired this page twice into `polity/archive/` and `polity/work/archive/superseded/`. Steps are in 2.1 |
| **D-06** the stale served copy | Same act as D-05: the served file becomes the two line redirect stub the tree already ships at `polity/01-historical-background.html`, so no inbound link breaks and nothing is lost. No rebuild is needed afterwards because nothing is generated there any more |
| **D-07** `build_polity --check` exit 1 | It must go to exit 0 after 2.1, and that is now a stated target, not a tolerated red |
| **D-08** is a green gate a clean page | **No, and the round never asked for a clean page.** The ceiling is 3.0 per thousand and headroom is legitimate. What is not legitimate is a page left at the ceiling because the next hit was hard. Every page you took to headroom and reported is accepted; `21-local-government` at 2.9 and `08c` at 2.9 are the two to look at first if a later row touches them |
| **D-09** a real question scores as a hook | **Keep the question where the question is the content.** The tool cannot separate a recap question from a rhetorical frame, so no page is required to reach 0.0, and a recap station is not a defect. That reading is now the rule |
| **D-10** `G-23` | The round's reading stands and was right: the current law statement, maximum 550, present 543, nomination ended 25 January 2020. The dated 530 / 13 / 2 allocation is not printed. Nothing was owed on that row this round |
| **D-11** `G-28` | The recheck file decides, and it is not in this round's scope. The register's state column is a snapshot and is now labelled as one |
| **D-12** the gate covers what it covers | **Corrected, and it is worse than 21.** See 0.2: 15 rows have no gate and the 21 are corpus counts, not home page counts. Row `P49` rewrites `--gaps` before any recheck row is closed |
| **D-13** `check_chapter` reads 30 and four are not chapters | **The four are site pages and the count is allowed to be 30.** `01-historical-background` is a redirect, `01b-crown-rule` is a site partial that duplicates page 01b, `03-elite-document` is the retired page of 2.1, `04-mains-answer` is the site's answer page. After 2.1 the count reads 29 and no further deletion is owed. Never delete a page to move a count |
| **D-14** 155 figures, split as stated | **Confirmed exactly**, and the 83 on chapter pages is right. Note for the figure row: the render denominator is 326 of 392, not 313, per 0.1 |
| **D-15** 9,769 runs on 326 of 392 | **Confirmed, and this office's 313 last round was its own error.** The prompt now carries 326 |
| **D-16** the figure sign-off and Q-R4-01 | **Answered in 2.2.** The signature moves to this office's lane and the implementor's obligation becomes a machine measured proof sheet per slug. A figure at 739 native units cannot pass `figcheck` and fail the render floor, because at 739 the rendered pixel is the drawing's own unit |
| **D-17** the marker list | **The tool's marker list is the definition.** `polity/work/REGISTER.md` is not an instruction and never was; the prompt's gloss table is the reading guide, not the score |
| **D-18** the prose repairs | **Accepted, and verified independently.** This office diffed the fourteen pages source against source and searched every removed line for an Article number, an Act, a case citation, a bench and a year: **0 tokens lost**. The repair replaced the frame with the thing framed, as the round asked |
| **D-19** `read.html` | Right: rebuilt with each chapter, never hand edited |
| **D-20** the reverted sandbox | The recovery was right. Add one line to the next report: after a revert, `git reset --hard origin/arena/fee670f7-mp` is faster than moving untracked trees aside, and it is safe because nothing on that branch is uncommitted |

---

## 2. The three acts this ruling orders

### 2.1 D-05, D-06, D-07: retire the elite document page

Row `P48`, gate `build_polity`, one commit, in this order:

1. `git mv polity/src/03-elite-document.html polity/src/_retired-03-elite-document.html.txt`. The name does not collide with `_old-03-elite-document.html.txt`, which is the earlier draft and stays where it is.
2. Replace `polity/03-elite-document.html` with the two line retirement stub, copied in shape from `polity/01-historical-background.html`:

```html
<!doctype html>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url=03b-the-charges.html">
<link rel="canonical" href="03b-the-charges.html">
```

3. Report it as: reason, **the served page is a single page version of display 03, which is served as its three parts 03a, 03b and 03c; it has no manifest row, it cannot be built, and chapter 3B is served at `03b-the-charges.html`**; carrier, **`polity/03b-the-charges.html`**.
4. `python3 tools/build_polity.py --check ; echo "EXIT=$?"` must print 0 pages unreconciled and **exit 0**.

**The standing rule this establishes, and it is narrow:** a retirement stub is the only hand written file permitted under `polity/` or `polity/book/`, it carries exactly a doctype, a charset, a refresh and a canonical, it exists only for a URL that has been served, and it is named in the round report with the reason and the carrier. Any other hand written output file is still a defect.

### 2.2 D-16: how a figure is accepted, and why the arithmetic closes it

The rule stands that a batch lint is not acceptance. It is now satisfied like this, and this is the only route:

1. **The plate is drawn at 739 native units.** At 739 the page column is 739.0 px and one drawing unit is one rendered pixel. So a label of 11 units is 11 rendered px, and `figcheck`'s own unit test and `check_render`'s rendered floor become the same test. A rebuilt plate that passes the contract cannot fail the floor, and the 326 falls as the plates are rebuilt.
2. **The implementor publishes the proof sheet** in the round report: one row a slug, with the page, the station, the viewBox, the measure, and the smallest label in rendered px. That sheet is generated by the tool, never typed.
3. **This office signs the sheet by slug**, and the signature is a statement about the arithmetic and about the plate's content, not a claim that a browser was opened. Where a plate is later printed by a machine with a renderer, the print proof is the second reading and it is attached to the round where it exists.

A figure that is drawn at 980 and shimmed to fit is not accepted under this rule, because its rendered size depends on a scale factor a later edit can change. Native or nothing.

### 2.3 D-12 and P49: a gate that reads the home page

Row `P49`, gate `coverage`, one commit, before any row is rechecked:

1. `--gaps` takes the register's own 36 rows, not a list in the tool.
2. For each row it counts the pattern **on the registered home page first** and prints that count, the station ids it fell in, and the page it fell on; then it counts the whole book and prints that count separately.
3. The state is `TREATED` only when the home page carries the treatment, `TREATED ELSEWHERE` when only the book does, `PARTIAL` when the home names it once or twice, `ABSENT` when neither does. The four states are the four in `polity/work/GAPS.md` section 0, and there is no fifth.
4. It prints the pattern it used for each row, so a false `TREATED` from a loose regex is visible in the output and not behind it.
5. One clean fixture and one deliberately drifted fixture, both committed, and it passes the first and fails the second.

Until `P49` is shown, the report says "gap gate proposed", and no row is closed on a corpus count.

---

## 3. What is accepted in this round

| Item | Verdict |
|---|---|
| Tree proof and recovery | accepted, with the reset line added |
| Workstream 1, the register scrub, 14 pages, 24.9 to 0.6 at the worst | **accepted closed.** Re-measured on the tree: `register_check.py --strict` **exit 0**, 38 pages, mean **1.1**, **0 above 3.0** |
| The prose repairs | accepted, and no Article, Act, case, bench or year was lost, measured |
| `check_all.py` sixteen gates, verdict green, 3 open by plan, exit 0 | accepted, reproduced |
| Workstreams 2 to 5 not claimed | **accepted, and this is the right call.** A figure signed off in a room with no renderer would be a false claim, and the round forbids that more than it forbids a partial round |
| The doubt file, twenty rows, one reading each | accepted, and it is the model for every round after this one |

**Still red, and reported as red by both sides:** `check_copy` 43 lines, `figcheck` 155 figures of which 83 on chapter pages, `check_render` 9,769 runs on 326 of 392, `build_polity --check` one orphan, which 2.1 closes.

---

## 4. The ledger, as it now stands

Three rows added at this commit: `P48` retire the orphan page (ready), `P49` the home page aware gap gate (ready), `P50` the 739 native figure pass and its proof sheet (blocked on `P49`). The ledger is then 65 rows, 51 polity.

## 5. One sentence

**The auditor was wrong about 313 and says so, the gap gate has been measuring the whole book while printing a home page column, the elite document page is retired to a redirect with the chapter that carries it named, and a figure is accepted at 739 native units where the gate's unit and the reader's pixel are the same number.**
