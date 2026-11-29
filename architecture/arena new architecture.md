Yes. **We’ll discuss here first. No more UI changes or example notes until we agree on what each output should look like.** The existing example is not an approved reference.

Let’s settle **one step at a time**, beginning with Step 1.

## After Step 1: you should see an actual empty book

Not a report about the skeleton. Not a chapter catalogue. Not a single selected heading.

The main document should look like this. These names are **illustrative structure only**, not a proposed complete history syllabus:

```text
MODERN INDIAN HISTORY

TABLE OF CONTENTS
    Chapter 1: Arrival of European Trading Powers
    Chapter 2: Expansion of Company Power
    ...
```

Below the TOC, the **actual complete skeleton**:

```text
CHAPTER 1: ARRIVAL OF EUROPEAN TRADING POWERS

    TOPIC 1.1: Background to European Arrival

        SUBTOPIC 1.1.1: Existing Trade Connections

            HEADING: Indian Ocean Trading Networks

                SUBHEADING: Main Routes and Ports

                SUBHEADING: Merchants and Trading Communities

            HEADING: European Interest in Asian Trade

                SUBHEADING: Commercial Interests

                SUBHEADING: Search for Maritime Routes

        SUBTOPIC 1.1.2: Conditions in India

            HEADING: Political Conditions

            HEADING: Commercial Conditions


    TOPIC 1.2: The Portuguese

        SUBTOPIC 1.2.1: Arrival and Early Establishment

            HEADING: Arrival of Vasco da Gama

                SUBHEADING: Voyage and Arrival

                SUBHEADING: Early Relations at Calicut

            HEADING: Establishment of Portuguese Power

        SUBTOPIC 1.2.2: Trade and Methods of Control

            HEADING: Trading Settlements

            HEADING: Naval and Commercial Control

                SUBHEADING: The Cartaz System

        SUBTOPIC 1.2.3: Decline and Continuing Presence

            HEADING: Factors Behind Decline

            HEADING: Remaining Possessions


    TOPIC 1.3: The Dutch

        [Its own complete, source-derived nested structure]


    TOPIC 1.4: The English

        [Its own complete, source-derived nested structure]


    TOPIC 1.5: The French

        [Its own complete, source-derived nested structure]


    TOPIC 1.6: Other Relevant Trading Powers

        [Required branches established from source coverage]


CHAPTER 2: EXPANSION OF COMPANY POWER

    TOPIC 2.1: ...

        SUBTOPIC 2.1.1: ...

            HEADING: ...

                SUBHEADING: ...

                    DEEPER HEADING, WHERE NEEDED: ...
```

**The bracketed placeholders above are only for this conversation. A completed Step 1 cannot contain “fill later” where the required structure has not been worked out.**

### What is—and is not—in this document

| Included after Step 1 | Not yet included |
|---|---|
| All required chapters and their nested topics, subtopics and headings | Copied passages from source books |
| A coherent reading order | Full explanatory paragraphs |
| Enough detail to identify where source material belongs | Researched answers to every content gap |
| Meaningful depth for each branch | Decorative images or finished layouts |
| Clear boundaries between overlapping sections | Repetitive review logs inside the book outline |

The outline should use meaningful headings—not generic boxes such as “Facts,” “Exam Trap” and “Summary” repeated everywhere.

## Evidence exists alongside the skeleton

When you inspect a heading, a separate evidence view should explain:

- Which inspected source sections support including it.
- Which syllabus requirement or learner question it addresses.
- Whether it is source-derived or a proposed gap.
- Any unresolved coverage issue.

**Those records support the skeleton; they must not replace it or clutter the main book document.**

## Then comes the Step 1 validation gate

You should be able to open a separate report showing:

1. **Completeness:** did we miss required source sections or syllabus areas?
2. **Structure:** are topics placed correctly, with appropriate depth and reading order?
3. **Overlap:** are sections duplicated or split confusingly?
4. **Improvements:** what better arrangement did the independent reviewer suggest?
5. **Repairs and retest:** what changed, and was the revised skeleton checked?
6. **Your decision:** approve the exact whole-book skeleton revision or request changes.

Only then does Step 2 start filling that approved structure.

### First, confirm this distinction

**Is this the Step 1 result you want: the entire empty book laid out as a continuous Word-style document, with every actual topic, subtopic and nested heading visible—and source/review evidence available separately?**

Also, should **“Heading 1 / Heading 2 / Heading 3”** be visible labels in the document, or should the document show **numbered titles and indentation**, using those heading levels internally like Word?

Good. **Step 1 is the complete empty book skeleton, followed by its independent review, improvements, repairs, retest and your approval.**

## After Step 2: the same skeleton, filled with source material

We do **not** replace the structure with a different report. We populate its exact headings from the Markdown transcripts of the selected books.

Below is a **format demonstration only**. The passages and book labels are invented to show placement—not quotations from actual sources.

### What you would see

