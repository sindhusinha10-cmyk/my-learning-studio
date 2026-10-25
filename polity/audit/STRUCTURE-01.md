# Structure of Chapter 01, and the rules for the split

Decided by the editor on 26 October 2026. This file governs the recut of the
chapter from two halves into three parts. `PROMPT-01-MASTER.md` part 6.0 carries
the story logic; this file carries the mechanics, the numbering and the order of
work.

Nothing in this file changes a fact. The split is a move, not a rewrite, and any
paragraph that changes during it is a defect.

---

## 1. The three parts

| Part | Range | The question | Opens on | Closes on | File |
|---|---|---|---|---|---|
| 1 | 1600 to 1757 | a licence becomes a power | the charter of 1600 | Plassey, June 1757 | `polity/01a-trading-company.html` |
| 2 | 1757 to 1857 | a power becomes a government | the diwani and the drain | the revolt and the transfer it forced | `polity/01b-company-rule.html` |
| 3 | 1857 to 1947 | a government becomes a constitution | the Queen's Proclamation | the transfer of power, and the graft to 1950 | `polity/01c-crown-and-transfer.html` |

Two old files become three:
`01-historical-background.html` (25,558 words, 47 figures) and
`01b-crown-rule.html` (54,419 words, 92 figures) are wound up, and both keep a
redirect page at their old address so that every existing link still lands.

**Why the cut falls there.** At 1757 the Company stops being a merchant that owns
warehouses and becomes a power that collects revenue. At 1857 it stops being a
power and becomes an office of the Crown. Those are the only two dates in the
period that change what the institution is, and a part boundary should be a
change of kind and not a change of year.

---

## 2. Where the cut falls in the text as it stands

The existing sections do not sit neatly on the two dates, so three of them are
re-cut. This is the only editorial work the split permits.

| Existing | Content | Where it goes |
|---|---|---|
| s1-0 | how the British arrived, 1600 to 1765 | split: the charter age to part 1; the diwani to part 2 |
| s1-1 | the starting point, 1600 to 1772 | split: the factory system to part 1; Plassey, Buxar and the drain to part 2 |
| s1-2 to s1-9 | 1773 to 1853 | part 2, unchanged |
| s1-10 | 1858 and the revolt | part 3, unchanged, and enlarged to the 1,500 word station |
| s1-10B to s1-18C | 1860 to 1947 | part 3, unchanged |
| s1-19 to s1-20 | the graft, 1935 to 1950 | part 3, at its end, as the closing bridge |
| s1-21 to s1-31 | the apparatus | follows part 3, outside the three parts |

The three re-cut sections are the only ones where a sentence may change, and each
change is logged in the merge receipts with the reason "cut at 1757".

---

## 3. Numbering

Section numbers follow the part: part 1 uses 1.x, part 2 uses 2.x, part 3 uses
3.x, and the apparatus uses 4.x. A reader who is told "section 2.4" knows the
period before opening the page.

| What | Old | New |
|---|---|---|
| Section id | `s1-14` | `p2-s4` |
| Section label | 1.14 | 2.4 |
| Figure id | `crown-rule-fig-55` | `p3-fig-12` |
| Figure label | Fig 55 | Part 3, Fig 12 |
| Plate | P9 | P9, unchanged, because plates are chapter wide |
| Table | none | `p2-t3` |

Three rules.

1. **Every old anchor survives as an alias.** The new file carries
   `<a id="s1-14"></a>` beside the new id, so an external link to the old anchor
   still lands on the right paragraph.
2. **Plates keep their numbers.** P1 to P27 are chapter wide and are cited in the
   plan, the brief and the acceptance tests. Renumbering them would break three
   documents.
3. **Figures renumber per part**, and the mapping table is published at
   `polity/work/01/30-figure-map.csv`. A caption that says "Fig 55" anywhere in
   prose is updated from that table, not by hand.

---

## 4. The migration, in order, with a gate at each step

This is stage 0 of the work, and it comes before the shelf and the register,
because the register is built against final section ids and building it twice is
waste.

| Step | Action | Gate |
|---|---|---|
| 0.1 | Publish `30-figure-map.csv` and the section map, from a script, before any file moves | the two maps cover every id in both old files |
| 0.2 | Create the three files, moving blocks byte for byte | `diff` of the concatenation against the old files shows only the expected cuts |
| 0.3 | Re-cut s1-0, s1-1 and the 1857 opening at the two dates, logging each changed sentence | the merge receipts name every changed sentence |
| 0.4 | Renumber sections, figures and tables from the maps | no duplicate id in any file, no anchor without a target |
| 0.5 | Write the two redirect stubs at the old addresses | both old URLs load and redirect in one step |
| 0.6 | Update `polity/index.html`, `polity/book/read.html` and the reading-time badges | three cards, one per part, badges computed at 200 words a minute |
| 0.7 | Run the three tools and the link check | `nodash`, `check_polity`, `platekit --test` all exit 0, and no broken internal link |

The badges, computed from today's text: part 1 about 35 minutes, part 2 about 120,
part 3 about 165. They will change once the parts are written, and they are
recomputed at the end, not carried forward.

---

## 5. The budget, per part

Floors, not ceilings. A part that comes in below its floor is under-written; a
part above its ceiling is repeating itself.

| Part | Stations | Movement sheets | Plates | Images | Words at delivery |
|---|---|---|---|---|---|
| 1 | the charter survey, then 2 stations | 6 | 6 | 6 | 9,000 |
| 2 | 8 stations | 14 | 10 | 12 | 24,000 |
| 3 | 6 stations, the graft, and the apparatus | 30 | 12 | 20 | 40,000 |

