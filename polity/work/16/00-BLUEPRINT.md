# Chapter 15 · The Supreme Court

Blueprint written before prose, as the standing method requires. The chapter file is
`polity/book/src/16-supreme-court.html`. The legacy page `polity/src/16-supreme-court.html` stays
where it is as superseded material and is not deleted.

## 1. What the chapter has to settle

1. Why the Court is called the most powerful in the world, and what Articles 124 to 147 actually
   give it.
2. How many judges there are, who raised the number, and why the number is a statute and not a
   constitutional figure.
3. Appointment: the word consultation and the four cases that changed its meaning, the collegium,
   the Commission of 2014 and the memorandum of procedure that was never settled.
4. Qualifications, oath, salary, tenure, the removal procedure and the one attempt that failed.
5. The acting, ad hoc and retired judge, which the shelf treats in a page and prelims asks as a
   difference between three articles.
6. Jurisdiction sorted by who else may act: exclusive original, concurrent writ, appellate, special
   leave, advisory, review, curative.
7. Judicial review, activism and PIL, separated from one another because they are three different
   things that are always taught together.
8. The five safeguards of independence, and which of them is loose.
9. Madhya Pradesh: the cases from the state that reached the Court, and the High Court at Jabalpur
   through which they travelled.

## 2. Source

- `polity/corpus/16-laxmikanth.txt` (33,367 words): chapter 26 of the shelf, Supreme Court, with the
  composition table, the consultation cases, the jurisdiction heads, judicial review, activism, PIL
  and the doctrines.
- Outside the shelf, marked with the double dagger: Surya Kant as the 53rd Chief Justice from
  24 November 2025; the split verdict of 23 September 2026 on the Election Commissioners Act and the
  suggestion of a permanent Constitution Bench; the seven judge references of September and October
  2026; the Article 142 order of 1 September 2026; the Madhya Pradesh matters in the state block.

## 3. Sections

| # | Section | Figures |
|---|---|---|
| 15.0 | The most powerful court, and why | none |
| 15.1 | Composition, and the seven increases | `ch16-strength` (bars) |
| 15.2 | Appointment and the word consultation | `ch16-consultation` (cascade) |
| 15.3 | Qualifications, oath, salary, tenure, removal | `ch16-removal` (flow) |
| 15.4 | Acting, ad hoc and retired judges | none |
| 15.5 | Seat, procedure, court of record | none |
| 15.6 | Jurisdiction in three groups | `ch16-jurisdiction` (tree) |
| 15.7 | Judicial review, activism, PIL | none, table |
| 15.8 | The five locks | `ch16-independence` (stack) |
| 15.9 | The amendment that lasted a year | `ch16-story` (plate) |
| 15.10 | Five dates | `ch16-timeline` (timeline) |
| 15.11 | Madhya Pradesh in the Court | `ch16-mp` (demand, plate) |
| 15.12 | Current affairs, two windows | none |
| 15.13 | The card, and what the chapter admits | none |

## 4. The Madhya Pradesh angle

The state block is built from matters a reader in Bhopal knows: the gas tragedy compensation and the
curative petition that followed, the recruitment scandal the Court supervised, the floor test it
ordered in March 2020, and the petition on the Governor's continuance that is pending in the High
Court. Each is stated with the year and marked where it comes from outside the shelf.

## 5. Traps to state explicitly

1. The writ jurisdiction of the Supreme Court is narrower than that of a High Court, not wider.
2. Special leave under Article 136 does not extend to a court martial.
3. A reference under Article 143 may be refused in the first category and must be answered in the
   second.
4. Review lies to the same bench and within thirty days; curative is a judicial invention with no
   article of its own.
5. No Supreme Court judge has ever been removed.
6. The retirement age is sixty five for the Supreme Court and sixty two for a High Court.
7. The Court of Record power includes contempt of subordinate courts and tribunals.
8. The Commission of 2014 was struck down, and the amendment that created it was voided with it.

## 6. Checks before commit

`check_chapter` clean on all ten counts, `figcheck` clean for the eight new figures, `check_polity`
clean, no dash in the built page, every number sourced or marked, and every figure rendered and read
as an image before commit.
