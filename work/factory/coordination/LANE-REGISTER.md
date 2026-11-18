# Free Lane Register

Date: 2026-11-18 (IST)
Status: `ACTIVE`
Owner: Lead Architect

Purpose: use the free GUI lanes in Antigravity alongside the two DeepAI slots, without letting them collide with each other or with the reviewed artifacts.

## 1. Why these lanes exist

The DeepAI orchestration layer refuses a third direct child in the same parent scope. The Lead observed the refusal when two direct children were active. Nested lanes have shown their own two-child scope, so the safe rule is two active children per scope, checked before every dispatch. That cap does not apply to Kilo Code, Cline, iCline, or Antigravity when they run as separate GUI sessions on separate free models. Those lanes add capacity without consuming a DeepAI slot.

They do not add independence. A free model reviewing a free model is still a same-family review unless the review record says otherwise. Every lane output is `PROPOSED` until a named human or a different-family reviewer accepts it.

## 2. Lane table

| Lane | Application and window | Selected free route in the screenshot | DeepAI slot | Allowed scope | Prompt | Output folder |
|---|---|---|---|---|---|---|
| Kilo | Antigravity IDE, Kilo Code sidebar | `Nemotron 3 Ultra` free selection | No | Validator and static build checks, patch proposals | `prompts/PROMPT-KILO-01.md` | `work/factory/lanes/kilo/` |
| Cline | Antigravity IDE, Cline pane | `cline-free/nemotron-3.5-super-vl` | No | Read-only citation and locator audit tooling | `prompts/PROMPT-CLINE-01.md` | `work/factory/lanes/cline/` |
| iCline | Antigravity IDE, iCline pane | `cline-free/nemotron-3.5-super-vl` | No | Zero-dash, ASCII, and copy scan | `prompts/PROMPT-ICLINE-01.md` | `work/factory/lanes/icline/` |
| Antigravity | Antigravity agent pane | Current Antigravity selection, decision review only | No | Decision memo, no edits | `prompts/PROMPT-ANTIGRAVITY-01.md` | `work/factory/lanes/antigravity/` |
| Arena | arena.ai link | To be shared later | No | Not opened yet | `NOT WRITTEN` | `work/factory/lanes/arena/` |
| Researcher 2 | DeepAI AVD, own clone | `NOT_STARTED` | Maybe | Source and evidence work | `RESEARCHER-2-WORK-BRIEF-2026-11-18.md` | `work/factory/researcher-2/` |
| Visual | DeepAI child | `deepai/qwen-3.8-flash` | Yes | Visual and teaching design | lane charter | `work/factory/subarchitect-visual/` |
| Coverage | DeepAI child | `deepai/qwen-3.8-flash` | Yes | Coverage and QA design | lane charter | `work/factory/subarchitect-coverage/` |

## 3. Free route admission rule

A lane is admitted for a session only after all of these are true:

1. The model name and route are visible in the application before the first prompt.
2. The route is marked free, or the account shows no charge and no balance error after the first response.
3. The response returns real text and does not ask for payment or credits.
4. The lane record states the exact model string and one of `FREE_CONFIRMED`, `FREE_UNVERIFIED`, or `NOT_RUN`.

If the first response reports a zero balance, insufficient credits, or an unlisted price, stop the lane and record `NOT_RUN`. Do not retry a paid route. The earlier Cline probe failed with `Insufficient balance` on `cohere/north-mini-code:free`, so the `:free` suffix alone is not proof.

## 4. Auto-approve rule

The Cline screenshot shows auto-approve enabled for Read, Edit, Commands, and Web. That is too broad for a shared repository.

For every lane:

1. Set auto-approve to Read only for the first prompt.
2. Allow Edit only inside `work/factory/lanes/<lane>/`.
3. Do not allow Commands or Web until the lane has completed one read-only task cleanly.
4. Never allow a lane to run `git commit`, `git push`, `git reset`, `git checkout`, or a branch switch.
5. Never allow a lane to edit `work/topics/history-1858/content/draft-r4.*` or the two architecture source files.

If the application does not support path-scoped auto-approve, keep auto-approve off and approve each action manually.

## 5. One lane, one task

1. Each lane takes one task at a time.
2. Claim the lane in `CLAIMS.log` before the first prompt:

```text
2026-11-18T10:05Z | LANE-KILO-01 | kilo | CLAIMED | Antigravity Kilo pane
```

3. Release it when the output file exists and the lane record states the check result.
4. Do not run Kilo and Cline on the same task. Duplicate work hides defects instead of finding them.

## 6. Known live state at registration

1. Kilo Code shows an active task named `Pre-1857 era data verification` at 28 percent. Do not interrupt it. Open a new Kilo session for `LANE-KILO-01`.
2. Cline shows a prior Article 136 conversation. Start a new task for `LANE-CLINE-01`.
3. iCline shows the same model as Cline. Treat it as a separate lane, not as an independent reviewer.
4. Antigravity is the host IDE. The Antigravity agent pane is for decision review only.
5. The IDE workspace is `F:\Code by Akshat\mppsc`, the Lead clone. The lane folders are inside that clone.
6. The Lead clone tip at registration is `4fafaf8`. Pull before starting a lane if the lane uses git.

## 7. Output contract for every lane

Each lane writes exactly one task file and any supporting scripts or fixtures inside its own folder:

```text
work/factory/lanes/<lane>/<TASK-ID>.md
work/factory/lanes/<lane>/<TASK-ID>-evidence/
```

The task file contains:

1. Task ID and model string.
2. Free route state: `FREE_CONFIRMED`, `FREE_UNVERIFIED`, or `NOT_RUN`.
3. Commands run and their exit codes.
4. Files read.
5. Files written.
6. Findings with exact paths and line numbers.
7. What was not checked, marked `NOT_RUN`.
8. A commit or push claim. This must be `NONE`.

## 8. Dispatch helper

`tools/lane_dispatch.py` uses pywin32 to focus the Antigravity window, copy a prompt to the clipboard, and paste it into the lane input. It does not press Enter unless `--send` is passed.

Example:

```bash
python tools/lane_dispatch.py --list-windows
python tools/lane_dispatch.py --lane kilo --prompt work/factory/coordination/prompts/PROMPT-KILO-01.md --wait 5
```

Before pasting, click the correct lane input. The helper reports the window handle and the clipboard byte count. It does not guess a click target. Add `--click X Y` only when the lane input position is known and stable.

## 9. Arena lane

The arena.ai link is not opened yet. When the owner shares it, add `LANE-ARENA-01` here, with the same admission and output rules. Do not create a prompt for it before the link and the model are known.
