# Master plan — the whole course, and how it gets built

**Status:** active. The build method and the definition of finished have moved to [`REBUILD-PLAN.md`](REBUILD-PLAN.md); this document still owns the stage model, the block contract and the schedule.

**Status:** active. This is the only planning document; the earlier plan it replaced has been folded into §2.
**Reads with:** `TEACHING-SYSTEM.md` (the writing contract) · `WORK-ORDER.md` (what each chapter is missing) · `resource/README.md` (sources) · `resource/laxmikanth-index.md` (page numbers) · `CURRENT-AFFAIRS-REGISTER.md` (the rolling timeline).

---

## 1. The one-line answer

**Twenty-nine chapters. Twelve blocks each. Eight stages per chapter, with a gate between stage 3 and stage 4. Every page of the spine book is claimed by a chapter; every chapter carries its own 2020–2024 retrospective, its own 2024–today feed, and its own Madhya Pradesh panel.**

The pipeline is the one in the StudyForge sketch you shared, with the stages renamed for our material. Its flow was: *input → extraction and analysis → split → blueprint → approve → generate → global validation → export*. Ours is the same flow, and the approval gate sits in the same place — **no chapter gets written before its blueprint is read and accepted.**

---

## 2. Where the course stands today

Measured, not remembered: `python3 tools/audit.py`.

| | Now | Target |
|---|---:|---:|
| Chapters | 29 (Part III split into 08a/08b/08c) | 29 |
| Pages built | 30 (29 + hub), 79 diagrams | 30 pages, ~100 diagrams |
| Words | 38,710 | 90,000–95,000 |
| Block slots filled | **63 of 348 (18%)** | 348 of 348 |
| Chapters at 12/12 | 0 | 29 |
| Best chapter | 08a — 9/12, 4,700 words | — |
| Median chapter | 2/12, ~850 words | — |
| Story (animated) figures | 1 (08a fig. 2) | ≥ 1 per chapter, 29 |
| Current-affairs items | 0 | ~230 |
| Madhya Pradesh items | 0 | ~175 |
| Laxmikanth pages claimed | 942 of 950 (99%) + 8 deliberately out of scope | 950 |

The gap is not evenly distributed: **08a is the reference implementation**, and 26 chapters are still v1 skeletons from before the contract existed. That is the honest baseline.

### 2a. Why v2 exists — the four failures it fixes

The v1 course was measured before any of this was planned, and four faults came out of the measurement. They are recorded here because every rule in §4 answers one of them.

| Failure | Evidence | The rule it produced |
|---|---|---|
| **Depth collapses** | 01–05 run 1,900–5,700 words; 06–27 average **914**. Ch 13 gave 684 words to Articles 79–122 — the whole of Parliament. | 2,500–4,000 words per chapter (§4). A 900-word chapter can list; it cannot explain a mechanism, walk a case ladder and stage an argument. |
| **Figures are tables in disguise** | 37 of 77 figures contained **no arrow, node or axis**; 0 mind maps, 0 axes, 0 labelled maps; only 2 decision shapes in the course. | The twelve permitted forms and the ban on bullets-in-a-box (§8, `TEACHING-SYSTEM` §5). |
| **No verbatim layer** | Across 35,644 words the Constitution was quoted in full in a handful of places; everything else was paraphrase. That is why the notes could not produce "UPSC wording" — the wording was not in them. | The Verbatim and Decode blocks, and the rule that a quote is never reconstructed from memory (§4). |
| **Reasoning is assertion-first** | Representative, from the old Ch 19: *"Article 249 is the one to remember … It has been used rarely."* Why the Rajya Sabha was given the power, what the one-year clock does, and whether it has ever been used were all absent — and "used rarely" was unfalsifiable. | The M-I-S-E standard and the Genesis chain (§3, S1), plus the source rule: a claim that cannot be traced is deleted, not softened. |

---

## 3. The production line: eight stages

Each chapter passes through S0 → S7. Stages 0–3 are planning; 3 → 4 is a **hard gate** ("Approve Blueprint"); 4–6 are production; 7 is publication.

### S0 · SCOPE — the chapter card
Ten lines, written before anything else:

```
chapter     08b — Equality and Freedom (Articles 14–22)
module      M2 · The Constitutional Core
target      4,000 words · 4 figures · 1 story · 8 CA items · 6 MP items
spine       Laxmikanth ch. 8, pages 113–159 (47 pp)
doctrine    JN Pandey ch. on equality & personal liberty
fresh       PMF Magnum 2026 (2024–25), MAINS 365 §1 (reservation, sub-classification)
PYQ         MAINS 365 §11 — pending; Laxmikanth PYQ tables in the meantime
split?      no — 4,000 words fits one chapter
```

