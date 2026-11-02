# Polity spec kit 06: quality and human review

## 1. What a machine cannot certify

A census can see that a figure is missing, that an overlay is absent, that a diagram has four labels. It cannot see that a figure is wrong, that a room is not that room, or that a line reads badly. Those are the four human reviews below, and no batch report replaces them.

| Review | What the person does | On what |
|---|---|---|
| figure proof | open the plate at 739.0 px and at 390 px, read every label | each figure, by slug |
| scene sign off | confirm the room is recognisable and the raster carries no letter | each raster, by slug |
| page read | read the page as a reader, not as a checker | each chapter, once per wave |
| facsimile read | confirm a candidate could have written it by hand in the time | each Mains answer |

**`D-16`: a figure is accepted when a person has seen it at its own rendered measure and signed off by slug. A batch lint is not acceptance.**

## 2. The typographic floor

- Smallest rendered label 11.00 px at the page's own column, which is **739.0 px**, and **697.2 px** inside a byhand block.
- A label that cannot reach the floor is redrawn, never shrunk to fit a ruler.
- A plate that needs fewer labels than the floor to keep its meaning is exempted **in writing, by name, with the reason**, and the exemption waives that reason only.

## 3. The reading rules

1. Every fact in a picture also appears as text or in a table twin.
2. Every person is introduced before acting.
3. Every jargon term is glossed in brackets at first use.
4. Every count carries its base in the same sentence.
5. No page talks about itself, the build or the round.
6. Cut prose may never cut an explanation, a gloss, an actor in a sentence, or what a case or abbreviation stands for.
7. Nothing is repeated between chapters except a deliberate cross reference.

## 4. The register and the dash

- Register rate under 3.0 per 1,000, measured on the served page. Today 44 pages at a mean of 1.1.
- Zero em dashes and zero en dashes anywhere. Byte checked.

## 5. The tone a reader should meet

Plain words. A short sentence after a long one. The conclusion before the mechanism, then the mechanism, then the exception. Never a sentence that flatters the book, and never a sentence that explains what the reader is about to read.

## 6. What is refused outright

- A silhouette, monogram, seal or blob standing in for a person or an institution.
- A generated face of a real named man.
- A chart drawn without its denominator.
- A model question presented as a past question.
- A claim of completion without the command that measured it.
