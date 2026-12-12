---
name: sfx-popup-animation-director
description: Direct SFX-only and voice-plus-SFX animation audio modes for book explainers and cartoon stories; export read-only story_seed.json for M4 Cartoon/Video Studio.
cluster: D
version: 1.0.0
triggers: animation audio, SFX cues, popup text, story_seed export, explainer video, cartoon voiceover
applies_to: step4-animation, step3-storyboard
---

# SFX Popup Animation Director Skill

Trigger: loading this skill when a task involves animation audio direction, SFX cue planning, popup text callouts, or preparing story seeds for video rendering. Skip for static visuals, print layout, or pure text work.

Load examples:
- Adding SFX cues and popup text to a 3-minute book explainer storyboard
- Preparing a story_seed.json export for a tech-short video (Mode A)
- Planning voiceover + SFX + speech bubbles for a cartoon story episode (Mode B)
- Designing a 60-second Shorts/Reels explainer with kinetic text popups

Skip examples:
- Creating static infographics or one-pagers
- Building print PDFs or sourcing images
- Designing character rigs without animation timing
- Writing the storyboard narrative script

## Core Principles & Non-Negotiable Rules

- **Mode A - Default** (`audio_mode = "sfx_only_text_popups"`): zero voiceover narration; rich royalty-free SFX cues (whoosh, pop, click, stamp, page_turn, typewriter, chime, alert_ping, success_ding) synchronized to crisp kinetic popup_text callouts <= 12 words with reading-speed hold timers calculated from word count: hold_ms = max(1600, words * 320 + 600).
- **Mode B - Optional** (`audio_mode = "voice_plus_sfx"`): character / narrator voiceover + SFX + optional comic speech bubbles / subtitles; used only for cartoon stories.
- **5 SFX families normalized to -16 LUFS**: Motion [soft_whoosh, fast_swoosh, camera_pan], Popup/Text [bubble_pop, card_snap, typewriter_tick, highlight_brush], Emphasis [chime_insight, stamp_lock, ding_correct], Conflict/Trap [low_thud, alert_ping, glitch_scratch], Transitions [page_turn, subtle_bed at -28 dB].
- **4 kinetic popup archetypes**: hook_banner, callout_pin_card, comic_speech_bubble, fact_stamp.
- **M4 decoupling**: Book Studio only exports read-only story_seed.json (schema_version: "story_seed.v1", repo-relative POSIX paths, sha256, license_verified: true, data-step layers, sfx_cue + popup_text hints). All video rendering / timeline editing lives in the separate M4 Cartoon/Video Studio repo.
- 16:9 (YouTube/Webapp) and 9:16 (Shorts/Reels) safe-zone framing enforced (title safe 90%, action safe 95%).
- Keyframe text-overlap and loudness QA required before handoff.
- SFX licensing: royalty-free only, CC0 or equivalent; sha256 and license_verified in manifest.
- Popup animation duration: 200-400ms enter, hold per formula, 150-300ms exit.
- Maximum concurrent popups: 2 (prevents cognitive overload).

## Step-by-Step Execution Workflow

1. Determine animation audio mode: Mode A (default, explainers/tech shorts) or Mode B (optional, cartoon stories).
2. Read story.json narrative arc; identify moments needing SFX cues and popup text callouts.
3. For Mode A: plan SFX cue for each transition; write popup_text <= 12 words; calculate hold timer from word count using hold_ms = max(1600, words * 320 + 600).
4. For Mode B: plan voiceover script + SFX + optional speech bubbles / subtitles; align bubble timing to dialogue.
5. Select SFX from 5-family catalog (-16 LUFS normalized) matching the moment type (Motion, Popup/Text, Emphasis, Conflict/Trap, Transitions).
6. Assign popup archetype (hook_banner, callout_pin_card, comic_speech_bubble, fact_stamp) to each text moment.
7. Set popup animation timing: enter 200-400ms (overshoot), hold per formula, exit 150-300ms (settle).
8. Build story_seed.json with schema_version "story_seed.v1", repo-relative POSIX paths, sha256 hashes, license_verified: true, data-step layers, sfx_cue + popup_text hints.
9. Verify story_seed.json is read-only export (no video editing logic inside Book Studio).
10. Confirm no video rendering or timeline editing code exists in Book Studio for this task.
11. Validate 16:9 and 9:16 safe-zone framing for all text and critical visual elements.
12. Run keyframe text-overlap check: no popup overlaps critical diagram content at any keyframe.
13. Run loudness QA: SFX peaks at -16 LUFS, subtle bed at -28 dB, no clipping (true peak < -1 dBTP).
14. Verify maximum 2 concurrent popups at any timestamp.
15. Hand off story_seed.json to M4 Cartoon/Video Studio repo for rendering.

## Concrete Anti-Patterns to Reject

- Voiceover narration in Mode A (sfx_only_text_popups).
- Popup text callouts longer than 12 words.
- Missing hold timers calculated from word count formula.
- Video rendering or timeline editing code inside Book Studio.
- story_seed.json missing sha256, license_verified, or repo-relative POSIX paths.
- Missing data-step layers in animation hints.
- SFX not normalized to -16 LUFS (or subtle bed not at -28 dB).
- Using SFX outside the 5-family catalog without justification.
- Popup archetype not matching the moment type (e.g., fact_stamp for a transition).
- Ignoring 16:9 / 9:16 safe-zone framing.
- Keyframe text overlapping critical content.
- Auto-signing or modifying story_seed.json after export (must remain read-only).
- More than 2 concurrent popups at any timestamp.
- Popup animation without overshoot/settle (Disney principles).
- Missing sha256 for SFX assets in manifest.

## Verification Checklist

- [ ] Audio mode explicitly declared (Mode A or Mode B)
- [ ] Mode A: zero voiceover narration; SFX cues present for all transitions
- [ ] Mode A: all popup_text <= 12 words
- [ ] Mode A: hold timers calculated from word count using hold_ms = max(1600, words * 320 + 600)
- [ ] SFX selected from 5-family catalog, normalized to -16 LUFS (subtle bed -28 dB)
- [ ] Popup archetype assigned correctly per moment
- [ ] story_seed.json: schema_version "story_seed.v1"
- [ ] story_seed.json: repo-relative POSIX paths only
- [ ] story_seed.json: sha256 and license_verified present
- [ ] story_seed.json: data-step layers and sfx_cue / popup_text hints
- [ ] No video rendering code in Book Studio
- [ ] 16:9 and 9:16 safe-zone framing validated (title safe 90%, action safe 95%)
- [ ] Keyframe text-overlap check passed
- [ ] Loudness QA passed (-16 LUFS peaks, -28 dB bed, no clipping, true peak < -1 dBTP)
- [ ] Maximum 2 concurrent popups verified
- [ ] Popup animation timing: enter 200-400ms, exit 150-300ms with overshoot/settle
- [ ] SFX manifest includes sha256 and license_verified for all cues
- [ ] Handoff target identified (M4 Cartoon/Video Studio repo)
- [ ] story_seed.json validated against JSON schema before handoff
