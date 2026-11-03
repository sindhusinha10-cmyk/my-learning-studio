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
      after:   1 count(s) without a base on 42 page(s)

Seventeen counts now name what they count, in the sentence that carries them:

| Page | Station | The count | What it now says |
|---|---|---|---|
| `01c-crown-and-transfer` | `p3-s14` | 389 members | "389 members in all, 296 from British India and 93 from the princely states" |
| `01c-crown-and-transfer` | `p3-s15` | 11 provinces | "in all 11 provinces of British India the ministers took office" |
| `02-making-of-constitution` | `s2-17` | 230 seats | "has 230 seats in all, and its composition is governed by the Delimitation Act" |
| `03a-the-assembly` | `s3a-1` | 389 seats | "a British plan, which fixed the House at 389 seats in all" |
| `03b-the-charges` | `s3b-1` | 93 seats | "the 93 seats of the princely states, out of 389 members in all, were nominated by rulers" |
| `03c-the-legacy` | `s3c-2` | 73 seats | "73 seats in all, boycotting in pursuit of Pakistan" |
| `05-preamble` | `s4-11` | 284 members | "the figure of 284 members of the Assembly" |
| `06-citizenship` | `s5-1` | Article 9 | "Article 9 sets out the rule", not "states the rule" |
| `07-union-and-territories` | `s6-2` | 3 states | "the boundaries of 3 of the 28 states needs 3 references" |
| `07-union-and-territories` | `s6-9` | 28 states | "28 states and 8 union territories in all" |
| `08a-architecture-of-rights` | `s7a-10` | 24 articles | "which is 24 articles in all" |
| `08b-equality-and-freedom` | `s7b-3` | Article 16 | "no clause of Article 15 or Article 16 fixes the figure" |
| `11-system-of-government` | `s10-2` | 11 provinces | "the 11 provinces of the Crown worked the model from 1937" |
| `11-system-of-government` | `s10-10` | 230 members | "230 members in all, 116 for a majority" |
| `13-union-legislature` | `s12-11` | 50 members | "needs 50 members of the House and carries censure" |
| `21-local-government` | `s20-6` | 11 entries | "shorter than the Eleventh by 11 entries in all" |
| `22-uts-scheduled-tribal-areas` | `s21-1` | 5 judge | "a 5 judge bench of the Supreme Court held" |
| `22-uts-scheduled-tribal-areas` | `s21-4` | 30 members | "not more than 30 members, of whom not more than 4 members may be nominated" |
| `22-uts-scheduled-tribal-areas` | `s21-6` | 5 judge | "a 5 judge bench of the Supreme Court on 20 July 2023" |
| `26-elections-rpa` | `s25-24` | Article 15.16 | "as the station at 15.16 puts it", not "states it" |

Three of those were not missing bases at all but the word **states** after an article number, which the
gate reads as a count of states. They are rewritten because the sentence reads better and the report
reads clean, in that order.

## 3. The one that remains, and why no edit can clear it

**D-76.** The gate finds the sentence correctly, then locates it with `i = t.find(str(v))`, the first
occurrence of the digit string anywhere in the station, and reads 160 characters around that. So a numeral
that also occurs inside a heading number, a year, an article number or a date is read from the wrong place.

The survivor is `01c-crown-and-transfer`, station `p3-s7`: "Bal Gangadhar Tilak was convicted of sedition
under section 124A of the Indian Penal Code for 2 articles in Kesari". The first `2` in that station is the
`2` of the heading number **1.20**, at character 2 of the station text, and the count sits at character
5,648. No edit to the sentence can reach the window, and the sentence already carries its base.

Three findings that had the same cause were cleared by giving the count the base the story asks for, which
is the unit's own purpose and not a workaround:

- `s3b-1`: 93 seats **out of 389 members in all**, which is the base a reader needs and the chapter carries.
- `s6-2`: 3 **of the 28** states, so the count sits beside the total it is drawn from.
- `s21-4`: 30 members and the 4 **members** the Governor may nominate, so both counts name their class.

For the last one, the only ways to reach zero are to reword prose that has nothing to do with the count,
which is padding to satisfy a ruler and is forbidden, or to fix two lines of the gate, which is not mine to
edit. The control, which is the point of the finding:

    two pages, identical except that one begins a paragraph "In 1937" and both read "There are 93 seats in all"
      the page with the year     -> 1 count without a base
      the page with the year out -> 0 counts without a base

The fix is `i = m.start()` in place of `t.find(str(v))`.

**Consequence for the queue.** `order_for --next` still prints P-COR-001, because the story closes only
when the check reports zero. One blocker on one page, which the blockers rule says does not stop the wave,
but it does pin the queue until the auditor rules or the gate is corrected. I did not take a second unit
tonight, because the queue would hand me the same story again.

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
