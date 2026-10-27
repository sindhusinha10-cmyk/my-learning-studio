# VALIDATION 02 · the implementor's return at `45a5243`

**Date.** 27 October 2026.
**Validated.** `origin/arena/fee670f7-mp` at `45a5243`, which is 21 commits ahead of the `c0eccef` state audited in AUDIT-09.
**Baseline for every comparison.** `c0eccef`, extracted to `/tmp/tbase`. The new tree extracted to `/tmp/tv45`.
**Method.** Every claim re-measured from the files, not read from the return. Commands are given so each count can be re-run.

---

## The verdict in one sentence

The three station reports are true, every number I could reproduce reproduced exactly, and the accuracy fix on the officers is a real fix of a real error; but one gate in the list does not measure what it appears to measure, and in the same window this branch lost two facts and seven numbers from chapter 01, because the delta gate was run on the nineteen chapter 02 stations and not on the three chapter 01 files it was also editing.

---

## 1. Claim by claim

| Claim | What I ran | Result | Verdict |
|---|---|---|---|
| `check_polity` checked 39 pages, 712 diagrams, all clean | `python3 tools/check_polity.py` in `/tmp/tv45` | `checked 39 pages, 712 diagrams / all clean` | true, exact |
| probes 56 / 43 / 97 became 51 / 37 / 108 | rebuilt the 196 probes from the auditor register `29-missed-facts.csv` and counted hits in the four chapter 02 files, two trees | `tbase 56 43 97`, `tv45 51 37 108` | true, exact, and reproducible at the rule "worked means two or more hits" |
| `station_delta` checked 19 stations, 0 with numbers missing | `station_delta.py /tmp/tbase /tmp/tv45` | every one of the 46 chapter 02 stations clean | true. The three red stations are chapter 01, see §2 |
| `nodash` no dashes on the served surfaces | `python3 tools/nodash.py` | clean | true |
| `byhand` all three rules hold, `check_page` ok on all four pages | read the tool, then ran it | the rules hold, but `PAGES` in `tools/byhand_check.py` is the three **chapter 01** files | true of chapter 01, **not evidence for chapter 02**. Report it under chapter 01 or drop it from this return |
| fact maps committed, 26 / 9 / 5 rows | read the three CSVs | 26, 9, 5 rows, five fields, one row per fact with `new_home` | true |
| s3a-3 corrected the officers' dates | checked the corpus | baseline said Mookherjee and Krishnamachari were chosen "two days later" than Prasad. Laxmikanth: Prasad 11 December 1946, H. C. Mookherjee 25 January 1947, V. T. Krishnamachari 16 July 1947 | true, and a genuine repair. This was a wrong fact, not a style issue |
| s3b-2's 98 word sentence split | longest sentence in the station, both trees | 94 words to 68 by my measure, sentence count 32 to 48 | direction true, exact figure depends on the splitter |
| the s2-7 page still carries ten figures | counted `figure` tags in `02-making-of-constitution.html` | 10 before, 10 after | true |
| s2-7 answers the committee count from the source, not a guess | read the station against the corpus | 8 major, 13 minor, 5 sub-committees, Drafting 7 members, four chairs for the eight | true, and every number matches Laxmikanth |
| clarity 139 to 121, SENT45 12 to 9, PARA90 47 to 41 | independent count on the four files | prose sentences over 45 words: 13 to 10. Prose paragraphs over 90 words: 46 to 42. Dashes 0, coaching 0 | direction true. I did not reproduce their exact instrument, so treat 121 as their count under their rule |
| prose on s3a-3 is 389 words against the 250 guide | counted `<p>` text in the station | 416 words | close, and the conclusion stands: s3a-3 is now the heaviest prose block in chapter 02 |
| Frank Anthony stays Absent | searched the corpus | no record in this repository | true, and the right call. Held, not asserted |

**Nothing invented.** I found no claim that overstated what the files show, apart from the `byhand` line's position in the list.

---

## 2. The one real problem, in chapter 01

