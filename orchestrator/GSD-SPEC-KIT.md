# GSD and Spec Kit in this project

## What is enabled

- The existing Antigravity GSD installation uses `.agent/workflows/`, `.agents/agents/`, `.agents/skills/`, and `.gsd/`. Its project and phase documents already existed and have not been reinitialized or independently validated as accurate status reports. `VERSION` identifies that repository installation as 1.6.0. This is the Antigravity GSD variant referenced by `.agent/workflows/install.md`, not a claim that another GSD distribution is installed.
- GitHub Spec Kit 1.2.2 is initialized in `.specify/`. Cline workflows are in `.clinerules/workflows/`, Kilo commands in `.kilo/commands/`, and Antigravity-style skills in `.agents/skills/speckit-*/`. The former `.clinerules` file was preserved as `.clinerules/studyforge.md` so Cline can also use the workflows directory. iCline should use these Cline files if its own version supports that layout; this has not been tested.
- Spec Kit files were generated from the `specify-cli==1.2.2` PyPI package in a staging directory. The three integration layouts and shared infrastructure are included in the repository; upstream em-dash and en-dash characters were changed to hyphens to respect this project's punctuation rule and managed-file hashes were updated. The project constitution is customized. Review upstream changes before upgrading; reinitializing in place with `--force` can overwrite local work.
- The CLI is not bundled with the repository. The workflows can be read as files, while CLI operations require a local install. The sandbox CLI used for setup lives under ignored `scratch/` and is not a durable installation.

## Safety rules before invoking either system

1. Read `SYSTEM.md`, `.specify/memory/constitution.md`, the current assignment, and relevant existing subject rules and artifacts. The user's current instructions and branch restrictions override generic workflow prompts.
2. Use the current assigned branch only. Do not use the optional Spec Kit Git extension, branch hooks, workflow suggestions to create or switch branches, GSD reinitialization, rebase, or force-push. Do not invoke task-to-issues or an external service without authorization. The Spec Kit helper's `BRANCH_NAME` output is a suggested feature identifier, not permission to create a branch.
3. Protect auditor-owned files and existing locked blueprints except where the user explicitly authorizes an edit. Do not change statuses merely because a workflow ran. Do not use `/install`, `/update` or `/new-project` over existing GSD state without a reviewed migration.
4. No system here starts other agents or independently reviews facts by itself. Record real checks and actual responses. Continue through routine decisions without inserting approval pauses; treat the stock Spec Kit workflow's approval gates as opt-in and use individual commands where appropriate.
5. Subject book pages remain static and have their own source, accessibility and print requirements. Spec Kit is not a new served book location.

## Small-change workflow

1. **Orient:** Read the relevant GSD phase and `.gsd/STATE.md` as context, then confirm status against the actual repository and current assignment. In Antigravity, existing GSD workflow files include `/progress`, `/plan`, `/execute`, and `/verify`; available invocation depends on the installed agent.
2. **Specify:** For a bounded change, use Spec Kit's `speckit-specify` command or skill with the requested outcome and scope. It creates a feature directory under `specs/` and a local pointer in `.specify/feature.json`. Feature directories are not branches. Assign one distinct directory per task and link existing source maps and blueprints instead of duplicating or overwriting them.
3. **Plan and implement:** Use `speckit-plan`, `speckit-tasks`, and `speckit-implement` in order, recording assumptions and targeted verification. Use `speckit-clarify`, `speckit-analyze`, and `speckit-checklist` as needed. Implement and verify only the assigned slice. The commands are agent instructions, not shell commands.
4. **Check:** Run the tests relevant to the changes. Use `python3 tools/nodash.py` with absolute paths for individual files outside `polity/`, plus `git diff --check`. An independent reviewer must actually perform any claimed independent review.
5. **Handoff:** Keep useful specification and evidence files with the change. Update GSD or chapter state only when authorized and supported by evidence. Stage explicit paths; commit and push only if requested or required by the task.

For parallel agents, give each a separate feature directory. `.specify/feature.json` is ignored and per checkout, not a shared task queue. Set `SPECIFY_FEATURE_DIRECTORY` explicitly in each process to avoid competing over the pointer. Never run two agents against the same working-tree files without coordination. It is possible to use separate workspaces assigned externally, but do not create or switch branches within an Arena session.

## Using the integrations

- Cline: invoke workflows such as `/speckit-specify`, `/speckit-plan`, and `/speckit-tasks` from its UI when the project is open.
- Kilo: invoke its command spelling such as `/speckit.specify`, `/speckit.plan`, and `/speckit.tasks` when supported by the installed version.
- Antigravity: discover the `speckit-*` skills from `.agents/skills/` and invoke them according to the installed client. GSD workflows remain in `.agent/workflows/`.
- Arena or another agent that does not load these automatically: explicitly read the matching skill or workflow file and perform its steps within the same constraints. No client discovery or slash-command UI was tested in this sandbox.

These are project files, not a guarantee that a particular IDE has reloaded or discovered them. Open or reload the project in the relevant client and check its available commands.

## Optional local CLI setup

Python 3.11 or newer is required. In an isolated environment, install the pinned version:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'specify-cli==1.2.2'
specify check
specify integration list
```

On Windows use the virtual environment activation command for the selected shell. The checked-in helpers are Bash scripts, so run them through a Bash environment such as Git Bash or WSL; do not assume native PowerShell can execute them. The project is already initialized: do not run `specify init --here --force` as a routine setup step. `.venv` is a local environment and should not be committed.

## Verify this integration

From the repository root:

```bash
bash scripts/validate-all.sh
python3 -m unittest discover -s orchestrator/tests -p 'test_spec_kit_integration.py' -v
git diff --check
```

The GSD validator checks file structure, not whether an IDE loads commands or whether chapter facts are correct. The Spec Kit smoke tests use an isolated temporary directory and do not create Git branches or production specs.
