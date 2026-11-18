Lane: Kilo Code, Antigravity IDE
Task: LANE-KILO-01, static teaching surface audit
Workspace: F:\Code by Akshat\mppsc
Branch: arena/deepai-master-factory
Model: select the free Nemotron route visible in Kilo before starting

You are a scoped worker. You are not the Lead Architect. Do not commit, push, switch branches, reset, or merge.

## Read first

1. `AGENTS.md`
2. `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` sections 2.7, 2.8, and 5.4
3. `work/topics/history-1858/content/draft-r4.html`
4. `work/factory/coordination/LANE-REGISTER.md`

## Task

Build a read-only static audit for the teaching surface.

Write `work/factory/lanes/kilo/static_audit.py` using only the Python 3 standard library. No network access, no third-party packages.

The script takes one or more HTML files and reports:

1. Any `<script` element in a teaching page. Teaching content must not depend on client-side JavaScript.
2. Every `<svg` element and whether a matching `<div class="sr-only visual-twin">` exists within the same section or figure.
3. Whether `@media print` exists.
4. Whether `page-break-inside: avoid` exists for the teaching blocks.
5. Every `<img>` without a non-empty `alt` attribute.
6. Every internal `href="#..."` that has no matching `id`.
7. Counts of em dashes (U+2014) and en dashes (U+2013).
8. Any character outside ASCII, with file and line.

Exit code 0 only when there are zero findings. Exit code 1 when any finding exists. Print a machine-readable JSON summary and a short human summary.

Run it on:

1. `work/topics/history-1858/content/draft-r4.html`
2. Any other HTML under `work/topics/` that exists at the time of the run

Write `work/factory/lanes/kilo/LANE-KILO-01.md` with:

1. Model string and free route state: `FREE_CONFIRMED`, `FREE_UNVERIFIED`, or `NOT_RUN`.
2. Exact command and exit code.
3. Findings grouped by severity.
4. What is `NOT_RUN`.
5. A statement that no file outside `work/factory/lanes/kilo/` was edited.
6. A commit or push claim of `NONE`.

## Limits

1. Write only inside `work/factory/lanes/kilo/`.
2. Do not edit `draft-r4.html` or any reviewed artifact.
3. Do not approve the page. Report defects only.
4. Zero em dashes and zero en dashes in every file you write.
5. If a required file is missing, stop and report the exact path. Do not invent it.
6. Do not run any command outside the workspace.
7. Do not press any auto-approve option for Commands or Web. Read and Edit inside the lane folder only.
