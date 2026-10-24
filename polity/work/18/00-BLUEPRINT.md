# Chapter 17 · Emergency Provisions

Blueprint written before prose, as the standing method requires. The chapter file is
`polity/book/src/18-emergency.html`. The legacy page stays in `polity/src/`.

## 1. What the chapter has to settle

1. Why Part XVIII exists at all, and Ambedkar's answer that this Constitution can be federal or
   unitary according to the time.
2. Article 352: the grounds after 1978, the Cabinet in writing, the one month approval, the six
   month cycle, the disapproval route and the absence of any outer limit.
3. What a national emergency actually changes in the executive, the legislative lists, the revenue
   sharing and the life of the House.
4. Articles 358 and 359: the difference between a right suspended and a remedy suspended, and the
   exception for Articles 20 and 21.
5. Article 356 and Article 365: the two month approval, the three year ceiling, the two conditions
   for extension beyond a year, and the effect on the High Court.
6. Bommai 1994: six propositions, and the two halves of the holding that every later government
   uses.
7. Article 360, which has never been used, and what a financial emergency would do.
8. The criticism from the Assembly, and the record of use: three national emergencies, more than a
   hundred and twenty five proclamations under Article 356, no financial emergency.
9. Madhya Pradesh: the proclamation of December 1992 and its place in the Bommai holding.

## 2. Source

- `polity/corpus/18-laxmikanth.txt` (7,466 words): chapter 17 of the shelf, Emergency Provisions,
  including the comparison table of 352 against 356 and the Assembly criticism.
- `polity/corpus/19-laxmikanth.txt` for the Sarkaria Commission's recommendations on Article 356.
- Outside the shelf, marked with the double dagger: the Jammu and Kashmir proclamation of June 2018
  and its end in October 2019; the Madhya Pradesh dates of December 1992; the election of November
  1993; and the judgment of 11 March 1994.

## 3. Sections

| # | Section | Figures |
|---|---|---|
| 17.0 | A chapter written for the worst case | none |
| 17.1 | The three proclamations | `ch18-three` (tree) |
| 17.2 | Article 352: grounds and the cabinet | none |
| 17.3 | The clock: approval, continuance, disapproval | `ch18-clock` (flow) |
| 17.4 | What changes | `ch18-toggle` (delta) |
| 17.5 | Fundamental rights: 358 and 359 | `ch18-fr` (stack) |
| 17.6 | Article 356 and Article 365 | none, table |
| 17.7 | Bommai, and the six propositions | none |
| 17.8 | Article 360 | none |
| 17.9 | The criticism, and the record | none |
| 17.10 | Nineteen months and the repair | `ch18-story` (plate) |
| 17.11 | Five dates | `ch18-timeline` (timeline) |
| 17.12 | Madhya Pradesh, December 1992 | `ch18-mp` (cascade) |
| 17.13 | Current affairs, two windows | none |
| 17.14 | The card, and what the chapter admits | none |

## 4. The Madhya Pradesh angle

The state's own case is the 1992 proclamation: the dismissal of 16 December 1992, the election of
November 1993 and the Bommai judgment of 11 March 1994, which upheld the dismissal on the ground of
secularism while laying down the rules that now restrain every future proclamation. The chapter uses
the state because the holding was made on it, not because the state is an example of misuse.

## 5. Traps to state explicitly

1. A national emergency may be proclaimed before the event, on an apprehension of imminent danger.
2. The proclamation needs the Cabinet's written recommendation since 1978.
3. A disapproval resolution needs the Lok Sabha only, and a simple majority.
4. Article 358 suspends Article 19 by itself, and only for a war or external aggression since 1978.
5. Article 359 suspends enforcement only, and never of Articles 20 and 21.
6. President's rule needs a simple majority, not a special one.
7. President's rule cannot touch the High Court.
8. The three year ceiling applies to Article 356 and not to 352 or 360.
9. A financial emergency has no maximum duration and needs no repeated approval.

## 6. Checks before commit

`check_chapter` clean on all ten counts, `figcheck` clean for the seven new figures, `check_polity`
clean, no dash in the built page, every number sourced or marked, and every figure rendered and read
as an image before commit.
