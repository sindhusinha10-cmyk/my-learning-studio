# Ruling 01, what a converted panel page is, relative to the station's prose

Question put to the auditor on 27 October 2026, before panel round 1: does a converted page
replace the station's prose, precede it, or collect at the end of the part?

**Ruling: it replaces the prose. A station that has been converted is the page, plus its two
sentence rails, plus its glossary strip, plus its answer box, plus the BY HAND block. There
is no trailing prose and no leading prose.** The other two readings are refused, and one of
them for a reason that has nothing to do with taste.

This ruling was not reached from the grammar. It was reached by measuring my own models, and
they fail. Section 3 is the evidence and it changes what the implementor is allowed to copy.

---

## 1. Why not "precede it, prose stays"

Because it is repetition, and repetition is the one thing the standard locks.

The editor's rule is "no word ceiling but no repetition". A page that sets out the same
facts the following paragraphs then narrate in sentences is the definition of repetition: the
candidate reads the four streams in a matrix and then reads them again as prose, and the
second reading earns nothing. The station grows from 2,614 words to roughly 3,400, the
chapter grows by 45 stations' worth of duplicate, and the reading time rises by the largest
amount in the project while the information content is unchanged. "Nothing is lost" is true
and it is not a defence, because nothing is gained either.

There is a second reason, and it is the one that decides it. A visual that precedes an
explanation is read as decoration, and decoration is skipped. A visual that *is* the
explanation gets read, because there is nothing else on the page. The 45 spreads only earn
their keep if the candidate cannot get the fact without them.

## 2. Why not "a separate panel section at the end of the part"

Because it detaches the drawing from the place where it earns marks.

Every station answers why, what happened, what changed, how it links to 1950. A page that
sits at the end of part 3 answers those four questions about part 3 in general, which is the
revision-atlas job and not the teaching job. It also creates a second mass of 45 pages that
is verified nowhere near the prose it came from, and it makes the chapter two documents that
must be kept in agreement by hand. That is the maintenance failure I have been trying to
remove all month.

The atlas instinct is sound and it already has an owner: 4.11, "The map for revision: eight
stages, fifteen statutes, twelve numbers", and 3.15, "Category by category". If the editor
wants a consolidated visual revision layer, it belongs in those two stations, built from the
45 converted pages, and it is a later round.

## 3. The evidence that made this hard: my models lose facts

The panel grammar was proven twice, on `page-revenue-1772.svg` (station `p2-s2`) and
`page-1919.svg` (station `p3-s10`). Both were built to a word budget. Neither had ever been
checked against the station's numbers until today, because no instrument existed to check it.

New instrument, `polity/audit/prototypes/fact_coverage.py`, one command:

```
python3 polity/audit/prototypes/fact_coverage.py <chapter.html> <station-id> <page.svg>
```

It reports every numeral in the station's prose and tables that is not on the page, and exits
1 if any are missing, so it can gate a turn. Numerals that are figure references are excluded.
It over-reports slightly (page furniture and list numbering appear as numbers), so each line
is read, not merely counted.

| Model page | Station | Numbers in the station | Missing from the page |
|---|---|---|---|
| `page-1919.svg` | `p3-s10` | 56 | **13** |
| `page-revenue-1772.svg` | `p2-s2` | 22 | **12** |

Reading the lines rather than the totals, and discarding furniture (`80 3 the close` is a
footer, `4 ·`, `5 ·`, `6 ·` are list numbering, `200 words` is a marking note):

**Lost from the 1919 page:** 120 members of the Chamber of Princes, 108 princes and 12
representatives; 26 official seats in the Legislative Assembly; 379 dead at Jallianwala Bagh;
the Lee Commission of 1924 and the Public Service Commission of 1926; the war from 1914;
1858 as the start of the five-instrument cascade; 1950, the Preamble's colonial ancestor.

**Lost from the 1772 page:** the Court of Directors' 24 members; the Dutch share of the
American tea market at 85 per cent; 1600 as the charter year; the First Anglo-Mysore War,
1766 to 1769; the 1767 demand of Parliament; the Bengal famine of 1769 and 1770.

That last one matters more than the other eleven. The famine figure is locked to a single
statement in this chapter, and the page that was supposed to be its showcase does not state
it. The candidate who revises from my model page alone does not know the famine happened.

So: the models are not compliant models. They are proofs of the grammar, which is a
different thing and was the job asked of them at the time. The implementor must build the
three pilot stations from the grammar plus the fact list plus `fact_coverage`, and must not
treat either prototype as an approved template for content coverage.

## 4. What replaces the prose, exactly

A converted station contains, and contains only:

1. **The page**, inline SVG or a figure with a link, rendered and inspected as a PNG.
2. **Two sentence rails**, 20 words each, the only full sentences in the body.
3. **The glossary strip**, one gloss per term, twelve words maximum, first use only.
4. **The answer box**, 120 words, in the form the answer is written in, with marks.
5. **The BY HAND block**, untouched, where the station has one.

Everything else goes: the narrative paragraphs, the "why it happened" commentary, the
repetitions between plate and prose, the tables whose content the matrix now carries. Git
history is the archive, and the fact list is the manifest.

The one concession to the "precede it" reading, and it is narrow: **the causal argument
survives, but it survives inside the answer box.** "Why it failed" is not a paragraph after
the page; it is 120 words of the written answer, with the reason numbered. That is the
difference between compressing an argument and dropping it.

## 5. The four conditions, all four or the station is not converted

1. `polity/work/01/42-facts-<station>.csv` exists, one row per fact, every row `placed`.
2. `fact_coverage.py` exits 0 for the station and the page, with the furniture read off and
   named in the report. Any genuine missing number is a cell to add, not a note to me.
3. The station still holds its rails, glossary, answer box and BY HAND block. A page with no
   answer box is a poster.
4. The gates still pass: `check_polity.py` clean, `nodash.py` clean, clarity 0 flags,
   `numbers_agree.py --strict` 0 new.

A station that fails condition 2 keeps its prose until it passes. That is not option B; it is
a station that has not been converted yet.

## 6. What this changes in the round 4 dispatch

- The two prototype pages are demoted from model to grammar reference. Copy the layout, never
  the coverage.
- `fact_coverage.py` is added to the acceptance tests, and it is the one that decides.
- I will rebuild both prototypes to pass condition 2 myself, in `polity/audit/prototypes/`,
  and publish the corrected versions. That is auditor work and it does not block the pilot:
  the pilot's coverage is checked against its own station, not against my pages.
- The 45-spread count stands at 0. Replacing prose is what makes it a count of 45; under
  either refused reading it would be a count of 90 or of 45 decorative pages.
