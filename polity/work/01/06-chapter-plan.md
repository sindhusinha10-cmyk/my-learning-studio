# Chapter 01 — the plan, before another line is written

*Working plan. Supersedes nothing; §7A of `05-final-blueprint.md` still governs the
six-pillar tables. This document adds the two things the chapter is still missing:
a **category spine** (what kind of change each Act makes) and a **story spine**
(what happened, to whom, and why it forced the change).*

---

## 0. Diagnosis — measured, not felt

Word and apparatus count per section of `book/src/01-historical-background.html`,
as it stands at `b4a7c6e`:

| Part | Sections | Words | Stories | Traps | Cues | Figures | Plates |
|---|---|---|---|---|---|---|---|
| Part 1 · 1773–1793 | 1.1–1.6 | **6,450** | 1 | 6 | 6 | 3 | 5 |
| Part 2 · 1813–1853 | 1.7–1.9 | **2,499** | 1 | 0 | 0 | 2 | 0 |
| Part 3 · 1858–1932 | 1.10–1.16 | **5,335** | 0 | 0 | 2 | 1 | 6 |
| Part 4 · 1935–1947 | 1.17–1.20 | **4,594** | 0 | 0 | 0 | 5 | 0 |
| Apparatus | 1.21–1.26 | **3,988** | 0 | 0 | 0 | 0 | 0 |
| **Total** | 26 | **~22,900** | **2** | 6 | 8 | 11 | 11 |

Two findings.

1. **Part 1 is now three times denser than Part 2 per instrument.** Six Acts share
   6,450 words in Part 1; three Acts share 2,499 in Part 2. The reader feels this as
   "it stopped being explained".
2. **The chapter explains what changed, but only Part 1 explains *what kind of thing*
   changed and *what happened* to force it.** Nine of the fifteen instruments have no
   scene, no cue and no conflict hook. That is the gap.

So the plan has one job: **give every instrument the same four things — a category
label, a scene, a cause, and a residue.**

---

## 1. The category spine — ten categories, five verbs

The six pillars (Company 1–6, Crown 1–6) are *Act-level checklists*. They are not
comparable across 175 years: "monopoly of trade" is meaningless after 1858, and
"provincial autonomy" is meaningless before 1919. A reader cannot see the shape of
the whole chapter through two different sets of six.

So we add one spine that runs the full length, and each Act is scored on it. Ten
categories, fixed for the whole chapter — and, later, for every other chapter that
touches a constitutional text.

| Code | Category | The question it answers |
|---|---|---|
| **C1** | **Sovereignty & constitutional status** | Who is sovereign over British India — the Company, the Crown, or the Indian people? |
| **C2** | **The executive** | Who heads the government, with what council, what portfolios, and what emergency power? |
| **C3** | **Control from London** | Who in Britain directs Indian policy, and who can be made to answer for it? |
| **C4** | **The central legislature** | Who makes law for all of British India, by what majority, with what veto, over what money? |
| **C5** | **Provincial government & legislature** | How much of its own government does a province run? |
| **C6** | **Federal division & territory** | How is power divided between centre and units, and where does residuary power sit? |
| **C7** | **Judiciary, law & codification** | Which court is supreme, whose law applies to whom, and who writes the code? |
| **C8** | **Revenue, finance & economic policy** | Who collects, who audits, who is paid first, and out of whose pocket? |
| **C9** | **Civil services & administration** | Who staffs the state, chosen how, answerable to whom? |
| **C10** | **Representation, rights & safeguards** | Is the Indian in the constitution as a subject, a petitioner, or a member? |

### The five verbs

Every cell in the matrix is one of five codes. This is what makes the matrix an
argument rather than a table.

| Verb | Code | Means | Example |
|---|---|---|---|
| **Created** | `NEW` | an institution that did not exist | Board of Control, 1784 |
| **Widened** | `EXT` | an existing body given more members, money or scope | council 4 → 3 with a casting vote |
| **Narrowed** | `CUT` | power removed from somebody | Supreme Court's revenue jurisdiction, 1781 |
| **Transferred** | `MOVE` | power moved from one authority to another | Company → Crown, 1858 |
| **Entrenched** | `ENT` | made hard to reverse — permanent, statutory, protected | dual control made permanent, 1793 |
| `—` | unchanged | untouched, and worth saying so | `unchanged ✅` in the pillar tables |

