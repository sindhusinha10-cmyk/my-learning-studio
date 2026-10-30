# The plates and the images for current affairs: what to draw, and what may not be drawn

**STATUS: proposed. Auditor 2 proposes, the planner rules, the implementor draws. Planner seed, 31 October 2026.**
**The governing policy is `polity/blueprints/IMAGE-AND-SVG-POLICY-01.md`. This file does not overrule it.**

## 1. Three rulings the plan works inside

1. **No raster image is made until the publisher rules.** Every plate below is **vector, drawn in the page, built by a `figkit` layout**, and the 57 retired images are not revived to illustrate current affairs.
2. **A plate is proposed only where it teaches something a sentence cannot.** The usual test: **a sequence, a proportion, a change over time, or a map.** If the fact is a single date, it is a sentence, not a plate.
3. **Every plate carries its facts in words inside its own key**, and a caption of fifteen words or more, per the self containment standard. **A colour with no word beside it is not allowed.**

## 2. The twelve plates to propose, and what each must carry

**Each row says the carrier type, the station, and the facts that must be in words inside the plate.**

| # | Plate | Carrier | Serves | Facts that must be in words |
|---:|---|---|---|---|
| **1** | **The 2020 to press timeline**, 20 to 30 anchors, one row a year, the State's rows marked | timeline | Appendix A, `sA-0` | every anchor's date and one line; the legend saying what the State mark means |
| **2** | **The amendment ladder after 1950**, the 106 acts, the last ten opened out | ladder | `10` and `04g` | the number, the year, the Articles touched for the last ten |
| **3** | **The 106th Amendment route**: assent, the census, the delimitation, the seats | flow | `26` | the four conditions and which one is pending |
| **4** | **Electoral bonds, the scheme before and the position after 15 February 2024** | two column comparison | `26` and `16` | who could buy, who could see, what the Court held, what the State Bank had to do |
| **5** | **The Governor's assent, four cases and four timelines** | timeline with cases | `14` | the State, the days elapsed, the holding |
| **6** | **The Finance Commission chain**: the 15th, the 16th, the share, the grants | flow | `19` and `23` | the percentages, the years, the grant heads |
| **7** | **Ken-Betwa**: the two basins, the dam, the canals, the districts displaced | map | `20` | the river names, the districts, the area, the displacement figure with its source |
| **8** | **The census and delimitation calendar**, 2026, 2027, 2036 | timeline | `26` and `19` | every date, and what happens if a date slips |
| **9** | **The data protection chain**: the Act, the Board, the obligations, the gap | flow | `08a` and `25` | the sections relied on, and that the Board is not constituted |
| **10** | **The reserved seats for women**: 543, 33 per cent, the three conditions | bar and condition strip | `26` | the numbers, the conditions, the date of assent |
| **11** | **The State's five groups**, one strip, 20 rows, dated | index strip | Appendix A, `sA-2` | the five group names and the row count under each |
| **12** | **The Special Intensive Revision**, the stages a roll goes through | flow | `26` | the stage names, the deadlines, the appeal route |

**Twelve plates, and no more.** A plate that does not appear above is not drawn in this plan; it is proposed in a row of its own and ruled before drawing.

## 3. What these plates may not take from the allowance ledger

**The ledger is at 93 lines and may only shrink.** So:

- **A new current affairs plate is not an allowance line.** It clears `check_plate_context --strict` by declaring its slots and entries, and it clears `check_render` at 11 pixels by design.
- **If a plate trips a structural check**, the line must be paid for by retiring one from a plate that R8 has fixed, and the report names both.
- **A new plate built in R9 or R12 cannot carry an allowance line at all**, because there is none to give.

## 4. The image question, in one page, so the publisher can rule once

**Facts that would suit a photograph, and are therefore the exact cases where the ruling matters:**

| Would a picture help? | Where | The rule if the ruling is yes | The rule if the ruling is no |
|---|---|---|---|
| the 2023 opening of a scheme in Bhopal | `09` State paragraph | a scene plate with six pins and a source per pin | the paragraph alone |
| the 2025 panchayat poll process | `21` | the same | the paragraph alone |
| the 2024 Parliament session | `13` | the same | the paragraph alone |

**My recommendation, and it does not need a picture:** all three are better served by a **vector plate with a date strip and a source line**, because a photograph carries no fact a reader can quote in an answer, and every picture costs a register row, a sha256, and a permission.

## 5. Acceptance for this file

1. **Twelve plates proposed**, each with a carrier type, a station, and the words its key must carry.
2. **Zero raster images proposed.**
3. **Zero allowance lines requested.**
4. **Every plate's facts already exist as register rows**, so a plate never invents a fact the text does not carry.
5. **Each plate is checkable**: a reader can name the fact it teaches without reading the chapter.