### S1 · EXTRACT — the claim inventory
`python3 tools/pull_source.py laxmikanth --pages 113-159` and read it. Then build the inventory the way StudyForge counts "definitions / formulas / PYQs / statistics / timelines":

| Inventory | What we log | Where it ends up |
|---|---|---|
| **Provisions** | Every article and clause in scope, verbatim | Block 1 (two quoted in full, the rest tabled) |
| **Judgments** | Case, year, bench, one-line holding | Block 4 ladder |
| **Doctrines** | Named tests and their elements | Block 3 mechanism |
| **Statistics** | Number, year, source, unit | Block 5 argument, CA block |
| **Committees** | Report, year, recommendation | Block 6 Way Forward |
| **PYQs** | Year, paper, exact phrasing | Block 7 exam |
| **Terms** | Vocabulary the chapter will use | Block 8 lexicon |
| **Misses** | What the sources do *not* answer | Block 9 argument residue |

Anything in the inventory that no block consumes is either cut or given a home. This is the mechanism that stops the notes being "unnecessary things".

### S2 · SPLIT — when a chapter is two chapters
A part is split when it exceeds **4,500 words** or **four figures**, or when it spans two distinct litigable questions. The split is decided here, not discovered halfway through. Part III is already split (08a/08b/08c); candidates for later splits are 10 (amendment vs basic structure), 13 (Parliament vs committees) and 26 (elections vs representation).

### S3 · BLUEPRINT — one page, approved before writing
For each chapter, a single file `polity/blueprints/<chapter>.md` containing:

1. the S0 card;
2. the 12-block plan, one line of intent per block;
3. the figure sheet — for each figure: **form** (from the twelve permitted), **the one relationship it shows**, and its **story steps** if animated;
4. the CA list (window A and window B) with dates;
5. the MP list;
6. the source ledger (pages used);
7. the answer-canvas question and the two quotable sentences.

**Gate.** No prose is written until the blueprint is approved. If a blueprint cannot state a figure's single message in one sentence, that figure is a table.

### S4 · BUILD — blocks and figures
Twelve blocks in fixed order (§4). Figures are built one at a time and each is rendered to PNG and looked at before the next one starts:

```
/tmp/v/bin/python /tmp/render.py polity/<chapter>.html     # one PNG per figure
```

### S5 · VALIDATE — seven gates (§7)
### S6 · ASSEMBLE — build, check, audit
```
python3 tools/build_polity.py && python3 tools/check_polity.py && python3 tools/audit.py
```
### S7 · PUBLISH — commit, push, present
One commit per chapter, message naming the blocks and the figures. The dashboard is re-run and the numbers in §2 updated.

---

## 4. The chapter object: twelve blocks

The eight blocks in `TEACHING-SYSTEM.md` remain. Three are added — **Current Affairs**, **Madhya Pradesh**, **Sources** — and the Lexicon absorbs the Hindi gloss you asked for.

| # | Block | Anchor | Budget | Must contain |
|---|---|---|---:|---|
| 1 | **Hook** | `#hook` | 90 w | The problem, posed as a gap. No "in this chapter". |
| 2 | **Verbatim** | `#verbatim` | 250 w | Two provisions quoted in full, with source line. **Never from memory.** |
| 3 | **Decode** | `#decode` | 250 w | 4–6 rows: phrase → what it does → what a court asks. |
| 4 | **Mechanism** | `#mechanism` | 350 w | One figure that shows the machine + the reasoning that explains it. |
| 5 | **Doctrine ladder** | `#ladder` | 400 w | 6–9 rungs, one line of holding each, ending "today's position". Superseded cases stay, marked. |
| 6 | **Argument** | `#argument` | 450 w | For / against as a two-column table, then the residue the Constitution leaves open. |
| 7 | **Exam** | `#exam` | 350 w | ≥3 prelims traps as wrong→right pairs; **Answer Canvas**; 2 original sentences. |
| 8 | **Lexicon** | `#lexicon` | 200 w | 10–20 terms, each glossed in one clause, **with a हिन्दी column**. |
| 9 | **Recall** | `#recall` | 150 w | One picture to redraw from memory + ≤8 application questions. |
| 10 | **Current affairs** | `#current` | 450 w | Window A (2020–24, settled) and Window B (2024→today). 6–10 items, each dated and sourced. |
| 11 | **Madhya Pradesh** | `#mp` | 350 w | The eight-slot MP panel (§6). 5–7 items. |
| 12 | **Sources** | `#sources` | 100 w | Pages used, rung table, "as of" date. Makes the chapter auditable. |

