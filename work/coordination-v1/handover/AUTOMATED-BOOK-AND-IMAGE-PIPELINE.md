# Master Operational Protocol: Automated Book Creation & Image Generation Pipeline

**Authority:** Chief Architect & Akshat (Owner)  
**Date:** 2026-11-19  
**Status:** ACTIVE DIRECTIVE / OPERATIONAL STANDARD  
**Controlling Policies:** OWNER-WAIT-5X2-V1 | AGENTS.md | GSD-BAMD-SPECKIT  

---

## 1. Dual-Track Book Creation Architecture

To complete the entire History manuscript efficiently, the factory operates on two parallel, synchronized tracks:

### Track A: Structured Text and Vector Visuals (DeepAI Fleet + Chief)
1. **Scope:** Chapters H01 through H28.
2. **Components per Section:**
   - Free-form reader narrative (prerequisites, mechanisms, regional Central India/MP context, outcomes).
   - Self-contained, accessible Vector SVGs (maps, timelines, dynastic trees).
   - Structured comparison tables with screen-reader accessible captions.
   - Segregated MPPSC Exam Practice Companions (illustrative 3-marker, 5-marker, 11-marker models).
3. **Quality Standards:**
   - Strictly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`).
   - Strictly 0 hardcoded `.phase-*` robotic template classes.
   - Complete citation traceability to verified physical sources.

---

## 2. Track B: Automated Image Generation Pipeline

For raster textbook illustrations (e.g. portraits of regional leaders, historic assemblies, architectural monuments), we implement the 3-step automated pipeline:

### Step 1: Direct API Generation (Gemini Keys / Local Generator)
- Target: Approved image specifications in `work/backlog/image-pool/` (e.g. `IMG-H17-001.json`, `H20-IMG-01.json`).
- If valid API keys are available, direct local scripts invoke the Gemini Image Generation API to produce high-resolution, print-ready illustrations directly to target assets.

### Step 2: 20-Image Omni Flow Batch Catalogs (Prompt Fallback)
- For any image specifications remaining ungenerated, we bundle them into **20-image comprehensive prompt catalogs** (matching `prompts/omni-flow/MASTER-OMNI-FLOW-ULTRA-DETAILED-IMAGE-PROMPTS-1000LOC.md`).
- Each prompt must be self-contained:
  - Exact historical setting, clothing, architecture, and lighting.
  - Strict negative prompt (no modern gear, no text inside image, no gore).
  - Explicit aspect ratio (16:9 or 4:3) and print contrast specification.

### Step 3: Automated Flow AI Ingestion & Unzipping Worker (DeepAI Assistant)
- **DeepAI Automation Task:**
  1. DeepAI opens Flow AI, initiates a new project with the prompt, submits, and downloads the project zip archive.
  2. The downloaded archive is processed by `tools/unzip_and_organize_images.py`.
  3. The script extracts the archive, validates image dimensions, checks for zero dashes in metadata, and automatically moves the file to its canonical location (`history/assets/img/`, `polity/assets/img/`).
  4. DeepAI sends a structured coordination mail confirming the generated image path and SHA-256 hash.

---

## 3. Immediate Action Items

1. **DeepAI Aniket / Clone:**
   - Execute the 20-image prompt batch compilation for remaining Modern History chapters.
   - Follow the unzipping and cataloging pipeline using `tools/unzip_and_organize_images.py`.
2. **Auditor 3:**
   - Continue Story `US-02` audit and review generated images against prompt briefs before mounting.
3. **Kilo:**
   - Mount approved images and verify print layout.
