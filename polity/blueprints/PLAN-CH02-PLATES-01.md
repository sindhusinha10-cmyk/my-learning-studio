# The chapter 02 plate programme, second draft

**Author.** Planner, `arena/edcf8c4f-mp`.
**Supersedes, for chapter 02 only.** The plate ordering in `CH02-SVG-ROOM-AND-DIAGRAM-STANDARD.md` (`d846387`).
**Keeps.** That standard's drawing grammar: subtitle disclaimer, absence panel, count lens, exam line, trap, source line, title and desc, HTML data twin. The grammar was right. The programme around it was not.
**Measured against.** `arena/fee670f7-mp` at `6e24d7d` and the served page `polity/book/src/02-making-of-constitution.html` at the same commit.

---

## 1. Three inversions, and why each one is arithmetic

### 1.1 Design from the four occupied figure slots, not from a subject list

Chapter 02 is **19 stations, `s2-0` to `s2-18`**, and it already carries **four figures**:

| Figure sits at | Its caption says | Text nodes | Allowance lines it costs |
|---|---|---:|---:|
| `s2-1` | The demand, rung by rung. Twelve steps | 64 | 2 |
| `s2-2` | The House, counted by community. The 296 returned | 35 | 2 |
| `s2-4` | The officers of the first sitting. Six tiles | 36 | 2 |
| `s2-7` | Seven on the warrant, nine in the room | 34 | 1 |
| | | **169** | **7** |

The register's 18 rows treat all 19 stations as empty. Eleven of them are not. Any row keyed to `s2-1`, `s2-2`, `s2-4` or `s2-7` is not a new plate, it is a rewrite, and a rewrite has a different budget from an addition: it must finish by deleting the allowance lines the old figure needed.

**This is already a live collision.** The pilot, `R02-03`, is the first sitting. `s2-2` already counts the 296 by community and `s2-4` already names Sinha as temporary chairman from 9 December and Prasad from 11 December. The plate as drafted teaches both a second time, which is the shape chapter 13 was failed for. **`R02-03` must be re-aimed**: the one thing neither figure shows is the gap between the House as designed (389), as elected (296 returned, 292 provinces), and as present (207). That is a plate about attendance, and it belongs at `s2-2` replacing the community split, not beside it.

### 1.2 The ledger is the programme's success metric, not its casualty

`tools/figure_allow.tsv` at `6e24d7d` is **95 data lines against a cap of 95**, and a line that no longer matches a reported problem fails the build as stale. So the ledger has three possible moves and no fourth:

| Move | Effect |
|---|---|
| Add a plate that trips a check | needs a line, cap reached, **build fails** |
| Add a plate that trips nothing | no line, allowed |
| Rewrite a plate so an old line goes stale | **line must be deleted**, cap has headroom, and the book gets greener |

All **seven** of chapter 02's lines are the same two checks: "no arrow or decision shape" and "smallest font" at **10.4px or 10.5px**. Every one of the four figures fails the house floor on one label. That is not four design failures, it is one habit: a label squeezed under a bar. Fixing the drawing fixes seven lines at once, and it is the only way this chapter earns the right to a fifth figure.

**Rule for the whole programme: no plate enters without a named exit.** Each row of the register carries `replaces` and `lines_out`, and the sum must be zero or negative.

### 1.3 One layout in `figkit`, and only if a layout is genuinely missing

`figkit` at `6e24d7d` already carries **eighteen layouts**. Four of them are the shapes this chapter needs, and the register's orders can be served without a new one:

| Register subject | Layout that already exists | Why it fits |
|---|---|---|
| Who was in the room, what each wanted, what each would not give | **`room`** | Its docstring is that sentence; four columns, and the result panel |
| The House as designed, elected and present | **`seats`** | `seats(groups)` draws one cell per member, coloured by category; 389 at 40 columns is ten rows |
| Demands and answers | **`demand`** | one row, one demand, one verdict chip |
| Before and after a statute moves a number | **`switch`** | stacked panels with the act as the hinge |
| Big single number beside what it counts | **`stat`** | |
| Six officers, six dates | **`actors`** | |