Mean budget ≈ 3,050 words of prose plus figures and tables → **~90,000 words across 29 chapters**, inside the 2,500–4,000 band you approved.

---

## 5. How every book and PDF is covered

Fourteen works sit in `polity/resource/`. They are not equivalent, and the plan does not pretend they are: **one is the spine, one is the doctrine layer, one is the freshness layer, and the rest are consulted on demand.**

| Work | Pages | Text? | Role | How it is used | Coverage rule |
|---|---:|---|---|---|---|
| **Laxmikanth 8th ed.** | 1,186 (950 chapter pp) | yes | **SPINE** | Wording and coverage for all 29 chapters; chapter numbers mapped in `laxmikanth-index.md` | **Every chapter page claimed** — 942 of 950 reach a chapter, the remaining 8 are Foreign Policy, out of syllabus |
| Laxmikanth alt scan | 1,198 | yes | Fallback | Same book; used when a spine page is corrupt | on demand |
| **J.N. Pandey** | 550 | yes | **DOCTRINE** | Deeper case reasoning where Laxmikanth states a holding without the argument | every chapter with ≥5 cases |
| **PMF IAS Prelims 2026** | 105 | yes | **FRESHNESS** | 2024–25 schemes, Acts, indices, statistics | every chapter's Window B |
| **Vision IAS Polity & Governance 2021** | 263 | yes | **GOVERNANCE** | Ch 27 wholly; governance halves of 19–26 | ch 19–27 |
| **Vision IAS PT-365 2022** | 60 | partial | **CA FORM** | The `Why in the News` idiom and Prelims trap patterns | ch 5–27 |
| **MAINS 365 2025** (extracts) | ~30 of 102 | yes | **MAINS REGISTER** | Answer Canvas, Key Words, for/against tables, 2023–25 facts | ch 1–8, 13, 16 |
| OnlyIAS Sampoorna 1 & 2 | 544 | yes | Cross-check | Tables; a second opinion on any bare claim | contested claims only |
| **Manuj Jindal (AIR 53)** | 250 | yes | Answer register | How an answer opens and closes | ch 4, 6, 7, 9 |
| AKS quick revision | 68 | yes | Revision lists | Never cited; used to check we have not omitted a standard point | per chapter, once |
| IAS Network notes (Eng + Hindi) | 223 | yes | Hindi terminology | The हिन्दी column of the lexicon | ch 5–27 |
| **D.D. Basu** | 248 | **no** | Reference | Read on screen if a point is contested; cannot be searched or quoted | never cited by page |
| Vision 2021 Parts 1–4 | 4 vols | **encrypted** | — | Blocked; ask for an unlocked copy | not used |
| Handwritten / Khan sir / Raj Holkar | 256 | no | — | Unusable | not used |

**The coverage rule, stated once:** a page is "covered" when a chapter claims it in its Sources block. The spine is claimed page by page and audited by machine (`audit.py` reports 99% + 8 out-of-scope). The secondary works are claimed by *question* — a page earns a read only if it answers something the chapter has already asked. That is deliberate: reading 4,000 pages of overlapping reference material produces notes, not a course.

---

## 6. Madhya Pradesh: the per-chapter panel

Every chapter ends with a fixed eight-slot panel. The slots never change, so the reader knows where to look and a contributor knows what to fill.

