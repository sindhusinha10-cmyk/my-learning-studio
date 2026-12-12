---
name: image-sourcing-rights-and-print-pdf
description: Source and license images safely, then export dual digital and print book PDFs with proper pagination and preflight.
version: 1.0.0
cluster: C
triggers: image sourcing, licensing, AI disclosure, PDF export, print layout, front matter, preflight
applies_to: step4-image-sourcing, step4-book-assembly, step5-release
---

# Image Sourcing Rights and Print PDF Skill

Trigger: loading this skill when a task involves finding, licensing, or embedding images, or when building book PDFs (digital and print). Skip for pure text, diagram-only work, or animation tasks.

Load examples:
- Sourcing a historical photograph for a chapter and verifying its public domain status
- Building the final `book_digital.pdf` and `book_print.pdf` with front/back matter
- Adding an AI-generated diagram with mandatory disclosure caption
- Quarantining an image found with a publisher watermark

Skip examples:
- Writing chapter narrative or fact extraction
- Creating SVG diagrams from scratch (use visual-svg-composer skill)
- Designing character rigs or animation choreography
- Building exam companion infographics

## Core Principles & Non-Negotiable Rules

Image sourcing:
- **Real-first waterfall**: verified Wikimedia / public domain / archival first; `AI_GENERATED_IMAGINATION` only when no real visual exists, and disclosed.
- **CRIT-COMM-LIC**: hard-reject CC-BY-NC, unknown licenses, and third-party copyrighted stock / publisher logos / watermarks. NEVER crop, blur, or hide a third-party logo; replace the image or quarantine it.
- **Researcher 2 Media & SVG Policy**: optional SVG callout overlays (pins, arrows, labels) only when they add teaching value; never force a plain raster into an SVG wrapper.
- **CRIT-MEDIA-DISC**: mandatory non-removable AI disclosure caption on every AI-generated image.
- **Metadata**: >= 300 DPI print raster check, repo-relative POSIX paths, SHA-256 hash, `license_verified: true`.
- **Accepted licenses**: CC0, CC-BY, CC-BY-SA, public domain, institutional open access.
- **Image formats**: TIFF or PNG for print raster; SVG for diagrams; WebP for digital only.

Print PDF:
- **Dual build**: `book_digital.pdf` (RGB, clickable links) and `book_print.pdf` (300 DPI, 100% embedded fonts, mirror gutters, bleed/trim safe margins) via Paged.js (primary) + optional Typst.
- **Auto-assembled front/back matter** (title page, copyright, dedication, TOC, acknowledgments, index).
- **Print pagination**: widow/orphan control (max 1 line), mirror gutters (inner >= 24mm, outer >= 18mm).
- **5B-Preflight**: 0 stale/unapproved chapters, SHA-256 manifest, `owner_signed: false` until the Owner signs.
- **Font embedding**: subset only used glyphs; Noto Serif for body, Noto Sans for UI.
- **Color profile**: sRGB for digital; CMYK-safe preview (FOGRA39) for print.
- **Page size**: A4 (210x297mm) or Letter (8.5x11in) with 3mm bleed on print.

## Step-by-Step Execution Workflow

1. Search verified open sources (Wikimedia Commons, Library of Congress, National Archives) for the needed image.
2. Check license; reject CC-BY-NC, unknown, or copyrighted stock/logos immediately.
3. For a logo/watermark found in an image: replace the image or quarantine it; never crop or blur.
4. Verify >= 300 DPI for print raster; compute SHA-256; store at a repo-relative POSIX path; set `license_verified: true`.
5. Add the AI disclosure caption if AI-generated: "AI-generated illustration (imagination), not a historical photograph."
6. For teaching-value images: add optional SVG callout overlays (pins, arrows, labels) as separate layer.
7. Assemble front matter (title, copyright, dedication, TOC) and back matter (acknowledgments, notes, index).
8. Render `book_digital.pdf`: RGB color, clickable internal/external links, no bleed needed.
9. Render `book_print.pdf`: 300 DPI, 100% embedded fonts (subset), mirror gutters, 3mm bleed, trim marks.
10. Fix widows/orphans: adjust tracking, hyphenation, or page breaks; max 1 stray line.
11. Run 5B-Preflight: verify 0 unapproved chapters, generate SHA-256 manifest, confirm `owner_signed: false`.
12. Package both PDFs with manifest and source image metadata for audit trail.
13. Validate CMYK-safe preview for `book_print.pdf` (no out-of-gamut colors).
14. Verify all internal links resolve in `book_digital.pdf`; external links marked with icon.

## Concrete Anti-Patterns to Reject

- Using CC-BY-NC or unknown-license images.
- Cropping or blurring a third-party logo or watermark.
- AI-generated image without mandatory disclosure caption.
- `license_verified: true` without DPI check, SHA-256, or POSIX path record.
- Absolute Windows paths for images (must use repo-relative POSIX).
- Plain raster wrapped inside an SVG wrapper with no callout value.
- Missing embedded fonts or mirror gutters in `book_print.pdf`.
- Auto-signing the Owner gate (`owner_signed` must remain false until manual sign-off).
- Skipping widow/orphan control in print layout.
- Using RGB images in `book_print.pdf` without CMYK-safe preview.
- Embedding fonts without subsetting (bloats PDF unnecessarily).
- Front matter missing copyright page or ISBN block.
- TOC not auto-generated from chapter headings.
- Index entries not verified against final pagination.

## Verification Checklist

- [ ] Real-first sourcing attempted and documented
- [ ] No CC-BY-NC / unknown / copyrighted stock accepted
- [ ] No cropped or blurred third-party logos
- [ ] AI disclosure caption present on every AI-generated image
- [ ] >= 300 DPI, SHA-256, POSIX path, `license_verified: true` for all images
- [ ] Front/back matter assembled and paginated
- [ ] `book_digital.pdf`: RGB, clickable links, no bleed
- [ ] `book_print.pdf`: 300 DPI, embedded subset fonts, mirror gutters, 3mm bleed, trim marks
- [ ] Widow/orphan control done (max 1 stray line)
- [ ] 5B-Preflight passed, `owner_signed: false`
- [ ] SHA-256 manifest generated for all assets
- [ ] Optional SVG callouts only where they add teaching value
- [ ] CMYK-safe preview validated for print PDF
- [ ] All internal links resolve in digital PDF
- [ ] Font subsetting verified (file size reasonable)
- [ ] TOC auto-generated and accurate
- [ ] Copyright page and ISBN block present
- [ ] Page numbers match TOC and index
- [ ] Bleed area free of critical content on print PDF
- [ ] Metadata embedded (title, author, ISBN, keywords) in both PDFs
