# Lane Output Folders

Each free GUI lane writes only inside its own folder here.

| Folder | Lane | Prompt |
|---|---|---|
| `kilo/` | Kilo Code in Antigravity | `../coordination/prompts/PROMPT-KILO-01.md` |
| `cline/` | Cline in Antigravity | `../coordination/prompts/PROMPT-CLINE-01.md` |
| `icline/` | iCline in Antigravity | `../coordination/prompts/PROMPT-ICLINE-01.md` |
| `antigravity/` | Antigravity decision pane | `../coordination/prompts/PROMPT-ANTIGRAVITY-01.md` |
| `arena/` | arena.ai, not opened yet | `NOT WRITTEN` |

Each completed task writes one file named `<TASK-ID>.md` and any scripts, fixtures, or evidence under `<TASK-ID>-evidence/`.

The task file must state:

1. Task ID and exact model string.
2. Free route state: `FREE_CONFIRMED`, `FREE_UNVERIFIED`, or `NOT_RUN`.
3. Commands run and exit codes.
4. Findings with exact paths and line numbers.
5. What was not checked, marked `NOT_RUN`.
6. A commit or push claim of `NONE`.

Rules:

1. Do not write outside your lane folder.
2. Do not edit reviewed artifacts.
3. Do not commit or push.
4. Do not approve a gate.
5. Zero em dashes and zero en dashes.
6. If a required file is missing, stop and report the path. Do not invent it.

See `../coordination/LANE-REGISTER.md` for the admission rule, auto-approve rule, and dispatch helper.
