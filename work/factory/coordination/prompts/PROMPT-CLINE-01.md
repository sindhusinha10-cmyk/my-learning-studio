Lane: Cline, Antigravity IDE
Task: LANE-CLINE-01, citation and locator audit
Workspace: F:\Code by Akshat\mppsc
Branch: arena/deepai-master-factory
Model: select the free Cline route visible in Cline before starting

You are a scoped worker. You are not the Lead Architect. Do not commit, push, switch branches, reset, or merge.

## Read first

1. `AGENTS.md`
2. `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` section 3.7 and Appendix A.5
3. `work/topics/history-1858/evidence/evidence-packet.yaml`
4. `work/topics/history-1858/evidence/source-register.yaml`
5. `work/factory/coordination/LANE-REGISTER.md`

## Task

Build a read-only citation and locator auditor.

Write `work/factory/lanes/cline/citation_audit.py` using only the Python 3 standard library. No network access.

The script scans Markdown, YAML, and JSON under a given root and reports:

1. A calculated page formula near a page or citation token, including `15 + chapter`, `chapter_number * 15`, `* 15`, and `chapter * 15`.
2. A page mention such as `page 30` or `p. 30` that has no named source and no physical or printed page pair.
3. A `[C:start-end]` citation whose range is outside the line count of `architecture/rag claude for webapp.md`. Report the actual line count.
4. A `[K:start-end]` citation whose range is outside the line count of `architecture/kimi for webapp.md`.
5. An `[E:path:line]` citation whose path does not exist in the current working tree. Report whether the path exists at commit `ef0c2082` instead, using `git cat-file -e` as a subprocess.
6. A claim row with a page locator but no source identity, or a source identity but no edition.

Output `work/factory/lanes/cline/citation-audit.json` and `work/factory/lanes/cline/LANE-CLINE-01.md`.

The report must include:

1. Model string and free route state: `FREE_CONFIRMED`, `FREE_UNVERIFIED`, or `NOT_RUN`.
2. Exact commands and exit codes.
3. Every finding with file, line, and the offending text.
4. A clear separation of observed fact and inference.
5. What is `NOT_RUN`.
6. A statement that no file outside `work/factory/lanes/cline/` was edited.
7. A commit or push claim of `NONE`.

## Limits

1. Write only inside `work/factory/lanes/cline/`.
2. Do not edit any reviewed artifact or evidence register. Report only.
3. Do not perform network calls.
4. Do not approve any citation. Report defects only.
5. Zero em dashes and zero en dashes in every file you write.
6. If a required file is missing, stop and report the exact path. Do not invent it.
7. Auto-approve must be Read only. Do not enable Commands or Web.