| Slot | What goes in it | Example (verified) |
|---|---|---|
| **MP-1 · Constitutional footprint** | MP's numbers in the Union: Lok Sabha and Rajya Sabha seats, Assembly strength, High Court principal seat and benches, number of districts | Assembly 230; HC principal seat Jabalpur with benches at Indore and Gwalior — *remaining numbers marked `verify` until taken from ECI / MP Vidhan Sabha* |
| **MP-2 · State institutions** | The state-level analogue of whatever the chapter is about | MPPSC, MP State Election Commission, MP Human Rights Commission, MP Lokayukta |
| **MP-3 · MP and the courts** | A judgment from the MP High Court or a Supreme Court case arising in MP, on this chapter's subject | to be filled per chapter from the MP HC reporter |
| **MP-4 · MP policy 2020–2024** | Settled state policy that illustrates the chapter | Ladli Behna Yojana (2023): ₹1,250/month to women aged 23–63 |
| **MP-5 · MP policy 2024–today** | Current, dated, sourced | Budget 2025–26 of **₹4,21,032 crore**, presented 12 Mar 2025, fiscal deficit 4% of GSDP, ₹18,669 crore for Ladli Behna |
| **MP-6 · MP data** | Two or three numbers usable in an answer, with year and source | GSDP, fiscal deficit, per-capita income — from the MP Economic Survey, not from memory |
| **MP-7 · MP in a Mains answer** | One sentence showing how to deploy the MP material without irrelevance | "The 2025–26 MP budget's 4% fiscal-deficit target illustrates the fiscal space constraint that Article 293 borrowing ceilings create for States." |
| **MP-8 · MP vocabulary** | 3–5 Hindi/administrative terms a Hindi-medium answer would use | to be filled with the lexicon |

**Verified seeds** (already gathered, to be reused rather than re-researched):

| Item | Date | Fact | Source |
|---|---|---|---|
| MP Budget 2025–26 | 12 Mar 2025 | ₹4,21,032 crore; no new taxes; fiscal deficit 4% of GSDP; ₹18,669 crore for Ladli Behna; beneficiaries to be linked to Atal Pension Yojana | MP Finance Minister's budget speech; TOI, Business Standard 12–13 Mar 2025 |
| Four state missions | 1 Jan 2025 | Yuva Shakti, Garib Kalyan, Farmer Welfare, Women Empowerment missions launched | CM's announcement, Nov 2024–Jan 2025 |
| Investment Promotion Policy 2025 | notified 24 Feb 2025 | State industrial policy for investment, jobs, balanced regional growth | MP Gazette; nsws.gov.in copy |
| MSME Promotion Scheme 2025 | 20 Jun 2025 | Financial, infrastructure and export incentives for MSMEs | MP MSME Department |
| Cyber Tehsil | 21 Apr 2025 | MP Revenue Department won the Prime Minister's Excellence Award for Cyber Tehsil | Civil Services Day awards |
| PM MITRA textile park, Dhar | 17 Sep 2025 | Foundation stone for the country's first PM MITRA park, at Bhainsola, Dhar | PIB / state releases |

