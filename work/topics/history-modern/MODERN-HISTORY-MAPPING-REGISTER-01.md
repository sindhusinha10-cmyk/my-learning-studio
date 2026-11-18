# Modern History Mapping Register 01

**Volume:** Volume 2, History of India and Madhya Pradesh
**Scope:** Part III, Modern India, Modules H16 to H24
**Authority for the roster:** `history/work/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`
**Measured against:** `history/book/src/` at the current head
**Status:** MEASURED, PENDING OWNER APPROVAL
**Zero dash rule:** em dashes 0, en dashes 0

---

## 1. Purpose

This register is the single answer to three questions the owner has asked repeatedly:

1. Which approved module does each built chapter actually correspond to.
2. Which approved modules have no chapter at all.
3. What was measured in each file, so nothing is claimed from a label.

It is written to be read by a machine. The unified webapp must consume this table rather than recomputing a friendlier story.

---

## 2. The measured map

Word counts and visual counts are taken by stripping tags and counting `<svg` occurrences. Station anchors are counted by matching `id="Hxx-Sn"`.

| Module | Approved title | Built file | Words | SVG | Station anchors | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| H16 | Advent of Europeans and British Expansion, 1498 to 1857 | `16-advent-europeans-expansion.html` | 5,448 | 2 | 6 | MATCH |
| H17 | Colonial Administrative and Territorial Machinery | none | 0 | 0 | 0 | MISSING |
| H18 | Colonial Economic Exploitation and Drain of Wealth | none | 0 | 0 | 0 | MISSING |
| H19 | Early Popular Uprisings, Tribal, Peasant and Civil | `22-peasant-tribal-trade-union.html` | 2,851 | 1 | 0 | MISMATCH |
| H20 | The Great Revolt of 1857 and Crown Transfer | `17-great-revolt-1857.html` | 6,215 | 3 | 11 | MISMATCH |
| H21 | Socio-Religious Reform Movements | `18-socio-religious-reform-movements.html` | 2,752 | 1 | 0 | MISMATCH |
| H22 | Indian National Movement I, Moderates and Extremists | `19-early-nationalism-inc.html` | 2,938 | 1 | 0 | MISMATCH |
| H23 | Indian National Movement II, Gandhian Mass Mobilisation | `20-gandhian-era-mass-movements.html` | 3,158 | 1 | 0 | MISMATCH |
| H24 | Towards Freedom, Partition and Integration, 1935 to 1950 | `24-partition-independence-integration.html` | 3,118 | 1 | 0 | MATCH |

Tally: 2 MATCH, 4 MISMATCH, 3 MISSING.

Two built files do not correspond to any single approved module and are unassigned:

| Built file | Words | SVG | Station anchors | Note |
| --- | --- | --- | --- | --- |
| `21-revolutionary-movements.html` | 3,066 | 1 | 0 | Not a module in the roster. Its subject is covered inside H23 and H24. |
| `23-subhas-bose-ina-final-surge.html` | 2,932 | 1 | 0 | Not a module in the roster. Its subject is inside H24. |

---

## 3. Defects, ranked

### D1, BLOCKING: three approved modules have no chapter

H17 colonial administrative machinery, H18 economic exploitation and drain of wealth, and H19 early popular uprisings have no chapter file. The built volume skips them and shifts revolt, reform, INC and Gandhian content three numbers earlier.

Consequence for a learner: the Subsidiary Alliance, the Doctrine of Lapse, the Permanent Settlement, Ryotwari, Mahalwari, the drain theory of Dadabhai Naoroji, the Santhal rising of 1855 and the Munda Ulgulan of 1899 have no home in the product. These are high frequency MPPSC and UPSC topics.

This defect cannot be fixed by relabelling. Two of the three missing modules plus the two unassigned files would need to be reconciled into the roster deliberately.

### D2, BLOCKING: the six station anatomy exists in two files out of nine

The architect ruling mandates six stations per chapter, with anchors in the DOM. Measured: only `16-advent-europeans-expansion.html` with 6 anchors and `17-great-revolt-1857.html` with 11 anchors comply. The other seven modern modules carry zero anchors, so the mandated structure was never applied.

### D3, BLOCKING: visual starvation against a six per chapter requirement

Nine modern chapters carry 12 SVG between them, against 54 required if each of six stations needs one. Eight of the twenty eight history files carry no SVG at all.

This is the measured basis for the owner complaint that SVG is very less. It is not a matter of taste.

### D4, WITHDRAWN: the duplicate chapter files are not in this repository

An earlier draft of this register listed duplicate file pairs under H25 to H28. That finding was wrong and is withdrawn.

It came from the CTO scratch clone, which held four stray untracked files that exist nowhere else: `25-major-dynasties-mp.html`, `26-tribal-personalities-freedom.html`, `27-world-heritage-sites-mp.html` and `28-art-culture-tribal-heritage.html`. The project location holds only the long version of each Part IV module, one file per module, with no duplicates.

Nothing needs fixing here. The correction is recorded rather than deleted, because the same mistake could hide a real defect next time.

### D5, MODERATE: word ceiling breach on the pilot module

The H16 specification sets a 3,200 word ceiling. The built file is 5,448 words, which is 70 percent over. The overage is not depth, it is unbroken prose, which is the same complaint as long long para.

---

## 4. What is verified, and what is not

Verified by opening the file or reading the measured output:

- Every word, SVG and anchor count in section 2.
- The existence and absence of each built file.
- The roster titles, from the architect ruling.
- The 3,200 word ceiling for H16, from `history/speckit/SPEC-HIS-H16-advent-europeans.md`.
- All history files carry zero `<script`, so the Book Only invariant holds for this volume.

Not verified, and therefore not claimed:

- Any date, name or figure inside any chapter. No page locator exists in this volume for any of them.
- Whether H16 station content matches its spec station by station. That requires a teaching audit that has not run.
- Any claim that a chapter is publication ready. No audit artefact exists in this volume.

---

## 5. What this register does not decide

It does not renumber the roster. It does not delete the two unassigned files. It does not choose between the Part IV duplicate pairs. Those are owner decisions, and they are listed here so they cannot be quietly assumed.

---

## 6. Next actions, in order

1. Owner approves or corrects the map in section 2. Nothing else starts first.
2. Write the missing H17, H18 and H19 chapters, or rule that their content is folded into existing modules. A decision is required either way.
3. Rebuild H16 as the reference chapter: six stations, each with a Trigger, Mechanism, Outcome and Exam Trap, one static SVG with a text twin per station, and prose inside the 3,200 word ceiling.
4. Only after H16 passes teaching and technical review, apply the same anatomy to H20 to H24.

Measured on the current head. Counts will be regenerated, not edited by hand.
