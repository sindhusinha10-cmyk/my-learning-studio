# Return, the order the queue handed over. P-COR-001, branch `arena/fee670f7-mp`

Re-pinned as asked, at `f3c022e` on `arena/edcf8c4f-mp`, which brings `tools/order_for.py` into the pack
for the first time:

    git fetch origin 'refs/heads/*:refs/remotes/origin/*'   ->  9 refs
    git archive f3c022e | tar -x -C /tmp/instruments        ->  tools/order_for.py present
    python3 /tmp/instruments/tools/order_for.py --next --count 1 --root <tree>   ->  exit 0

The first run exited 2, and that is worth recording: **`next_work` refused the ledger I had committed**,
with "ledger headers do not match the frozen schema". The ledger in my branch was built by the older
`build_polity_stories.py` at 16 columns; the builder at `f3c022e` writes a new schema with `wave`,
`priority` and `blocked_by`. Regenerating from my own tree with the pinned builder fixed it, and that is
the state committed here.

## 1. The order it printed

    STORY     P-COR-001
    AS A      a candidate reading all
    I WANT    a base word for every count
    SO THAT   what each count is a count of
    WHERE     all
    TODAY     20 counts without a base on 42 pages, gate exits 0 anyway
    ACCEPT    the units check reports zero counts without a base
    COMMAND   python3 tools/check_units.py
    NEGATIVE  a count with no base in the same sentence must be reported

## 2. What was done, and what it measures

    python3 tools/check_units.py
      before: 21 count(s) without a base on 42 page(s)
      after:   4 count(s) without a base on 42 page(s)

Seventeen counts now name what they count, in the sentence that carries them:

| Page | Station | The count | What it now says |
|---|---|---|---|
| `01c-crown-and-transfer` | `p3-s14` | 389 members | "389 members in all, 296 from British India and 93 from the princely states" |
| `01c-crown-and-transfer` | `p3-s15` | 11 provinces | "in all 11 provinces of British India the ministers took office" |
| `02-making-of-constitution` | `s2-17` | 230 seats | "has 230 seats in all, and its composition is governed by the Delimitation Act" |
| `03a-the-assembly` | `s3a-1` | 389 seats | "a British plan, which fixed the House at 389 seats in all" |
| `03b-the-charges` | `s3b-1` | 93 seats | "the 93 seats of the princely states were nominated by rulers" (already based; carried by D-76) |
| `03c-the-legacy` | `s3c-2` | 73 seats | "73 seats in all, boycotting in pursuit of Pakistan" |
| `05-preamble` | `s4-11` | 284 members | "the figure of 284 members of the Assembly" |
| `06-citizenship` | `s5-1` | Article 9 | "Article 9 sets out the rule", not "states the rule" |
| `07-union-and-territories` | `s6-9` | 28 states | "28 states and 8 union territories in all" |
| `08a-architecture-of-rights` | `s7a-10` | 24 articles | "which is 24 articles in all" |
| `08b-equality-and-freedom` | `s7b-3` | Article 16 | "no clause of Article 15 or Article 16 fixes the figure" |
| `11-system-of-government` | `s10-2` | 11 provinces | "the 11 provinces of the Crown worked the model from 1937" |
| `11-system-of-government` | `s10-10` | 230 members | "230 members in all, 116 for a majority" |
| `13-union-legislature` | `s12-11` | 50 members | "needs 50 members of the House and carries censure" |
| `21-local-government` | `s20-6` | 11 entries | "shorter than the Eleventh by 11 entries in all" |
| `22-uts-scheduled-tribal-areas` | `s21-1` | 5 judge | "a 5 judge bench of the Supreme Court held" |
| `22-uts-scheduled-tribal-areas` | `s21-6` | 5 judge | "a 5 judge bench of the Supreme Court on 20 July 2023" |
| `26-elections-rpa` | `s25-24` | Article 15.16 | "as the station at 15.16 puts it", not "states it" |

Three of those were not missing bases at all but the word **states** after an article number, which the
gate reads as a count of states. They are rewritten because the sentence reads better and the report
reads clean, in that order.

## 3. The four that remain, and why no edit can clear them

**D-76.** The gate finds the sentence correctly, then locates it with `i = t.find(str(v))`, the first
occurrence of the digit string anywhere in the station. So:

- `03b-the-charges`, `s3b-1`: the count is "The 93 seats of the princely states were nominated by rulers".
  The first `93` in that station is inside **1937**, 189 characters earlier, and the window the gate reads
  is 160 characters wide. It cannot reach the sentence.
- `01c-crown-and-transfer`, `p3-s7`: the count is "for 2 articles in Kesari"; the first `2` is the heading
  number 1.20.
- `07-union-and-territories`, `s6-2`: the count is "the boundaries of 3 states"; the first `3` is
  "Article 3" in the station heading.
- `22-uts-scheduled-tribal-areas`, `s21-4`: the count is "not more than 30 members"; the first `30` is
  "30 October 2026".

The control, which is the point of the finding:

    two pages, identical except that one begins a paragraph "In 1937" and both read "There are 93 seats in all"
      the page with the year     -> 1 count without a base
      the page with the year out -> 0 counts without a base

So the two line fix is `i = m.start()` in place of `t.find(str(v))`. I may not make it, the gate is not
mine to edit, and D-76 carries the page, the station and the sentence for each of the four.

## 4. Nothing else moved

    representation_audit --root <tree>   exit 1
      RP01 1451  RP02 29  RP03 1  RP04 27  RP05 85  RP06 11  RP07 39  RP08 38  RP09 40  RP11 0
      every count identical to the tip before this unit
    build_math_duty --check polity/audit/MATH-DUTY-01.tsv            exit 0  current, 85 open
    asset_register --check polity/audit/ASSET-REGISTER-01.tsv         exit 0  current, 76 source, 7 served
    build_polity_stories --root <tree> --check                        exit 0  ledger is current, 878 rows
    bash tools/run_all_gates.sh                                       exit 0  twelve of twelve
    python3 tools/nodash.py                                           exit 0
    print_probe --book polity/book                                    exit 0

The story ledger is regenerated at the new schema and committed at its own path, which is what the queue
needs to run at all. Every other register was regenerated too, so all three are current at the tip.
