# Kit — the machinery behind the prompts

Not for sending to anyone. These are the working files.

| File | What it is |
|---|---|
| `_TEMPLATE.md` | The prompt protocol with placeholders. `tools/make_prompts.py` substitutes each chapter's content into it to produce the 29 prompts one level up. Edit here to change the method in every prompt at once. |
| `_example-return.md` | A short worked answer: all eleven sections, plus two deliberate faults (an unsourced judgment, an unsourced fact). Use it to see what a good answer looks like and to test the validator. |
| `99-validator.md` | A different prompt: give it a **finished chapter** and it returns a ranked list of defects with quotations — wrong holdings, unsourced numbers, stale positions. |
| `INDEX.md` | All 29 prompts with the question each chapter must answer. |
| `00-master-protocol.md` | One-page summary of the method, for a human reader. The full protocol is inside every prompt as sections 2, 6 and 7. |

The validation tool lives at `tools/ingest_research.py`:

```
python3 tools/ingest_research.py polity/prompts/responses/08b-equality-and-freedom.md --chapter 08b
```
