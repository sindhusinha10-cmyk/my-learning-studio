# Chapter 16 · The High Courts

Blueprint written before prose, as the standing method requires. The chapter file is
`polity/book/src/17-high-courts.html`. The legacy page stays in `polity/src/` as superseded material
and is not deleted.

## 1. What the chapter has to settle

1. The twenty five High Courts: which are common, which territory has its own, and where the others
   sit.
2. Composition and appointment, including the difference between the constitutional text and the
   collegium that now decides.
3. Tenure at sixty two, removal by the same route as a Supreme Court judge, and transfer, which is
   the one power that touches a judge without a hearing.
4. The acting, additional and retired judge, which are three different provisions with three
   different limits.
5. The nine safeguards of independence, and the two that are peculiar to this court: the pension on
   the Consolidated Fund of India and the bar on practice except in the Supreme Court and other High
   Courts.
6. Jurisdiction: original, writ, appellate, supervisory, control over subordinate courts, court of
   record and judicial review, with the writ power of Article 226 shown against Article 32.
7. The subordinate judiciary under Articles 233 to 237, and the district judge who is also the
   sessions judge.
8. The five statutory courts: family courts, lok adalats, permanent lok adalats, gram nyayalayas and
   commercial courts.
9. Madhya Pradesh: the court at Jabalpur, its benches, its sanctioned strength of fifty three and the
   working strength of thirty three in September 2026, and its thirtieth Chief Justice.

## 2. Source

- `polity/corpus/17-laxmikanth.txt` (13,363 words): chapter 34 of the shelf, High Court, and the
  chapters on subordinate courts, lok adalats, family courts, gram nyayalayas and commercial courts.
- Outside the shelf, marked with the double dagger: the transfer of Justice Alpesh Yeshvant Kogje
  from Gujarat and his oath on 10 September 2026 as the thirtieth Chief Justice; the sanctioned and
  working strength of the Madhya Pradesh High Court; the new criminal codes of 2024; and the
  appointment of the twenty ninth Chief Justice in July 2025.

## 3. Sections

| # | Section | Figures |
|---|---|---|
| 16.0 | The court below the Court | none |
| 16.1 | Twenty five courts, three of them common | `ch17-common` (tree) |
| 16.2 | Composition and appointment | none |
| 16.3 | Qualification, oath, salary, pension | none |
| 16.4 | Tenure, removal and transfer | `ch17-transfer` (flow) |
| 16.5 | Acting, additional and retired judges | none |
| 16.6 | The nine safeguards | none, table |
| 16.7 | Jurisdiction, and the writ that is wider below | `ch17-writ` (stack) |
| 16.8 | A colonial court continued | `ch17-delta` (delta) |
| 16.9 | The subordinate judiciary | `ch17-below` (cascade) |
| 16.10 | Five courts Parliament invented | `ch17-statutes` (demand, plate) |
| 16.11 | The court that moved | `ch17-story` (plate) |
| 16.12 | Five dates | `ch17-timeline` (timeline) |
| 16.13 | Madhya Pradesh: Jabalpur, Indore, Gwalior | `ch17-mp` (bars) |
| 16.14 | Current affairs, two windows | none |
| 16.15 | The card, and what the chapter admits | none |

## 4. The Madhya Pradesh angle

The state's court is the oldest institution in this chapter with a continuous history: Letters Patent
of 2 January 1936 at Nagpur, the principal seat moved to Jabalpur on 1 November 1956, the benches at
Indore and Gwalior made permanent on 28 November 1968, and half the districts lost to the new High
Court of Chhattisgarh in 2000. The strength is a figure, fifty three sanctioned against thirty three
working, because composition data belongs in a drawing.

## 5. Traps to state explicitly

1. The writ jurisdiction of a High Court is wider than that of the Supreme Court, not narrower.
2. A High Court judge retires at sixty two and a Supreme Court judge at sixty five.
3. The salary of a High Court judge is charged on the state Consolidated Fund but the pension on the
   Consolidated Fund of India.
4. A High Court's jurisdiction under the Constitution cannot be curtailed by Parliament or by a state
   legislature.
5. The conduct of a judge cannot be discussed in a legislature except on a removal motion.
6. An additional judge is appointed for a period not exceeding two years, and neither an additional
   nor an acting judge can hold office past sixty two.
7. Only the transferred judge may challenge a transfer.
8. The power of superintendence under Article 227 does not extend to military courts.

## 6. Checks before commit

`check_chapter` clean on all ten counts, `figcheck` clean for the nine new figures, `check_polity`
clean, no dash in the built page, every number sourced or marked, and every figure rendered and read
as an image before commit.
