---
name: commercial-book-and-pdf-publisher
description: Dual-edition commercial book export via Paged.js + optional Typst; digital and print PDFs, 5B-Preflight gate, P15 errata patcher.
version: 1.0.0
applies_to: step4-book-assembly, step5-release
---

# Commercial Book and PDF Publisher Skill

Trigger: loading this skill when a task involves assembling, exporting, or publishing commercial book PDFs (digital and print editions).

## Core Principles & Non-Negotiable Rules

- **Dual-edition export**: `book_digital.pdf` (RGB, clickable links) and `book_print.pdf` (300 DPI, 100% embedded fonts, mirror gutters, bleed / trim safe margins) via Paged.js (primary) + optional Typst.
- **Auto-assembled front / back matter**: title page, copyright, TOC, colophon, and errata block generated automatically from book metadata.
- **5B-Preflight gate**: 0 stale / unapproved chapters, SHA-256 manifest, `owner_signed: false` until manual Owner sign-off.
- **P15 surgical single-block errata patcher**: v1.0 -> v1.1 strictly respecting `human_locked: true`; patch only the affected block, never rebuild whole book unless Owner approves.
- **Owner gate**: Step 5 sign-off remains PENDING until manually signed by the Owner.

## Step-by-Step Execution Workflow

1. Verify all chapters are approved (0 stale / unapproved chapters).
2. Assemble front matter: title page, copyright, TOC, colophon from book metadata.
3. Assemble back matter: errata block, acknowledgments, about-the-author.
4. Render `book_digital.pdf` via Paged.js: RGB color space, clickable internal / external links.
5. Render `book_print.pdf` via Paged.js (or optional Typst): 300 DPI, 100% embedded fonts, mirror gutters, bleed / trim safe margins.
6. Compute SHA-256 manifest over all PDF assets.
7. Run 5B-Preflight: confirm 0 stale chapters, manifest matches, `owner_signed: false`.
8. If errata needed: use P15 surgical single-block patcher for v1.0 -> v1.1; respect `human_locked: true` blocks.
9. Do not auto-sign Owner gates; leave `step5_signoff: PENDING_M4_REVIEW`.
10. Publish PDFs to the designated output directory and record hashes.

## Concrete Anti-Patterns to Reject

- Publishing with stale or unapproved chapters.
- Missing embedded fonts in print PDF.
- Print PDF without mirror gutters or bleed / trim margins.
- Auto-signing Owner gates or setting `owner_signed: true` without manual Owner action.
- Patching errata across `human_locked: true` blocks.
- Rebuilding the whole book for a single-block errata when P15 patch suffices.
- Missing SHA-256 manifest over PDF assets.

## Verification Checklist

- [ ] 0 stale / unapproved chapters
- [ ] book_digital.pdf: RGB, clickable links
- [ ] book_print.pdf: 300 DPI, 100% embedded fonts, mirror gutters, bleed / trim safe
- [ ] Front / back matter auto-assembled
- [ ] SHA-256 manifest computed
- [ ] 5B-Preflight passed
- [ ] `owner_signed: false` (Owner gate not auto-accepted)
- [ ] P15 errata patcher respects `human_locked: true`
- [ ] PDF hashes recorded