The chapter lands near 73,000 words of new and moved text against 79,977 today,
which is lower only because the movement sheets replace prose that repeats itself.
No fact leaves with that prose: part 5 of the brief governs, and the
reconciliation must still read zero dropped.

---

## 6. The sheets, by part

This is the work list. Names, not numbers, because a number is not a plan.

**Part 1, six sheets.** The Surat factory and the Mughal firman; the interlopers
and the Act of 1694; Bombay, and the Company as a landlord; Calcutta and the three
presidencies; the French in the Carnatic; Plassey.

**Part 2, fourteen sheets.** Buxar; the famine of 1770; the dual government and
the drain; Nandakumar; Cossijurah; the Sannyasi and Fakir risings; Vellore; the
Paika rising; the Bhil risings; the Bundela rising of 1842; the Santhal hul;
Mangal Pandey and Barrackpore; Meerut to Delhi; Kanpur, Lucknow, Jhansi and
Gwalior, with the Central Provinces column inside it.

**Part 3, thirty sheets.** The indigo revolt; Pabna; the Deccan riots; the Munda
Ulgulan; the partition of Bengal and Swadeshi; the Simla deputation; Surat;
Champaran; Kheda; Rowlatt; Jallianwala; Khilafat with Non-Cooperation as one
sheet; Chauri Chaura; Moplah; Eka; Rampa; the flag satyagraha at Jabalpur;
Bardoli; the Simon Commission; the Nehru Report; Lahore; Dandi; Dharasana; the
three Round Tables; the Communal Award and the Poona Pact; the ministries of 1937;
Tripuri; the August Offer and Cripps; Quit India; the INA trials; the RAN and RIN
mutinies; the Cabinet Mission; Direct Action Day; the interim government; the
Mountbatten plan; the integration of the states.

Two of these are stations and not sheets, and both are already written: the
Round Tables and the ministries of 1937.

---

## 7. What the split must not do

1. **No rewriting.** A moved paragraph is a moved paragraph. If a sentence has to
   change at a cut, the change is logged.
2. **No new fact, no lost fact.** The register comes after the split, and the
   split itself must be provably neutral, which is why 0.2 is a diff.
3. **No renumbering twice.** The maps are built once, at 0.1, and every later
   change is a row in the map and not an edit in the file.
4. **No touching the audit folder.** `polity/audit/` is the auditor's, including
   this file.

---

## 8. Rulings of 26 October, after the implementor's measurement

The implementor reported that stage 0 could not start: the chapter has 41 sections
and no seam at 1757 that can be opened without moving prose, and it asked for one
of three options. Three rulings follow, and the first also corrects a contradiction
that was in this file.

**8.1 The seam is 1757, and the surgery is authorised.** Option (b). The editor
decided the three parts, and a split that quietly moves the boundary to 1772 in
order to keep a mechanical rule would be the tail wagging the dog. Part 1 ends on
Plassey, and the material that belongs to the diwani crosses into part 2:

- the paragraph opening "Before the statutes there is the transaction that made
  them necessary";
- the treaty of Allahabad, 1765;
- the figure that carries it;
- the settlement of 1765 in rupees.

That is about 950 words and four figures, and it is a cut, not a rewrite: every
sentence that changes is named in `polity/work/01/21-merge-receipts.md` with the
reason "cut at 1757".

**8.2 The contradiction this exposed, now corrected.** Part 6.0 of the brief said
that part 1 ends "with the Company holding a province's revenue", while the part
table said part 1 closes on Plassey. Both cannot be true, because the revenue
arrives in 1765. The ruling: the victory closes part 1, the revenue opens part 2,
and the brief has been corrected to say so. An implementor who noticed this and
said nothing would have produced a part 1 that argued with its own last page.

**8.3 The order is two commits, not one.** The neutrality rule is kept and the
surgery is isolated.

| Commit | Content | Proof |
|---|---|---|
| 0.a | the mechanical move at the 1773 seam, all 41 sections whole, no prose touched | `diff` of the concatenation against the two old files shows only the cuts and the moved blocks |
| 0.b | the cut at 1757: the four items above cross into part 2, each with its receipt | one receipt per item, four receipts, and the reconciliation at zero dropped |

Splitting it this way means the reviewer can verify the mechanical move as a
mechanical move, and then read the surgery as an editorial decision with a paper
trail, instead of having both tangled in one diff.

**8.4 The slugs are these three**, and they come from this file and not from the
implementor's proposal:

```
polity/01a-trading-company.html      1600 to 1757
polity/01b-company-rule.html         1757 to 1857
polity/01c-crown-and-transfer.html   1857 to 1947
```

Two reasons the proposed `01a-charter-age`, `01b-company-statutes`,
`01c-crown-rule` are not taken. The old file for the second half of the chapter is
already named `01b-crown-rule.html`, so a new `01c-crown-rule` would put the same
words in two filenames and confuse every redirect. And a filename should say the
range, not the institution: the reader who sees `01c-crown-and-transfer` knows
where it begins and where it ends.

**8.5 What the implementor has already fixed, verified by the auditor.** Read from
`2b5ca21`: the Hoare caption is corrected, the badges now read 133 and 280 minutes,
and the three orphaned images are deleted. Those were findings F9 and part of the
image schedule, and they are closed.

**8.6 What has not moved, measured against its own new text.** The same probe that
produced `MISSED-FACTS-01.md` was run against the chapter at `2b5ca21`, which is
1A at 24,942 words and 1B at 56,543. All thirty priority one absences are still
absent, including Champaran, Kheda, Bardoli, Moplah, Eka, Chauri Chaura, Khilafat,
the four graft articles, the four Madhya Pradesh rows and eight of the named
women. The 2,124 words added to 1B are not the movements, and the movements are
where the chapter's marks are.
