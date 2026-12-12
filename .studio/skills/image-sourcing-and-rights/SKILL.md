---
name: image-sourcing-and-rights
description: Source and license images for book publication; real-first waterfall, AI-generated only as last resort, hard license rejection, mandatory AI disclosure.
version: 1.0.0
applies_to: step4-image-sourcing, step3-visual-content
---

# Image Sourcing and Rights Skill

Trigger: loading this skill when a task involves finding, licensing, embedding, or auditing images for book publication.

## Core Principles & Non-Negotiable Rules

- **Real-first media waterfall**: verified Wikimedia / public-domain / archival images first; `AI_GENERATED_IMAGINATION` only when no real visual exists or for stylized comic / concept art.
- **CRIT-COMM-LIC hard rejection**: CC-BY-NC, unknown licenses, and third-party copyrighted stock / publisher logos or watermarks are hard-rejected. NEVER crop, blur, or hide third-party logos / watermarks; replace or quarantine instead.
- **CRIT-MEDIA-DISC mandatory AI disclosure**: every `AI_GENERATED_IMAGINATION` must carry a non-removable AI disclosure caption.
- **Metadata invariants**: >= 300 DPI print raster check, repo-relative POSIX paths only, SHA-256 hash recorded, `license_verified: true` required before any image is committed.

## Step-by-Step Execution Workflow

1. Search verified Wikimedia Commons, public-domain archives, and institutional image repositories for the needed visual.
2. If no real visual exists and the context is stylized comic or concept art, flag `AI_GENERATED_IMAGINATION` as eligible.
3. Check license: reject CC-BY-NC, unknown, or third-party copyrighted stock / publisher logos / watermarks immediately.
4. For any third-party logo / watermark found in an image: do not crop or blur; replace the image or quarantine the file.
5. Verify DPI >= 300 for print raster targets; record the actual DPI.
6. Compute SHA-256 hash of the image file; store in metadata.
7. Store image under repo-relative POSIX path only (never absolute Windows paths, never `C:\tmp\`).
8. Add AI disclosure caption (non-removable) for any AI-generated image.
9. Set `license_verified: true` only after all checks pass; otherwise keep `false` and do not commit.
10. Log the sourcing decision in the task report.

## Concrete Anti-Patterns to Reject

- Using CC-BY-NC licensed images in a commercial book export.
- Cropping or blurring a third-party logo instead of replacing the image.
- Publishing an AI-generated image without its disclosure caption.
- Committing an image with `license_verified: true` but no SHA-256 or DPI record.
- Using absolute Windows paths (C:\...) for image references.
- Skipping the real-first waterfall and going straight to AI generation.

## Verification Checklist

- [ ] Real-first waterfall attempted before AI generation
- [ ] No CC-BY-NC, unknown, or copyrighted stock / publisher logos accepted
- [ ] No cropped or blurred third-party logos / watermarks
- [ ] AI disclosure caption present on every AI-generated image
- [ ] DPI >= 300 recorded for print rasters
- [ ] SHA-256 hash recorded for every image
- [ ] All paths are repo-relative POSIX
- [ ] `license_verified: true` set only after all checks pass
