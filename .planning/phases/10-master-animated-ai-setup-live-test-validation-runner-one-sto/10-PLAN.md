# Phase 10: Master Animated AI Setup, Test/Validation Runner, Master IDE Prompt & Explanation Scorer -- GSD Wave Plan

Target branch: `arena/deepai-master-factory`.
Disjoint ownership so **DeepAI** and **Kilo** implement in parallel using GSD + SpecKit without conflicts.

## Wave Map

| Wave | Owner | Owned Files | Scope |
|---|---|---|---|
| **1A (Backend)** | **Kilo** | `mppsc new nov/step0/server.py`, `free_model_router.py`, `mppsc new nov/step3/explanation_scorer.py`, `tests/` | `GET /api/ai/status`, `POST /api/vault/init`, `POST /api/ai/config`, `POST /api/tests/run`, `POST /api/ide/master-prompt`, `POST /api/score/explanation` |
| **1B (Prompts)** | **Kilo** | `mppsc new nov/prompts/master-ide-step0-to-step5-prompt.md`, `explanation-quality-scorer-prompt.md` | Resume-aware Step 0->5 IDE prompt + length-independent Explanation/SVG/Image scorer prompt |
| **2A (Frontend)** | **DeepAI** | `mppsc new nov/step0/index.html` | Top-bar `AI Setup` pill + 4-stage animated discovery/selection/validation UI + `Tests & Health` live runner + `One-Stop IDE Prompt` button + `Explanation + SVG/Image Scorer` view |
| **3 (Verify)** | **Both** | `pytest`, `py_compile`, `node --check`, `tools/nodash.py` | Full pass + live smoke check on `127.0.0.1:8089` |

## Acceptance Checks
- [ ] `pytest` passes all Phase 10 backend & scorer tests
- [ ] `node --check` passes extracted inline JS
- [ ] `tools/nodash.py` exits `0` on all modified/created files
- [ ] Zero plaintext secrets or personal answers in Git