`MOVE` is the chapter's thesis made countable. **Every MOVE before 1919 goes in one
direction: from Leadenhall Street to Westminster. After 1919 a second direction
appears — from Westminster to New Delhi — and 1947 is the first MOVE that goes to
Indians.** That sentence is the chapter, and the matrix proves it.

---

## 2. The change matrix — 15 instruments × 10 categories

Legend: `NEW` created · `EXT` widened · `CUT` narrowed · `MOVE` transferred ·
`ENT` entrenched · `—` untouched. `†` marks an instrument that is not a Westminster
statute. Every cell is verified against the source during drafting; nothing enters the
prose that is not in this grid.

| # | Instrument | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Regulating Act 1773** | `EXT` | `NEW` | `EXT` | `NEW` | — | — | `NEW` | — | — | — |
| 2 | **Amending Act 1781** | — | `EXT` | — | `EXT` | — | — | `CUT` | — | — | — |
| 3 | **Pitt's India Act 1784** | `MOVE` | `EXT` | `NEW` | — | — | — | — | `EXT` | — | — |
| 4 | **Charter Act 1793** | `ENT` | `EXT` | `ENT` | `EXT` | — | — | `CUT` | `EXT` | — | — |
| 5 | **Charter Act 1813** | `EXT` | — | — | — | — | — | — | `CUT` | `NEW` | — |
| 6 | **Charter Act 1833** | `MOVE` | `EXT` | — | `ENT` | `CUT` | — | `NEW` | `EXT` | `NEW` | — |
| 7 | **Charter Act 1853** | — | — | — | `NEW` | — | — | — | — | `NEW` | — |
| 8 | **GOI Act 1858** | `MOVE` | `NEW` | `NEW` | — | — | — | — | `EXT` | `EXT` | — |
| 9 | **Indian Councils Act 1861** | — | `EXT` | — | `EXT` | `EXT` | — | — | — | — | `EXT` |
| 10 | **Indian Councils Act 1892** | — | — | — | `EXT` | — | — | — | `EXT` | — | `EXT` |
| 11 | **Indian Councils Act 1909** | — | `EXT` | — | `EXT` | `EXT` | — | — | — | — | `NEW` |
| 12 | **GOI Act 1919** | — | `EXT` | `EXT` | `EXT` | `NEW` | `EXT` | `EXT` | `EXT` | `NEW` | `EXT` |
| 13 | **Communal Award & Poona Pact 1932** † | — | — | — | — | — | — | — | — | — | `NEW` |
| 14 | **GOI Act 1935** | — | `EXT` | `EXT` | `EXT` | `NEW` | `NEW` | `NEW` | `NEW` | `NEW` | `EXT` |
| 15 | **Indian Independence Act 1947** | `MOVE` | `CUT` | `CUT` | `EXT` | `EXT` | `NEW` | — | — | — | `EXT` |

### What the grid says, in six lines

1. **C1 moves five times and never backwards** (1784, 1833, 1858, 1947) — each one a
   statutory admission that the Company was never sovereign.
2. **C3 is built in three strokes** — 1773 report, 1784 Board, 1858 Secretary of
   State — and then only widened.
3. **C4 is the slowest category**: created 1773, given a separate chamber 1853, a
   second chamber 1919, and a *vote on the budget* only in 1921. Ninety-four years
   from law-making to money.
4. **C5 and C6 are almost empty until 1919** — the chapter's largest negative fact is
   that for 146 years British India had a strong centre and no provinces worth the
   name.
5. **C10 is absent until 1861 and has no numbers until 1909.** Presence, then
   questions, then electorates, then responsibility — in that order, never faster.
6. **C9 is the quiet category**: 1853 exam, 1858 "natives may hold office", 1919
   Public Service Commission, 1935 entrenched All-India Services. The state builds its
   own continuity before it will share power.

---

## 3. The story spine — eighteen scenes

One scene per instrument, plus a prologue and an epilogue. Each scene is written to a
fixed recipe, because a scene without a recipe becomes a paragraph of background:

