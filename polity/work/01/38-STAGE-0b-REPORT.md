# Stage 0.b: the cut at 1757, reported

One page. Commit 0.b of the recut, 26 October 2026, after `cdcfaa8`.

## What this commit is

Part 1 is called 1600 to 1757 and ended in 1772, because the section titled "the starting
point, 1600 to 1772" carried the charter age and the diwani in one body. This commit cuts it
where the ruling of 26 October put it: the victory closes part 1, the revenue opens part 2.

| | before | after |
| --- | --- | --- |
| sections | 41 | 43 (two new at the head of part 2) |
| part 1 | 1600 to 1772, 2,422 words | 1600 to 1757, 2,808 words built, 9 figures |
| part 2 | 1773 to 1853, 8 sections | 2.1 the diwani 1765, 2.2 the starting point 1772, then 2.3 to 2.10 |
| part 3 | 31 sections | 31 sections, unchanged, four of its references shifted |

Nothing is rewritten. Blocks are selected by index and each one has to match a signature, so
the script refuses rather than moving the wrong paragraph. Every block keeps its own text,
its own order relative to its neighbours, and its own figures.

## The four items, and the five that followed them

| receipt | item | words | pictures |
| --- | --- | --- | --- |
| R9 | "Before the statutes there is the transaction that made them necessary" | 89 | 0 |
| R10 | the treaty of Allahabad, 1765, its two paragraphs and the Buxar plate | 209 | 2 |
| R11 | the figures that carry it, `ch01-allahabad` and `ch01-money1765` | 0 | 2 |
| R12 | the settlement of 1765 in rupees, the four-stream table and the salt story | 340 | 0 |
| R13 | five blocks the ruling did not name, and why each had to cross | 988 | 6 |

The ruling estimated 950 words and four pictures. The four named items came to 493 words and
two pictures, and 988 more words and six more pictures crossed with them, because a part that
ends in 1757 cannot then spend 800 words on 1772. R13 names each of the five with a reason, so
the auditor can accept or send back any one of them without unpicking the rest.

## The proof

    python3 tools/figure_map.py --report
    139 old figures, 139 new figures, 139 mapped, 0 unmatched

    python3 tools/check_polity.py
    checked 39 pages, 578 diagrams
    all clean

    python3 tools/fact_register.py --check
    1137 rows, 0 not found on their page

    python3 tools/gap_scan.py
    139 checked, 37 absent, 18 thin, 84 present

    python3 tools/nodash.py
    no dashes on the served surfaces

    python3 tools/platekit.py --test
    platekit self test: 7 checks passed

Running text 79,969 words before the cut, 79,987 after. The 18 are the two new headings. The
figure map again matches on captions, so it would fail if a picture had been dropped instead
of moved, and 578 diagrams is the same count for the third time running.

## Two references repaired because the numbers moved under them

1. The Nagpur row in the Madhya Pradesh section said the doctrine of lapse is described in
   §1.5, the Charter Act of 1793. It is described in the Act of 1853, now §2.10. The error
   predates the split; the split is what made it visible.
2. Part 3's first section carried `data-nav="The map, second half"`. It reads "The map, part 3".

## Where the chapter now stands

| part | file | words | figures | sections | badge |
| --- | --- | --- | --- | --- | --- |
| 1 | `polity/01a-trading-company.html` | 2,808 | 9 | 2 | 15 min |
| 2 | `polity/01b-company-rule.html` | 21,702 | 38 | 10 | 118 min |
| 3 | `polity/01c-crown-and-transfer.html` | 55,477 | 92 | 31 | 280 min |

Part 1 is thin against the 9,000 word budget in the structure file, and thin is the honest
state of it: the charter age was always the shortest part of this chapter and will be grown by
the six sheets the structure file names, from the Surat factory to Plassey. That is stage 1
work and not stage 0 work.

## The question this stage ends on

One line, because the ruling answered everything else: **R13 moved 988 words and six pictures
beyond the four items you named, because the alternative was a part that says 1757 and then
explains 1772. Confirm the five, or name the ones to send back to part 1, and I will move them
and reissue the receipts.**
