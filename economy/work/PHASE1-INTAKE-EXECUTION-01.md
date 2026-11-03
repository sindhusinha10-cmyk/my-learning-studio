# Volume 4 Economy: Phase 1 Intake Execution 01

**Purpose:** Convert WU-E0, WU-E0X and numbered research returns from manual claims into repeatable commands.

**Status:** Tools issued and tested. Source production remains blocked until the actual books and examination files are deposited.

## 1. Resource inventory and PDF text triage

Tool: `economy/work/resource_intake.py`

The tool scans `economy/resource/`, ignores `.gitkeep`, hashes every actual file, compares file paths and hashes with the resource manifest, samples PDF pages across the file and classifies the text layer as text native, mixed, image based, encrypted or unreadable, extraction failed or unknown because no PDF engine is installed.

It writes a candidate report only. It does not edit the canonical manifest, mark a file deposited, verify bibliography, assign permitted use or map chapters.

### Environment

Create the PDF environment outside the repository:

```text
python3 -m venv /tmp/econ-vp
/tmp/econ-vp/bin/pip install pymupdf pypdf
```

### Run

```text
/tmp/econ-vp/bin/python economy/work/resource_intake.py \
  --out-tsv /tmp/econ-resource-intake.tsv \
  --out-md /tmp/econ-resource-intake.md \
  --check-manifest \
  --strict-pdf
```

`--check-manifest` fails on an unregistered file, a missing deposited file, a manifest status mismatch, a hash mismatch or a page count mismatch.

`--strict-pdf` fails when a PDF cannot be classified because no engine is present or the file is encrypted, empty or extraction failed. It does not fail merely because a readable file is image based. Image based is a valid triage result and creates an OCR sample task.

### Human steps after a clean scan

1. Verify title, author, publisher, edition, year, ISBN where present and permitted use from the title and copyright pages.
2. Enter the verified fields into `RESOURCE-MANIFEST-01.tsv`.
3. Extract the complete table of contents.
4. Map each internal chapter in `BOOK-TOC-COVERAGE-LEDGER-01.tsv`.
5. OCR only the page ranges identified as mixed or image based.
6. Proof OCR samples against page images before bulk extraction.
7. Run the main audit harness.

## 2. Research result validation and splitting

Tool: `economy/work/research_result_check.py`

Validate one result:

```text
python3 economy/work/research_result_check.py \
  economy/research/research-result/RR-01-banking-awareness-current.md
```

Validate and split a combined result:

```text
python3 economy/work/research_result_check.py \
  economy/research/research-result/COMBINED-current-return.md \
  --split-to economy/research/research-result
```

The checker requires a known RR ID, the nine result sections, nonempty section bodies, valid station and subtopic IDs and a station, subtopic or explicit whole book home for each evidence table row.

It does not ingest claims into canonical ledgers and does not mark a request accepted. Source opening, calculation checks, deduplication and ledger mapping remain the ingestion step.

## 3. Number census

Tool: `economy/work/number_census.py`

```text
python3 economy/work/number_census.py economy/book/src/02-national-income.html
```

The main audit harness runs the same census on every present chapter draft. A visible data value must resolve to a verified row in `ECONOMY-NUMBER-LEDGER-01.tsv` through `data-number-id` or `data-number-ids`.

## 4. Regression commands

Run after every intake or research return:

```text
python3 -m unittest discover -s economy/work/tests -v
python3 economy/work/audit_economy.py --allow-incomplete
git diff --check
git status --short
```

At a claimed source lock milestone, run the strict harness without `--allow-incomplete` and report the unmasked exit.

## 5. Smoke proof recorded at issue

The live Economy resource scan found zero actual files, 14 manifest rows and one ignored placeholder.

The PDF classifier was separately smoke tested on copies of three existing Polity shelf PDFs in `/tmp`. It produced text native, mixed and image based classifications. Those files were test inputs only and were not counted as Economy deposits.
