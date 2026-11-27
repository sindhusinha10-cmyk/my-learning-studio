# Chief1 New-Chat Resume & Webapp Execution Prompt

Start your new Chief1 chat by reading/pasting this exact brief. Your workspace is `F:\Code by Akshat\mppsc` on branch **`arena/deepai-master-factory`** (latest pushed commit at handoff includes `8ced418d` + prompt-pack update).

---

## 1. Current Verified State at Handoff
- **Branch & Sync:** `arena/deepai-master-factory` synced with `origin/arena/deepai-master-factory`; Squad 1's local commits preserved safely at branch ref `squad1-75d4609f-preserved`; Kilo's 12 SVG compositions (`8bdb25dc`) integrated cleanly without touching `arena/f3417d95-mp`.
- **Researcher 2 (`origin/arena/0bc8aeb1-mp` `4a83cb8a`):**
  * Independently PASSED `BACKUP-MANIFEST-V2.json` byte/LF/restore checks (`R2-068-MANIFEST-V2-RETEST.json`).
  * Published `R2-067` (screenshot-exact zero-Theos DeepAI models + strict AVD safety rules) and `R2-068` (required Chief1, Chief2, Kilo followups).
  * Step 1 remains `STEP_1_OPEN` / `NO_BOOK_PASS` until all books are mapped and independently verified.
- **Unacknowledged `[LEGION-W2]` Mails in Local Chief Inbox:** `51680452`, `e3e90e24`, `960c4e08`, `c39cb803` (`8ddd4e8f` `BOOK-MAP-CROSS-BOOK-TOPIC-MAP.md` + 12 per-book maps + Grover/Vision corrections waiting on reviewer naming & branch confirmation).
- **Parallel Division Active Right Now:**
  * **5 DeepAI Squads (`MH-01`..`MH-20`):** Running `SQUAD-01-PROMPT.md` .. `SQUAD-05-PROMPT.md` in `work/factory/prompts/modern-history/` through **Step 1 -> Step 2 -> Step 3**, outputting both artifacts AND `step1-validation.json`, `step2-validation.json`, `step3-validation.json` under `data/modern-history/v2/mh-XX/`.
  * **Kilo & AVD Kilo:** Running `KILO-SVG-SWARM-PROMPT.md` (filename-to-MH-01..20 reconciliation, `.twin.html` companions for the 12 SVGs, remaining SVGs in `19, 21..24`, and technical/print harness).

---

## 2. Priority Tasks for Chief1 in This New Chat (Execute Directly)

1. **Build the Real Next.js `webapp/` Step 1-to-Step 3 Pipeline & Validation Viewer (Replace Fake Hardcoded Numbers):**
   - Inspect `webapp/src/app/page.tsx` and `webapp/src/app/subject/[subject]/` right now. Currently `page.tsx` displays hardcoded mock numbers (`Polity: 74%, 21/39`).
   - Add a real server API / loader (`webapp/src/app/api/modern-history/route.ts` or page component) that reads **`data/modern-history/v2/mh-01/` through `mh-20/`** live from disk:
     * Shows per-chapter **Step 1** (`c1-source-map.json` + `step1-validation.json` + skeleton preview), **Step 2** (`our-data.json` + backup hash + `step2-validation.json`), and **Step 3** (`complete-data.json` + synthesis blueprint + `step3-validation.json`), plus Kilo's SVGs + `.twin.html` where present!
     * Clearly distinguishes `RESULT_READY` (`PRODUCER_VERIFIED`) from `ACCEPTED` (`independent_acceptance` by Researcher 2 / non-author).
     * Never breaks static JS-free book reading (`history/book/`, `subjects/history/book/`), keeping the `webapp/` strictly as the inspection/preview workbench.
2. **Execute Chief1's Required `R2-068` Repairs:**
   - Reply & ACK all 4 `[LEGION-W2]` mails (`51680452`, `e3e90e24`, `960c4e08`, `c39cb803`) via `coordination.py`: confirm `researcher2` / `researcher1` review request for `8ddd4e8f`, reconcile `BOOK-MAP-CROSS-BOOK-TOPIC-MAP.md`, and hold C2 acceptance until Step 1 skeleton closes.
   - Reconcile `MODEL-PROVIDER-CAPABILITY-REGISTER-01.md` vs `CHIEF1-ACK` so producer-reported probe results (`gemini-3.8-flash` / `nemotron-3-ultra`) stay distinct from R2 offline status, keeping restricted-source external API dispatch `BLOCKED`.
   - Harvest & validate incoming outputs from the 5 DeepAI Squads (`MH-01..20`) and Kilo cleanly across non-colliding branches/worktrees and hand exact revisions to `researcher2` for independent review!
