# Wave 1 report: the instruments, row P48, row P49, row P47

```
wave      W1, rows P48, P49 and P47, the instruments of section 6A
baseline  7755b4f, the round 2 push
branch    arena/fee670f7-mp
report    one block a commit, ten rows a block, as section 10 of the round asks
```

## 0. The tree, proved before a byte was changed

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*'                       EXIT=0
git checkout arena/fee670f7-mp                                             EXIT=0
git reset --hard origin/arena/fee670f7-mp                                  EXIT=0, HEAD 7755b4f
git status --porcelain | wc -l                                             0 after three untracked files were moved to /tmp
```

The three untracked files were `polity/08-fundamental-rights.html`,
`polity/src/01-historical-background.html` and `polity/src/08-fundamental-rights.html`,
left in the workspace by an earlier session. They were moved aside, not deleted, and the reset
put the tree on the pushed commit before any row was worked.

The master prompt was read at the planner's branch, never copied. The planner is at `e3e2742`
and the prompt is 44227 bytes at that commit, read with `git show
origin/arena/edcf8c4f-mp:polity/blueprints/FINAL-IMPLEMENTOR-MASTER-PROMPT.md`. Section 0 of the
round says a prompt that also sits in the tree becomes a second instruction set, so it stays on
the planner's branch.

## 1. P48, the orphan page retired

```
wave       W1, row P48, section 6A part A
commit     8c061dd
command    git mv polity/src/03-elite-document.html polity/src/_retired-03-elite-document.html.txt
           python3 tools/build_polity.py --check
exit       0
before     build_polity.py --check exit 1, one page unreconciled: 03-elite-document.html: no manifest entry
after      exit 0, 0 page(s) unreconciled, 30 page(s) would build
proof      not a figure row
doubts     D-05 and D-06 answered by the round, 0 new rows
not done   nothing; the served URL keeps its address and the source is kept as a retired file beside the older _old copy
next       P49
```

The reason: `polity/src/03-elite-document.html` is the single page version of display 03, which is
served as `03a`, `03b` and `03c`, and it has no manifest row, so the builder refuses it.

The carrier: `03b-the-charges.html`. The stub at `polity/03-elite-document.html` is four lines in
the shape of `polity/01-historical-background.html`, a charset, a `refresh 0` to the carrier, a
canonical link to the same, and a body that names the retired page, the carrier and its two
neighbours. It is the only hand written file under `polity/` in this wave.

## 2. P49, the gap gate rewritten against the register

```
wave       W1, row P49, section 6A part B
commit     d6e6865
command    python3 tools/coverage_audit.py --gaps
           python3 tools/coverage_audit.py --gaps --selftest
exit       0
           0
before     21 hard coded subjects over the whole book, three states, a home page column it never read
after      36 rows read from polity/work/GAPS.md, four states, home first: TREATED 5, TREATED ELSEWHERE 0, PARTIAL 14, ABSENT 17
proof      not a figure row
doubts     4 new rows, D-21 to D-24, and D-25 written with this commit
not done   no row is closed and GAP-RECHECK-01.tsv is not written: that is the recheck row, not this one
next       P47
```

The six requirements of the order, and where each is answered:

1. the rows come from the register. `gap_gate.register_rows` reads the three tables of
   `polity/work/GAPS.md` and no list survives in the tool;
2. the home page is counted first and printed: the row prints the count, the page, the station id
   and the station number each match fell in, as `24-non-constitutional-bodies#23.11:5`;
3. the whole of `polity/book/src` is counted separately and printed as a count and a page count;
4. four states and no fifth. The gate refuses to report a state outside the four, and it fails if
   it ever produces one;
5. the pattern is printed per row with the head phrase it developed against, so a loose one is
   visible in the output and not in an argument;
6. `tools/fixtures/gaps-clean` returns all four states and exits 0, `tools/fixtures/gaps-drifted`
   cuts one treatment to a passing mention and deletes the page that carried another, and exits 1.