**`seats` has one cost that must be planned for.** It draws an arrow on its axis, so a seat plate always trips "no arrow or decision shape" and spends a line. Every other shape above is arrow free and spends nothing. **Prefer `room`, `demand`, `switch`, `stat` for new plates; use `seats` only where the count is the argument, and pay the line knowingly.**

The one shape still missing is a **plan view**: a chamber or a bench with positions, for the plates that draw where people sat rather than how many. That is genuinely absent from all eighteen. If it is written, it is written as a layout inside `tools/figkit.py`, by review, taking data and not text, and it is named `floor`. It is needed by **two** rows in the whole register, not by eighteen.

---

## 2. The chapter 02 programme, in execution order

Four rewrites and two openers. Order is by price, cheapest certainty first.

| # | Station | Plate | Layout | Lines out | Lines in | Net |
|---:|---|---|---|---:|---:|---:|
| 1 | `s2-2` | **The House three ways**: 389 designed, 296 elected, 292 provinces plus 4 Chief Commissioners, 207 present, nine women | `seats`, with absent seats in a muted tone | 2 | 1 | **-1** |
| 2 | `s2-4` | **Six officers, one afternoon**: Sinha temporary from 9 December, Prasad from 11 December, and the two numbers the first day is asked for | `actors`, six cells, no squeezed label | 2 | 0 | **-2** |
| 3 | `s2-7` | **Seven on the warrant, nine in the room**: the Drafting Committee as appointed on 29 August 1947 and the two it lost | `room` | 1 | 0 | **-1** |
| 4 | `s2-1` | **Fifty one years of asking**: the twelve rungs, British answer at each, unchanged in content, redrawn to the floor | `flow` or `ladder` | 2 | 1 | **-1** |
| 5 | `s2-3` | **The League's two decisions**: the 1946 election, 73 of the 89 Muslim seats absent, and what the other 16 were | `matrix` or `room` | 0 | 0 | **0** |
| 6 | `s2-16` | **Madhya Pradesh in the Assembly**: the State's own case, which the chapter carries in prose and has never drawn | `stat` or `actors` | 0 | 0 | **0** |

**Entry 7 lines, exit 2 lines, and the cap has five lines of headroom for the rest of the book.** That is the whole argument for this order: the first four plates pay for the last two, and nothing here asks the ledger for a favour.

Numbers 5 and 6 are the only ones that need new research, and they are last. `s2-3` needs the breakdown of the 16 non-League Muslim seats, which the pack does not carry: **send it to the researcher as a question, do not draw it twice.** `s2-16` needs the MP members' names and what each did, and it must not repeat the MP prose already at `s2-16`.

Everything else in the register is deferred, not cancelled, and it goes back to its own chapter: rows **R02-12 to R02-18** are keyed to `s3a`, `s3b` and `s3c` stations and are chapter 03 business.

---

## 3. What survives from the first draft, unchanged

- The drawing grammar, in full: subtitle disclaimer, absence panel, count lens, six step sequence where a sequence exists, numbers panel, exam line, trap, source line.
- `title` and `desc` on every plate, and the HTML data twin.
- "Dot positions are count symbols, not the historic seating" wherever the geometry is schematic. This sentence is mandatory and it is the best sentence in the packet.
- The 220 to 340 word budget for a scene setter, subject to the replacement rule: a second plate in one station must replace prose of at least its own length.
- The font floor, restated once, in rendered pixels: **at 980 wide the floor is 11 units and at 1200 wide it is about 13.5**. One convention.
- The prototypes are the prototype record. They stay as prototypes and are not pasted into a served page.

## 4. Gates, all four mechanical

1. `tools/check_units.py` clean, or every remaining problem named on a live allowance line.
2. `tools/figure_allow.tsv` at **seven lines or fewer for this chapter, and 93 or fewer overall** after plate 4, counted before and after.
**No line added that is not matched by a problem the build actually prints.**
3. Every printed number carries a claim ID from the research side, or is deleted. The register's own gate, applied to the register.
4. Every anchor the plate is keyed to resolves in `/tmp`-style extraction of the served page. Currently **one of eighteen does not: `s3a-9`, for `R02-15`.**

## 5. The one thing not to do

Do not build a fifth prototype, and do not open a second chapter, until plate 1 is on the served page and the ledger line count is reported. The book has four figures in this chapter that all fail the same two checks; the value on offer is the seven lines, not the eighteen plates.
