# Skill Index - Consolidated `.studio/skills/`

## Mandatory UI Visual Gate

Before any agent marks frontend/UI work as Done:
1. Load `ui-ux-pro-max` and inspect headless Playwright screenshots of every changed screen.
2. Verify WCAG AA contrast, keyboard navigation, and `prefers-reduced-motion` fallback on all interactive elements.
3. Confirm zero U+2013/U+2014 dashes in all UI copy and zero SVG text below 12px.

---

## UI / UX & Visual Craft

| Name | Path | Source | 1-line When to Load |
|------|------|--------|---------------------|
| ui-ux-pro-max | `.studio/skills/ui-ux-pro-max/SKILL.md` | `~/.claude/skills/ui-ux-pro-max/` | UI structure, visual design, interaction, or UX quality control |
| ui-styling | `.studio/skills/ui-styling/SKILL.md` | `~/.claude/skills/ui-styling/` | Beautiful accessible UIs with shadcn/ui + Tailwind |
| ui-matte-design-and-motion | `.studio/skills/ui-matte-design-and-motion/SKILL.md` | `~/.kilocode/skills/ui-matte-design-and-motion/` | Book Studio Warm Matte Editorial Desk frontend |
| frontend-design | `.studio/skills/frontend-design/SKILL.md` | `github.com/anthropics/skills` | Distinctive intentional visual design for web UIs |
| svg-visual-and-map-composer | `.studio/skills/visual-svg-composer.md` | `.studio/skills/` | Clean SVG diagrams with 12px font floor |
| svg-diagrams-timelines-and-flowcharts | `.studio/skills/svg-diagrams-timelines-and-flowcharts/SKILL.md` | `~/.claude/skills/svg-diagrams-timelines-and-flowcharts/` | Deterministic SVG diagrams, timelines, flowcharts |
| svg-maps-and-geospatial-storytelling | `.studio/skills/svg-maps-and-geospatial-storytelling/SKILL.md` | `~/.claude/skills/svg-maps-and-geospatial-storytelling/` | 2-layer editable SVG maps from TopoJSON/GeoJSON |
| comics-and-visual-storytelling | `.studio/skills/comics-and-visual-storytelling/SKILL.md` | `~/.claude/skills/comics-and-visual-storytelling/` | Comics and visual stories in SVG/image modes |
| image-sourcing-and-rights | `.studio/skills/image-sourcing-and-rights/SKILL.md` | `~/.claude/skills/image-sourcing-and-rights/` | Source and license images for book publication |
| image-sourcing-rights-and-print-pdf | `.studio/skills/image-sourcing-rights-and-print-pdf/SKILL.md` | `~/.claude/skills/image-sourcing-rights-and-print-pdf/` | Source images and export dual PDF editions |
| webapp-engineering | `.studio/skills/webapp-engineering.md` | `.studio/skills/` | Frontend engineering for Studio UI |

---

## Superpowers & Workflow Discipline

| Name | Path | Source | 1-line When to Load |
|------|------|--------|---------------------|
| dispatching-parallel-agents | `.studio/skills/dispatching-parallel-agents/SKILL.md` | `~/.claude/skills/dispatching-parallel-agents/` | Dispatch one agent per independent problem domain |
| subagent-driven-development | `.studio/skills/subagent-driven-development/SKILL.md` | `~/.claude/skills/subagent-driven-development/` | Fresh subagent per task + task review + final review |
| executing-plans | `.studio/skills/executing-plans/SKILL.md` | `~/.claude/skills/executing-plans/` | Execute plan task-by-task inline |
| finishing-a-development-branch | `.studio/skills/finishing-a-development-branch/SKILL.md` | `~/.claude/skills/finishing-a-development-branch/` | Verify tests → detect env → present options → execute |
| writing-plans | `.studio/skills/writing-plans/SKILL.md` | `~/.claude/skills/writing-plans/` | Write implementation plans before touching code |
| writing-skills | `.studio/skills/writing-skills/SKILL.md` | `~/.claude/skills/writing-skills/` | TDD applied to process documentation |
| verification-before-completion | `.studio/skills/verification-before-completion/SKILL.md` | `~/.claude/skills/verification-before-completion/` | Evidence before completion claims |
| multi-agent-handoff-hygiene | `.studio/skills/multi-agent-handoff-hygiene.md` | `.studio/skills/` | Clean handoff between parallel agents |
| owner-work-inbox-execution | `.studio/skills/owner-work-inbox-execution.md` | `.studio/skills/` | Owner inbox execution |
| multi-agent-git-and-release-ops | `.studio/skills/multi-agent-git-and-release-ops/SKILL.md` | `~/.claude/skills/multi-agent-git-and-release-ops/` | Parallel agent git coordination and release ops |

