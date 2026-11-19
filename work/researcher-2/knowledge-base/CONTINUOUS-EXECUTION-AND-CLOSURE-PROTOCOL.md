# Continuous execution, repair and closure protocol

## What is needed now

The four role sessions need the send-now prompts and committed inputs. The source preparation is already delivered at `821d7542ff0e1ae9460553bbadeca6a51d9945d5`. This continuation package adds portable intake and explicit execution/return rules. It does not claim that the agents have received messages, acknowledged tasks or run work.

A fresh published-ref check is saved in `evidence/AGENT-RETURN-OBSERVATION.json`. Absence of published files does not prove inactivity in unpushed or private sessions. No live subagent-dispatch tool is available in this session, so the owner must send each prompt to its corresponding session or use an actual authorized scheduler. File preparation alone cannot start those sessions.

## Execute work, not another planning loop

An agent receiving its prompt should identify its actual branch, inspect local changes and check its namespace before intake. It must preserve existing work and stop only the conflicting writes, not delete or reset a checkout.

Perform the next ready action, inspect its result, repair a demonstrated defect, rerun the affected check and preserve evidence. Continue with the next ready task in the assigned scope. Do not replace actual execution with an additional architecture proposal.

The existing source queue is an initial scope, not proof that the library has no other useful files. Triage all 237 inventory paths; reconcile changed/new files; explicitly admit, retain as leads, defer or exclude them. If scope expands, version the worklist rather than silently add an unbounded research universe.

Work through bounded batches so that useful results can be reviewed while other sources are still being processed. Batch size is an operational capacity choice, never a word-count or asset quota for teaching.

## The continue-or-block decision

- If the source and tools are ready, perform the extraction, review, consolidation or test.
- If a noncritical detail is missing, mark the dependent field and continue other pages or topics.
- If decisive source text is unreadable, preserve a partial state, try a permitted alternate extraction or inspect the page image, and identify the exact dependent claim.
- If an encrypted source requires credentials, do not bypass it or search for secrets. Record the blocked source and seek a lawful accessible edition if authorized; another edition is not silently the same source.
- If a format is unsupported, implement or use a safe format-specific reader in the agent's namespace, preserving native anchors and non-prose limitations. Do not invent PDF page numbers for EPUB/DOCX.
- If a network/model is unavailable, preserve actual errors and continue authorized local evidence work. No hidden paid escalation or unauthorized external source upload.
- If a reviewer finds a real defect, return to the responsible producer with the exact version and evidence. The producer repairs a new version; the reviewer retests that version.
- If a request would overwrite another owner's paths, prepare a proposal/patch in your namespace and continue disjoint work.
- If an independent reviewer is unavailable, complete producer checks and leave independent acceptance pending. Do not impersonate the reviewer.

Repeat a failed command only after changing a relevant condition or narrowing the investigation. Avoid indefinite polling, repeated identical retries and invented progress. A real terminal blocker requires a durable checkpoint and a precise escalation, not an endless empty loop.

## Repair sequence

A finding must identify the actual artifact/hash, affected claim/page/evidence IDs, observed problem, supporting locator and dependent impact. Severity follows the consequence, not a universal numerical score.

The producer records what changed, why, which source supports it and which outputs became stale. It preserves the reviewed input. Reviewers keep the original finding and record corrected, still open, disputed with evidence or deferred with impact.

A successful structural test does not close a source-fidelity finding. A corrected source claim does not close a mobile-layout finding. Use the check appropriate to the defect.

## Goal closure by role

Implementor 1 closes production within the admitted source/batch scope: traceable extraction, unresolved elements, chapter/evidence manifests, reproducible retrieval, rights-aware packets and producer self-tests. It cannot close independent acceptance.

Auditor 1 closes the declared source-review scope: identified sources, actual inspected pages, supported/unsupported claims, source-forward omissions, repair retests and limitations. A sample must not become a claim of whole-library review.

Auditor 2 closes its bounded consolidation scope: all admitted evidence has a disposition, conceptual promises are reconciled, disagreements remain visible, genuine questions are resolved or bounded, and teaching-readiness recommendations follow the evidence. It cannot independently approve its own consolidation.

Auditor 3 closes technical scope: actual record integrity, reproducible index behavior, independently designed retrieval queries, failure/negative tests and portable export review. It cannot establish semantic truth merely from a database pass.

Whole-source, whole-topic, whole-book and release closure are separate decisions. A blocked/deferred source may permit a clearly limited topic draft but not a false claim of exhaustive source coverage. The owner determines release acceptance after the required reviews.

## Persistence and return record

Each role owns `work/knowledge-base/<role>/RETURN.json`, plus its detailed artifacts. Create this record only after real work begins. Do not copy a template and report it as acknowledgment or completion without filling it truthfully.

Required keys:

```json
{
  "role": "the actual role slug",
  "status": "WORKING or READY_FOR_REVIEW or CHANGES_REQUESTED or BLOCKED_DEPENDENCY or COMPLETED_WITH_LIMITS",
  "input_commit": "full actual 40-character input commit",
  "scope": "precise sources/pages/topics and what is excluded",
  "artifacts": [],
  "checks": [],
  "findings": [],
  "next_actions": []
}
```

Artifact entries should include path, hash, producer versus inherited provenance and state. Check entries should include command/method, actual result, tested version and limitations. Finding entries should include dependencies and the repair owner. No guessed timestamps, commits, approvals or tool results.

A commit cannot contain its own hash as a stable content field. Report the final return commit in the chat; use actual earlier input/artifact commits and hashes inside the return record. Keep full SHA evidence where applicable, not short hashes as sole identity.

A receiving session must work on its current assigned branch, commit only owned changes and push only that branch. Do not switch branches, force-push, reset others' work or treat a historical branch label as current authority.

## Safe intake and portability

`tools/bootstrap_agent.py` can read the package from a committed Git object without switching branches. It defaults to dry-run. With explicit materialization it writes an immutable input snapshot and a separate run copy under the receiving role's namespace. It refuses changed snapshot files rather than overwriting them.

The run environment uses `R2_KB_ROOT` and `R2_KB_CACHE` so baseline tools write only into the run copy and role-specific excluded cache. Do not execute mutating baseline tools against the immutable snapshot or Researcher 2's original namespace. Every copied producer artifact remains inherited until the receiving agent actually checks or revises it.

The full discovery SQLite file is not in Git and is not automatically available in a different session. Rebuild locally if needed. The small pilot requires five original sources, including two excluded mirrors; the restore tool verifies hashes and only fetches missing pinned files when explicitly requested. No tool should silently substitute a different edition.

## Completion communication

Return the exact accomplished scope, source gaps, remaining dependent work, actual tests, full SHA and next owner action. If all ready work is exhausted behind a real dependency, record that fact and checkpoint. Do not claim all project goals are done because a turn ended, and do not remain in an infinite wait just to satisfy the words 'do not stop'.
