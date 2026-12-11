# Skill: book-craft (.studio/skills/book-craft.md)

Maintained for all Universal Book Studio coding agents (Kilo, Aniket, Qoder, Researcher 2, and background workers).

## Purpose
Guide documentary-grade book authoring across Competitive Exams (MPPSC, UPSC, State PCS), Technical Books, General Non-Fiction, and Current Affairs under `TEACHING-STANDARD-02.md`. Produce bookstore-ready Digital and Print PDFs plus a read-only `story_seed.json` handoff for the separate Cartoon/Video Studio Webapp.

## Core Doctrine: Freedom in Form, Rigor in Outcomes (`TEACHING-STANDARD-02.md`)
- Every chapter and topic starts from a validated `TopicGoalCharter` (`.studio/pedagogy/topic_goal_charter.schema.json`).
- **Never enforce rigid beat or visual quotas.** Composable Style Packs and visuals exist solely to serve the Topic Goal Charter and cognitive transfer.
- **Documentary storytelling first:** open with a real, source-grounded turning point, dilemma, or misconception; build causal chains clearly; close with crisp exam-transfer and retention anchors.
- **Zero banned templates:** never emit legacy `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, or `.phase-trap` HTML classes or mechanical template scaffolds.
- **Zero invented facts:** never fabricate historical quotes, speeches, private motives, dates, or statistics. Modern History must remain `>= 99%` verified primary/secondary fact. Any fictional teaching scenario in Economy, Polity, or Technical subjects must carry an explicit teaching-frame badge.
- **Zero forbidden punctuation:** `0` `U+2013` (en-dash) and `0` `U+2014` (em-dash). Use plain ASCII `-` only.

## The 7 Composable Style Packs (`.studio/pedagogy/styles/`)
Select and compose Style Packs per topic based on the `TopicGoalCharter` learning objective rather than forcing one uniform template:
1. `history_connect_alif_laila.yaml` - Interwoven documentary storytelling for multi-thread historical cause-and-effect chains and turning points.
2. `bookstawa_micro_frame.yaml` - Crisp, high-retention micro-frames for rapid revision, timelines, constitutional articles, and exam recall.
3. `veritasium_misconception_first.yaml` - Confront a common student misconception first, test why it fails, then reveal the underlying mechanism.
4. `vox_spatial_map.yaml` - Geography-first visual narrative combining 2-Layer TopoJSON maps with spatial causal annotations.
5. `courtroom_socratic_dialogue.yaml` - Structured multi-perspective inquiry for constitutional law, ethics, policy debates, and judicial reasoning.
6. `technical_postmortem.yaml` - Systems-engineering breakdown (incident, root cause, architecture trade-off, invariant, fix) for technical and programming books.
7. `comic_storyboard.yaml` - 4 to 6 panel graphic-novel teaching sequences (text-free art + SVG vector overlays) governed by `COMIC-TRUTH-01` through `COMIC-TRUTH-05`.

## 100% Fact-Grounded Exam SVGs
- Every Exam SVG (timeline, constitutional hierarchy, economic flow, treaty comparison, spatial map, architecture diagram) must trace 100% of dates, names, figures, and causal links to inspected chapter sources (`our_data.json` per `<slug>`).
- Never invent filler numbers, decorative percentages, or unverified arrows to make a diagram look full.
- All text inside SVGs must meet the legibility floor (`>= 12px` / `9pt` at `96 DPI`) and survive monochrome print.
- Pair every SVG with a semantic text equivalent so screen readers and print proofers can verify every claim.

## Per-`<slug>` Isolation & Human-Edit Protection
- Write all book artifacts strictly under `work/<slug>/...` (never legacy global `runtime/step2/subject/our_data.json` or `runtime/step3/chapters/`).
- Respect `human_locked: true` on any Owner-edited section or beat; never overwrite locked blocks.
- Keep `step0_accept`, `step1_accept_toc`, `pilot_calibration` (Step 2.5), and `step5_signoff` in `PENDING_M4_REVIEW` until explicitly signed by the Owner (`auto_signed: false`).

## Read-Only `story_seed.json` Export
- After Step 4/5 verification, emit a clean, read-only `work/<slug>/exports/story_seed.json` summarizing verified characters, settings, chronological beats, visual cues, and source citations for downstream Cartoon/Video Studio consumption without mutating book state.