```
$ python3 tools/coverage_audit.py --gaps --selftest ; echo "EXIT=$?"
SELFTEST gaps-clean    plain   4 row(s) G-01 TREATED, G-02 TREATED ELSEWHERE, G-03 PARTIAL, G-04 ABSENT, exit 0, expected TREATED 1, TREATED ELSEWHERE 1, PARTIAL 1, ABSENT 1 and exit 0: PASS
SELFTEST gaps-drifted  plain   4 row(s) G-01 PARTIAL, G-02 ABSENT, G-03 PARTIAL, G-04 ABSENT, exit 1, expected TREATED 0, TREATED ELSEWHERE 0, PARTIAL 2, ABSENT 2 and exit 1: PASS
SELFTEST gaps-drifted  strict  4 row(s) G-01 PARTIAL, G-02 ABSENT, G-03 PARTIAL, G-04 ABSENT, exit 1, expected the same states and exit 1: PASS
SELFTEST: the four states are returned over the clean fixture, the drifted fixture is refused, and the deleted page is the reason it is refused
EXIT=0
```

Until this commit the report said "gap gate proposed". From this commit the gate is shown, and no
row is closed on it: a row closes on the recheck and on the writing, not on a corpus count.

## 3. P47, the four measurements in every report

```
wave       W1, row P47, the instruments
commit     the third commit of the wave, the one that carries this report
command    python3 tools/report_measurements.py
exit       0
before     a report carried whichever numbers its author chose to quote
after      the four rows below, run unpiped on this tree at this commit, overall exit 0
proof      not a figure row
doubts     D-22 for the ledger reading, D-24 for where the fixtures live
not done   no gate was made green in this row; it wires measurement into the report and nothing else
next       wave 2 is not this implementor's, the round names rows P20 to P23 as wave 2
```

```
MEASURED FOUR, on the tree at /home/user/mp, in the report shape of section 10
  row 1  python3 tools/station_words.py          exit 0   the words a station takes, and the words a page takes
         says  s26-5          705  26.5Madhya Pradesh: five divisions, the collector, and a s
  row 2  python3 tools/build_book.py --check      exit 0   the book surface
         says  book checks out
  row 3  python3 tools/build_polity.py --check    exit 0   the site surface
         says  0 page(s)
  row 4  python3 tools/coverage_audit.py --gaps   exit 0   the 36 gap rows, four states
         says  GAP GATE: 31 row(s) carry content to write, 14 PARTIAL and 17 ABSENT, and 0 row(s) need the register amended, the ELSEWHERE rows
MEASURED FOUR: overall exit 0, all four agree the tree is green
```

Asked for the station ceiling, the same tool answers it and the answer is not green, which the
report carries rather than hides: `python3 tools/station_words.py --max 650` exits 1 with 94
stations outside the band, the worst `p2-s7` at 3836 words. Bare `station_words.py`, which is the
command the acceptance list names, exits 0 and prints every station.

## 4. The gates this wave touched

```
python3 tools/report_measurements.py                                    EXIT=0
python3 tools/check_all.py                                              EXIT=0
python3 tools/nodash.py                                                 EXIT=0
python3 tools/build_polity.py --check                                   EXIT=0
python3 tools/build_book.py --check                                     EXIT=0
python3 tools/coverage_audit.py --gaps                                  EXIT=0
python3 tools/coverage_audit.py --gaps --selftest                       EXIT=0
python3 tools/coverage_audit.py --gaps --strict                         EXIT=1, 31 of 36 rows open, which is the register's state and not a defect
```

`check_all.py` reports three gates open by plan and still red: render, plates and copy. None of
them is in this wave's rows and none of their numbers moved.

## 5. Doubts

Five rows were written this wave, D-21 to D-25, and they are in
`polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`. The two that matter to a reader of this report are
D-21, the own station rule that makes G-10 TREATED, and D-25, the two rows the gate reads lower
than the register: G-28 at PARTIAL against the round's "treats Article 224A in full", and G-21 at
ABSENT against the register's "passing mention". Both were left as measured, because lowering the
floors to one match would make a single naming a treatment.

## 6. The push

```
git push origin arena/fee670f7-mp
```

The exit code of that push is a row of the round report and of the pull request comment, because
the code is not knowable until the branch has been pushed. The two earlier commits of the wave are
`8c061dd` for P48 and `d6e6865` for P49, and both are on the branch this report travels with.
