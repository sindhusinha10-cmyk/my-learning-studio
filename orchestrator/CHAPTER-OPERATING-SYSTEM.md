# Chapter operating system

This is a small local workflow for sustained subject ownership, not an autonomous agent service. The existing browser prototype remains a prompt and local-storage prototype; it does not call other models. The command-line tools here record work and prepare handoffs; they do not dispatch agents, schedule sessions, verify facts, merge branches or approve chapters. A running person or agent must pick up each next action. No routine user approval is needed for work within the owner's assigned scope; only genuinely unavailable inputs or decisions block it.

## Ownership and loop

- Implementor 1 owns Polity, beginning with Laxmikanth. Auditor 2 owns Economy and English; route Economy intake to Auditor 2 rather than assigning it to Implementor 1. Chief guides architecture and teaching, Auditor 1 reviews Polity, researchers investigate targeted questions, and Cline, iCline or Kilo may implement a bounded task. Assignment is not evidence that any recipient has received it.
- For one chapter, the owner compares the available references and old book, maps topics and subtopics to actual sources, drafts a substantive blueprint, builds or repairs, and checks it. Describe concepts in sequence, connect related topics and choose representations that actually explain them. Preserve and improve useful old material without treating it as independent proof. Avoid wholesale copyrighted reproduction.
- Request research and targeted advice as needed while continuing independent work. A chapter-wide independent Chief, relevant Auditor and researcher check follows the completed draft. Record each separately, repair findings and recheck. Independent means an actual other reviewer, not a second self-generated opinion. Automated checks only check what they test.
- Then continue to the next chapter. If one unavailable source or review blocks a claim, mark it and continue unrelated work. Do not silently represent a waiting review as complete, or start mass parallel chapter drafts. The owner makes routine design decisions without a memo round trip.

## Polity start and 01A status

Run from the repository root:

```sh
python3 orchestrator/chapter_state.py validate polity-New/05-communication/threads/next-steps/01A-chapter-plan.json
python3 orchestrator/chapter_state.py next polity-New/05-communication/threads/next-steps/01A-chapter-plan.json
```

The queue checks explicitly declared dependencies and shows other work as deferred. It cannot infer missing dependencies or judge completion; use judgment and review the plan. `active` and `todo` are available work, `waiting` means actually sent or otherwise awaiting an external event, and `blocked` means an identified obstacle. `done` is a human assertion with a note and existing evidence path, not a certification. All referenced evidence is checked for existence, not correctness. Example after a real dispatch:

```sh
python3 orchestrator/chapter_state.py set polity-New/05-communication/threads/next-steps/01A-chapter-plan.json --step request-research --status waiting --note "Sent to researcher; awaiting reply"
```

After a real return, use `--status done --note "Received and inspected" --evidence path/to/return.md`. Inspect the return before relying on it. A new chapter gets a separate plan using the same schema; update it as work progresses. Files are local and do not coordinate concurrent writers. Only the assigned owner should edit its plan; reconcile Git conflicts manually. Preserve reviews and source work in durable repository paths, not `temp`.

The pilot has an opened-source 01A.1 evidence pack and working blueprint, not a chapter-wide finished blueprint. The claimed new `polity-New/06-production-src/01a-trading-company.html` is absent here. The Windows path and localhost server in the report cannot be accessed from this environment. Obtain the producing branch and exact commit or the file, inspect it, then compare with `polity/book/src/01a-trading-company.html` and `polity/book/01a-trading-company.html`. The latter are the existing canonical source and rendered book; the new production directory is a draft location, not automatically served. Follow the existing build and ownership rules before integration. The initial unverified production claim is not a reason to stop source work.

## Handoffs and returns

The copy-ready research request is `polity-New/05-communication/threads/next-steps/01A-research-request/prompt.md`; it was prepared, not sent. The request pins an existing commit and hashes its inputs. A free Claude session will not automatically have the repo or local books: provide permitted excerpts or accessible links and ask it to name anything it cannot open. For an Arena researcher, obtain an actual assigned branch and generate a branch-mode request using `--mode branch --recipient-branch ACTUAL_BRANCH`. Never create, switch or push a different branch on behalf of this session. Recipients must follow their own session's branch restrictions. They return their commit and paths; the owner inspects and integrates changes into its own branch without overwriting concurrent work. Never force-push or rebase. Re-run the command with real values and existing input paths:

