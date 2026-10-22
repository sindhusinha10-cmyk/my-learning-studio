# Research prompt · 01 · Historical Background, 1773–1947

> **How to use this file.** Paste everything below the line into a capable model with web access (or give it to a human researcher). Ask for the answer in the **return contract** at the end — that format is machine-readable and `tools/ingest_research.py` will validate and file it. Do not renumber the item IDs.

---

## Your task

You are preparing verified raw material for a UPSC-grade chapter on **Historical Background, 1773–1947** (chapter 01 of a 29-chapter Indian Polity course). You are not writing the chapter. You are supplying **claims that can be checked**, each with a source and a date.

### The chapter in one question

**Which colonial provisions actually survived into the 1950 Constitution, and through which article?**

### Scope

- Provisions in scope: **Regulating Act 1773 → Indian Independence Act 1947; the Government of India Acts of 1919 and 1935 in detail**
- Laxmikanth 8th edition covers this in the chapter(s) mapped to `01` (see `resource/laxmikanth-index.md` for page numbers). Where he and a primary source disagree, **the primary source wins** — say so explicitly.

### What I need from you, in order of value

1. **VERBATIM** — the exact text of the provisions named above, as amended, with the amendment that last touched each. No paraphrase. If you cannot verify the text, say `verbatim not verified` rather than reconstructing it.
2. **JUDGMENTS** — for each case listed below: **full case name, year, bench strength, and the holding in one sentence**. If a case has been overruled or doubted, say by whom and when. Cases to confirm:
   - Government of India Act 1935 → Articles 1, 3, 246, 254, 256–263 (the federal scheme)
   - 1919 Act → provincial autonomy, dyarchy, communal electorates
3. **FACTS AND NUMBERS** — verify or correct these. Each needs a value, a year and a source:
   - Exact number of Acts between 1773 and 1947
   - Which Act first used the word "federation"
   - The 1935 Act's three lists: exact subject counts
4. **CURRENT AFFAIRS** — in two windows. **Window A (1 Jan 2020 – 31 Dec 2024)** is what *settled*: amendments, judgments, statutory changes, institutional practice changes. **Window B (1 Jan 2024 – today)** is what is *live*. Not awards, not personalities, not party politics. Place each item in the right window yourself. Suggested starting points — some are deliberately early, to be dated:
   - 75 years of the Constitution (26 Nov 2024)
   - Any 2024–26 statute that traces its drafting lineage to a colonial Act
5. **STATUS OF EVERY ITEM** — for each current-affairs claim: `current`, `superseded` or `withdrawn`, with the date of the change. A superseded position is still examinable, so keep it and label it.
6. **MADHYA PRADESH** — material for a fixed eight-slot panel. Give me what exists, and mark anything you cannot confirm as `UNVERIFIED`:
   - MP-1 constitutional footprint (Lok Sabha/RS seats, Assembly strength, HC seats and benches, districts)
   - MP-2 the state-level analogue of this chapter's institutions
   - MP-3 a judgment of the MP High Court (or an SC case arising in MP) on this subject
   - MP-4 MP policy 2020–24 · MP-5 MP policy 2024–today
   - MP-6 two or three MP numbers usable in an answer
   - MP-7 **one sentence** showing how the MP material can be used in a Mains answer without irrelevance
   - MP-8 three to five Hindi administrative terms an answer would use
   - Specific hook to check: MP was formed from CP & Berar + princely states; the 1956 reorganisation — exact dates and the States Reorganisation Act provisions
7. **PYQ** — every UPSC question (Prelims and Mains) asked on this chapter, **2013 to 2025**, with the **exact wording** and year. This is the most valuable section; do not summarise the questions, reproduce them.
8. **WHAT THE STANDARD BOOKS GET WRONG** — errors, oversimplifications or stale statements you can identify in Laxmikanth, in coaching notes, or on the internet. Name the source and the correction.

### Rules

- **Never invent.** If you do not know, write `UNKNOWN`. An honest gap is worth more than a confident error.
- **Every number needs a year and a source.** "About 40%" is not an answer.
- **Every judgment needs a year.** "The Supreme Court has held" is not an answer.
- **Say when something changed.** If the position in 2019 differs from the position in 2025, give both and date the change.
- **Distinguish the text from the practice.** A provision may say one thing and the institution do another; both are examinable.
- Prefer primary sources: the Constitution, the statute, the judgment, PIB, PRS, ECI, NCRB, the Finance Commission, the state gazette. Use newspapers only for dates and for colour you will label as such.
- Do not pad. Nothing in the answer should be there because the topic is "important".

### Return contract — use this format exactly

Return one block per claim. The ingestion tool reads `ID`, `TYPE`, `CLAIM`, `SOURCE`, `DATE`, `CONFIDENCE`. Anything else is optional but welcome.

```
### [V-01] VERBATIM · Article 14
CLAIM: <the exact text, quoted>
SOURCE: Constitution of India, Article 14 (unamended since 1950)
DATE: 1950-01-26
CONFIDENCE: high
NOTE: <optional: what changed, what to watch>
```

```
### [J-01] JUDGMENT · Maneka Gandhi v. Union of India
CLAIM: <holding in one sentence>
BENCH: 7 judges
SOURCE: (1978) 1 SCC 248
DATE: 1978-01-25
CONFIDENCE: high
```

```
### [F-01] FACT · number of States in the Union
CLAIM: 28 States and 8 Union Territories
VALUE: 28 / 8
SOURCE: <source>
DATE: <as-of date>
CONFIDENCE: high
```

```
### [C-01] CURRENT · <event>
CLAIM: <what happened, in one sentence>
WINDOW: A            # A = 2020-2024 settled, B = 2024-today live
DATE: YYYY-MM-DD
SOURCE: <primary source first>
CONFIDENCE: high | medium | low
STATUS: current | superseded | withdrawn
```

```
### [M-01] MP · <slot, e.g. MP-5 policy 2024-today>
CLAIM: <what happened / what the number is>
SLOT: MP-5
SOURCE: <state gazette / PIB / department release>
DATE: YYYY-MM-DD
CONFIDENCE: high | medium | low
```

```
### [P-01] PYQ · <year> <paper>
CLAIM: <the question, verbatim, with marks>
SOURCE: UPSC question paper
DATE: YYYY
CONFIDENCE: high
```

```
### [X-01] CORRECTION · <what is wrong>
CLAIM: <the correction>
WRONG_IN: <Laxmikanth p. ___ / coaching note / website>
SOURCE: <authority for the correction>
DATE: YYYY-MM-DD
CONFIDENCE: high
```

### Finally

Close with a short section headed **GAPS** listing what you could not verify and what someone would need access to in order to verify it. That section is read more carefully than the rest.
