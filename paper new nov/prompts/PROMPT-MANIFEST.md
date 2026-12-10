# Prompt Manifest (MPPSC Factory Studio)

This manifest records which prompt files in `mppsc new nov/prompts/` are authoritative and which legacy rules are superseded by `AGENTS.md`.

## Authoritative In-App & Pipeline Prompts
- `mppsc new nov/step0/topic_intake.py` (`SYSTEM_PROMPT_SCOPE`, `SYSTEM_PROMPT_EXPOSITION`, `AI_01A_SCOPE`, `AI_01B_EXPOSITION`, `MP_CONNECT`, `CURRENT_AFFAIRS`)
  - Enforces: Zero U+2013/U+2014 dashes, no banned `phase-trigger`/`phase-mech`/`phase-outcome`/`phase-trap` templates, grounded facts.
- `mppsc new nov/step3/writer.py` (`_SYSTEM_PROMPT_TEACHING`, `_SYSTEM_PROMPT_EXAM_COMPANION`)
  - Enforces: Evidence-backed teaching, separate `.exam_companion.html` boundary, zero U+2013/U+2014 dashes.
- `mppsc new nov/prompts/auto-run-subject-or-book.md` (with human Owner gates enforced at Step 1 `accept_toc` and Step 5 `sign-off`; automated actors are rejected).

## Superseded Rules in Legacy Prompt Packs
The following legacy rules in `mppsc new nov/prompts/master-ide-step0-to-step5-prompt.md`, `mppsc new nov/prompts/step3-writing-prompt.md`, and older volume packs are **SUPERSEDED** by `AGENTS.md` sections 3.1, 3.2, and 3.3:
- Compulsory four-phase sequence (`phase-trigger`, `phase-mech`, `phase-outcome`, `phase-trap`) and fixed word ceilings.
- Compulsory 3/5/11-marker answer bands.
- Fixed visual/SVG quotas per chapter and fixed 3-color palettes.
- Coaching sources treated as canonical primary authorities.
- Autonomous branch switching, force-pushing, or non-Owner sign-off.
