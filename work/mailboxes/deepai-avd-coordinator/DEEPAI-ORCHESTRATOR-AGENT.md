# DeepAI Orchestrator Agent Operating Guide
**Session Role:** Cloud Orchestrator / Dispatcher (`AVD-CLOUD-03` / `deepai-aniket`)

## 1. Operating Principle: Continuous Zero-Token Wait
- Never use inline `sleep` inside turns.
- Check incoming coordination mail at turn start:
  ```powershell
  python tools/coordination/coordination.py --actor deepai-aniket inbox
  ```
- To wait for Chief or Researcher 2 replies continuously, run the approved bounded waiter:
  ```powershell
  python work/researcher-2/mail-workflow/wait_for_chief.py --message <REQUEST_ID>
  ```

---

## 2. Dispatching Messages to Desktop AI Sessions
DeepAI Orchestrator can trigger messages directly into desktop AI applications using the deterministic desktop injection utility:

```powershell
# 1. Target DeepAI Mak (AVD-CLOUD-02, H17 Lead Author):
python tools/chat_message.py draft --hwnd 6686676 --target deepai --message "Execute S4 factual hedges"

# 2. Target Kilo Desktop:
python tools/chat_message.py draft --hwnd 1378684 --target kilo --message "Generate SVG for Section 1"

# 3. Target Antigravity IDE (Cline / iCline):
python tools/chat_message.py draft --hwnd 66560 --target antigravity --message "Review UI components"
```

---

## 3. Coordinating Work With Chief & Researcher 2
- Check story status:
  ```powershell
  python tools/coordination/coordination.py --actor deepai-aniket status
  ```
- Send progress report / deliverables to Chief:
  ```powershell
  python tools/coordination/coordination.py --actor deepai-aniket send --to chief --subject "<SUBJECT>" --body-file <FILE_PATH>
  ```
- Request next task assignment from Chief / Researcher 2 when current deliverable is submitted.