---

## Backend & Pipeline Engineering

| Name | Path | Source | 1-line When to Load |
|------|------|--------|---------------------|
| book-studio-webapp-craft | `.studio/skills/book-studio-webapp-craft/SKILL.md` | `~/.claude/skills/book-studio-webapp-craft/` | Book Studio webapp: UI/UX, React, Vite, SQLite/Neon DB |
| step0-ingest-ocr-quarantine | `.studio/skills/step0-ingest-ocr-quarantine.md` | `.studio/skills/` | Step 0 forensic intake with poisoning guards |
| corpus-intake-and-poison-guards | `.studio/skills/corpus-intake-and-poison-guards/SKILL.md` | `~/.claude/skills/corpus-intake-and-poison-guards/` | Step 0 forensic intake with 4 hard guards |
| mcp-builder | `.studio/skills/mcp-builder/SKILL.md` | `github.com/anthropics/skills` | Build MCP servers for LLM-tool integration |
| webapp-testing | `.studio/skills/webapp-testing/SKILL.md` | `github.com/anthropics/skills` | Playwright web application testing |
| pdf-processing | `.studio/skills/pdf-processing/SKILL.md` | `github.com/seb1n/awesome-ai-agent-skills` | Inspect, extract, OCR, create, and verify PDF documents |

---

## Book Craft, Pedagogy & SVG

| Name | Path | Source | 1-line When to Load |
|------|------|--------|---------------------|
| commercial-book-and-pdf-publisher | `.studio/skills/commercial-book-and-pdf-publisher/SKILL.md` | `~/.claude/skills/commercial-book-and-pdf-publisher/` | Dual-edition commercial book export via Paged.js |
| storytelling-mastercraft | `.studio/skills/storytelling-mastercraft/SKILL.md` | `~/.claude/skills/storytelling-mastercraft/` | Narrative-driven book chapters from story.json |
| step3-book-craft | `.studio/skills/step3-book-craft.md` | `.studio/skills/` | Write book prose chapters |
| step4-print-editorial-assembly | `.studio/skills/step4-print-editorial-assembly.md` | `.studio/skills/` | Print editorial assembly |
| step5-release-provenance | `.studio/skills/step5-release-provenance.md` | `.studio/skills/` | Release provenance |

---

## QA, Testing & Visual Self-Audit

| Name | Path | Source | 1-line When to Load |
|------|------|--------|---------------------|
| qa-and-judging | `.studio/skills/qa-and-judging.md` | `.studio/skills/` | Quality checks and rubric-based judging |
| independent-qa-and-judge-calibration | `.studio/skills/independent-qa-and-judge-calibration/SKILL.md` | `~/.claude/skills/independent-qa-and-judge-calibration/` | TDD/review rigor + Playwright webapp testing |
| test-driven-development | `.studio/skills/test-driven-development/SKILL.md` | `~/.claude/skills/test-driven-development/` | Write test first, watch it fail, write code |
| code-review | `.studio/skills/code-review/SKILL.md` | `github.com/seb1n/awesome-ai-agent-skills` | Structured code review across quality dimensions |
| debugging | `.studio/skills/debugging/SKILL.md` | `github.com/seb1n/awesome-ai-agent-skills` | Systematic bug diagnosis and resolution |
| refactoring | `.studio/skills/refactoring/SKILL.md` | `github.com/seb1n/awesome-ai-agent-skills` | Restructure code without changing behavior |
| testing | `.studio/skills/testing/SKILL.md` | `github.com/seb1n/awesome-ai-agent-skills` | Generate, execute, and analyze tests |
| step2-claims-evidence | `.studio/skills/step2-claims-evidence.md` | `.studio/skills/` | Claims evidence |
| step1-toc-coverage | `.studio/skills/step1-toc-coverage.md` | `.studio/skills/` | TOC coverage |
| step2-5-pilot-calibration | `.studio/skills/step2-5-pilot-calibration.md` | `.studio/skills/` | Pilot calibration |
| verification-before-completion | `.studio/skills/verification-before-completion/SKILL.md` | `~/.claude/skills/verification-before-completion/` | Evidence before completion claims |
