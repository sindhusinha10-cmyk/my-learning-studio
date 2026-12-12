---
name: storytelling-mastercraft
description: Build narrative-driven book chapters from story.json narrative arc, not raw TOC trees; enforce teaching standard Freedom in Form, Rigor in Outcomes.
version: 1.0.0
applies_to: book-authoring, step3-quality-gate
---

# Storytelling Mastercraft Skill

Trigger: loading this skill when a task involves writing, editing, or reviewing book chapter narrative content, story arcs, or teaching-quality gates.

## Core Principles & Non-Negotiable Rules

- **Freedom in Form, Rigor in Outcomes** (TEACHING-STANDARD-02.md): form follows evidence and learner goals, chapter by chapter. Do not impose fixed headings, exam-trap boxes, visual quotas, or rigid sentence limits. The eight-beat pattern is an available pattern, not a mandate.
- **Ban cookie-cutter templates**: `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap` are prohibited in any created or edited file, including renamed classes, headings, colors, or hidden generator templates.
- **Start from story.json narrative arc** before any raw TOC tree. Never build skeleton-first without a narrative arc.
- **AC-STORY-06 claim-lineage/quote grounding**: every factual claim must cite its source quote and chain back to a verified book or syllabus line.
- **3C / 4C verbatim-copy copyright guard**: no verbatim copying of copyrighted text beyond fair-use limits; paraphrase with attribution.
- **P11 cross-chapter / cross-subject consistency**: a fact stated in Chapter 3 must match the same fact in Chapter 7 and in any related subject.
- **Shared series/<series_slug>/ continuity**: world_bible.md, characters/, visual_style_sheet.yaml must exist for any multi-chapter series; link technical comic series (e.g. ancient-india-modern-tech) to shared_inputs/code_repos/.

## Step-by-Step Execution Workflow

1. Locate or create `story.json` defining the narrative arc: hook, conflict, evidence, resolution, learner transfer goal.
2. Read `shared_inputs/code_repos/` and `series/<series_slug>/world_bible.md` for continuity constraints.
3. Draft chapter outline from story.json beats only; skip `.phase-*` templates entirely.
4. Write prose with claim-lineage grounding: every factual claim followed by its source quote in brackets.
5. Run P11 consistency check against all previously written chapters and related subjects.
6. Run 3C/4C verbatim-copy check; flag any copy beyond fair-use limits.
7. Self-review against Freedom-in-Form: no rigid headings, no exam-trap boxes, no visual quotas imposed.
8. Produce verification checklist (see below) and attach to task report.

## Concrete Anti-Patterns to Reject

- Using `.phase-trigger` / `.phase-mech` / `.phase-mechanism` / `.phase-outcome` / `.phase-trap` as heading or class names.
- Enforcing exactly eight beats per chapter regardless of topic fit.
- Building TOC tree before story.json exists.
- Dropping factual claims without source quotes.
- Inconsistent terminology across chapters on the same subject.
- Ignoring world_bible.md or visual_style_sheet.yaml for series work.

## Verification Checklist

- [ ] story.json narrative arc exists and was read first
- [ ] No `.phase-*` tokens anywhere in created/edited files
- [ ] Every factual claim has a source quote (AC-STORY-06)
- [ ] 3C/4C verbatim-copy check passed (zero violations)
- [ ] P11 cross-chapter consistency verified against related subjects
- [ ] series/<series_slug>/world_bible.md and visual_style_sheet.yaml referenced
- [ ] Freedom-in-Form self-review: no rigid quotas imposed
