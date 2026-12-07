# MPPSC Factory: Master Pipeline Plan, Status, and Gaps

Owner: honey singh (Akshat). Branch: `arena/deepai-master-factory`.
Last updated: 2026-12-07. Maintained by the Qwen lane (Perch Desktop).
Typography rule: zero U+2013 and zero U+2014 in this file. ASCII hyphens only.

This document is the single handover for any agent that picks this work up. It records
what the Owner asked for, how we understood it, what we planned, what is actually done
with evidence, what we got wrong, what is still missing, and the exact pipeline any
agent can run from the backend without skipping a step.

---

## 1. What the Owner asked for (in the Owner's own terms)

Collected from this thread, in order. These are the requirements, not our summary of them.

1. Read `AGENTS.md`, `STARTER-GUIDE.txt`, and `work/coordination-v1/DEEPAI-MASTER-EXECUTION-PLAN.txt` before any work.
2. Work only on branch `arena/deepai-master-factory`. Pull with `--rebase` first.
3. Strictly zero U+2013 and U+2014 anywhere.
4. Never auto-accept Owner gates (`Step 1 accept_toc`, `Step 5 sign-off`).
5. Never print or commit raw API keys or PATs.
6. Build `tools/perchance_image.mjs`: Playwright Edge tool that drives
   `https://perchance.org/ai-text-to-image-generator` through `#outputIframeEl`,
   sets Art Style (default `Painted Anime`), clicks Generate, saves to `--out`.
7. Add a Step 4 Image Prompt Manager to `Step4View.jsx` plus backend:
   an "All Image Prompts" drawer, 20-prompt batches up to 100 per step, saved
   automatically; each prompt has Copy (green tick), Done / Attach Image (unlocks the
   next prompt), and Generate via Perchance or Cloudflare; plus a Dynamic Arena / Flow
   Prompt button that regenerates one comprehensive prompt for only the rejected or
   missing images (camera angle, Indian-style anime for persons, clearest info layout,
   paired inline SVG plus `sr-only` context).
8. Coordinate with `deepai-legion` and `chief` through `work/coordination-v1/data/mail/`,
   finish Step 1 `skeleton_builder.py` parenting, then run Modern History Steps 1 to 5
   end to end with per-step validation, testing, and Allure HTML reports, fixing and
   retrying on any failure.
9. Verify with `npm run build` (commit `frontend/dist/`), `pytest`, and
   `tools/nodash.py "mppsc new nov"`. Commit with a `[qwen]` prefix and push.
10. Deploy subagents to understand the folders; check all commits of chief1, chief2 and
    researcher2 properly.
11. DeepAI free models are unmetered and may be used as subagents for steps, validation,
    or testing as needed. Vault `secrets.enc` unlocks with `akshay` / `mayank` / `jabalpur`.
12. Duck AI plus pywin lets DeepAI download and create images. Plan all of it properly.
13. Three-subagent image architecture: one creates images, one writes prompts and feeds
    the creator, one records the work for Flow AI through omni comprehensive prompts.
    Save 20 image prompts as one omni prompt. Plan the worst case too.
14. Every approval must be made by a dedicated subagent that checks and approves or
    disapproves. We want proper user stories with detailed acceptance criteria per step,
    then testing with detailed positive and negative test cases. Any bug found: fix it,
    create a story, re-test, repeat until 90 percent is accepted and passed.
15. Complete the whole webapp with Modern History run step by step, each with its own
    report, testing and validation. One step is done only when it has 90 percent or more
    of its testing and validation passing, then the next step. Each step needs proper
    sub-steps. One single pipeline, with AI integration as needed, and one single
    pipeline to perform each kind of testing and validation.
16. UI must be redesigned properly with full functionality, easy and proper pipelines,
    animations, AI integration or deterministic where appropriate, things happening one
    by one. If DeepAI works without UI through the backend, the UI must update
    automatically with all reports.
17. Check for security issues in AVD caused by our work. Check why a security issue
    happened in Chief1's commits.
18. Document our understanding and work somewhere so other AIs understand. Have a folder
    to log the whole journey, and share future work there too.
19. Share all MD files, do not put them in gitignore.
20. Economy and Polity: complete Step 0, then validation and testing, then Step 1 and
    validation and testing, and so on. Polity Step 0 was done by the Owner.
21. If any blockers appear, deploy a subagent to fix them. If approval is needed, use a
    free model or our own intelligence as a critic subagent. Every step needs critic
    testing so a student understands and gets proper storytelling as in History Connect
    or Bookstawa.
22. Proper SVG and image explanation is a key requirement, together with storytelling.
23. Legion created a folder structure. Give input or sync and continue.
24. Do not repeat the same stuck loop and waste tokens.
25. Create a detailed MD file of what we planned, what we did, and what we missed, plus a
    dedicated proper pipeline any agent can run from the backend without skipping
    anything. Commit everything.

---

## 2. Our understanding (the interpretation we worked to)

These are the readings we acted on. Where an interpretation turned out wrong, it is
marked WRONG and corrected in section 6.

1. The book is a static, print safe HTML publication with a PDF proof, teaching complete
   with JavaScript disabled, every claim traceable to an inspected source page.
2. "Done" means a step's own validation and testing both pass at 90 percent or more, not
   that a build command exited zero. A step that builds but maps nothing to sources is
   not done.
3. Owner gates are absolute. An agent may prepare, report, and recommend, but only the
   Owner clicks Accept TOC and Final Sign-Off. Any agent that flips these is wrong by
   construction.
4. A validator is not trusted because it returns `ok: True`. It is trusted when its own
   numbers support that verdict. This reading came late, after the 1.1 percent incident
   (section 6), and is now enforced in code.
5. Generated imagery is illustration, never evidence. Every image needs a provenance
   record, and every visual needs an accessible text twin.
6. Storytelling is a hard requirement, not decoration: documentary narrative flow
   (History Connect plus Khabargaon Alif Laila style) paired with Bookstawa frame based
   clarity, opening on real stakes, then backstory, turning point, mechanism, and
   consequence, with dated current affairs kept separate from historical narrative.
7. The pipeline, not a chat session, is the unit of work. A run must be reproducible from
   the backend by any agent, with the same gates, the same scoring, and the same reports.
8. `runtime/` is gitignored by design, so anything another machine must see has to be
   published into a tracked path. This was learned the hard way (section 6).
