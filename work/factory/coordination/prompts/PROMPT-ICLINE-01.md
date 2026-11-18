Lane: iCline, Antigravity IDE
Task: LANE-ICLINE-01, punctuation and copy integrity scan
Workspace: F:\Code by Akshat\mppsc
Branch: arena/deepai-master-factory
Model: select the free Cline route visible in iCline before starting

You are a scoped worker. You are not the Lead Architect. Do not commit, push, switch branches, reset, or merge.

## Read first

1. `AGENTS.md` sections 2 and 3
2. `work/factory/coordination/LANE-REGISTER.md`
3. `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` Part 1

## Task

Build a read-only copy integrity scanner.

Write `work/factory/lanes/icline/copy_scan.py` using only the Python 3 standard library. No network access.

Scan every `.md`, `.html`, `.svg`, `.css`, `.ts`, `.tsx`, `.json`, and `.yaml` file under these roots:

1. `architecture/`
2. `work/factory/`
3. `work/topics/`
4. `decisions/`
5. `prompts/`

Exclude `.git/`, `node_modules/`, `.venv`, and any file larger than 2 MB.

Report for every file:

1. Count of em dashes (U+2014).
2. Count of en dashes (U+2013).
3. Count of smart quotes (U+2018, U+2019, U+201C, U+201D).
4. Count of mojibake sequences, including the three-byte UTF-8 em dash and en dash sequences decoded as Latin-1, written as `\xe2\x80\x94` and `\xe2\x80\x93`, and the two-byte `\xc3` prefix.
5. Count of characters outside ASCII, with the first five line numbers and code points.
6. A short list of the worst files by total defect count.

Exit code 0 when all counts are zero. Exit code 1 when any count is non-zero.

Write `work/factory/lanes/icline/LANE-ICLINE-01.md` with:

1. Model string and free route state: `FREE_CONFIRMED`, `FREE_UNVERIFIED`, or `NOT_RUN`.
2. Exact command and exit code.
3. Total defect counts by category.
4. The worst files.
5. A statement that no file outside `work/factory/lanes/icline/` was edited.
6. A commit or push claim of `NONE`.

## Limits

1. Write only inside `work/factory/lanes/icline/`.
2. Do not auto-fix anything. Report only.
3. Do not edit the master architecture or any reviewed artifact.
4. Zero em dashes and zero en dashes in every file you write. Use plain ASCII.
5. If a root is missing, record it as `NOT_PRESENT` and continue.
6. Auto-approve must be Read only. Do not enable Commands or Web.