**Validation note, and an example of why the gate exists:** the 2025–26 budget was reported as a "15% increase over ₹3,65,067 crore" by one paper and "over ₹3.75 lakh crore" by another. The two cannot both be right. The rule resolves it — **the primary document wins** (the Finance Department's budget-at-a-glance), and the secondary reports are cited only for the date. Every MP item carries a `verified` or `verify` flag, and unverified items are not published.

---

## 7. Current affairs: two windows, one discipline

### Window A — 2020 to 2024, settled
Eight items maximum per chapter, chosen for what has **settled into the syllabus**, not for what was loud. Tests, in order:

1. Did it change the constitutional or statutory text? (105th, 106th Amendments; BNSS/BNS/BSA 2023)
2. Did a court settle a doctrine? (*Davinder Singh* 2024 on sub-classification; *Property Owners* 2024 on Article 39(b); the Article 370 judgment 2023)
3. Did an institution change its practice? (CEC appointment law 2023; electoral bonds struck down Feb 2024; CAA rules 2024)
4. Is there a number that a Mains answer needs? (women in the 18th Lok Sabha: 74; pendency 4.7 crore)

Rejected without discussion: awards, appointments of individuals, party politics, anything that will be false in two years.

### Window B — 2024 to today (23 Oct 2026), rolling
The same tests, but items carry a **date and an "as of" stamp**, and are re-checked at every build. Three states are allowed: `current`, `superseded` (kept, labelled — the examiner still asks about the old position), `withdrawn`.

### The item format — fixed, so it can be validated
```
2024-02 · Electoral bonds struck down
Fact     The Supreme Court held the electoral-bond scheme unconstitutional (Feb 2024).
Holding  Anonymous political funding violates the voter's right to information under Article 19(1)(a).
Use      Ch 26 (elections), Ch 8a (Article 19), Ch 27 (transparency).
Source   SC judgment; PIB; PRS. Verified.
```

### Where the items come from
PIB · PRS Legislative Research · Supreme Court and High Court judgments · ECI · Law Commission · NCRB · Economic Survey · MoSPI · Vision PT-365 and MAINS 365 · PMF Magnum · one newspaper **only for dates**. A newspaper is never the sole source for a legal fact; the judgment or the statute is.

### The gap that matters
MAINS 365 §11 is the **PYQ bank 2013–2024, syllabus-wise** (p. 93) and it is unreachable: the PDF fetcher stops at page 30. Download the file in a browser and drop it into `polity/resource/mains365-2025/`. Until then, PYQs come from Laxmikanth's per-chapter tables and from the questions already quoted in `04-mains-answer`. **This is the single highest-value thing you can add.**

---

## 8. SVG: from diagram to story

Three tiers. Every chapter gets tier 1, most get tier 2, a few earn tier 3.

**Tier 1 — static diagram.** The twelve permitted forms in `TEACHING-SYSTEM.md` §5. Still the majority: a comparison rail or a matrix does not need to move.

**Tier 2 — staged story.** The figure reveals its groups in reading order, one step at a time, when it scrolls into view. Implemented already, no dependency:

```html
<figure class="fig story">
  <svg viewBox="0 0 980 520" role="img" data-story="1" aria-label="…the relationship, stated as a sentence…">
    <g class="s" style="--step:1"> … </g>
    <g class="s" style="--step:2"> … </g>
  </svg>
  <figcaption><span class="step-count">6 STEPS</span><b>Figure 8a.2</b> — the takeaway.</figcaption>
</figure>
```

Rules:
- **6 steps maximum.** Each step is a complete thought — a question asked, a branch taken, a consequence named.
- **The static frame is the truth.** Print, `prefers-reduced-motion`, and no-JS all show the finished diagram. Animation is never load-bearing.
- **One runner per figure at most** (a travelling dot on a flow), never decorative motion.
- **A replay control** is added automatically; it exists because students re-watch, which is the whole point of interactive visual learning.
- **Animation must survive resvg.** Every figure is rendered with animations disabled and checked as a still — if the still is wrong, the animation is decoration on a broken figure.

**Tier 3 — the case story strip.** Three or four panels that narrate *claim → objection → holding → consequence*, staged like a comic. Used where the doctrine is a story rather than a structure: 08b (Article 21: *Gopalan* → *Maneka* → *Puttaswamy*), 10 (the amendment ladder), 18 (the Emergency of 1975). One per chapter at most.

**What "animation" is *not* here:** no video, no scroll-jacking, no canvas, no external library, nothing that fails offline or in print. The test is whether a student can redraw the final frame from memory — motion only buys attention on the way there.

---

## 9. Data validation: seven gates

| Gate | Question | How it fails | Caught by |
|---|---|---|---|
| **G1 Text** | Is the provision quoted from the Constitution, not from memory? | Paraphrase presented as quotation | Source line under every quote; `[verbatim not verified]` where it cannot be checked |
| **G2 Case** | Name, year, bench, holding — all four? | "The Supreme Court has held…" with no case | Ladder table has a year column; a missing year is a build error |
| **G3 Number** | Value + year + unit + source? | A statistic with no year | CA item format has fixed fields |
| **G4 Conflict** | If two sources disagree, is the primary cited? | Two irreconcilable figures, both quoted | MP budget case above — primary wins, secondary cited for date only |
| **G5 Currency** | Is every CA item dated and every claim "as of" today? | A 2021 fact presented as current | "As of" line in the Sources block |
| **G6 Template** | Are all twelve blocks present? | A chapter that reads well but has no Current Affairs panel | `audit.py` — 12/12 or it is not done |
| **G7 Figure** | Does it render, and does it show a relationship? | Text in a box; a still that is blank | `check_polity.py` + a rendered PNG reviewed by eye |

**Rung tags** stay as they are: `[C]` constitutional text · `[S]` statute · `[J]` judgment · `[R]` report/commission · `[T]` secondary · `[N]` news. A sentence with no tag in the argument blocks is a sentence that has not been checked.

---

## 10. The schedule

Eight batches. Each batch ends with a build, a check, an audit, a commit and a short report to you.

| Batch | Chapters | Theme | Words | Figures | Why in this order |
|---|---|---:|---:|---:|---|
| **B0** | 08b, 08c | Finish Part III | 7,000 | 7 | Every other chapter cross-refers to them; 08a is the template |
| **B1** | 10, 09, 05 | The doctrine core | 9,500 | 9 | The amendment ladder is the spine of the course's reasoning |
| **B2** | 13, 16, 26 | The three worst ratios | 10,200 | 10 | Parliament 688 w, Supreme Court 906 w, Elections 794 w — and the three most examined |
| **B3** | 11, 12, 14, 15 | Machinery | 10,400 | 10 | Depends on 13 landing first |
| **B4** | 17, 18, 06, 07 | Judiciary, emergency, Part II | 10,200 | 10 | |
| **B5** | 19, 20, 21, 22 | Federalism + two maps | 10,800 | 11 | Needs the fiscal data from B3 |
| **B6** | 23, 24, 25, 27 | Bodies, regulators, governance | 11,200 | 10 | 27 is built from Vision + PMF, not Laxmikanth |
| **B7** | 01, 02, 03, 04 | Foundations, rewritten | 8,800 | 9 | Last on purpose: 01 must be *cut* to 1,800 words, easiest once the standard is set |

**Totals: 29 chapters · ~88,000 words · ~86 diagrams (of which ~29 animated) · ~230 CA items · ~175 MP items.**

**Effort:** one chapter is one working turn, plus one gate turn per batch. Roughly **40–45 turns**. B0 within two turns; B2 is the batch that changes the marks most.

---

## 11. Definition of done

A chapter is published when all ten are true:

1. `audit.py` shows **12/12**.
2. Words within 2,500–4,000 (or a recorded exception, as with 08a's tables).
3. 2–4 figures, at least one animated at tier 2; every figure rendered and looked at.
4. Every quotation has a source line; every case has a year; every number has a year and a source.
5. Answer Canvas present with a real question in the examiner's phrasing.
6. Lexicon has the हिन्दी column filled.
7. Window A and Window B present, dated, with `verified` flags.
8. MP panel has all eight slots, with `verify` flags where a fact is not yet confirmed.
9. `check_polity.py` clean; `build_polity.py` builds 30 pages.
10. Committed with a message that names the blocks and the figures.

---

## 11b. Parallel research — the prompt loop

Every chapter has a **research brief** in `polity/prompts/` that can be handed to another AI or a researcher. That is how verification, currency and the MP layer scale without me guessing.

```
prompts/08b-equality-and-freedom.md
   → (any model with web access)
   → answer in the return contract (VERBATIM / JUDGMENT / FACT / CURRENT / MP / PYQ / CORRECTION blocks)
   → python3 tools/ingest_research.py answer.md --chapter 08b
   → polity/research/08b.md   (validated, with a GAPS section)
   → chapter
```

Why the contract matters: an answer in prose cannot be checked, and prose answers quietly contain invented citations. The ingestion tool **rejects a claim that has no source**, flags "recently", flags a judgment with no year, and refuses a malformed date. The prompt asks; the tool enforces.

| File | Job |
|---|---|
| `prompts/01-…`–`27-…` | One standalone prompt per chapter — method, causal chain, provisions, cases, numbers to verify, both CA windows, the MP slots, the PYQ ask, the return format |
| `prompts/_kit/99-validator.md` | A **different** prompt: hand it a finished chapter and it returns a ranked defect list with quotations |
| `prompts/_kit/_example-return.md` | A sample answer, containing two deliberate failures, so the format and the validation are both visible |

Expected yield per chapter: **60–120 claims**, of which roughly a third will be corrections to something we currently assert. Research is ingested before the batch that needs it, never after.

This changes the schedule in §10 for the better: **B0, B1 and B2 can run in parallel with three research calls**, because the prompts do not depend on the prose.

## 12. What I need from you, and when

| # | Item | Blocks | Needed by |
|---|---|---|---|
| 1 | **MAINS 365, pages 34–102** (the PYQ bank at p. 93) | Nothing, but it improves every chapter's Exam block | B2 at the latest |
| 1a | **Run three prompts** — `08b`, `10`, `13` — through whichever model you use, and drop the answers anywhere in the repo | Cuts my research time per chapter by roughly half and adds an independent check | Before B0 |
| 2 | **MP depth** — is the MP panel for MPPSC-level recall, or only as Mains illustration in a UPSC answer? | The MP panel's size (350 w vs 800 w) | B0 |
| 3 | **MP source preference** — state government releases only, or coaching compilations acceptable? | MP validation rule | B0 |
| 4 | **CA cut-off** — treat 23 Oct 2026 as the standing "as of" date? | Window B | B1 |

Until these arrive I will proceed on: UPSC-level MP illustration (350 w), primary sources first with coaching compilations as leads, and a standing "as of 23 October 2026" stamp.
