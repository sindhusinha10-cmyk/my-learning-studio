# Audit 05, the verification of `6cfbdb6`

Head verified: `6cfbdb6`, the merge carrying `538002f`, "Eight patches from audit 04,
and the clarity count down by one". Read at `/tmp/ai5`.

| | |
|---|---|
| Gates | three green: 39 pages, 590 diagrams, 7 plate checks |
| Clarity, scan v2 | **214** flagged blocks, from 215 |
| SENT45 | 46, from 46 |
| Probe register | **92** of 241 open, from 93 |
| Rubric | **78 of 100** |
| Verdict | **Conditional Pass** |

## 1. The gates, and the claim

`tools/nodash.py` exit 0 on the served surfaces, `check_polity.py` 39 pages and 590
diagrams clean, `platekit --test` 7 passed. The implementor's before-and-after table is
accurate, including the 214, which I reproduced with scan version 2 at the stated
commit.

## 2. The eight patches, checked in the text

All eight are present, and three are better than the instruction.

| Patch | Found |
|---|---|
| Article 105 and 194 | present at 3.20, and carried properly: section 28 of the 1935 Act, the refusal of the penal jurisdiction of the Commons, the clause (3) departure, the 44th Amendment, and the 2024 reference |
| Annie Besant | a ledger row with Home Rule at Madras in September 1916, Tilak's Deccan league beside it, and the Calcutta presidency of December 1917 |
| The wagon | 64 on opening, six in hospital, 70 in all, and the date bracketed: district record 10 November, railway record 19 and 20 |
| Article 270 | repaired to the taxes the Union "levies and does not keep for itself" |
| The graft paragraph | split four ways, the superlative gone |
| The two sheet paragraphs | split, and the Chauri Chaura sentence is now a four-row table |
| Kheda | a threshold in both places, and stated explicitly: "a crop of exactly four annas was outside the rule" |
| The deputation | date and demand kept, the count of fourteen dropped, the reason given in one clause |

The Kheda patch is the model for how a one-word decision should land: the prose says
what the rule was and says what it was not.

## 3. What is still open, and it is now short

- **Two sentences over 45 words** in 3.20, both older than this round. The implementor
  is right that they predate the job. They are still the standard's ceiling and they
  still count.
- **Three riddle headings** survive from the clarity audit: "Revenue: four streams, one
  of them invisible", "The Act of 1786: a Governor-General sets his price", "The second
  test: the ladder of self-government, in eight stages". The first is the editor's own
  example and is still on the page.
- **Patch 7 and patch 8 are untouched**, correctly: 150 clause-chain cells and 0 of 43
  BY HAND blocks.

## 4. The rubric

| # | Category | Was | Now | Why |
|---|---|---|---|---|
| 1 | Causal problem statement | 9 | 9 | unchanged |
| 2 | Pillar 1, trade | 8 | 8 | unchanged |
| 3 | Pillar 2, London | 9 | 9 | unchanged |
| 4 | Pillar 3, council | 8 | 8 | unchanged |
| 5 | Pillar 4, legislature | 7 | 7 | three inventories still in cells |
| 6 | Pillar 5, purse | 7 | 7 | the sentence is repaired, the pillar is unchanged |
| 7 | Pillar 6, judicature | 8 | 8 | unchanged |
| 8 | The graft | 6 | 7 | privileges in, with parent clauses and a departure; 8 of 12 probes still thin |
| 9 | Subaltern and MP | 6 | 7 | Besant and Home Rule worked; 16 movement, 14 women and 7 MP probes still open |
| 10 | Typography and source discipline | 7 | 8 | garbled sentence gone, two long paragraphs split; 214 flags and 2 sentences still over the ceiling |

**78 of 100.** The remaining twelve marks are not in more patch rounds. They are in the
page conversion, the two missing dossiers (1600 and 1950), and the coverage rows. That
is what `polity/audit/COMPLETION-PLAN-01.md` sets out.
