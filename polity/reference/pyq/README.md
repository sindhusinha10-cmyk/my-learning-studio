# `polity/reference/pyq/`: the official paper intake, and why it is empty

**Created** 3 November 2026 under Chief Architect ruling **D-2**: ingest the two UPSC papers and the verified MPPSC Mains papers of 2020 to 2023 as static files here, and do not rely on live network calls.

**The folder is empty of papers on purpose.** No official paper has been supplied to this repository, and this office will not write one from memory, from a coaching summary, or from a third party repository. A fabricated previous year question is the single worst object this book could carry, because a candidate revises from it and an examiner never asked it.

## 1. What the file must be

One file per paper, named for the body, the stage and the year:

```text
polity/reference/pyq/upsc-prelims-gs1-2023.md
polity/reference/pyq/upsc-prelims-gs1-2022.md
polity/reference/pyq/mppsc-prelims-2023.md
polity/reference/pyq/mppsc-mains-2022.md
```

Every file carries this head, and no item may enter the book without it:

```yaml
---
body: UPSC | MPPSC | other
stage: prelims | mains
paper: General Studies Paper I
year: 2023
held_on: 2023-05-28            # the date the paper was sat
source_url:                     # the official page the file was taken from
retrieved: 2026-11-03           # the date a person downloaded it
key_source_url:                 # the official answer key, or blank if none was published
key_verified_by:                # the person who checked the key against the paper
digest_sha256:                  # of the paper file as downloaded
---
```

Then one row per item, in this shape, and nothing else:

```text
### Item 12
question: the question, verbatim, with its options
options: (1) ... (2) ... (3) ... (4) ...
key: 3
key_basis: official | reasoned
solution: one paragraph, added by this book, never presented as the commission's words
chapter: the chapter that answers it
```

## 2. The two rules that bind the intake

1. **`key_basis: official` requires `key_source_url`.** An item without a published key is `reasoned`, and the page that serves it must say so in the same sentence as the key.
2. **`digest_sha256` must match the file.** If the paper is edited after ingestion, the digest fails and every item from it is withdrawn until it is re-read. That is the only defence against a quiet paraphrase entering the official column.

## 3. The intake tool that is not written yet, and why

A validator belongs here: it reads each file's head, checks the digest, checks that every item has a key and a basis, and refuses a file with `key_basis: official` and an empty `key_source_url`.

**It is not written because there is nothing to validate against.** A validator with no fixture proves nothing, which is the exact failure this project has spent three rounds removing. It will be written in the same commit as the first real paper, and its negative fixture will be a file that claims an official key with no source, which it must refuse.

## 4. What is owed, in one list

| Paper | Stage | Years wanted | Who can supply it |
|---|---|---|---|
| UPSC Civil Services Preliminary, General Studies Paper I | prelims | 2022 and 2023, the two asked for in the ruling | publisher, from the Commission's own archive |
| MPPSC State Service Preliminary | prelims | 2020 to 2023 | publisher, from the Commission's own archive |
| MPPSC State Service Mains | mains | 2020 to 2023 | publisher, with the official key where one is published |

**Until one row lands here, chapter 27 continues to serve authored items labelled `MODEL`, which is honest and is not the same thing as a previous year question.** The census check `QP01` will accept a `PYQ_OFFICIAL` row only when it carries a year, a paper and a question number, so the first real ingest will light up exactly the rows that earned it.