> **Scene = a person + a place + a physical object + a decision that could have gone
> the other way.** The constitutional change is the *consequence*, never the opening
> sentence.

| # | Scene title | Protagonist | Place & object | The decision that could have gone otherwise | Residue left behind |
|---|---|---|---|---|---|
| 0 | **The shopkeeper asks for a loan** | the Court of Directors | Leadenhall Street; the £4 lakh demand | Parliament lends instead of blaming | no one answerable for 1770 |
| 1 | **Five chairs, one office** | Warren Hastings | Calcutta; the vote tally on the council table | the Act gives a head no majority | a head who cannot govern |
| 2 | **The writ and the musket** | Impey / Hastings | Cossijurah; an unregistered regulation | the Court refuses to register, the Council sends sepoys | revenue beyond the courts, for ever |
| 3 | **Two keys to one door** | Pitt, aged 24 | Westminster; Fox's defeated bill | take the Company in two bites | blurred accountability |
| 4 | **The price of twenty years** | the shareholder | Leadenhall Street; a dividend warrant for ten per cent | renew the monopoly and charge it in sovereignty | licensed country trade → opium |
| 5 | **The bale and the Bible** | Manchester and the missionaries | a warehouse; cloth and scripture in one crate | sell the monopoly for a clause | ₹1 lakh for education, no Indian in power |
| 6 | **One government, one law-maker** | Bentinck / Macaulay | Calcutta; the first draft of the Penal Code | make law a function of the state | a legislature with no Indian in it |
| 7 | **The examination** | the first candidate, 1855 | London; an answer paper | replace patronage with a test | a test written by the rulers |
| 8 | **The Company dies at Allahabad** | Canning | Allahabad, 1 November 1858; the Queen's Proclamation | crown rule, not Company reform | an empire with no Indian institution |
| 9 | **The first Indian in the room** | Canning's three nominees | Calcutta; an empty chair, filled | nominate, do not elect | presence without power |
| 10 | **Functions without power** | the nominated member | Calcutta; a budget that may be discussed, not voted | discuss, do not decide | the demand for real budgets |
| 11 | **The line drawn through the electorate** | Morley & Minto | two ballot boxes | separate electorates | 1919, 1932, 1935, 1947 |
| 12 | **Two rulers in one province** | Montagu | a provincial secretariat; two sets of keys | divide the subjects, not the power | dyarchy dies of finance |
| 13 | **Seven Englishmen and no Indian** | the Simon Commission | a station platform, a lathi | nothing — the boycott *is* the answer | three Round Tables, then 1935 |
| 14 | **The fast unto death** | Gandhi & Ambedkar | Yerwada jail; a prison window | reserved seats in joint electorates | Article 330 |
| 15 | **The constitution India nearly had** | the draftsmen | Westminster; 451 clauses | federal, responsible, and never fully in force | the 1950 text |
| 16 | **Nine months, two dominions** | Mountbatten & Radcliffe | a map, five weeks, no survey | partition the province, not just the country | Article 1, and Kashmir |
| 17 | **The graft** † | the Assembly's draftsmen | Constitution Hall; Article 372 | keep the machinery, reject the principle | the chapter's epilogue |

† Scene 17 is the apparatus, not an instrument: what the Constitution took, what it
refused, and the charge of copying answered with Article 372 and Article 395.

### Scene rules

- **One object per scene.** Readers remember the seal, the writ, the dividend warrant,
  the ballot box, the two keys, the prison window. They do not remember clause numbers.
- **The decision must have been genuinely open.** If the outcome was inevitable, there
  is no scene — there is a fact.
- **The residue is mandatory.** A scene that ends in triumph teaches nothing. Every
  Act in this chapter leaves a hole, and the hole is the next Act's Stage A.
- **No scene runs over 180 words** inside the chapter. The full telling is 90–150
  words; anything longer is a lecture wearing a costume.

---

## 4. Story inventory — what exists, what is written new

