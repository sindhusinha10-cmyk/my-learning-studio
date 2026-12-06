# Qwen Lane Journey Log (MPPSC Factory)

This log records the Qwen lane (Perch Desktop, Saffron operator) work on branch
arena/deepai-master-factory so any future AI session can follow the whole journey
without re-deriving it. Append, do not rewrite history.

## 2026-12-06 (single long session)

### Orientation
- Read AGENTS.md, STARTER-GUIDE.txt, DEEPAI-MASTER-EXECUTION-PLAN.txt.
- Branch was already arena/deepai-master-factory; pulled --rebase to 4720f198.
- Deployed explore subagents to map: factory pipeline (step0-step5), coordination
  mail, and chief/researcher commit history.

### Built and shipped
1. tools/perchance_image.mjs: Playwright Edge driver for perchance.org AI image
   generator (BUILT, live smoke NOT_RUN; Owner declined the network action).
2. Step 4 Image Prompt Manager: step4/image_prompts.py (20-prompt batches, max
   100/step, copy/done/reject, Dynamic Arena prompt), /api/step4/image-prompts
   routes, All Image Prompts drawer in Step4View.jsx. 9 unit tests.
3. Step 1 era re-parenting: step1/era_parenting.py applied the 9 Owner-flagged
   TOC moves; report at work/step1-artifacts/avd/parenting_report.json.
4. Step 0 repairs: reverted encryption guard id to verified d4d12604..., remapped
   preconverted_links.json book_ids to current catalog ids.
5. Single pipeline runner: mppsc new nov/pipeline_runner.py (Steps 0-5, 90% gate,
   Owner-gate stop, persisted runs) + /api/pipeline/run and /api/pipeline/latest.
6. Step4 UI redesign: pipeline tracker with framer-motion animations, AI badge,
   report links; screenshot-verified live on :8089.
7. Story/AC/TC docs: STEP4-IMAGE-PROMPTS, PIPELINE-RUNNER, STEP1-ERA-PARENTING,
   plus STORYTELLING-STYLE-AC-SPEC (18 ACs from the teaching manuals) and
   STEP3-STORYTELLING stories.
8. Dash sanitizer: step0/dash_sanitizer.py (typography-only U+2013/U+2014 fix).
9. book_md preservation: 226 Step 0 book.md copied to tracked mppsc new nov/book_md/
   (not gitignored), index re-pointed, MANIFEST.json written.
10. Per-step critic: step4/step_critic.py grades each step against the
    storytelling/SVG rubric (advisory, never gates, never approves Owner gates).

### Security audit (Owner asked)
- No fleet persistence (no scheduled tasks / startup / Run keys).
- Removed GitHub PAT from .git/config (remote is clean URL); credential helper now
  reads the Owner-sanctioned pat.
- Redacted raw OrcaRouter/Coarena keys from 3 work/ docs (commit 75286ffc); Owner
  should still rotate them (they sit in git history).
- Flagged RDP exposure (TermService 0.0.0.0:3389) to Owner; not changed by us.

### Key corrections learned (do not repeat)
- A fresh Store(...) scan does NOT carry the live server's in-memory completed-job
  history, so it under-reports md_ready versus the UI. Read the live server gate
  (/api/pipeline/gates?subject=...) as the source of truth, not a fresh scan.
- An unscoped Step 1 build wrote stray skeleton.json/toc.json at the project root
  and pulled all subjects; scope builds to the subject and write to runtime/step1.
- Step 0 "227/229 MD ready" counts MD existence; the dash gate is a separate rule.
- Modern History is owned by deepai-legion in this session; Qwen lane took Economy
  and Polity.

### Current state at end of session
- Modern History: step0 PASSED, step1 PASSED, step2 READY (live gate).
- Economy: step0 PASS 100% (137/137); step1 builds 5616 nodes; 24->~7 page-ledger
  extractions queued/running on the live server.
- Polity: step0 PASS 100% (41/41); step1 builds 12061 nodes; 35+3 page-ledger
  extractions queued behind Economy workers.
- Owner gates (Accept TOC, Final Sign-Off) never auto-accepted.
