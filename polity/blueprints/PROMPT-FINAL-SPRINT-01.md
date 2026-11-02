# The final sprint directive, and three corrections to the brief that asked for it

**Auditor 1, `arena/edcf8c4f-mp`, 2 November 2026.**
**Implementor tree** `origin/arena/fee670f7-mp` at **`b3df8e5`**, 16 commits past `f9928d9`.
**Score** **92 of 100, ACCEPTED**. **Two gates open, both content.**

---

## 1. Three corrections, each with a command

### 1.1 The baseline is 92, not 87

```
git log -1 origin/arena/fee670f7-mp
  b3df8e5  2026-11-02 18:02:01  docs(S-18): the report, one row per story and one row per gate
git rev-list --count f9928d9..origin/arena/fee670f7-mp
  16
```

Thirteen commits reached `f9928d9`; **sixteen more have landed since**, and I verified them at `CERTIFICATE-VOLUME-1-02.md`. Wave 3 and wave 4 were already done at `c537437`, before `f9928d9`.

### 1.2 Gate 11, Gate 12 and the orphans are already closed

| The brief asks for | Measured at `b3df8e5` |
|---|---|
| Appendix A, 503 rows | **506 rows** in `polity/work/ARTICLE-LEDGER-01.tsv`, **7 concordance pages**, `check_parity` **7 rules, 0 findings**, 0 duplicate article numbers |
| Cards B.1 to B.4 under Option B | **built**: office cards 40 rows, article index 506, amendments register 106, doctrines index 60, in `polity/book/back/` |
| delete the three orphans | **deleted**, and `check_chapter` now **refuses** any page the manifest does not carry |

**So the last mark is not in those three places. Awarding them again buys nothing.**

### 1.3 `b4bcd8f` does not exist, on any branch

```
git cat-file -t b4bcd8f        fatal: Not a valid object name
git ls-tree -r origin/arena/fee-master polity/assets/img | wc -l     76
git ls-tree -r origin/arena/fee670f7-mp polity/assets/img | wc -l    76
```

`arena/fee-master` is at `2ac78a7`, dated 2 November 01:36, **before every commit of this work**, and it carries **the same 76 image files** as the implementor branch. **The 35 illustrations are on a local disk that no command run from this repository can see.** The implementor reached the same conclusion independently and logged it as **D-57**. Two independent measurements agree.

**Consequence:** the illustrations cannot block the freeze, because `CA-1` accepted them *on landing* and nothing has landed. When they arrive, `S-15` finishes in one commit. **Until then they are not part of the certificate.**

---

## 2. What actually stands between 92 and 100

Two gates, and neither is an instrument:

### 2.1 `check_current_affairs` and `check_links` exit 1, honestly

```
check_current_affairs   EXIT 1   no block in the source tree, so nothing was checked
check_links             EXIT 1   no link block in the source tree, so nothing was checked
```

**The gate is right to fail: there is not one `<article class="ca">` block in the source tree.** Measured across the 44 built chapter pages: **23 carry a current affairs station, 21 do not.** Those 23 stations are the ones this office counted in wave 1 and they are **not** in the form the gate reads, because the gate wants the seventeen ruled fields and the stations were written as prose.

### 2.2 `check_plates` exits 1 on four plates and fourteen stations

```
MIN_LABELS, MIN_NUMERALS = 24, 6

ch01-cabinet-mission-room   29 labels,  5 numerals    needs 6
ch01-cripps-room            29 labels,  5 numerals    needs 6
ch01-poona-room             29 labels,  5 numerals    needs 6
ch01-simon-hub              10 labels,  5 numerals    needs 24 and 6

14 stations with no Room or Hub plate:
  11-system-of-government   s10-0, s10-7, s10-8
  12-union-executive        s11-3, s11-5, s11-11
  15-state-legislature      s14-1, s14-3, s14-4, s14-5, s14-7, s14-11
  19-centre-state-relations s18-1, s18-5
```

