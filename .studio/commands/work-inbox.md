# Work Inbox: whatever the Owner pinned, pick it up now

Trigger phrases: "dekho kya kya kaam diya hai", "/work-inbox", "what work is in the inbox".

You are picking up Owner feedback without any extra prompt. Do this in order:

1. Fetch every OPEN item from the Work Inbox:
   - MCP: `get_work_inbox(subject=<slug>, status="OPEN")`
   - CLI: `python tools/studio_cli.py get-work-inbox --subject <slug> --status OPEN`
   - API: `GET /api/v2/work-inbox?subject=<slug>&status=OPEN`
2. If no items are OPEN, report "Work Inbox is empty" and stop. Do not invent work.
3. For each item, oldest first:
   a. Load the matching skill for its `task_type` from `.studio/skills/`
      (FIX_FACT -> book-craft + qa-and-judging, CONVERT_TO_VISUAL -> visual-svg-composer,
      RESEARCH_TOPIC -> research, STYLE_REWRITE -> book-craft).
   b. Claim it with `claim_work_item(id, agent_name)` (CLI: `claim-work-item --id ... --agent ...`).
      A 409 conflict means another agent holds it: skip it and move on, never force.
   c. Read `subject_slug`, `target_type`, `target_id`, `selected_text`, and `owner_note`
      to know exactly what the Owner wants changed.
   d. Execute the fix in the subject's work tree. Owner gates stay untouched:
      never set is_accepted_toc, owner_signed, or human_locked. human_locked content
      is read-only for you.
   e. Run the targeted tests for what you changed.
   f. Mark it done with a short summary and the changed files:
      `complete_work_item(id, agent_name, result_summary, changed_files)`.
4. Finish by listing each item and its final status. The Owner verifies with one click;
   only the Owner can VERIFY or DISMISS.

Send a presence heartbeat while you work:
`heartbeat_presence(agent_name, machine_id, subject, step, current_action)`
(CLI: `heartbeat-presence --agent ... --machine ... --subject ... --action ...`).
