# Part 1. Economy v0.3

I applied D10 and rebuilt the figure for narrow screens. I wrote v0.2 and I wrote v0.3, so neither is independently reviewed. Nothing here is accepted or verified.

| Change | What I did | Rows |
|---|---|---|
| D10 | Situation one no longer says "as a blunt last resort". It now reads "or a rise in CRR, which acts on every bank at once", which matches the D7 mechanism wording. | E-37 |
| V1 and the split | The two-panel figure is now two single-purpose figures. `rbimp-fig-1` is the corridor and `rbimp-fig-2` is the five hand-offs. Each has its own twin. | E-30, E-38 |
| V1 sizing | Each viewBox is 480 units wide, and every label is at least 16 units. Fine print I had in the old figure is gone. The detail moved to the prose and the twins. | E-38 |
| New D13 | The old caption said the schematic was "drawn from the RBI Act, 1934 and the Reserve Bank's published operating framework". I have not opened either, so that was a provenance claim I could not support. The captions now say only "drawn for this page". | none |
| Desc shortened | The SVG `desc` is now two sentences that point to the twin. Before, it repeated the twin, and a screen reader would have read the content twice. Auditor 3 should confirm parity. | none |
| Cross-reference | "In the second panel of the figure" became "in the second figure". | none |

**Found while rebuilding, not applied, and I recommend applying both with your go-ahead:**
- **D11.** The opening says "the Governor announces". The page now says the committee decides, so the sentence should read "the Reserve Bank announces the committee's decision". It is source-independent, under E-08 and E-13.
- **D12.** Unsourced frequency and strength words remain: "tends to stay inside", "mostly deposits", "a large share", "mostly as government securities", "Students often reverse" and "often said". Each needs a source or a softer verb. This is the E-37 scan.

**Still held:** D2 (E-36), D5 and D6 (E-33, E-34), and D4 (Auditor 3).

**New row:** E-38 asks Auditor 3 to measure the effective text size of both figures at the narrowest supported width, against N7.

```html