```text
CHAPTER 1: ARRIVAL OF EUROPEAN TRADING POWERS

    TOPIC 1.2: The Portuguese

        SUBTOPIC 1.2.1: Arrival and Early Establishment

            HEADING: Arrival of Vasco da Gama

                SUBHEADING: Voyage and Arrival

                    [BK-A | printed p.12 | block A-0041]
                    Source A's actual passage about the voyage
                    and arrival would appear here, unchanged.

                    [BK-B | printed p.28 | block B-0108]
                    Source B's actual passage about the same
                    event would appear separately here.

                SUBHEADING: Early Relations at Calicut

                    [BK-A | printed p.13 | block A-0042]
                    The relevant actual source passage would
                    appear here.

                    [BK-C | printed p.7 | block C-0023]
                    Another source's relevant passage would
                    appear here.
```

The real output contains the **actual text**, not “a passage would appear here.”

### The important rules

| Situation | What Step 2 does |
|---|---|
| Two books repeat information | Keeps their passages separately with attribution. Step 3 reconciles them. |
| Books give different accounts | Preserves both and flags the disagreement. Does not silently choose one. |
| One passage supports several headings | Links the original block to the relevant destinations, preserving its identity. |
| A source contains a missing topic | Preserves the passage in an unplaced queue and proposes a skeleton revision. Does not discard it or silently change the approved structure. |
| OCR has an uncertain word, date or Hindi character | Flags it and checks the original page. Does not guess. |
| A source includes tables, captions or meaningful images | Accounts for them too—not just ordinary paragraphs. |
| A heading has no source material | Shows it as an explicit gap. Does not invent content to make it appear filled. |

**Step 2 is source-faithful collection and placement—not the final rewrite.** Only checked transcription/formatting repairs happen here, with the original retained.

## How your line-by-line checking appears

Alongside the populated book, each source book has an accounting view:

```text
BOOK: BK-A
Source PDF: [identity/hash]
Transcript: [version]
Backup: [verified snapshot]

Block A-0041 → Chapter 1 / Topic 1.2 / ... / Voyage and Arrival
Block A-0042 → Chapter 1 / Topic 1.2 / ... / Early Relations
Block A-0043 → UNPLACED: proposed missing heading
Block A-0044 → Caption linked to its figure
Block A-0045 → Unreadable: original-page check required
```

Every source block needs a destination or a justified reviewed disposition. **“Processed” cannot mean “we opened the book.”**

## Between Steps 2 and 3: validation gate 2

You see a separate review with:

- **Fidelity:** does the copied text match the original PDF?
- **Accounting:** did we miss any required source blocks?
- **Placement:** is each passage under the correct heading?
- **Attribution:** are book labels and page/block links correct?
- **Improvements:** should passages be split, linked differently or placed more precisely?
- **Repairs and independent retest:** were the findings actually resolved?

### What completing Step 2 means

You now have **the whole book structure filled with attributed, checked source material**, with remaining gaps and disagreements explicitly recorded for Step 3. No unchecked omissions are hidden behind a completion flag.

**Is this Step 2 output correct: preserve the actual passages and short source labels under each heading, then do the merging, rearranging, research and removal of repetitive labels in Step 3?**



************ reseracher1 plan********
## What I inspected

I stayed on `arena/457a4487-mp`. Your existing modified and untracked files are untouched. I fetched the referenced branches for read-only inspection and made no file changes this turn.

I read the handover at `c1c78d98`, including its requirements for discussing the design here before building the UI. I also inspected:

- The stage definitions in commit `3ff234aa`, including `01-SOURCES-AND-SKELETON.md`, `02-EXTRACTION-AND-OUR-DATA.md`, `03A-RESEARCH-AND-COMPLETE-DATA.md`, `03B-TEACHING-TEXT.md`, and `07-VALIDATION-AND-IMPROVEMENT.md`.
- The relevant changes to the workshop in `bb2f953d`, `6d582e15`, `38e86e61`, and `6a4209ef`, plus its `README.md`, `EXAMPLE.md`, and `questions.json`.
- The actual candidate skeleton, source map, and Step 1 validation record at `8829a741`.

The existing workshop README calls the example illustrative, says the browser review was not run, and does not claim the Q&A is the full production app. The Step 1 records at `8829a741` also say the candidate TOC is not accepted, independent review is pending, and coverage across all books is not proved. In the MH-01 source map, the recorded scope is structural mapping, not source-passage extraction or reader prose. Those are important limits, not details I would hide behind a “ready” status.

**Date warning:** the supplied handover commit `c1c78d98` and inspection commit `8829a741` are dated November 28, 2026, which is later than today, November 7, 2026. The commit objects and files are present, but those timestamps mean their chronology and date-based status claims need clarification.

## Step 1 example for discussion

I propose using **GST**, since you used it as your example. It can eventually exercise a historical explanation, constitutional structure, transaction flow, real cases, economic evidence, Madhya Pradesh context, and current affairs. This is a **proposed example branch**, not a claim that I have checked GST against the selected MPPSC syllabus or source corpus. I am not asking you to approve a finished GST outline today.

Step 1 should show the **whole empty Word-style skeleton for the selected book**. The branch below is the expanded example inside that full-document view. Step 1 contains headings and empty content slots, not copied passages, factual summaries, or teacher-written explanations.

