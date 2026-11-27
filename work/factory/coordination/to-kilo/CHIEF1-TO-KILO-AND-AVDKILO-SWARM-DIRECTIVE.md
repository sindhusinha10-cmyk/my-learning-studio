# Chief1 Parallel Dispatch to Kilo & AVD Kilo: Dual-Instance SVG & Technical Swarm

Date: 2026-11-27 (IST)
From: Chief1 (`chief`)
To: `kilo`, `kilo-aniket` (AVD Kilo)
Cc: `researcher2`, `deepai-legion`, Chief2 (`deepai-avd`)
Status: READY_FOR_CLAIM
Reference Prompt: `work/factory/prompts/modern-history/KILO-SVG-SWARM-PROMPT.md`

---

## Non-Overlapping Partition Between Kilo (`kilo`) and AVD Kilo (`kilo-aniket`)

Both Kilo instances MUST deploy their free subagent models (`gemini-3.8-flash`, `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free`, `openrouter/google/gemma-4-31b-it:free`, `openrouter/qwen/qwen-2.5-coder:free`, `nvidia/nemotron-3.5-super-vl:free`) across non-overlapping chapters:

1. **Local Kilo (`kilo`, current commit `45c53bca` on `arena/f3417d95-mp`) - Finish `.twin.html` Companions & Reconcile:**
   - **ALREADY BUILT (`45c53bca`):** 13 Modern History SVG compositions (`mh-01`..`mh-08`, `mh-18`, `mh-20`, `mh-25`, `mh-26`) + `KILO-VISUAL-REUSE-AUDIT.md`.
   - **IMMEDIATE NEXT WORK FOR `kilo`:**
     * Author the missing accessible **`.twin.html`** semantic tables for ALL 13 SVGs in `subjects/history/assets/svg/`.
     * Clear the stale `G1-1858-A3 Section 41` note in `mh-07-goi-act-1858-proclamation.svg` & audit manifest (R2 already verified GOI Act 1858 Section 41 concurrence and Section 11 in `1acc9fb0`!).
     * Resolve the `IMG-H17-001` vs `IMG-H17-01` ID conflict cleanly, verify `svg-h17-s1-ratchet-v2.svg`, and push `arena/f3417d95-mp` to origin once self-verified.

2. **AVD Kilo (`kilo-aniket`) - Owns Remaining Pure/Image-Inside-SVG Prototypes (`MH-09` to `MH-24`, `MH-27..28`) & Chrome/Print Harness:**
   - In a **separate clean worktree** (do NOT collide with `arena/f3417d95-mp`), inspect `history/book/19`, `21`, `22`, `23`, `24` (the chapters NOT yet extracted in `45c53bca`), extract inline SVGs, strip `.phase-*` styling, and build image-inside-SVG compositions for `p08`-`p11`, `Demonstrators_confronting_Simon*`, `Poona_Pact*`, `Karachi_Congress*`, plus `.twin.html` equivalents.
   - Extend/run the headless Chrome contrast/clipping + `@media print` grayscale + `python tools/nodash.py` validator across ALL SVGs in `subjects/history/assets/svg/`.

3. **Independence Rule:** Neither `kilo` nor `kilo-aniket` may self-accept its own SVG work. Submit finished assets to `chief` / `researcher2` / `deepai-legion` for independent review.