| Status | Item |
|---|---|
| **Exists** | salt and the *lavanadhyaksha*; the tiger and Bentinck mnemonic |
| **Written, Part 1** | the shopkeeper's loan; five chairs; the writ and the musket; two keys; the dividend warrant |
| **To write** | the bale and the Bible; Macaulay's draft; the 1855 examination; the greased cartridge (plate exists, story does not); Allahabad 1858 (plate exists); Canning's three nominees; the budget that cannot be voted; the two ballot boxes; the two sets of keys; the Simon boycott (plate exists); Yerwada (plate exists); the longest statute; Radcliffe's five weeks; the graft |
| **Mnemonics** | *Pitt splits the tiger, Bentinck paints the stripes* (1784/1833) · *Five chairs, two friends; four chairs, one tie; ten per cent, five lakh* (1773/1784/1793) · *Nomination, Question, Electorate* (1861/1892/1909) · *Dyarchy dies of finance, federation dies of princes* (1919/1935) · *Two dominions, one line, five weeks* (1947) |

---

## 5. Visual plan — 14 figures, no figure dumping

Existing 11 SVGs, in reading order, each re-tagged with the categories it carries:

| Fig | Figure | Carries | Action |
|---|---|---|---|
| 1.1 | The machine of 1772 | C1–C10 baseline | keep |
| 1.2 | 1773: one office, one council, one court | C2, C4, C7 | keep |
| 1.3 | Five renewals, 1793–1858 | C1, C8 | keep |
| 1.4 | The civil service | C9 | keep |
| 1.5 | Dyarchy | C5 | keep |
| 1.6 | The three lists, 59/54/36 | C6 | keep |
| 1.7 | 1935 | C2–C9 | keep |
| 1.8 | The transfer of power | C1 | keep |
| 1.9 | Money | C8 | keep |
| 1.10 | Emergency | C2 | keep |
| 1.11 | Madhya Pradesh | C6, C10 | keep |

Three new figures, each with its explanatory text **inside the SVG**:

- **1.0 · The ten categories.** A wheel of ten spokes around "the constitution of
  British India", each spoke naming its category and its one question. This is the
  legend the reader meets before Act 1 and returns to at every table. It makes the
  chapter's structure visible instead of implied.
- **1.3a · The sovereignty line, 1773–1947.** One horizontal timeline; five `MOVE`
  markers (1784, 1833, 1858, 1947, plus 1919 as the first westward move); a second
  line beneath it for `C10` (representation) showing *nothing at all* until 1861 and
  then a thin, late rise. Two lines, one picture, the whole chapter's argument: the
  state was being built while the citizen was being postponed.
- **1.7a · The conduit.** 1858 → 1919 → 1935 → 1950 drawn as a pipe, with the
  clauses that survive word-for-word labelled on the pipe and the ones the Assembly
  cut labelled as valves. This replaces prose in §1.19 and is the picture a Mains
  answer can sketch in twenty seconds.

Placement rule: **never two full-width figures in one screen.** Each figure sits at a
section boundary and is followed immediately by prose that uses it.

---

## 6. Section architecture and word budget

The 26 sections stay. One is added, and the four parts are brought to a common
density.

| Section | Content | Words now | Target |
|---|---|---|---|
| 1.0 | **NEW — the ten categories, and how to read this chapter** (wheel figure) | 0 | 600 |
| 1.1–1.6 | Part 1 (done; add the sovereignty-line figure at 1.6) | 6,450 | 6,500 |
| 1.7 | 1813 — the bale and the Bible | 736 | **1,700** |
| 1.8 | 1833 — one government, one law-maker | 1,017 | **1,900** |
| 1.9 | 1853 — the examination | 746 | **1,600** |
| 1.10 | 1858 — the Company dies at Allahabad | 807 | **1,900** |
| 1.11 | 1861 — the first Indian in the room | 690 | **1,300** |
| 1.12 | 1892 — functions without power | 691 | **1,300** |
| 1.13 | 1909 — the line through the electorate | 843 | **1,500** |
| 1.14 | 1919 — two rulers in one province | 1,366 | **2,000** |
| 1.15 | Simon and the Round Tables | 357 | **1,000** |
| 1.16 | The Award and the Pact | 381 | **1,100** |
| 1.17 | 1935 — the constitution India nearly had | 1,068 | **2,200** |
| 1.18 | 1947 — nine months, two dominions | 1,199 | **1,900** |
| 1.19 | What the Constitution took and refused (conduit figure) | 752 | **1,300** |
| 1.20 | The graft: 372, 395, and the charge of copying | 461 | **1,100** |
| 1.21 | The examination: fourteen distinctions | 1,946 | 2,000 |
| 1.22 | Mains model answer | 354 | 900 |
| 1.23 | Madhya Pradesh | 631 | 1,000 |
| 1.24 | The live edge | 249 | 400 |
| 1.25 | Lexicon | 282 | 350 |
| 1.26 | Recall | 415 | 450 |
| | **Total** | **~22,900** | **~34,500** |

