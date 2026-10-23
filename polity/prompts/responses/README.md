# `responses/` — where answers go

Drop the answer to a brief in this folder and tell me the filename. Nothing else is needed.

## Naming

| Brief | Answer goes here |
|---|---|
| `08b-equality-and-freedom.md` | `08b-equality-and-freedom.md` |
| `10-amendment-basic-structure.md` | `10-amendment-basic-structure.md` |

**Same name as the brief.** That is the whole convention — it lets me match an answer to a chapter without opening it. If you have several answers for one chapter (different models, or a second round), add a suffix: `08b-equality-and-freedom--run2.md`. I will ingest them in order and keep the last.

Formats accepted: `.md` (preferred), `.txt`, or pasted text in a message. If something comes back as `.docx` or `.pdf`, that is fine too — say so and I will extract it.

## What I do with it

```
python3 tools/ingest_research.py polity/prompts/responses/08b-equality-and-freedom.md --chapter 08b
```

That validates the answer against the contract — eleven sections present, every claim sourced, every date well-formed — and writes `polity/research/08b.md`. The validation report is the first thing in that file, so you can see at a glance what came back weak:

- **ERROR** — a claim with no source. I send that item back or drop it.
- **warn** — "recently" instead of a date, a judgment with no year, a fact with no number.
- **sections missing** — usually DIAGRAMS or PYQ. Those are the two most often skipped, and both are worth chasing.

## If an answer arrives unformatted

Send it anyway. A good prose answer can be ingested as a `## 3. TOPIC TREE` body with a note that it carries no claim blocks — it will be worth less (nothing can be machine-checked) but it is still usable. **Do not** rewrite an answer by hand to fit the format; tell me what is wrong with it and I will adapt.

## Priority

If you only run a few, run these, in this order:

1. **`08b`** — currently 747 words of old text where 4,000 belong, and every other rights chapter refers to it.
2. **`10`** — the amendment and basic-structure ladder is the spine of the whole course.
3. **`13`** — Parliament, 688 words today, the worst ratio in the course.
4. **`26`** — elections; the largest single gap in the current notes (no delimitation, no electoral bonds).

## If the file disappears

This workspace is periodically reset to the last commit; a file that was never
committed is lost with it. So:

- **Pasting the answer into chat is safest.** I will save it under this name and
  commit it in the same turn, and then it cannot be lost.
- If you drop a file here, say so in the same message — I ingest it and commit
  the result immediately.
