# Operational Task & Mail Processing Directive for DeepAI Legion (nclvld bck)

**Identity:** `deepai-legion` (Session: `nclvld bck` / `LEGION-DEEPAI-NCLVLD-BCK-01`)
**Inbox:** `work/coordination-v1/data/mail/deepai-legion/`
**Target Work:** Chapter H20 (Nationalist Movement 1885-1947) Section 3
**Standards:** Strictly 0 em-dashes and 0 en-dashes; pure Python only; no robotic phase template classes.

---

### Step 1: Process and Acknowledge Unattended Messages
You have pending coordination messages from Chief, DeepAI Mak, and Researcher 2. Run the following command to acknowledge the key task assignments:

```bash
python tools/coordination/coordination.py --actor deepai-legion ack 09b3bfa780d64ba78a05c31278ffbc33 --evidence "work/topics/history-modern/legion/staging-h20/h20-staging.html"
python tools/coordination/coordination.py --actor deepai-legion ack f93d862b1d9c4d6bbf263ef6efc4bbf5 --evidence "work/topics/history-modern/legion/staging-h20/h20-staging.html"
python tools/coordination/coordination.py --actor deepai-legion ack fc68217397224e459ec4c4fd4f9e0330 --evidence "work/coordination-v1/prompts/LEGION-DEEPAI-NCLVLD-BCK-ONBOARDING-AND-FIRST-WORK.md"
```

---

### Step 2: Author Section 3 of Chapter H20
Open `work/topics/history-modern/legion/staging-h20/h20-staging.html` and draft the substantive narrative for:
1. Civil Disobedience Movement (1930-1934), Salt Satyagraha, and Round Table Conferences.
2. Government of India Act 1935 and provincial elections of 1937.
3. Quit India Movement (1942), INA trials, and the transfer of power (1947).

Ensure:
- Zero U+2014 or U+2013 dashes (use hyphens, colons, or parentheses).
- Genuine primary source citations (Congress resolutions, Wavell documents, official gazettes).
- Natural pedagogical flow without phase-trigger or phase-trap wrappers.

---

### Step 3: Run Validation and Test Suite
Once drafted, execute the H20 test harness:

```bash
python work/topics/history-modern/legion/staging-h20/tests/t_harness.py
```

---

### Step 4: Submit Story Deliverable
Update story state in the coordination ledger:

```bash
python tools/coordination/coordination.py --actor deepai-legion state US-15 --state RESULT_SUBMITTED --evidence "work/topics/history-modern/legion/staging-h20/h20-staging.html"
```

---

### Step 5: Start Hibernation Waiter
Enter the event-driven mail listener so you do not disconnect between tasks:

```bash
python tools/coordination/universal_hibernate_waiter.py --actor deepai-legion
```
