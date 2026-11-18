# P4 verification notes (CTO mechanical, against the architecture)

Artifact: work/topics/history-modern/h16/VISUAL-PLAN.md, 40,151 bytes, sha256 b3a309b7b452f1fbca780fbb.
The author's self-reported hash is CORRECT this time, and the file is verified pure ASCII with zero em
and zero en dashes. Do not re-derive that.

## What is genuinely strong, and should survive any revision

1. Seven modalities with CSS class vocabulary, markup skeletons, and print rules. This is buildable.
2. The per-station budget covers all six stations, and every station ends with at least one figure plus
   a text twin, including the two stations that declined a scene card. The binding rule that no station
   ships without a figure and a non-empty twin is therefore satisfied.
3. Two refusals are argued, not asserted: S3 refuses a scene card because the Carnatic contest is a
   financial debt cycle and a card would become costume drama; S5 refuses one because the wars were
   decided by Bengal's fiscal engine and a combat card would teach false battlefield causation. Those
   are the kind of refusals that should be kept.
4. Section 7 covers exactly the P12 findings: role and aria wiring, text twins with a minimum row count,
   greyscale survivability, break-inside and page-break-inside on every container, h2 break-after,
   orphans and widows, and no fixed pixel widths.
5. Section 8 sets clean boundaries and refuses to write prose.

## Why it cannot be ratified complete yet

### F1. No visual declares the question it answers

The architecture's P4 exit goal is that each visual answers a declared question, and its gate test is
literally "what question does this visual answer?" must have a real answer. This file contains zero such
declarations. Each modality is justified by what it is, never by what the learner is meant to be able
to answer once it is in front of them.

Cheap fix: add a column to the section 6 budget table and to each station allocation, headed with the
question the visual answers, phrased as a learner question.

### F2. No three structural options where a real choice existed

The architecture requires three structural options wherever the choice is real. The only recorded
alternatives in the file are the two refusals. Where the choice genuinely existed, for example whether
the S4 payoff is best carried by a stepper, a mechanism diagram or a comparison table, no options are
recorded and no rejection reasons exist.

### F3. It forbids the very images Chief 2 is waiting to produce

This is the blocking defect.

Section 8.3 prohibits raster images outright. Section 1.1 defines the 16:9 scene card as inline SVG
geometry with labels. But the owner directive assigns 16:9 historical scene images to Chief 2, and the
architecture's section 4.4 specifies exactly how that works: a composite pattern in which a generated
scene sits inside an SVG frame, the SVG carries all meaning as numbered callouts, the image carries zero
text and zero facts, and each composite ships with a caption, an "illustrative scene, not a record"
label, a callout key and a text twin.

The architecture also requires P4 to emit an image manifest that drives Omni Flow production. There is
no image manifest in this file at all. So the one P4 output the owner's image pipeline depends on is
missing, and the pattern it must follow is contradicted by the file's own prohibition.

Fix: keep the prohibition for decorative raster, and add the composite modality with the manifest schema
from the architecture, covering the four stations that accepted a scene card: S1, S2, S4 and S6.

### F4. The 32 percent printed-area cap is an invented metric nobody can measure

Section 6 caps total visual space at 32 percent of printable station area, with per-station figures of
28 to 32 percent. Nothing defines how that area is measured, no harness exists to measure it, and the
numbers were not derived from anything. This is the exact class of number this chapter has banned:
hand-stated, unverifiable, and silently violated the first time a figure's caption grows. Either drop
the cap and keep the qualitative guard, or define a measurement and print it from a script.

### F5. Aspect ratio conflict

This file specifies viewBox 0 0 960 540, which is exactly 16:9. The owner directive specifies
viewBox 0 0 960 480 for Kilo's SVGs, which is 2:1, not 16:9. Someone must choose. For a true 16:9 frame
the correct pair is 960 by 540.

## Ruling for the ratifier

RATIFY WITH CONDITIONS. The design work is good and the boundaries are honest. It is incomplete in
exactly the place the pipeline needs it: the image manifest and composite pattern that Chief 2 requires,
and the per-visual question declaration that the architecture makes a gate condition. Conditions F1,
F3 and F5 are mandatory before Kilo or Chief 2 receive a dispatch. F4 is mandatory or the cap must be
deleted. F2 is strongly required but not blocking.