Every Act section from 1.7 to 1.18 is written to the same five blocks, in this order,
and never in another:

1. **`[Scene]`** — 90–150 words, the object, the decision.
2. **`Stage A · Input`** — the drawbacks of the previous Act, the crisis, and the
   numbered Indian demands where they exist (1885, 1906, 1916, 1919…).
3. **`Stage B · Processing`** — the six pillar table (Company set to 1853, Crown set
   from 1858), every row tagged with its category code, every `modified` row given a
   number, a date or a mechanism.
4. **`Stage C · Output`** — the new reality, the loophole, the feed-forward.
5. **`[Visual Scene / Diagram Cue]`** — one per instrument, describing a picture that
   could be drawn, not a subject that could be discussed.

---

## 7. Drafting rules for the rewrite

1. **No `MODIFIED` without a cause.** If a row says the council changed size, the same
   paragraph gives the arithmetic and the date.
2. **No cause without a scene.** Every change traces back to a named event.
3. **Every instrument gets a category line** in its heading, e.g.
   *1861 · `C4 EXT` · `C10 EXT` — presence without power*.
4. **Numbers are the argument.** 4 → 3 with a casting vote; 6–9 months; £5 lakh;
   59/54/36; 451 clauses; 5 weeks. A reader who remembers the number remembers the
   Act.
5. **Names are the anchor.** Hastings, Impey, Nandakumar, Pitt, Cornwallis, Bentinck,
   Macaulay, Canning, Morley, Minto, Montagu, Simon, Ambedkar, Mountbatten, Radcliffe.
   One name per scene, used exactly once as the protagonist.
6. **The Indian is never a background.** Where the Act does nothing for him, say so in
   the `C10` row: `unchanged ✅ — and that is the finding`.
7. **No adjective does the work of a fact.** "Draconian", "historic", "landmark" are
   banned unless a number follows.

---

## 8. QA gates before this chapter is called done

- [ ] 15 instruments, each with a scene, a cue, a six-pillar table, and a `C10` row.
- [ ] All 10 categories appear in at least four instruments' tables.
- [ ] Matrix in §2 matchable line-by-line against the prose — no orphan cells.
- [ ] 14 figures, each legible with the stylesheet removed, each with text inside.
- [ ] Word count 32,000–36,000; no Act section under 1,300.
- [ ] 14 distinctions intact; 70+ fact-register rows; 19+ sources.
- [ ] MP section: 1857 centres, Jabalpur flag, 1956 reorganisation, present-day.
- [ ] `build_book.py`, `build_polity.py`, `check_polity.py` clean; page opens from the
      hub in one click.

---

## 9. Order of work

| Step | Work | Commit |
|---|---|---|
| 1 | §1.0 categories + wheel figure; re-tag all 11 existing figures | `ch01: category spine and wheel` |
| 2 | Part 2 rewrite (1813, 1833, 1853) to the five-block recipe | `ch01: part 2 at depth` |
| 3 | Part 3 rewrite (1858, 1861, 1892, 1909, 1919, Simon, Award) | `ch01: part 3 at depth` |
| 4 | Part 4 rewrite (1935, 1947, took/refused, graft) + conduit figure | `ch01: part 4 at depth` |
| 5 | Apparatus (Mains, MP, live edge, lexicon, recall) + QA pass | `ch01: apparatus and QA` |

Each step rebuilds both renderers and runs `check_polity.py` before committing. The
chat delivers the rewritten part as prose, in the same order, so the site and the
conversation never diverge.
