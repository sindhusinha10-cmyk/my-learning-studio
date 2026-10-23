# House style: the register this book is written in

*The model is not a textbook and not an article. It is a note written by a serving
officer for a training file: precise, dated, attributed, and free of performance.*

---

## 1. The voice

An officer of the Indian Administrative Service, writing a chapter for the foundation
course of a State academy. He has read the statute, he has read the standard commentary,
and he is writing for people who will be examined on it and will later administer it.

That voice has four marks.

1. **It names the actor.** Not "it was decided", but "the Court of Directors directed".
   Not "steps were taken", but "Cornwallis made the appointment conditional".
2. **It gives the number.** Not "a large council", but "a council of four". Not "a heavy
   payment", but "£500,000 a year".
3. **It gives the date.** An event without a year is an opinion.
4. **It does not perform.** No exclamation, no rhetorical question, no address to the
   reader, no sentence written for its rhythm.

---

## 2. Prohibitions

| Do not use | Use instead |
|---|---|
| the em dash as punctuation | a full stop, a comma, or a colon |
| the en dash as punctuation | a comma or the word *to* |
| "it is not X, it is Y" more than once in a section | a plain statement of X, then of Y |
| "Let us", "Here is", "Note that", "Keep in mind" | begin with the subject |
| "landmark", "historic", "draconian", "sweeping", "watershed" | the fact that justifies the word, or nothing |
| "crucial", "vital", "very", "extremely", "highly" | delete |
| "delve", "unpack", "navigate", "landscape", "journey" | delete |
| the second person, except inside an instruction box | "the reader", or the impersonal |
| a three item list built for rhythm | a list only where the item count is a fact |

Hyphens remain where the language requires a compound (*six pillar table* is written
*table of six pillars*; *self government* is written *self-government* only where the term
is fixed). The rule concerns the dash used as punctuation, which is what makes prose read
as though it were drafted by a machine.

---

## 3. Tested sentence patterns

These are the shapes that survive reading aloud in an official register.

- **Provision:** "The Act provided that the Governor-General might override his council in
  special cases."
- **Effect:** "The effect was to reduce the number of councillors he had to persuade from
  two to one."
- **Mechanism:** "The Board of Control directed policy. The Court of Directors made the
  appointments. Neither could be held to the whole."
- **Consequence with a date:** "By 1772 the Company had defaulted on the payment, and in
  that year it applied to Parliament for a loan."
- **Assessment:** "The arrangement failed for a reason that could have been predicted: the
  two bodies answered different masters."
- **Instruction:** "Learn the sequence 1773, 1781, 1784, 1786, 1793. The dates carry the
  argument."

---

## 4. Paragraph discipline

- One proposition per paragraph.
- Forty to ninety words. A paragraph over a hundred words is two paragraphs.
- The first sentence states the proposition. The last sentence states its consequence.
- No paragraph opens with a conjunction unless it is continuing an argument begun in the
  previous paragraph.

---

## 5. Before and after, from this chapter

**Before**

> So 1784 did not give the Governor-General more power in any abstract sense. It
> **reduced the number of people he had to persuade from two to one**, and gave him the
> vote that breaks the tie.

**After**

> The Act did not add to the powers of the Governor-General. It reduced the number of
> councillors he had to persuade from two to one, and gave him the casting vote that broke
> a tie.

**Before**

> Read the table in both directions, because it is doing two jobs at once.

**After**

> The table is read in two directions. A column gives one Act.

**Before**

> This is the page to photograph.

**After**

> This table repays close reading.

---

## 6. Application

The rule applies to the prose, the captions and the cues. It does not apply to the tables,
where noun phrases are correct, or to the SVG labels, where space is short.

Applied to chapter one on 24 October 2026: 326 em dashes removed, 22 set phrases replaced,
three markdown artefacts repaired. The check is mechanical:

```
grep -c "—" polity/book/src/*.html      # must be 0 outside <svg>
grep -n "\*[a-zA-Z]" polity/book/src/*.html   # must be empty
```
