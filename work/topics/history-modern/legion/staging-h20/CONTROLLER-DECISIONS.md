# Controller decisions on the open questions raised by the repair lanes

Author: Stream B Chapter Architect (this thread). These are the assembly-side answers the
repair log asked for, recorded so nobody has to re-litigate them. Zero dashes.

## CD-01: print order (blueprint F-11 alternative)
Decision: the chapter keeps the chronological order, bridge first and laboratory second. It is
NOT reordered to put H20-LAB ahead of H20-BRIDGE.
Reasons: the drafts reference sections by ordinal throughout (for example "of section 3", "the
twin of section 7"), so reordering would silently break a dozen cross-references and would need
a renumber pass over four lanes; and a reader meeting the 1907 to 1919 repression before the
1917 experiments is being taught in the order the events happened.
What is done instead, to satisfy the legacy-anchor requirement that motivated F-11: the old
anchor ids survive as real anchors. h20-s1 through h20-s6 are emitted at the sections that now
carry that content (laboratory, 1919, Khilafat, Swarajists, Civil Disobedience, Quit India). An
old deep link still lands on the right subject, and print order stays readable.
Recorded deviation: the built chapter therefore ships against blueprint v1 section order with
R2 headings, which is stated here and in the handoff manifest rather than left implicit.

## CD-02: meta-strip wording (repair item 10, controller dependency)
Decision: the banner now reads "Movement boundary 1915 to 1942", keeps "Bridge from 1907", and
adds "Three named rows reach 1945-1947". This matches the sentence printed in the Quit India
section instead of contradicting it.

## CD-03: table register numbering (repair item 11, controller dependency)
Decision: the drafts' order governs. T-04 prints in section 8 and T-05 in section 7 as the lanes
wrote them, because the tables appear in that document order, and a caption number that does not
follow document order is a worse defect than a blueprint register that disagrees. The blueprint
register is superseded on this point, recorded here rather than edited into R2 to avoid two
competing authoritative documents.

## CD-04: table accessibility (repair item 13, assembly side)
Done in the builder: every header cell now carries scope="col".
Not done: a caption row is only emitted where the lane wrote one in the "Table ..." form; no
caption text is invented by the builder, and every table in this build does carry a lane-written
label line. break-after: avoid is applied to h2, h3 and h4, and the figure, table and twin
blocks carry break-inside rules.

## CD-05: blueprint 4.3 "hearings from 29 October" (repair item 8)
Decision: the drafts' month-level wording governs. The blueprint line is beyond claim N-052, so
the chapter prints the autumn 1919 sequence at month level and the blueprint sentence is treated
as superseded. No reader copy carries 29 October.

## CD-06: gates left open, deliberately
- NR-06 (December 1919 passage with a printed locator): unopened. The Act prints by commencement
  only, so T-01 carries one function for it, not two.
- Delhi Proposals row: unopened. The date and the Madras acceptance are out of reader copy.
- N-099 locator check: unopened. The Assam item and any sub-regional strength phrase are absent.
- div-07 and div-08 numeral conflicts: still gated. Neither the fraction denominator nor the
  Award seat figure prints as a settled number.
All six are listed in the handoff manifest so the integrator and the validator see them before
any canonical write.