```text
TABLE OF CONTENTS

Book: Indian Economy and Madhya Pradesh Economy
  Status: proposed book title, not approved

  Chapter: Taxation and Fiscal Federalism
    Status: proposed chapter, syllabus and source mapping pending

    Topic: Goods and Services Tax
      Status: proposed topic

      Subtopic: Background and the problem the reform addressed
        Heading 1: Indirect taxes before GST
          Heading 2: Central and state tax structures
          Heading 2: Taxation across a supply chain
        Heading 1: The reform question
          Heading 2: Problems identified in the sources
          Heading 2: Goals attributed to the reform

      Subtopic: Constitutional and institutional design
        Heading 1: Constitutional framework
          Heading 2: Relevant amendments and provisions
          Heading 2: Responsibilities of the Union and states
        Heading 1: GST Council
          Heading 2: Membership and functions
          Heading 2: Decision process and qualifications

      Subtopic: How a GST transaction works
        Heading 1: Following a transaction through the tax system
          Heading 2: Intra-state transaction
          Heading 2: Inter-state transaction
        Heading 1: Input tax credit
          Heading 2: How credit moves through a supply chain
          Heading 2: Conditions, limits and exceptions

      Subtopic: Legal questions and disputes
        Heading 1: Selected cases and legal questions
          Heading 2: Case background and parties
          Heading 2: Arguments and issue before the court
          Heading 2: Decision, reasoning and limits
        Heading 1: What the cases do and do not establish

      Subtopic: Economic effects and evidence
        Heading 1: Revenue and tax-base measures
          Heading 2: Definitions, units and time periods
          Heading 2: Union and state comparisons
        Heading 1: Interpreting observed changes
          Heading 2: What the evidence supports
          Heading 2: What the evidence cannot establish

      Subtopic: Madhya Pradesh and current developments
        Heading 1: Madhya Pradesh-specific relevance
          Heading 2: State evidence and source gaps
        Heading 1: Current status and developments
          Heading 2: Dated updates and review dates
```

The titles above are **candidate destinations only**. Some may need to change, split, move, or disappear after checking the official syllabus and selected source books. “Madhya Pradesh-specific relevance,” for example, must not become a factual chapter section unless the syllabus and evidence justify it. The facts and explanations remain empty at this step.

### How the AI should produce Step 1

The AI should receive the approved syllabus and exam scope, the source-book maps and contents, and the existing book structure. It should:

1. Extract and retain the source and syllabus headings with their identifiers and locators.
2. Propose a merged hierarchy with stable node IDs, while preserving source-derived headings separately from proposed gap headings.
3. Check for missing syllabus topics, unmapped source topics, duplicates, orphan headings, unexplained prerequisites, and inconsistent chapter boundaries.
4. Mark uncertain structure as proposed. Do not turn an AI-created heading into a verified syllabus requirement.
5. Output the complete empty hierarchy, plus a separate coverage and review panel. Do not paste source passages here. That is Step 2.

The visible document view should show the whole outline, with the GST branch expanded and all its content slots visibly empty. A separate panel should show which syllabus or source-map entries informed each candidate node. An AI activity panel should show the input revisions, extraction or mapping actions, proposed changes, and unresolved questions. It should not imply live AI activity unless a real worker actually ran.

### A concrete review and repair example

The actual R2 candidate at `8829a741` has an MH-01 chapter with source-derived topic entries, but its validation record says `independent_acceptance: PENDING`, `reviewer: null`, and that completeness across all books is not proved. That is a real Step 1 limitation I found, not a simulated reviewer event.

Applied to the GST example, a one-line proposal such as:

```text
Chapter: GST
```

would fail the requested Word-style hierarchy. It gives later workers nowhere to place material by topic, subtopic, or heading.

**R1 finding:** “The proposed chapter is only a title. It does not demonstrate the empty hierarchy, distinguish source-derived topics from proposed gaps, or provide destinations for later source placement.”

**Repair proposal:** Expand it into the candidate hierarchy shown above, give each node an ID and status, and keep every content area empty. Keep unverified topics marked as candidates rather than silently treating them as approved.

**R1 structural retest of this example:** It now visibly contains TOC, chapter, topic, subtopic, Heading 1, Heading 2, and Heading 3 depth where shown. It still has **not** passed source-map completeness, syllabus alignment, independent review, or Owner approval. I have not represented the repair proposal as a production edit or as an independent reviewer’s sign-off.

This is the point where the UI should show the finding, the proposed repair, and the remaining gate state together. It should not mark Step 1 accepted because the tree looks complete.

## Questions before I demonstrate Step 2

1. Is **GST** a suitable representative branch for the next demonstration, or would you prefer a different topic?
2. Should Step 1’s main document view show the **entire book skeleton**, with the example chapter highlighted? That is my recommendation and matches the handover.
3. For the hierarchy display, do you want literal `Heading 1`, `Heading 2`, `Heading 3` labels, Word-style numbering, or both? My recommendation is both: visible numbering plus semantic heading levels.

I will wait for your response before demonstrating Step 2. The exact boundary between arranged/researched complete data and teacher-style writing remains unresolved; I will show those as separate transformations and ask you to confirm their numbering and boundary rather than assume approval.
