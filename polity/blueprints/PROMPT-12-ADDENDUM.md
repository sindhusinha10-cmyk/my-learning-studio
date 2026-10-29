# Third round, addendum: two more corrections

**For.** the implementor on `arena/fee670f7-mp`, in the same round as `PROMPT-07-FIXLIST-THIRD.md`.
**Basis.** `AUDIT-ARTICLE-SWEEP-01.md`, SW-01 and SW-02, both measured at `aeed28c`.

---

## 16. `03b-the-charges.html`, charge one, the answer in twenty seconds

> "Answered by Article 326 and the 1952 election, in which 173 million were registered and about 106 million voted."

becomes

> "Answered by Article 326 and the 1952 election, in which **173 million** were registered and about **79 million** voted, a turnout of **45.7 per cent**."

**Why.** The pack's own block F-025 says "an electorate of about 17.3 crore, of whom about 45 percent voted", and 45 per cent of 173 million is about 78 million. The Election Commission's series gives 173.2 million electors and 45.7 per cent, so about 79 million. **106 million is 61 per cent, which belongs to a later election.** This is the proof sentence of the first charge, so it is the one place in the book where a wrong number costs the argument and not just the fact.

## 17. `08b-equality-and-freedom.html`, Article 21, three places

The heading "Article 21: seventeen words, and the ladder that grew out of them", the prose "Article 21 is a single sentence of seventeen words, "No person shall be deprived of his life or personal liberty except according to procedure established by law"", and exam item "(i) Article 21 is seventeen words".

The quotation the page prints is **eighteen** words. Choose one and apply it in all three places:

- **eighteen words**, or
- **seventeen words** with the words it leaves out named: "seventeen words apart from the opening "No person"".

Do not leave a heading that says seventeen over a sentence a reader can count to eighteen, because the item is keyed.

## The test for these two

Old text and new text for both, the exact count quoted in the report for correction 17, and the two source lines for correction 16 (the pack block and the Commission's figure). Nothing else changes, no figure is added, and `figure_allow.tsv` still ends at 95 or fewer.
