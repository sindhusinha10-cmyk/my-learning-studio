# Report, S-19 to S-21

The two gates the certificate left open were the current affairs and link blocks (item 3) and the
plates (item 4). Both are green. Twelve of twelve exited 0 on 2026-11-03, unpiped, and the run is
written to `polity/work/GATE-RUN-2026-11-03.tsv`.

## Receipt

    git fetch origin 'refs/heads/*:refs/remotes/origin/*'   ->  9 refs
    git branch -r | wc -l                                  ->  9
    git rev-parse origin/arena/edcf8c4f-mp:polity/blueprints/CERTIFICATE-VOLUME-1-02.md
                                                           ->  0a1e3b21d22eb383975bf9a4ee313c5bcebc5d00
    git log --oneline -1                                   ->  8d1bcac tool(S-20): the plate gate reads the drawing, and reads its own table

S-12 to S-18 were already committed before this pass began (`5a8a87b` to `b3df8e5`), one test commit
and one tool commit and one content commit per story. They were not redone. This pass is S-19, S-20 and
S-21 only.

## S-19, the blocks

**T-1, the seventeen field block.** Before: `check_current_affairs` found no block at all on 42 source
pages, because there was nothing for it to find. Twenty two stations were converted in place, the
article going round the paragraphs that were already there with not one word of the prose moved, and
six new stations were written from facts each page already printed. Twenty eight blocks in all.

    check_current_affairs -> 0   28 block(s) on 42 page(s) scanned, 14 page(s) excluded with a reason, 0 failure line(s)

**T-2, the links.** Before: 0 blocks. Twelve now, one direction each, the return link left to the
build, a claim inside the 25 to 40 word band, a dated basis, and a review date inside the cycle its
basis earns: 75 days where the block names the `CA-nnnn` it rests on, 241 days where it rests on a
doctrine.

    check_links -> 0   12 block(s) on 42 page(s) scanned, 0 failure line(s)

**T-3, the exclusions.** Fourteen pages genuinely carry no block and each is written into the tool's
own table with its reason, in the form the plate withdrawals use: `01a`, `01b`, `03a` and `03b`,
because their chapter's live layer sits at `01c p3-s24` and `03c s3c-4`; and the ten question bank and
method pages `28a` to `28e` and `29a` to `29e`, whose currency is the syllabus and the key and is
checked by `check_keys.py`.

**Negative, run.** One block deleted from `26-elections-rpa.html`:

    check_current_affairs -> 1   27 block(s), by finding: NO BLOCK 1
    page restored         -> 0   28 block(s)

Every link block removed from a copy of the tree:

    check_links -> 1   0 link block(s), nothing was checked, exit 1

## S-20, the plates

**This section is rewritten.** An earlier draft of this report recorded the plate ruler as correct at
`8d1bcac` and reported 55 to 62 labels a plate. That count was wrong: it counted line breaks, put every
plate over the ceiling of 40 and let a ten label hub through a floor of 18. The certificate
(`CERTIFICATE-VOLUME-1-03.md`, held back two marks for it) was right and this report was wrong. What
follows replaces it, and two commits carry it: `718bf83` the ruler, `c572511` the written exemption.

**The ruler.** `8d1bcac` fixed the numeral half, and that fix stands: numerals are read from every run
between two tags, because a numeral inside `tspan` is one a reader sees, and `cripps` carries 7 and not
5. The label half now counts one label per `text` element with its `tspan` children joined, because the
build folds a wrapped label into one element. The band is read from the standard and from the drawing's
own layout, ceiling included:

    room  24 to 40 labels, at least 6 numerals    PLATE-STANDARD-INFO.md 2.1
    hub   18 to 30 labels, at least 8 numerals    PLATE-STANDARD-INFO.md 2.2

The thirteen plates, measured with `python3 tools/check_plates.py --plates` (exit 0):

| plate | kind | labels | band | numerals | stands |
|---|---|---:|---|---:|---|
| `ch01-1935-bill-room` | room | 29 | 24 to 40 | 14 | ok |
| `ch01-assembly-adoption-room` | room | 29 | 24 to 40 | 17 | ok |
| `ch01-assembly-first-sitting-room` | room | 29 | 24 to 40 | 15 | ok |
| `ch01-burgoyne-room` | room | 29 | 24 to 40 | 10 | ok |
| `ch01-cabinet-mission-room` | room | 29 | 24 to 40 | 12 | ok |
| `ch01-cossijurah-room` | room | 29 | 24 to 40 | 11 | ok |
| `ch01-cripps-room` | room | 29 | 24 to 40 | 7 | ok |
| `ch01-fox-lords-room` | room | 29 | 24 to 40 | 13 | ok |
| `ch01-hoare-room` | room | 29 | 24 to 40 | 13 | ok |
| `ch01-nandakumar-room` | room | 29 | 24 to 40 | 14 | ok |
| `ch01-poona-room` | room | 29 | 24 to 40 | 18 | ok |
| `ch01-simla-room` | room | 28 | 24 to 40 | 12 | ok |
| `ch01-simon-hub` | hub | 10 | 18 to 30 | 18 | **exempt, with its reason** |

**`ch01-simon-hub`, and what was done about it.** It carries ten labels by element count against a
floor of eighteen, and it was not padded. The hub is drawn as a centre and four spokes, and the build
folds each spoke head and its three rows into one `text` element; what a reader sees is a title, four
spoke heads, twelve rows, a centre and a footer, which is nineteen. The element count cannot rise
without splitting those elements, and splitting them would change no word, no number and no reader's
view: it would move a counter and nothing else. So the resolution is the third one the story allows,
written into the tool's own table in the form of the six plate withdrawals and the fourteen page
exclusions, and the row names its own death: *reopen when the hub is redrawn as one element a row*.
Its numerals are 18 against the standard's 8, so the exemption is about the label count alone.

