# Two outbound prompts, 29 October 2026

One to the chapter 02 SVG auditor on `arena/861081c9-mp` (read at `d846387`), one to the implementor on `arena/fee670f7-mp` (read at `6e24d7d`). Both are also in the chat as copyable blocks. The reasoning behind each is in `REVIEW-CH02-SVG-PLAN-01.md`, and neither prompt repeats it.

---

## P-06-A · to the chapter 02 SVG auditor

Purpose: correct the one thing that would break every plate (the font floor unit), stop the register spreading across four chapters before one plate is served, and give the builder a home inside `tools/` instead of beside it.

Not asked for: more chapters, more prototypes, more plates. One plate, ported properly.

## P-06-B · to the implementor

Purpose: the numbering sweep first, because it is what `PROMPT-05-FIXLIST-SECOND.md` already asked for at `2c1f630` and `6e24d7d` still shows 368 headings with 67 unnumbered and 280 printing a number that disagrees with `data-num`. Second, one coordination line: when a `floor` layout lands in `tools/figkit.py`, it lands by review, and the allowance ledger stays at 95 or below.

Order is deliberate. A plate keyed to a station is keyed to an anchor id, and 33 cross references are still on the old numbers.

---

## Record of what was checked before writing these

- `origin/arena/861081c9-mp` is still **`d846387`**, unchanged since my review. Nothing to re-measure.
- `origin/arena/fee670f7-mp` is still **`6e24d7d`**. `tools/figure_allow.tsv` there is **95 data lines under a cap of 95**, and `tools/figkit.py` carries `room` at line 1314 and `scene` at line 1528 in the `LAYOUTS` dict, with no layout named `floor`.
- `figkit`'s `room` is a four column table of who, what they wanted, what they would not give, and the result. It is not a plan view. That is why one new layout is still needed, and only one.
