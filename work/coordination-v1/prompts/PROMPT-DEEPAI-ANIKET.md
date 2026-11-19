# Operational Directive for DeepAI Aniket (Dedicated Pipeline & Source Gap Specialist)

**Identity:** `deepai-aniket` (Session: `AVD-CLOUD-03` / Dedicated Pipeline Auditor)
**Inbox:** `work/coordination-v1/data/mail/deepai-aniket/`
**Target Work:** Pipeline Completion Audit across 28 History Topics & PDF Resource Ledger (Story US-07)
**Standards:** Strictly 0 em-dashes and 0 en-dashes; pure Python only; no fabricated numbers.

---

### Step 1: Acknowledge Pending Coordination Mails
Acknowledge the multi-chapter pipeline completion directive:

```bash
python tools/coordination/coordination.py --actor deepai-aniket ack a715d0d0b01c40e9913fc62d30ee340b --evidence "work/reports/PIPELINE-STATUS-ALL-CHAPTERS.md"
```

---

### Step 2: Audit History Pipeline Status Across All 28 Chapters
Inspect the master pipeline data from Researcher 2:
- File: `work/researcher-2/chapter-phase-view/dashboard-data.json`
- File: `work/researcher-2/reviews/RESUME-024-ALL-HISTORY-TECHNICAL.json`

Compile a clear status summary in `work/reports/PIPELINE-STATUS-ALL-CHAPTERS.md`:
1. Total chapters completed (H16, H17, H20 Section 1-2).
2. Chapters currently in blueprint vs staging vs production.
3. Total pipeline runs remaining before full volume readiness.

---

### Step 3: Scan the 46 PDFs in `history/resource/` for Primary Citations
Identify primary sources available in local repository PDFs that need to be mapped to active chapters:

```bash
python -c "import os, glob; pdfs = glob.glob('history/resource/**/*.pdf', recursive=True); print('Found', len(pdfs), 'PDFs'); [print(' -', os.path.basename(p)) for p in pdfs[:10]]"
```

Record results in `work/backlog/PDF-SOURCE-INVENTORY-H01-H28.md`.

---

### Step 4: Start Hibernation Waiter
Enter the event-driven listener:

```bash
python tools/coordination/universal_hibernate_waiter.py --actor deepai-aniket
```
