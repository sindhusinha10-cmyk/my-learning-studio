# Prompts — the research loop

Twenty-nine briefs, one per chapter, plus a folder for the answers.

```
brief  ──▶  another AI (or a researcher)  ──▶  responses/<chapter>.md  ──▶  research/<chapter>.md  ──▶  chapter
```

**Start with [`INDEX.md`](INDEX.md)** for the list, and [`_TEMPLATE.md`](_TEMPLATE.md) for the protocol that every brief embeds.

## The problem these solve

The chapters need three things I cannot supply alone:

- **verification** — is this number right, is this the current position, is this case still good law;
- **currency** — what happened in 2024, 2025 and 2026, which no textbook carries;
- **Madhya Pradesh** — the state layer, which no national source covers properly.

An answer in prose cannot be checked and quietly contains invented citations. So every brief asks for material in a **fixed shape**: eleven output sections, and at the end a set of machine-checkable claim blocks. `tools/ingest_research.py` rejects a claim with no source, flags "recently", and flags a judgment with no year. **The brief asks; the tool enforces.**

## What is in this folder

| File | What it is |
|---|---|
| [`INDEX.md`](INDEX.md) | All 29 chapters, with the one question each must answer |
| [`_TEMPLATE.md`](_TEMPLATE.md) | **The protocol** — Part B of every brief. Reason-first method, the nine-part judgment dossier, the search plan, the eleven output sections, the SVG specification, the claim-block format |
| `01-…` … `27-…` | One brief per chapter: the genesis chain to expand, the topics and subtopics, the provisions to quote, the judgments to dossier, the numbers to verify, both current-affairs windows, the MP hooks |
| [`responses/`](responses/) | **Where you put the answers.** Same filename as the brief |
| [`_example-return.md`](_example-return.md) | A short worked answer — every section, two deliberate faults, so you can see the validator working |
| [`99-validator.md`](99-validator.md) | A different prompt: audit a **finished chapter** and return a ranked defect list |

## Running one chapter

1. Open the brief, e.g. `08b-equality-and-freedom.md`. It is self-contained — the model needs nothing else.
2. Paste the whole file. If the tool has a document upload, upload it as a file.
3. Ask: *"Produce the answer now, following Part B §B5 exactly."*
4. Save the reply as `responses/08b-equality-and-freedom.md`.
5. I ingest it: `python3 tools/ingest_research.py … --chapter 08b`.

## What a good answer looks like

4,000–7,000 words, 15–30 sources, 2–4 SVG figures, and roughly:

| Section | Volume | The test it has to pass |
|---|---|---|
| GENESIS | 8–20 rows | Every instrument has a *problem* in the cell to its left |
| TOPIC TREE | 20–40 subtopics | Each subtopic explains why, not only what |
| PROVISIONS | 5–15 rows | The operative words are quoted, not summarised |
| JUDGMENTS | 6–12 dossiers | Both sides' arguments appear, not only the holding |
| CURRENT AFFAIRS | 10–20 items | Every item dated; window A and window B distinguished |
| MADHYA PRADESH | 8 slots | MP-7 is a usable sentence, not a restatement |
| PYQ | 10–25 | Verbatim questions, not summaries |
| DIAGRAMS | 2–4 | An arrow, node or axis in each |
| CLAIMS | 40–80 blocks | Every one sourced |

If an answer comes back thin, quote its own GAPS section back to the model and ask for the missing categories by name. That works better than "make it longer".

## The three to run first

**08b** (currently 747 words where 4,000 belong) · **10** (the basic-structure ladder, the spine of the course) · **13** (Parliament — 688 words, the worst ratio in the course).

## Regenerating the briefs

The briefs are generated, not hand-written:

```
python3 tools/make_prompts.py
```

- **Data** — `tools/chapter_data_a.py` (01–10), `_b.py` (11–20), `_c.py` (21–27).
- **Protocol** — `polity/prompts/_TEMPLATE.md`.
- **Output** — the 29 files here.

Change a chapter's scope, cases or MP hook in the data file and re-run; never hand-edit a generated brief, or the next run will overwrite it.
