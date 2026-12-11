---
name: learning-studio-workflow
description: Standard operating workflow for Learning Studio (arena/deepai-master-factory): Steps 0-5 pipeline, Step 1 TOC quality & 17-guard validation, per-agent status files, Drive/Neon rules, and Owner gate boundaries.
---

# Learning Studio Workflow

Use this skill whenever working on `learning-studio` (`https://github.com/sindhusinha10-cmyk/my-learning-studio.git`, branch `arena/deepai-master-factory`).

## 1. Non-Negotiable Rules (`AGENTS.md`)
- **Zero forbidden dashes:** Never emit `U+2013` (en-dash) or `U+2014` (em-dash) in prose, Markdown, HTML, SVG, Python, SQL, or logs. Verify with `tools/nodash.py`.
- **Owner gates stay PENDING:** Never auto-accept `Step 1 accept_toc` or `Step 5 sign-off`.
- **No temp script droppers or port polling:** Never write `.bat`/`.ps1`/`.py` to `C:\tmp\` or run port-8089 polling loops.
- **Secrets hygiene:** `secrets.env` is encrypted (`.env.keys` and `secrets/` stay gitignored). Never commit plaintext secrets.
- **Honest statuses only:** `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `PENDING`, `NO_EVIDENCE`.

## 2. Canonical Paths & Ports
- **Pipeline & UI:** `paper new nov/` (`step0/`..`step5/`, `frontend/`, `testing/`). Default port: `8089` (`LEARNING_STUDIO_PORT` in `step0/config.py`).
- **Subject data & coordination:** `work/subjects/<slug>/` and `work/status/<agent>.md` (one file per agent: `kilo.md`, `mak.md`, `aniket.md`, `akfile.md`, `antigravity.md`).
- **Architecture & briefs:** `architecture/ARCHITECTURE-LOG.md` (append UTC entry before every commit), `architecture/OWNER-END-TO-END-VISION-AND-VALIDATION-BRIEF.md`.

## 3. Standard Verification Commands
```powershell
& "paper new nov\step0\.venv\Scripts\python.exe" tools/run_step1_subject.py --subject <slug>
& "paper new nov\step0\.venv\Scripts\python.exe" tools/step1_validate_snapshot.py --subject <slug>
& "paper new nov\step0\.venv\Scripts\python.exe" -m pytest "paper new nov/step1/tests" -q
& "paper new nov\step0\.venv\Scripts\python.exe" "paper new nov/testing/run_all_suites.py"
& "paper new nov\step0\.venv\Scripts\python.exe" tools/nodash.py "paper new nov"
```

## 4. Per-Agent Status & Handoff
Before finishing any task, update `work/status/<your-agent>.md` with:
- `Last Updated (UTC)`
- `Branch: arena/deepai-master-factory`
- `Completed Work` (exact file paths, commit hashes, verified test/nodash counts)
- `Remaining / Next`
- `Owner Gates: PENDING`