The ruler bites before the exemption is read, which is the order that matters: at `718bf83`, with the
table empty, the gate failed the plate.

    check_plates --plates (ruler only) -> 1   1 plate(s) outside the budget
    check_plates          (ruler only) -> 1   ch01-simon-hub: labels 10 below the floor of 18

**The regression case.** `--selftest` now seeds the case the certificate named, and its control refuses
to run while a real plate is outside its band:

    CONTROL: 13 plate(s) checked, 0 outside its band
    CAUGHT: a room plate cut to twenty labels            (20 labels over 90 text run(s))
    CAUGHT: ten labels, each wrapped across three lines  (10 labels over 30 text run(s))
    CAUGHT: a plate with its numerals removed            (29 labels, 0 numerals)
    CAUGHT: a plate with one raster in it
    CAUGHT: a station with no row in the table
    RESOLVED: a station withdrawn
    RESOLVED: a station promised in R8

A ruler that counts lines reads that third case as thirty labels and passes it. This one reads ten and
fails it, which is what stops the defect recurring.

**The fourteen stations** stand as recorded in the previous pass: eight `promised in R8` by name, six
`withdrawn` with a reason, none unrecorded. `s18-1` is a withdrawal, `s18-5` a promise.

## S-21, the gates

Twelve of twelve exited 0 on 2026-11-03, each run unpiped from `tools/run_all_gates.sh`, which
records the exit code of the process and not of a pipe. Three lines a gate: what it read, the number it
printed, and the exit.

    figures          the SVG count, the fail count and the pass count, --strict
                     818 figures, 0 fail, 818 pass
                     exit 0

    chapters         every chapter against the scorecard, --strict
                     29 chapters checked, 29 pass, 0 fail
                     exit 0

    gaps             the 36 register rows, home page first and the tree second, --strict
                     TREATED 36, TREATED ELSEWHERE 0, PARTIAL 0, ABSENT 0, UNMEASURED 0
                     exit 0

    parity           the seven rules that keep the surfaces in step
                     7 rule(s), 0 finding(s)
                     exit 0

    render           the drawn figure count and the smallest rendered type
                     697.2px display on 3 pages and 40 figures, 393 drawn, 0 under 11.00px
                     exit 0

    markers          build markers that survived into a built page
                     0 unresolved markers in the 46 built pages
                     exit 0

    numbering        station labels, blueprints and references
                     SWEEP: labels, blueprints and references agree
                     exit 0

    units            counts printed without a base
                     20 count(s) without a base on 42 page(s)
                     exit 0

    keys             the keyed answers and the mains items
                     30 keyed answers and 12 mains items checked, 0 disagree
                     exit 0

    images           the image ledger and every reference to it
                     every file has a status and every reference resolves
                     exit 0

    plate context    every plate that declares its slots
                     every plate that declares its slots carries them
                     exit 0

    dashes           em and en dashes on the served surfaces, byte by byte
                     no dashes on the served surfaces
                     exit 0

    VERDICT: GREEN. twelve of twelve exited 0 on 2026-11-03.
    bash tools/run_all_gates.sh -> 0

The three gates the certificate left open, in the run's second band, all exit 0 for the first time:

    current affairs -> 0   every block carries seventeen fields, a derived window and a live review date
    links           -> 0   every block carries twelve fields, a reason in the band and a target that resolves
    plates          -> 0   PASS: every plate meets the budget and every promised station has one

and the eight further gates the run prints: `copy` 0, `annot` 0, `fonts` 0, `self contained` 0,
`facsimile` 0, `station words` 0, `register` 0, `by hand` 0.

    python3 -m pytest -q tools/tests/     ->  35 passed
    python3 tools/nodash.py               ->  0   no dashes on the served surfaces
    python3 tools/build_book.py --check   ->  0

**This round's acceptance, each run unpiped:**

    python3 tools/check_plates.py --selftest  -> 0    the three line case caught
    python3 tools/check_plates.py             -> 0    every plate in band or exempt, every station resolved
    python3 tools/check_plates.py --plates    -> 0    0 plate(s) outside the budget, 1 drew an exemption
    bash tools/run_all_gates.sh               -> 0    VERDICT: GREEN. twelve of twelve exited 0 on 2026-11-03.
    git status --porcelain                    -> 0 lines
    em and en dashes, byte checked            -> 0 in every file this round touched
    python3 -m pytest -q tools/tests/         -> 35 passed
    python3 tools/nodash.py                   -> 0    no dashes on the served surfaces

`polity/work/GATE-RUN-2026-11-03.tsv` was regenerated by that run and came back byte identical to the
one already committed, because no gate's last line changed: the plates gate printed the same PASS line
before and after, and the ruler's numbers are in its table and not in its tail.

## What this pass did not do

* The 35 illustrations the S-15 conditional waits on never arrived, so that clause is not triggered
  and S-15 stands as committed.
* No page was added to `figure_allow.tsv`, no gate was edited in the commit that turned it green, no
  page left a scorecard, and every withdrawal in this report is written with its reason.
* The eight `ch18-levers-hub` style plates are promises, not drawings. They are named, they are in the
  R8 round, and the gate says `promised in R8` rather than `drawn`.

## Doubts added

`D-63` the links line prints `exit 0` while exiting 1 (cosmetic, carried, not edited in the green
commit). `D-64` the plate ruler and the four plates it named. `D-65` the eight `drawn in R8` rows. `D-66`
42 sources against 46 built pages. `D-67` the two tests rewritten in `fd62b94`. `D-68` the hub exemption. Sixty eight rows now.
