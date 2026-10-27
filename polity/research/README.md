# `research/` : verified material, waiting to become chapters

One file per chapter, produced by `tools/ingest_research.py` from an answer to a prompt in `../prompts/`. **This folder is not published**. It is the evidence a chapter is built from.

```
prompts/08b-equality-and-freedom.md  →  answer.md
        →  python3 tools/ingest_research.py answer.md --chapter 08b
        →  research/08b.md
```

## Who writes the answer

Since 28 October 2026 the answer is written inside this repository, by the auditor on `arena/edcf8c4f-mp`, and it is committed under `PACK-01/parts/`. The other AIs in the project read the repository; they do not clone it and they do not write to it. A part brief in `PACK-01/parts/` is therefore either a plan, in the plan shape, or an answer, in the ingest shape, and the two are told apart by one line: the answer says `**Researched by.**`.

Each file opens with the type counts and a validation report, then lists claims by type, then the **GAPS** the answering model admitted.

## How a chapter uses this file

Not by pasting. The rule is:

- **A `[V]` block** becomes the Verbatim block, or the source line under it.
- **A `[J]` block** becomes a rung on the doctrine ladder, with its year and bench.
- **An `[F]` block** may be asserted in the argument — it has a value, a year and a source, which is exactly what the rung tags require.
- **A `[C]` block** fills the Current Affairs panel by window; `superseded` items stay, labelled.
- **An `[M]` block** fills an MP slot, by its `SLOT` field.
- **A `[P]` block** goes into the Exam block verbatim — never paraphrased.
- **An `[X]` block** is a correction: check that the error is not reproduced anywhere in our text.

Anything in a GAPS section is a known hole. It is either filled in a second round or the sentence that needed it is cut. **A chapter does not cite a gap.**

## Rules

1. **Nothing here is published.** Facts are re-derived for the chapter and cited to the authority, not to this file.
2. **Errors are fixed, not ignored.** `ingest_research.py` exits non-zero on hard errors; a file carrying an `ERROR` line should not be used until that item is re-sourced or dropped.
3. **Re-ingest rather than hand-edit.** If a second round arrives, ingest it with the same `--chapter` and it overwrites, so the file always reflects a single validated answer set.
