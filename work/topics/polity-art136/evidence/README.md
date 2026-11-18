# Topic 2 evidence package: Article 136, Special Leave to Appeal

Producer package, revision `350bdf3`. Independent review `NOT_RUN`. Publication `NOT_APPROVED`.
Claim status ceiling `PENDING_SOURCE`, and no legal proposition is verified.

Charter: `../charter.yaml` (`G1-ART136`). Register: `source-register.yaml`. Acquisition gaps and the
candidate claim checklist: `gaps.yaml`.

## The finding that decides this pod

Both sources that the charter makes mandatory are absent from this working tree:

- No official Constitution of India text from the Ministry of Law and Justice, the Legislative
  Department or India Code.
- No official law report volume and no official judgment copy.

The search covered every PDF and EPUB outside `.git`, the tracked file index, the full text of every
polity PDF that carries a text layer, and every markdown, text and HTML file. The clause 1 opening
phrase appears only inside the two architecture design documents, which quote it as a draft and say
the text must be verified first. Those files are not sources and were not modified.

So this is an orientation pack, not an evidence packet for teaching. Clause wording, the clause 2
carve out, every judgment holding and every practice limit remain open.

## What was opened

All four files are secondary. No file in this tree is primary or official.

| Key | File (under `polity/resource/`) | PDF pages | Pages opened (PDF / printed) |
|---|---|---:|---|
| LAX8E | `Laxmikant 8th edition ... .pdf` | 1186 | 408 / 421, 409 / 422, 413 / 426, 420 / 433 |
| SGCON | `Indian Constitution  Indain Polity ... (S. G. Subramanian) ... .pdf` | 521 | 363 / 17.20, 364 / 17.21, 365 / 17.22 |
| ONLYIAS | `A Complete Solution to Important Judgements ... (Only IAS) ... .pdf` | 61 | 2 / 1, 48 / 47 |
| JNPANDEY | `JN Pandey - constitution ... .pdf` | 550 | 5 and 10 with no folio, 100 / 66, 300 / 264, 470 / 433 |

Methods: eight page rows were rendered and read visually as well as read from the text layer. The
ONLYIAS contents page and the five JN Pandey rows were text read only. JN Pandey renders in a legacy
Devanagari font whose extracted characters do not map to Unicode, so its body is unusable and only
its Latin folio extracts.

Two observations worth carrying forward:

- LAX8E printed 422 quotes the Supreme Court with no case name, year, volume or paragraph. It cannot
  support a judgment proposition.
- JN Pandey is a worked example of why calculated pages are banned. Its physical to printed offset is
  34 at PDF 100, 36 at PDF 300 and 37 at PDF 470, so it is not constant within one file.

## What exists but is not usable as authority

- `ONLYIAS` printed 47 calls the special leave petition Article 131. Article 131 is original
  jurisdiction. The page is quarantined and nothing from it may be used.
- `Indian Polity 8e` (1198 pages) is a second scan of the same textbook with different bytes and a
  different page offset. Not opened. LAX8E page numbers must never be transferred to it.
- Both D D Basu files are image backed, 513 and 248 pages, with 2 and 0 text pages. Not swept.
- Vision, OnlyIAS Sampoorna, Ghatna Chakra and similar files are coaching compilations. They are
  leads, never authority for a judgment or for clause wording.

## What is missing

Eleven gaps are recorded in `gaps.yaml`. Seven are `BLOCKING` for clause level teaching: official
Constitution text, official judgment copy, clause 2 carve out, attribution of practice limits, the
Constituent Assembly quotation, interlocutory and tribunal reach, and the grave injustice and wealth
tests. Two more are `BLOCKING_FOR_RELEASE`: rights and independent review. One is
`NON_BLOCKING_FOR_OUTLINE` and one whole shelf item is a `RECORDED_LIMIT`, not a completion.

Fourteen candidate claims are listed, one row per proposition to verify, each `PENDING_SOURCE` with
the governing gap and the local secondary lead where one exists.

## How to validate this package

```sh
python - <<'PY'
import yaml
for p in ["work/topics/polity-art136/charter.yaml",
          "work/topics/polity-art136/evidence/source-register.yaml",
          "work/topics/polity-art136/evidence/gaps.yaml"]:
    yaml.safe_load(open(p, encoding="utf-8"))
    print("YAML OK", p)
PY
```

Page pair check: reopen each `opened_pages` row, confirm the physical page is inside the measured
page count, and confirm the recorded printed label appears in that page's own text. Dash check:
count U+2014 and U+2013 in all four files and require zero.

## Exact next action

Acquire the official Constitution of India text under an owner approved route, place it in a clearly
named official folder, record its SHA-256 and physical page count, open the page carrying Article 136,
record the printed page label as observed, and register it. No clause wording and no learner HTML
until that row exists.