The same run of work converted six chapter 01 stations to the mixed carrier format. Those stations were cut hard: `p2-s3` from 3,244 words to 1,310, `p2-s6` from 3,343 to 1,173, `p2-s8` from 1,756 to 1,148. The delta gate was not pointed at them.

```
python3 polity/audit/prototypes/station_delta.py /tmp/tbase /tmp/tv45
checked 243 stations, 3 with numbers missing
01b-company-rule.html  p2-s3  4 numbers gone
01b-company-rule.html  p2-s6  2 numbers gone
01b-company-rule.html  p2-s8  1 number gone
```

Five of the seven still occur elsewhere in the file, so they are relocations. Two do not occur anywhere in the repository at `45a5243`:

1. **Clive's fortune, 234,000 pounds, defended in the Commons in May 1773.** Present in `p2-s3` at the baseline, absent from the whole tree now. It is the money fact that explains why the Commons turned on the Company in 1772 and legislated in 1773.
2. **13 August 1784, the royal assent date of Pitt's India Act.** Present in `p2-s6` at the baseline, absent from the whole tree now, and never present in `p2-s5`, which is Pitt's own page. So it is lost and not merely moved.

Neither is a repetition of anything else. Both are exactly the kind of fact the rule forbids losing, and both went with prose that was compressed to fit a panel. The cause is mechanical: the gate was named for chapter 02 in the order, and chapter 01 was outside its scope while being edited in the same branch.

**Repair, and it is small.** Put the fortune back into the Regulating Act station's route card (it is one cell), and the assent date into `p2-s5`'s Act line. Then run the delta across the three chapter 01 files after every conversion, not just at the end.

---

## 3. Smaller items

1. **`0d8e97e` message says "Darting seven tiles".** Cosmetic, and it will be the commit that a search for "Drafting" misses.
2. **The return's scope and the branch's scope differ.** The branch is 21 commits ahead, of which three are the stations reported. The other eighteen are chapter 01 conversions. The user reading "three stations, three commits" will not know that six chapter 01 stations changed in the same push.
3. **s3a-3 at 416 words of prose** is the largest prose block in the chapter, and it holds a table that could carry some of it. The implementor offered to trim. Accept the offer, but trim by moving the officer sentences into the table cells, not by deleting dates.
4. **`polity/figures.html` changed by 1,425 lines in `48c2061`.** It is generated, so this is fine, but a reader diffing commits will not find the station edits under that noise. Worth a line in the return.

---

## 4. What to send back

```
Checked at 45a5243, and the three stations validate: check_polity 39 pages and 712 diagrams clean,
probes recomputed at 56/43/97 to 51/37/108 exactly, 19 chapter 02 stations with no number lost,
nodash clean, the three fact maps at 26/9/5 rows, and the officers' dates now correct against
Laxmikanth: Prasad 11 December 1946, Mookherjee 25 January 1947, Krishnamachari 16 July 1947.
Frank Anthony held as Absent is the right call.

Four things.

1. Your byhand line is chapter 01 only. tools/byhand_check.py has PAGES set to the three chapter 01
   files, so it says nothing about the chapter 02 pages you reported on. Move it to the chapter 01
   section of the return.

2. Chapter 01 lost two facts in this window, and the delta gate is why it was not caught:
   station_delta /tmp/tbase /tmp/tv45 reports p2-s3 four numbers gone, p2-s6 two, p2-s8 one.
   Five are relocations. Two are gone from the whole repository:
   Clive's fortune of 234,000 pounds defended in the Commons in May 1773, and 13 August 1784,
   the royal assent of Pitt's India Act, which was never on p2-s5 either.
   Put the fortune into the Regulating Act route card and the assent date into p2-s5's Act line.
   Then run station_delta on all three chapter 01 files after every conversion.

3. Trim s3a-3: my count is 416 words of prose, not 389. Move the officer sentences into the table
   cells rather than deleting the dates.

4. 0d8e97e says "Darting seven tiles". And say in the return that figures.html is regenerated,
   so the diff noise is expected.

s2-1, s2-2 and s2-4 are approved, after items 2 and 3.
```
