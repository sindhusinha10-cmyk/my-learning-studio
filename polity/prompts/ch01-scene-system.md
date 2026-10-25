# Prompt 08 · the scene system, and character introductions

The editor's instruction of 26 October 2026: a scene should be able to carry more
than one image. Where the understanding needs it, a station may show **who the
person was, what his role was, and then what happened**, as a sequence rather than
as one crowded picture. Text inside a drawn picture is allowed and often required.

This file is the specification. It extends part 13 of
`polity/audit/PROMPT-01-MASTER.md` and never overrides its three clauses or its
ban on generated lettering.

---

## 1. The unit is a scene, not an image

A **scene** is one thing happening at one time in one place. A **plate** is a
scene drawn once, with its facts on it. A **sequence** is two or three plates read
in order, because the reader cannot understand the second without the first.

The maximum is three. A fourth plate means the station is being told in pictures
because it has not been thought through in words.

---

## 2. The five kinds of plate

| Kind | What it shows | Where it earns its place |
|---|---|---|
| **The character card** | who the person was, what office he held, what he wanted, what stopped him | wherever a statute turns on one man's decision, and the reader has never met him |
| **The room** | the people in one place, their number, their votes, the rule between them | councils, committees, round tables, cabinets |
| **The action** | the event itself: the march, the firing, the arrest, the signing | where the sequence of beats is the point |
| **The consequence panel** | what changed, drawn as before and after, or as a chain to the clause | every action plate that is followed by a statute |
| **The place** | a map, a route, a spread of risings, a city | wherever geography is doing the explaining |

A plate may combine two kinds, a room with a consequence strip beneath it for
example. It may not combine three.

---

## 3. The character card

Seven fields, always in this order, always with these labels. The working
example is `polity/audit/prototypes/scene-pair-1773.svg`.

| Field | Content | Test |
|---|---|---|
| **APPOINTED BY** | the body or person who put him there, with the year | it is never "the British" |
| **IN OFFICE** | the office with its dates, and the office before it | a reader can place him on the spine plate |
| **WHAT HE WANTED** | one sentence, in his interest, not in the moral register | it could have been written by him |
| **WHAT STOOD IN THE WAY** | the clause, the rival, the arithmetic | it names a thing, not a mood |
| **WHAT IT COST HIM** | the price: dismissal, impeachment, exile, execution, a lost estate | a date or a verdict |
| **THE ARTICLE IT BECAME** | the 1950 provision that carries the office, or the word "none" | an article number, or none |
| **HOW TO REMEMBER HIM** | six words at most, and no judgement | it fits in a margin |

**A card is not drawn for a passing name.** Two conditions, and both must hold:
the person decides the outcome of something on the page, and the person appears at
two stations or more. Otherwise the name goes in the dossier table and no picture
is made.

**The face.** A portrait is taken from an archive whose licence permits reuse,
with the licence, the file name and the retrieval date in the register. Where no
such portrait exists, the card carries an emblem (a seal, a cannon, a flag, a
sword), and the card says in three words that it is an emblem. **No likeness of a
named person is ever generated.** That rule stands and the scene system does not
relax it.

---

## 4. Text inside a picture

Three surfaces, three rules, and mixing them is the commonest error.

| Surface | Lettering | Where the words go |
|---|---|---|
| **Drawn plate, SVG** | required. This is where the text belongs | labels of three to six words, the name and office, dates, a quoted clause of eight words or fewer |
| **Photograph** | none added | everything in the caption, nothing on the image |
| **Generated image** | none at all, ever | the caption and the plate beside it carry the words |

A drawn plate without text is a decoration. A generated image with text is a
fabrication, because the model invents the lettering and the lettering looks like
evidence. The two rules point in opposite directions and both are strict.

**Quoting on a plate.** A clause may be quoted on a plate if the quotation is
verbatim, if it is eight words or fewer, and if the plate carries the section it
comes from. A paraphrase inside quotation marks is the worst defect available to
this chapter, because a picture reads as a facsimile.

---

## 5. The sequences

Three, and no others.

**S1, the person then the room.** The card, then the room that defeated him. Used
where a statute is decided by an arithmetic the reader cannot see. Example: 1773.

**S2, the room then the action.** The council that ordered it, then the street, the
field or the jail where it happened. Used where an order and its execution are one
story. Example: 1919, the Rowlatt committee then Jallianwala.

**S3, the action then the consequence.** The event, then the clause. Used wherever
a movement produced a statute, which is most of part 3. The consequence panel may
be a small strip inside the action plate rather than a separate frame, and usually
should be.

**Order is meaning.** A sequence reads left to right and is numbered on the plate
itself, "1 of 2" in the corner, because a reader who meets the second before the
first will misread the first.

---

## 6. What this costs, and the budget

| | Chapter | Part 1 | Part 2 | Part 3 |
|---|---|---|---|---|
| Character cards | 24 | 4 | 9 | 11 |
| Scene pairs and triples | 18 | 3 | 6 | 9 |
| Plates that stay single | the rest | | | |

Twenty four cards is the ceiling, and it is not a target. The list should be
argued down, not filled up: a card for every name in the dossier table would be
ninety cards and would bury the chapter.

**The evidence rule for every card and every scene**: the plate is not the only
carrier of any fact on it. If a sentence in the station does not also state the
fact, the fact is not yet written, it is only drawn.

---

## 7. The register, extended

`polity/work/01/26-image-register.csv` gains four columns:
`scene_id, sequence, panel, text_on_image`, and keeps the rest. A row is added
for every plate, drawn or generated, and `sequence` names the pair or the triple
the row belongs to. `text_on_image` is `yes` for a drawn plate, `no` for a
photograph and `never` for a generated image; any other value fails the register
check.

---

## 8. The tests

1. No sequence is longer than three panels.
2. Every panel carries "1 of 2" or "2 of 2" where it belongs to a sequence.
3. Every character card carries all seven fields and no judgement in the last.
4. Every portrait has a licence, a file name and a retrieval date, or an emblem
   and the three words that say so.
5. No generated image carries a character, and no generated image carries
   lettering.
6. Every drawn plate carries text, and every label is six words or fewer.
7. Every quoted clause on a plate is verbatim, eight words or fewer, and carries
   its section.
8. Every fact on a plate is also in a sentence in the station.

A plate that fails test 8 is a picture with no argument behind it and is removed,
not captioned.
