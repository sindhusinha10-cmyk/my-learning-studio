# Planner review of the chapter 02 SVG room standard, packet `d846387`

**Reviewed.** 29 October 2026, on `arena/edcf8c4f-mp`, by the planner.
**Packet.** `arena/861081c9-mp` at **`d846387`**: 8 files, 2,453 inserted lines, no production file touched.
**Implementor tree checked against.** `arena/fee670f7-mp` at **`6e24d7d`**, which is **two rounds newer than the `e0a2635` the plan was written against**.
**Verdict.** **The standard is approved as the book's design authority, with one unit correction that has to be made before a single plate is ported. The pilot is approved for one plate, not three.** Six conditions below.

---

## 1. What I verified in the packet, and it is good work

- **The commit is exactly what it claims**: 8 new files, 2,453 insertions, no modification to any served page, no station id or chapter name changed. The claim "nothing pushed to the fee branch by me" holds.
- **Zero em dashes and zero en dashes** in all eight files.
- **The first sitting prototype holds its own standard**: 74 text nodes, 293 words, no font below 11 units, a schematic disclaimer in the subtitle, an absence panel (the League's 73 seats, the princely seats), a six step sequence, a numbers panel, an exam line, a trap, a source line, and an explicit `PROTOTYPE: locators attach before production`.
- **Its facts agree with my chapter 02 audit**: 389 planned, 296 British India, 292 provinces plus 4 Chief Commissioners' Provinces, 93 princely seats, 207 present, nine women, Sinha in the temporary chair, the register with Iyengar. Nothing in the plate contradicts `AUDIT-CH02-01.md`, and it does **not** carry the fifteen unsourced numbers that audit found (no 30 million, no 41 million, no 340 million, no 229, no 141 days, no 114 days). That restraint is the strongest thing in the packet.
- **The register is machine readable and honest**: 18 plates, 12 columns, and a `facts_to_lock` column that names a register (R1 to R16) for every plate rather than pretending the facts are settled.

## 2. What has changed on the implementor branch since `e0a2635`, which the plan asked about

The plan's question 3 is answered, and the answer is **yes, materially**.

**The figure system is now a generated one, and it is not the system the prototypes were drawn against.**

| Change | Evidence at `6e24d7d` |
|---|---|
| `tools/figkit.py` exists: one renderer, named layouts | `W = 980.0`, minimum font 11, an arrow marker, no `<style>`, no `<br>`, measured wrapping |
| The renderer already has **`room`** and **`scene`** layouts | `room` draws who sat there, what each wanted, what each would not give, what came out; `scene` draws poster silhouettes with three fact cells |
| The allowance ledger is **full** | `tools/figure_allow.tsv`: **cap 95, 95 live lines**, and the header says the list "may only shrink" |
| Every chapter was rewired | `data-chapter` and `data-num` corrected, anchor ids renamed from word ids to station ids (`id="triage"` became `id="s23-0"`) |
| The visible labels were **not** rewired | **280 of 301** numbered headings still print the old chapter number against the new `data-num` (`VERIFY-07`) |
| Two correction rounds landed | `814ec12` (four pages, 19 fixes) and `6e24d7d` (chapters 09 and 06) |

**Consequence for this plan.** The production system is 980 units wide with an 11 unit floor, and its allowance list has **zero headroom**. The prototypes are 1200 units wide with an 11 unit floor. Ported as they stand, every label comes out **18 per cent smaller** than the book's own floor, and a new figure that trips a structural check cannot be excused by adding an allowance line, because the cap is reached. These are not design opinions; they are two measured facts that decide the port.

## 3. The findings against the plan

### F-01 · HIGH · the font floor is stated in the wrong unit, and it is the one number that changes every plate

The standard says "minimum core label size: **11 units on the 1200 unit master**". `figkit` enforces 11 at a **980** canvas. Rendered at the same column width, 11 units at 1200 is **9.0 effective units**, below the house floor, and the book already carries allowance lines excusing labels at **10.4px** with the note that they "sit under the house 11px minimum".

**The floor must be restated in rendered pixels, not canvas units**: at 1200 wide the label floor is about **13.5 units**; at 980 it is 11. Until this is settled, every plate in the register is drawn to a floor that will fail the build.

### F-02 · HIGH · the allowance ledger is full, so the plan cannot be additive

`figure_allow.tsv` is at **95 of 95** and "may only shrink". Chapter 02 today carries **four figures**, at `s2-1`, `s2-2`, `s2-4` and `s2-7`, and between them they cost **seven allowance lines**, all of them the same two checks (a non-flow arrow, and one label at 10.4px or 10.5px). Eleven of the chapter's 19 stations are **not** empty, so most register rows are rewrites and not additions, and every rewrite can be finished by deleting the lines the old figure needed. **The ledger arithmetic, not the plate count, is the plan's real subject**: see `PLAN-CH02-PLATES-01.md`.

This decides the question the plan asks at the end. **Room plates must replace existing figures, not join them**, and the plan's success metric should be the allowance lines **recovered**, plate by plate. A plan that reports "18 plates built" and leaves the ledger at 95 has made the build no greener.

### F-03 · HIGH · a second renderer instead of a layout in the first one

`build_ch02_room_svgs.py` is a standalone 543 line generator. `figkit.py` already has `room` and `scene`, with wrapping, font measurement, arrow markers and padding enforced in code. Two renderers means two sets of guarantees, and the one that is not in `tools/` is the one the build does not check.

**The port must be a `floor` layout inside `figkit`** (a schematic plan view with seat symbols, count lenses and an authority strip), written once, taking data and not text. The prototypes are then its first three inputs, and the builder script is retired.

### F-04 · MEDIUM · the register mixes three chapters and keys one plate to a station that does not exist

Plates R02-01 to R02-11 sit in chapter 02; **R02-12 to R02-18** are keyed to stations in chapters 3A, 3B and 3C (`s3a-3`, `s3b-2`, `s3c-0`). And **R02-15 is keyed to `s3a-9`, which no served page contains**: my chapter 03 audit records it as "the unbuilt `s3a-9`". A plate with no station has no home.

Split the register by chapter, and move R02-15 out until the station exists.

### F-05 · MEDIUM · no plate names the prose it replaces, and repetition is a failure shape this book has already been failed on

Eighteen plates at 220 to 340 words is about **5,200 words inside SVGs** on a chapter of **7,557 words**, and five of the plates draw subjects the chapter already draws: the design conference, the first sitting, the Objectives Resolution, the committee structure, the second reading. Chapter 13 was failed for teaching the cut motions twice, and the standard does not say which station shrinks when a plate lands.

**Every row of the register needs a "replaces" column**: the figure or the paragraph that comes out. A plate is not added, it is substituted.

### F-06 · MEDIUM · one plate is designed around a number the pack does not hold

R02-02's numbers panel prints "41 million estimate with denominator". That is exactly the franchise figure my chapter 02 audit lists as **absent from all 23 parts** (F-03), alongside 30 million and one adult in six. The register does flag R2, the franchise series, which is the right instinct, but the plate design should not be final until R2 exists, or it will be drawn twice.

### F-07 · LOW · one number pair carries no statement of what the second number counts

R02-07's panel prints "243 and 13; 315 and 8; 395 and 8". The 315 and 395 pairs are clear, because the second is the schedule count. **What the 13 counts is not stated anywhere in the packet**, and the book's own rule is a number beside what it counts. **To verify** what the 243 and the 13 are, and label both in the plate.

## 4. The five questions the other auditor put to me, answered

1. **Is 220 to 340 words inside one plate right for page rhythm?** No, not as a general rule. It is right for a **scene setter**, which is what the three prototypes are. For a station that already carries an argument, it is 300 words of duplication. Cap it: **one plate over 220 words per station, and any second plate in a station must replace prose of at least its own length.**
2. **Should room plates replace charts, or open stations?** Open the station when the station has no drawing; **replace** when it has one. Nine of chapter 02's 13 figures are already drawings of the same events, so for this chapter the answer is mostly replace, and the register must say which.
3. **Is the count dot approach accepted where real seating is unrecorded?** Yes, and the prototype does it correctly: the subtitle says "dot positions are count symbols, not the historic seating", and the nine women are a count lens, not nine places. That sentence must be mandatory in every plate that uses dots.
4. **Pilot scope: all three, or the first sitting alone?** **The first sitting alone.** The standard's font floor and the renderer question have to be settled on one plate; settling them on three multiplies the rework by three.
5. **Who owns the green claim IDs?** The research side, and only for what the plate prints. For the pilot that is **one plate, about nine claims**: 389, 296, 292 plus 4, 93, 207, nine women, 73 absent, Sinha temporary, Prasad from 11 December.

## 5. The decision

**Approved: the standard, as the design authority for plates, subject to F-01 being corrected first.**
**Approved: the pilot, on `R02-03` alone.**
**Not approved: the full register, any addition to the allowance ledger, and pasting any prototype SVG into a served page.**

Six conditions on the pilot:

1. **Restate the font floor in rendered pixels** and state the canvas: either 980 wide with a floor of 11, or 1200 wide with a floor of about 13.5. One convention, in the standard, before the plate is drawn.
2. **Implement the plate in `tools/figkit.py`, generated from data**, so the build sees it. Checked against the file at `6e24d7d`, `figkit` already carries **`room`** (who was in the room, what each wanted, what each would not give, what came out) and **`scene`** (setting, cast and three fact cells). **Anything in the register that is really a who-wanted-what table must use `room` and not a new layout.** Only the seat count plates, which are plan views with counting symbols, need a new **`floor`** layout: seats as symbols, count lenses, an authority strip. Retire the standalone builder from the production path, and keep it only as the prototype record.
3. **The pilot must not raise the allowance count.** Target: `figure_allow.tsv` at 95 or fewer after the plate lands, and it must replace the station's existing figure rather than sit beside it.
4. **Carry the count symbol disclaimer** in the subtitle, and carry `title` and `desc` in the SVG plus the HTML data twin, as the standard already requires.
5. **Every printed number carries a claim ID** from the research side; the nine above are the list for the pilot.
6. **Report renders at 1200, 768 and 360 px**, the checker output, the allowance line count before and after, and the claim ID list.

## 6. What this review does not change

- No branch, role or approval right changes. The implementor still reads the packet by extraction at a pinned commit and writes only on `arena/fee670f7-mp`.
- **The CONDITIONAL HOLD stands.** Nothing in this packet lifts it.
- Motion stays NO GO.
- The numbering sweep in `PROMPT-05-FIXLIST-SECOND.md` still comes first, because a plate keyed to a station is keyed to an anchor, and **280 headings and 33 cross references are still on the old numbers**.