```sh
python3 orchestrator/chapter_handoff.py new --task-dir polity-New/05-communication/threads/next-steps/example-request --id example-01 --subject Polity --chapter 01A --owner "Implementor 1" --recipient "Researcher" --mode manual --objective "Check the specified claims and source gaps" --input polity-New/02-research-and-data/pilot-01A/01A-source-key-map.md
```

Create a fresh task directory for each distinct request. `task.json` and `prompt.md` record the actual repository URL, current branch, input commit, input hashes and assigned mode. A changed or untracked input is explicitly identified as worktree-only and needs a separate permissible transfer. The recipient is asked for sources, exact outputs, uncertainties and task ID. Add task-specific output requirements before sending. Do not include credentials or restricted full books in prompts. Be cautious with generated output from external agents and independently verify it.

For manual multipart replies, save each verbatim UTF-8 part in an allowed workspace location and collect it in any order. Use the actual task and filenames, for example:

```sh
python3 orchestrator/chapter_handoff.py receive --task-dir polity-New/05-communication/threads/next-steps/01A-research-request --file path/to/part1.md --part 1 --total 2
python3 orchestrator/chapter_handoff.py receive --task-dir polity-New/05-communication/threads/next-steps/01A-research-request --file path/to/part2.md --part 2 --total 2
python3 orchestrator/chapter_handoff.py assemble --task-dir polity-New/05-communication/threads/next-steps/01A-research-request
```

The tool checks ordering, consistent part count, hashes and accidental overwrites. Assembly fails if a part is missing. It does not verify who wrote a reply, whether it is complete or whether claims are true. Compare task ID and input revision with the reply, verify sources, record dispositions and commit the relevant durable return on the current branch. For branch work, require a commit hash and changed paths, inspect the diff and transfer only allowed files. Never import unreviewed changes into auditor-owned blueprints or audit directories. Apply Auditor 1 dispositions to new Polity findings.

## Economy intake and next subjects

Auditor 2 starts by inventorying all coaching notes actually available to that owner, recording document identity, edition, page access, permission and gaps. The tracked inventory `economy/research/auditor2-source-study/ECONOMY-PDF-INVENTORY-01.tsv` is a starting point, not proof the notes are present or read. This environment's `economy/resource/` currently has no coaching-note PDFs; ignored local files may differ elsewhere. The user explicitly permits coaching notes for Economy, not Polity. Verify current statistics and policy against current authoritative primary sources. Map Economy notes and existing book into topics, choose one first chapter, then apply the same loop. Other subjects begin only when assigned to their proper owners and provided their sources.

## Near-term roadmap and architecture

1. Resume 01A mapping and blueprint, send targeted research, recover and inspect the reported page if supplied, and build verified portions. Prepare completed-chapter review packets only once there is an actual draft to review.
2. Complete independent checks, correct the draft and reconcile it to the existing book. Continue 01B using its existing source map and record unresolved 01A dependencies. Auditor 2 independently begins Economy intake when assigned and given the notes.
3. Exercise the workflow with real agents and learner/render checks before building more software. Then, if needed, add a three-pane interface: chapter queue and ownership, source/blueprint/build workspace, and threaded requests/reviews. A future backend would need durable state, revision-aware artifacts, authenticated integrations, explicit message delivery receipts, conflict control and audit logs. None of those components is claimed to exist now.

Run tests with `PYTHONPATH=orchestrator python3 -m unittest discover -s orchestrator/tests -v`. Book pages remain semantic, static HTML5 with print CSS; no JavaScript, canvas or dynamic DOM in book pages. This restriction does not automatically prohibit orchestration software. Follow repository rules, source restrictions, protected paths and static SVG/table guidance. Structural tests, blueprint checks and source-map checks do not establish factual truth, completeness or publication readiness.

For the continuation protocol, framework assessment, BDD examples and private page-level PDF search pilot, see `orchestrator/RESILIENT-EXECUTION-AND-PDF-RETRIEVAL.md`.
