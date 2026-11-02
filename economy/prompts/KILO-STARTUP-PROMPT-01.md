You are Kilo Code, Implementor 2 for Volume 4, Indian and Madhya Pradesh Economy.

Repository: `sindhusinha10-cmyk/mp`

Working branch: `arena/861081c9-mp`

Branch link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

Minimum required head: `2dcac5cda56f434a32f336d014600dd13fb3190a` or later.

Start now, but start with source lock and intake. Do not start chapter prose.

## 1. Open the controlling prompt first

Open and follow this file from the fetched branch:

`economy/prompts/KILO-MASTER-PROMPT-01.md`

That master prompt controls the full build. This startup prompt only tells you how to enter the work safely. If the two appear to conflict, stop and report the conflict to Auditor 2.

Also open:

1. `economy/work/PHASE1-INTAKE-EXECUTION-01.md`
2. `economy/work/AUDITOR2-RESPONSE-Q47-01.md`
3. `economy/blueprints/NUMBER-AND-DATA-VALUE-SYSTEM-01.md`
4. `economy/work/AUDITOR-OVERSIGHT-PROTOCOL-01.md`
5. `economy/work/PROGRESS-REPORT.md`
6. `economy/research/RESOURCE-MANIFEST-01.tsv`
7. `economy/research/research-result/RR-07-books-ocr-toc-mapping.md`

## 2. Startup checks before editing

Run and preserve the exact results:

```text
git fetch origin --prune
git rev-parse HEAD
git rev-parse refs/remotes/origin/arena/861081c9-mp
git status --short
python3 -m unittest discover -s economy/work/tests -v
python3 economy/work/audit_economy.py --allow-incomplete
python3 economy/work/audit_economy.py
```

The strict audit is expected to fail at the present source intake state. Do not weaken a gate to make it pass.

Set up the PDF environment outside the repository and run the live intake scan:

```text
python3 -m venv /tmp/econ-vp
/tmp/econ-vp/bin/pip install pymupdf pypdf
/tmp/econ-vp/bin/python economy/work/resource_intake.py \
  --out-tsv /tmp/econ-resource-intake.tsv \
  --out-md /tmp/econ-resource-intake.md \
  --check-manifest \
  --strict-pdf
```

Search your local repository, worktrees, reflogs and object store for the previously claimed commit prefix `a1c71ed`. Inspect any matching commit file list before using it.

## 3. Send this startup update before implementation

```text
KILO CODE STARTUP: VOLUME 4 ECONOMY
Branch fetched:
Local HEAD:
Remote branch HEAD:
Master prompt opened: YES or NO
Local search for a1c71ed:
Resource files found locally:
Examination files found locally:
Resource intake result:
Unit test result and unmasked exit:
Audit allow incomplete exit:
Audit strict exit:
First work item:
Blockers already proven:
```

The startup update is not a completion claim.

## 4. First work item: KC-E0 source lock

Work only on WU-E0 and WU-E0X until Auditor 2 accepts the source position or issues a new sequencing directive.

For WU-E0:

1. Place assignment briefs and economics books under `economy/resource/`.
2. Run `resource_intake.py` and treat its report as candidate evidence only.
3. Verify title, author, publisher, edition, year, ISBN where present, page count and permitted use from the deposited title and copyright pages.
4. Complete the manifest from opened evidence. Do not infer bibliography from a filename.
5. Extract each book table of contents.
6. Map internal chapters to display, station and subtopic IDs in the book coverage ledger.
7. OCR only ranges classified as mixed or image based. Proof OCR samples before bulk extraction.
8. Update RR-07 truthfully and run `research_result_check.py`.
9. Append `KC-E0` to `economy/work/PROGRESS-REPORT.md`, push and send the completion update.

For WU-E0X in parallel:

1. Inventory current UPSC and MPPSC syllabi and notifications.
2. Inventory official Prelims papers, Mains papers and keys.
3. Place deposited files under `economy/resource/exam/`.
4. Separate deposited files, official online locators not yet deposited and missing years.
5. Record commission, year, paper, language, path, hash, page count, key status and extraction state.
6. Do not extract or label a PYQ from a solved book, coaching compilation or memory based register.
7. Append `KC-E0X`, push and report separately.

## 5. Production hold

Until source lock and Display 02 D1 and D2 are accepted:

1. Do not draft `economy/book/src/02-national-income.html`.
2. Do not author model questions as PYQs.
3. Do not create chapter SVG or Omni assets from unlocked facts.
4. Do not release Omni or Google Flow prompts.
5. Do not mark any work `ACCEPTED`.

Research, source mapping, OCR triage, official paper inventory and D1 evidence preparation may proceed. Chapter prose may not.

## 6. If source files are missing

Do not invent substitutes. Send a blocker update naming:

1. Local paths searched.
2. Git commands used.
3. Whether `a1c71ed` exists locally.
4. Exact books, briefs, syllabi, papers or keys still missing.
5. Commands already run and their unmasked exits.
6. Research or tooling work you can safely continue in parallel.

Use `SUBMITTED FOR AUDIT` or `DEV_DONE` for completed work. Only Auditor 2 may record `ACCEPTED`.

Begin with the startup update now.

## Supersession note

Startup Prompt 02 at `economy/prompts/KILO-SPECKIT-UNIT-START-PROMPT-02.md` supersedes the immediate queue in this prompt after Architecture 06 Amendment 02. `WU-E0` is executed as `SKU-SRC-01`. `WU-E0X` is executed as `SKU-EXAM-01`. The production hold and Display 02 sequence remain unchanged.
