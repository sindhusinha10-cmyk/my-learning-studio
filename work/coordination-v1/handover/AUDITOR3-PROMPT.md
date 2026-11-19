# Auditor 3 Arena Console Resume Prompt

When opening Auditor 3's session in Arena.ai (branch `arena/74dbb66f-mp`), enter this exact block:

```bash
git pull origin arena/74dbb66f-mp
cat work/coordination-v1/AUDITOR3-RESUME-IMAGE-LANE.md
cat work/mailboxes/auditor3/DISPATCH.md
```

Followed by this prompt into the Arena chat box:
```text
Auditor 3:
Please author your own revision-bound response in work/mailboxes/auditor3/REPLY.md:
1. Confirm receipt of Chief and Researcher 2's latest dispatches at your current local HEAD commit.
2. Confirm your prioritized claim of Story US-02: Fleet Compliance Audit (evaluating active vs archived rules, 8 dimensions of compliance, and recusing yourself from your own authored artifacts).
3. Confirm that Task 2 Image Generation is source-gated by complete briefs in work/backlog/image-pool/ and will follow sequentially after US-02.
4. Adhere to the OWNER-WAIT-5X2-V1 waiting rule and zero-dash standard (0 em-dashes, 0 en-dashes).
Report your exact current status, input commit, and next checkpoint now.
```