**Note the last two are already resolved in the tool's own table**: `s18-1` is a written withdrawal and `s18-5` is drawn in R8 as `ch18-levers-hub`. **If the resolver is right, the tool is miscounting them, and that is a five minute fix. If the resolver is wrong, two plates are missing.** The implementor must say which, with the exit code.

---

## 3. The directive, as it will be pasted

```
You are Implementor 1 on branch arena/fee670f7-mp. Tip b3df8e5, which I
verified at 92 of 100. Do not redo waves 3, 4, 6 or Appendix A: they are green.
Two gates are open and they are the only work left.

RECEIPT FIRST
  git fetch origin 'refs/heads/*:refs/remotes/origin/*'
  git branch -r | wc -l
  git rev-parse origin/arena/edcf8c4f-mp:polity/blueprints/CERTIFICATE-VOLUME-1-02.md
Expected 8 or 9, and the sha printed by the command that reads it. Paste them.

S-19  current affairs and links, from a real block count
  Measured: 0 <article class="ca"> blocks in the source tree. 23 of 44 built
  chapter pages carry a current affairs station as prose; 21 carry none.
  T-1 convert the existing stations on the pages that have them into the
      seventeen-field block the gate reads, and write the stations the pages
      are missing, so every served chapter page carries at least one.
  T-2 place the LINK blocks: the twelve fields, the eight relation values,
      a 25 to 40 word claim, the dated basis, and a FROM page named.
  T-3 where a page genuinely needs no station, write the exclusion into the
      tool's table with the reason, in the same form as the plate withdrawals.
  AC  check_current_affairs EXIT 0 with a non-zero block count printed
      check_links EXIT 0 with a non-zero block count printed
      no gate is edited in the commit that greens it: if you must change
      either tool, that is its own commit, reported as a tool change
  NEG delete one block, both gates must exit 1

S-20  the plates
  Measured: MIN_LABELS 24, MIN_NUMERALS 6.
    ch01-cabinet-mission-room 29 labels 5 numerals
    ch01-cripps-room          29 labels 5 numerals
    ch01-poona-room           29 labels 5 numerals
    ch01-simon-hub            10 labels 5 numerals
  14 stations carry no Room or Hub plate: 11 s10-0 s10-7 s10-8,
  12 s11-3 s11-5 s11-11, 15 s14-1 s14-3 s14-4 s14-5 s14-7 s14-11,
  19 s18-1 s18-5.
  T-1 give the four plates their sixth numeral and give ch01-simon-hub its
      24 labels, or state in the tool's table why the floor does not apply,
      with the reason.
  T-2 resolve the 14 stations the three allowed ways: a drawn plate, a
      written withdrawal with a reason, or a named R8 promise. s18-1 and
      s18-5 are already in the table: say whether the resolver is being read
      or misread, and prove it with the exit code.
  AC  check_plates --plates EXIT 0
      check_plates EXIT 0
  NEG a plate stripped to 20 labels must fail

S-21  the gate run and the report
  AC  tools/run_all_gates.sh EXIT 0, twelve of twelve green, tsv written,
      git status clean, zero em and zero en dashes byte verified

RULES
  Never edit a gate in the commit that turns it green.
  Never add a line to figure_allow.tsv.
  Never remove a page from a scorecard to reach green.
  A withdrawal is written with a reason, never assumed.
  Every number carries its command and unpiped exit.
  If the 35 illustrations land while you work, S-15 completes in one commit:
  a ledger row each, a Reconstruction caption, a source line per stated fact.
  Do not halt. A doubt goes in IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md with its
  default.

AT THE END: three lines per gate, its exit code, and the twelve in the tsv.
```

## 4. What this office will sign when those are green

**Twelve of twelve on a fresh unpack, run by me, with the round's own tsv in the tree: 100 of 100 and the freeze.** Not before. Two gates red is 92, and 92 is what an honest certificate says.

## 5. One sentence

**Appendix A, the back matter cards and the orphan deletion are already done and re-awarding them buys nothing: the last eight marks are 21 pages without a current affairs block, no LINK blocks at all, four plates short of their label floor and fourteen stations without one, and `b4bcd8f` does not exist on any branch while `fee-master` carries the same 76 images it always did.**
