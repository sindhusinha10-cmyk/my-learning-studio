# Work order — 27 chapters

The plan says *what kind* of chapter to write. This says **what each one is missing**. One row per chapter; a contributor opens the row, pulls the Laxmikanth pages, and rewrites.

`Lax` = `pypdf` page indices into `Laxmikant 8th edition …pdf`, pullable with `python3 tools/pull_source.py laxmikanth --pages a-b`. The full map, including the chapters no Laxmikanth page covers, is in `resource/laxmikanth-index.md`.

`Now` = words / figures in the current build. `Target` = prose words for v2 (figures excluded from the count).

## The single test

A row is done when a reader who has never seen the chapter can do all four:

1. **State the rule** in the Constitution's own words, from memory.
2. **Say why it is that way** — the Constituent Assembly's reason, or the judgment's reason.
3. **Redraw the figure** from memory on a blank page, arrows and all.
4. **Answer a Mains question** using the chapter's Answer Canvas, with two authorities cited by name.

If any of the four fails, the chapter is not done, however long it is.

---

## M1 · Foundations

| # | Chapter | Now | Lax | Target | The hole | Figures to build |
|---|---|---:|---|---:|---|---|
| 01 | Historical Background | 5,737 / 9 | 11–24 | 1,800 *(already 3× target — cut, don't grow)* | It is a **chronology**, not an argument. Nothing says what the 1919 Act bequeathed to 1950 that survived: dyarchy's provincial autonomy became the States' sphere; the 1935 federation's three lists became ours. Add one argument: *the Constitution did not invent Indian government, it inherited it and then changed three things.* | Timeline with **two rails** (Company / Crown) and a "survives into 1950" tag on each node |
| 02 | Making of the Constitution | 2,694 / 6 | 25–41 | 2,600 | Strongest chapter. Only gap: the **cost of partition** on the Assembly's composition and the absence of the Muslim League, which explains why secularism is *stated* in the Preamble rather than assumed. | Keep. Add one figure: the Assembly's composition as a **stacked bar** (Congress / others / nominated) |
| 03 | Elite Document | 2,212 / 2 | 42–70 | 2,400 | The charge sheet is the best writing in the course. What it lacks is the **reply in the Assembly's own numbers** — the 1946–49 membership, the defeated amendments. | One figure: **six charges → six replies**, a two-column matching board. Fix the duplicate-id bug (done) and the two dead-end links. |
| 04 | Mains Answer (M1) | 1,894 / 2 | 48–70, 867 | 2,000 | It teaches *structure* but never shows a **bad answer being repaired**. | One figure: a 150-word answer **annotated** — margin notes pointing at each fault |

## M2 · The constitutional core

| # | Chapter | Now | Lax | Target | The hole | Figures to build |
|---|---|---:|---|---:|---|---|
| 05 | Preamble | 1,930 / 4 | 71–78 | 2,200 | Good. Missing *why the words are in that order* — sovereign, socialist, secular, democratic, republic is a **sequence of consequences**, each depending on the last. | One figure: the Preamble as a **dependency chain**, not a word-list |
| 06 | Citizenship | 822 / 3 | 96–112 | 2,600 | Nowhere states that citizenship is **single and federal** — the one thing that distinguishes India from the USA and the one thing Part II is protecting. The CAA and Section 6A need the *Assam Accord → NRC → 6A* chain (see `resource/mains365-2025/extract-1-constitution.md`). | Dual-citizenship **comparison rail** (India / USA / EU); 1955→2024 **amendment timeline** |
| 07 | Union & Territory | 776 / 3 | 79–95, 573 | 2,400 | Article 3's proviso is quoted but never *reasoned*: why must the State be consulted but not obeyed? Because the Constituent Assembly had just watched Hyderabad and Junagadh. | **Procedure flowchart** with three gates (President's recommendation / State consultation / Parliament's ordinary majority) |
| 08 | Fundamental Rights | 1,823 / 3 | 113–159 | **split** | See M2-A below. | 10 |
| 09 | DPSP | 1,141 / 3 | 160–178 | 3,000 | The classification (socialist / Gandhian / liberal) is listed and then abandoned. The chapter must answer: *given Article 37 says DPSPs are non-justiciable, why are they the most powerful part of the Constitution?* Answer: they set the direction of every amendment since 1976, and the basic structure gives them a weapon. | **Three-family mind map**; the Art 31C / 39(b) chain from *Kesavananda* to *Property Owners* (2024) |
| 10 | Amendment & Basic Structure | 899 / 3 | 179–191 | 3,500 | The case ladder is a list of names. It must be a **debate with four positions** and every judge's *reason* — and it must state the honest open question: nobody can list the basic features exhaustively, and the Court has never said who decides. | **Doctrine ladder** (*Shankari Prasad* → *Sajjan Singh* → *Golaknath* → *Kesavananda* → *Indira Gandhi* → *Minerva Mills* → *Waman Rao* → *NJAC*); a **decision tree** for "is this amendment valid?" |

### M2-A · the Fundamental Rights split

One chapter cannot hold Articles 12–35. Three chapters, 29 in total:

| New | File | Covers | Words | Figures | Status |
|---|---|---|---:|---|---|
| **08a** The Architecture of Rights | `08a-architecture-of-rights` | Art 12 (State), 13 (void / eclipse / severability), 32 and 226 (enforcement, writs), 33–35 and the suspension provisions | 4,700 | **4 built** — Part III mind map; Art 12 instrumentality tree; Art 13's two deaths; the five-writ matrix | **Done** — renders verified |
| **08b** Equality and Freedom | `08b-equality-and-freedom` | Arts 14–18 (equality, intelligible differentia, the enabling clauses 15(3)–(6), 16(4) and *Davinder Singh*), Arts 19–22 (the eight freedoms, Article 21's expansion, preventive detention) | 4,000 | 4 — two-gate Art 14 test; Art 15's stack of enabling clauses; Art 19's freedoms inside the reasonableness ring; the Art 21 ladder (rebuild it from the seven-rung version now inside 08a) | Ported v1 text (747 w, 1 fig) — **next** |
| **08c** Exploitation, Religion, Minorities | `08c-exploitation-religion-minorities` | Arts 23–24 (forced labour), 25–28 (freedom of religion, essential practices, the *Sabarimala* reference), 29–30 (culture, minority institutions) | 3,000 | 3 — religion articles as a **concentric map** (individual → denomination → institution); the essential-practices test as a decision tree; Art 29 vs 30 comparison rail | Ported v1 text (500 w, 0 figs) — queued |

## M3 · Government machinery

| # | Chapter | Now | Lax | Target | The hole | Figures to build |
|---|---|---:|---|---:|---|---|
| 11 | System of Government | 868 / 2 | 192–206 | 2,400 | Parliamentary vs presidential is asserted, not proved. The chapter must derive the whole system from **one fact**: the executive holds office only while it holds the House. Everything else — collective responsibility, the PM's primacy, the absence of separation of personnel — follows from that. | **Derivation flowchart**: confidence → collective responsibility → Cabinet secrecy → PM's power to advise dissolution |
| 12 | Union Executive | 1,124 / 2 | 262–312 | 3,200 | Article 53 says the executive power is the President's; Article 74 says he acts on advice. The chapter must resolve that tension explicitly, and state the one discretionary residue with the case that proves it (*S.R. Bommai* on Article 356). | **Org chart** (President → PM → Council → Cabinet committees) plus a **power-vs-duty table** for the President |
| 13 | Union Legislature | 688 / 2 | 313–379 | 3,500 | 684 words for Parliament is the worst ratio in the course. Needs: the ordinary law-making path with every gate, the money-bill *certification* power (the Speaker's one unreviewable act), the three readings of a Budget, and the committee system as the real legislature. | **Bill-to-Act flowchart** (five gates, both Houses); **money vs ordinary vs financial bill** comparison; the **committee ladder** |
| 14 | State Executive | 943 / 2 | 438–465 | 2,400 | The Governor's discretion is listed. The chapter must show **why the office is structurally conflicted** — appointed by the Union, answerable to the State — and give the commissions' verdicts (Sarkaria, Punchhi) rather than adjectives. | **Two-hat diagram**: Governor as constitutional head vs as Union's agent, with the cases on each side |
| 15 | State Legislature | 743 / 2 | 466–493 | 2,200 | Thin to the point of error — the Legislative Council's composition, the 1/3 / 1/12 rules and the abolition procedure (Art 169) must be exact. | **Bicameral comparison** table-figure; **Art 169 procedure** as a three-stage flow |
| 16 | Supreme Court | 906 / 1 | 400–437, 511 | 3,500 | One figure for five jurisdictions. Needs: original (131), writ (32), appellate (132–134), advisory (143), special leave (136) — each with *who may invoke it and what it produces*, plus collegium (the 2015 NJAC judgment and the 2023–24 dissent) | **Jurisdiction map** (five doors into the Court, with the door's key-holder); **collegium timeline** to 2024 |
| 17 | High Courts | 727 / 2 | 494–533 | 2,200 | Article 226 is wider than 32 but the chapter never says *in what way* — the answer is "for any other purpose", and it must be stated. Tribunals under Articles 323A/323B belong here. | **Art 32 vs 226** — one figure, referenced by both chapters; **tribunal pyramid** |
| 18 | Emergency | 775 / 2 | 245–261 | 3,200 | The three proclamations are described. The chapter owes the reader the **44th Amendment's arithmetic** — exactly which words changed, and which case forced each change (*ADM Jabalpur* → Articles 20–21 non-suspendable; *Minerva Mills* → "armed rebellion"). | **Three-row emergency table-figure**; the **1975 timeline** with the 44th Amendment's repairs annotated on it |

## M4 · Federalism & local government

| # | Chapter | Now | Lax | Target | The hole | Figures to build |
|---|---|---:|---|---:|---|---|
| 19 | Centre–State Relations | **13,812 / 16 — done** | 207–236 | 3,000 | **Written 25 October 2026** from the shelf's chapter 15 and checked against the record for the 16th Finance Commission, the 56th GST Council and the two cases. All five doors are on one grid with their key, effect and duration; the fiscal chapter runs from the thirteen and eighteen tax entries to the 7.35 per cent that begins in April 2026. Remaining: nothing structural. | **Built:** `ch19-three`, `ch19-lists`, `ch19-repugnancy`, `ch19-instruments`, `ch19-command`, `ch19-money`, `ch19-devolution`, `ch19-criteria`, `ch19-gst`, `ch19-bench-wb`, `ch19-bench-mohit`, `ch19-story`, `ch19-timeline`, `ch19-chain`, `ch19-mp`, `ch19-ca` |
| 20 | Inter-State Relations | 1,539 / 2 — **next** | 237–244, 746 | 2,400 | Article 262 and the water disputes are named; the *Vansadhara* / *Mahanadi* facts are absent. Needs the Inter-State Council's actual meeting count, and the Zonal Councils' constitutional status (statutory, not constitutional). | **Water-dispute tribunal timeline**; **council map** (ISCS / Zonal / NEC / IB) with constitutional vs statutory badges |
| 21 | Local Government | 1,072 / 2 | 534–572, 750 | 3,000 | The 73rd/74th Amendments are described as a package. The chapter must show the **11th and 12th Schedule devolutions** and the two-thirds gap: what the Constitution *mandates*, what the States *actually* devolved, and why the gap exists (no fiscal counterpart to Article 243-I). | **Three-tier pyramid** with the 29 subjects; **devolution bar chart** (functions vs funds vs functionaries) |
| 22 | UTs & Scheduled Areas | 985 / 2 | 573–584, 777–789 | 2,400 | PESA and the Fifth/Sixth Schedule distinction is the point and it is under-explained: Fifth = Scheduled Areas *within* States (administration by the State, Governor reports), Sixth = autonomous districts *in four States* (their own councils, their own law-making). | **Fifth vs Sixth Schedule** side-by-side; **UT classification** by legislature type |

## M5 · Bodies, elections, governance

| # | Chapter | Now | Lax | Target | The hole | Figures to build |
|---|---|---:|---|---:|---|---|
| 23 | Constitutional Bodies | 889 / 3 | 585–631 | 2,800 | Nine bodies in 889 words. Needs an **appointment / removal / tenure** matrix — that single table is the whole chapter, and it is what prelims and Mains both test. | **Matrix figure**: constitutional / statutory / executive, with removal procedure as the discriminating column |
| 24 | Non-Constitutional Bodies | 953 / 2 | 653–749 | 2,600 | NITI Aayog vs Planning Commission is the interesting part and is missing: what actually changed (no fund allocation, no power to approve State plans, collaborative federalism). | **Before/after** governance diagram; **statutory vs executive** badge map |
| 25 | Regulatory & Quasi-Judicial | 850 / 3 | 511–533, 690–718 | 2,600 | "Quasi-judicial" is never defined — a body that decides disputes but whose members are not judges, whose procedure is not the CPC, and whose orders are appealable to a tribunal. Needs SEBI/TRAI/CCI/IRDAI plus the *Madras Bar Association* line on tribunals. | **Tribunal → appellate tribunal → Supreme Court** ladder; **regulator mandate grid** |
| 26 | Elections & RPA | 794 / 3 | 790–834 | 3,200 | The biggest omission in the course: **delimitation** (Article 82, the 2026 freeze expiry), **electoral bonds** (struck down Feb 2024), **criminalisation** (*Lily Thomas*, *Public Interest Foundation*), and the RPA's three disqualification grounds (Sections 8, 8A, 9, 9A, 10, 10A). | **Election machinery org chart**; **disqualification decision tree**; **delimitation timeline** 1951→2026 |
| 27 | Administration & Governance | 694 / 3 | 763–771, 835–866 | 3,000 | Two-thirds of this chapter is not in Laxmikanth: mission Karmayogi, e-governance, RTI's 2019 amendment, the 2nd ARC's 15th report, citizen's charters, Sevottam. Must be rebuilt from `vision2021` + `pmf`, not from Laxmikanth. | **Governance reform timeline** (1969→2025); **RTI architecture** with the 2019 dilution marked |

---

## Order of work

1. **08b, then 08c** — 08a is done; finish the set before moving on, because 08b is the chapter every other one refers to.
2. **10** — the case ladder is the course's intellectual spine.
3. **09** — cheap to make excellent, and it is where Mains answers are won.
4. **13, 16, 26** — the three worst ratios, and the three most examined.
5. Everything else in numeric order.

## Standing constraints on every row

- Every claim tagged `[C]` text · `[S]` statute · `[J]` judgment · `[R]` report · `[T]` secondary · `[N]` news.
- No fact in two chapters. If it must appear twice, one of them is a pointer: "see 13.4".
- No sentence that begins "It is important to note".
- Every figure must contain an arrow, a node, or an axis. A boxed list is not a figure.
- Laxmikanth's sentence is the default wording for anything he covers; where we depart from him, the departure is a fact newer than 2021 or a judgment he omits.

---

## Queued: one site wide repair, after chapter 27

**Chapter numbers.** The page for Centre–State Relations calls itself Chapter 18 and numbers its
sections 18.0 to 18.19, while this work order, the site index and every blueprint call it 19. The
cause is the split of Part I into 1A and 1B, Part III into 3A to 3C and the rights chapter into 7A,
7B and 7C: the rendered numbers were never reissued after those splits, so from chapter 09 onwards
the page number is one behind the plan number, on every page of the course.

It is queued rather than fixed now because the repair is mechanical but wide: every `chapno`, every
`data-chapter`, every section id and label, every "see chapter 17" in twenty chapters of prose, the
index, the read page and `build_polity.py`'s own tables. It is one commit done with the builders, and
it is done after chapter 27 so that the chapter writing is not interrupted by a diff that touches
every file in the book.
