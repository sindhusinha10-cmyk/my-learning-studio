# Multi-agent learning architecture

## The practical choice

Use the repository as the shared memory, not a webapp that impersonates users in chat windows. Keep model logins in their own applications and do not put API keys, tokens, cookies or chat exports in the repo. An agent may run while its session is active; no script here schedules it or sends it messages. Requests and replies become durable Markdown, and a person or agent explicitly hands over the commit and path. A read-only dashboard can come later if the workflow proves useful. Do not build automatic browser control or a universal chatbot relay first.

**Current roles, as provided by the user**

| Role | Workspace or branch | Responsibility |
|---|---|---|
| Implementor 1 | `arena/fee670f7-mp` | Polity owner: source map, chapter structures, blueprints, implementation and follow-through. |
| Auditor 1 | `arena/edcf8c4f-mp` | Independent Polity audit and dispositions. |
| Auditor 2 | `arena/861081c9-mp` | English and Economy audit and subject coordination within assigned ownership. |
| Auditor and Implementor 3 | `arena/74dbb66f-mp` | Hybrid audit and implementation. Subject and file ownership must be assigned per task, not guessed. |
| Researcher | `arena/457a4487-mp` | Cross-subject source research, validation and precise evidence returns. |
| Chief architect | Antigravity, workspace chosen for each task | Cross-subject architecture, representation comparisons, integration guidance and independent review. |
| Builders | Kilo, Cline, iCline and later suitable tools | Bounded implementation or research tasks on an explicitly assigned branch and file set. |

The branches above are assignments, not evidence of a running agent, delivery, acceptance or exclusive access. Arena sessions must obey their own fixed branch restrictions. Local tools may work with other branches only when the operator chooses the correct workspace and verifies its state. Never silently switch the Arena session, force-push, rebase or write another agent's protected paths. Avoid running two editors on the same file in the same working tree. A separate worktree or clone per concurrent local agent can help if permitted by that operator's environment; this does not relax Arena branch rules. Name a single integrator and an explicit file owner for every overlapping change.

## Three phases and a continuous owner

1. **Parts and blueprints.** For each assigned subject, inventory actual books and old chapters, compare the syllabus with opened sources, arrange parts, chapters, topics and subtopics, then create a meaningful chapter blueprint. A subject's owner proceeds chapter by chapter and records access gaps. This is not an instruction to mass-generate unverified content or claim all chapters are mapped. Polity starts with Laxmikanth; Economy starts with all coaching notes actually supplied and accessible, with appropriate permissions. Coaching notes are not authorised for Polity by that Economy exception.
2. **Implementation.** Builders receive one well-scoped chapter or component plus blueprint, paths, revision, sources and finish conditions. The owner reviews and integrates; other chapters can be researched while an implementation is underway. Existing content is mapped and improved, not blindly replaced. Static book pages use semantic HTML, print CSS and static SVG; do not put JavaScript or canvas in book pages.
3. **Validation and improvement.** The subject owner requests independent Chief, relevant Auditor and researcher checks of the completed chapter. Check facts, omissions, learning flow, examples, SVG explanation, source coverage and rendering. Repair and recheck. Fact and review status are distinct from structural test status. Continue to the next ready chapter or phase without waiting for routine approval. Where the user wants a full blueprint phase first, the pilot may still validate the workflow with one chapter without pretending the remaining blueprints exist.

Each blueprint names the learner's starting point, destination, concept sequence, accurate terminology, common misunderstandings, worked examples, source-to-topic links, cross-subject bridges, proposed visuals, exercises and open questions. Do not force every subject into a legal-history template. For technical subjects include correct interfaces, examples, assumptions, limitations and runnable checks where appropriate. For English or literature distinguish language usage, interpretive judgment and sourced context. For economics distinguish historical facts, models, illustrative numbers, live data and policy as of a stated date. Synthetic stories must be labelled; use verifiable real incidents where they improve teaching, without making facts up to fill a scene.

## Research, representations and visuals

For each substantial topic, ask at least one genuinely independent agent for three distinct useful representations and a recommendation with tradeoffs. These are representations of the topic, not three cosmetic themes. The owner can also draft options but must label them as self-generated. Examples: a narrated real incident, a comparative table, or a stepwise mechanism and worked example. A discussion ends with a short decision and reason; do not wait in endless proposal loops. Distinguish a prepared request from a sent one and an actual independent response from a self-review.

Use SVG for explanatory images as requested. Make the explanation readable inside the figure when useful, including labels, speech bubbles or sequential panels, and add context and explanation outside. Choose diagrams, annotated scenes, tables or text according to the concept: SVG is not a reason to draw decoration or cram every fact into a single picture. Include accessible text alternatives, legible print sizes and meaningful captions. Historical reconstructions must not fabricate visual evidence. Generated imagery requires review for inaccurate details, legibility, provenance and rights. The user referred to an image example, but no example image was available in this session; do not claim to have analysed one.

Researchers examine both planned blueprints and completed work. For each fact supply an exact accessible source, location, date-sensitive context where needed, what was actually checked, uncertainty and a suggested destination. Use primary or authoritative sources appropriate to the subject, verify user-provided notes against those sources where possible, and handle current affairs with an as-of date and expiry/recheck trigger. No copied whole copyrighted books. External chat is a fallback for targeted gaps and current updates: supply a complete prompt and permitted excerpts or links, not keys or a claim that it can see local files.

## Topic graph rather than one universal chapter template

A subject has a syllabus, sources and chapters. A chapter contains sequenced topics and a blueprint. A topic can have multiple prerequisites, representations, examples, exercises and checks. A **bridge** links two topics with named owners, purpose, prerequisites and an explicit boundary. It does not duplicate or transfer ownership. Relevant reusable concepts can be linked from PSC, languages, finance, literature, engineering, computer science or programming while each subject keeps its own pedagogy and source policy. Version any shared concept: consumers should know which revision they use and which owner handles disagreements. Avoid creating a central taxonomy for every future field before there is actual material.

For example, Economy's crypto topic may link to a computer science topic on hash functions and data structures. The Economy owner covers the economic question, risks and dated jurisdiction-specific regulation; the computing owner covers mechanisms and code. A shared bridge explains their relationship without claiming all cryptocurrencies work alike. `orchestrator/examples/blockchain-economy-computing.html` is a small static prototype with labelled hypothetical transfers, an SVG explanation and a runnable hash-link demonstration in `toy_chain.py`. It does not implement wallets, signatures, transactions, a real blockchain, consensus or secure money. It is not a finished Economy chapter. The note at `orchestrator/examples/BLOCKCHAIN-BRIDGE-BLUEPRINT.md` supplies the next substantive steps and three representation proposals pending independent critique.

## Communication: append-only events

A conversation belongs under `orchestrator/docs/communications/threads/<thread-id>/events/`. Each request and reply is a new timestamped Markdown file, not a shared file that multiple branches append concurrently. Every reply quotes the original ask and identifies requester, intended recipient, input revision, request commit/path and responding actor. The event's filename includes branch and a random suffix. The local system clock can be wrong; events explicitly identify it as unverified. Check the machine clock before relying on chronological order and use commit ancestry and request references for causality. Do not claim a timestamp was independently certified.

`orchestrator/agent_thread.py` writes these events without sending them. Its optional `--commit` commits only the new event even if unrelated files are staged. The user wants each AI exchange committed: use `--commit`, inspect the result and push only the agent's own current branch. No automatic push, cross-branch merge, polling, remote identity authentication or delivery receipt is implemented. A generated event records a local request, not a sent message. Include the actual repository, source branch, exact source commit, input paths, recipient branch, desired output paths, constraints and return procedure in the request body. The previous `chapter_handoff.py` remains useful for revision-pinned packets and multipart manual returns; a packet is not a logged dispatch or review.

A branch-based recipient should fetch the source branch into Git's object database, inspect the exact commit and event by `git show`, and respond on its own assigned branch. A recipient whose branch does not contain these tools must first inspect and safely bring the required tool and dependency into its own allowed work area, or write the same Markdown fields manually. Merely fetching a branch does not install files into its worktree. Return the reply branch, commit and path. The owner fetches and inspects the specific event and artifacts before integrating. Do not merge or copy an entire agent branch as a shortcut. UUID filenames reduce collisions but do not make concurrent edits to the same chapter safe. No automated state synchronisation exists across branches.

For non-repository chat, a human copies the complete prompt and brings the answer back. The responsible agent records the reply as an event and identifies it as a manually relayed response, with original wording, source and any unavailable material. Long responses can be assembled using the existing multipart helper; keep the parts and their hashes. Never claim the relay proves the identity or factual correctness of the response.

### Run the event tool

From a clean or known worktree, prepare a UTF-8 body in an appropriate communication path. Put the input and output paths and recipient's assigned branch in that body. Then use the full actual input commit, not a branch label alone:

```sh
python3 orchestrator/agent_thread.py request --thread design-01 --actor "Implementor 1" --recipient "Auditor 1" --input-commit FULL_40_CHARACTER_INPUT_COMMIT --body path/to/request.md --commit
```

Share the resulting event path and its new commit with the intended recipient. The recipient fetches that commit and records the response:

```sh
python3 orchestrator/agent_thread.py reply --actor "Auditor 1" --request-commit FULL_40_CHARACTER_REQUEST_COMMIT --request-path orchestrator/docs/communications/threads/design-01/events/ACTUAL_EVENT.md --body path/to/response.md --commit
```

Replace the uppercase examples with real values. `--body` is read from a file inside that recipient's repository; the request itself is read from the exact committed Git object, not a local possibly modified copy. The output preserves the ask and reply, but actor names and source claims remain assertions. Test locally with `PYTHONPATH=orchestrator python3 -m unittest discover -s orchestrator/tests -v`. The tool does not verify source permissions or review quality.

## Skills, MCP and future tooling

The reusable skill `multi-agent-chapter-owner` and existing `.agents/skills/mppsc-*` give agents task instructions. Explicitly mention the skill in each prompt and verify discovery in the installed tool; compatibility has not been tested in every client or account. Do not assume that another VS Code profile shares settings or extensions. Use approved tool authentication in the tool's own UI, not committed secrets. MCP is optional, not a prerequisite: only add a trusted, documented server with minimum permissions after confirming a real need, with no credentials in the repo and no unapproved access to local books. No MCP server is configured by this architecture. Separate profiles/workspaces must not expose another account's credentials.

Only after a real multi-branch pilot should a local read-only viewer index existing Git events and status, display request/reply links, copy complete prompts and highlight unknowns. It must not claim automatic delivery, fake model identity, store secrets or write protected paths. Automatic agent adapters, scheduling, concurrency controls and a shared backend are future work, not implemented services. The three-pane concept can show subject/phase queue, source/blueprint/build, and conversation/review. The Git artifacts remain the portable source of truth.

## Current pilot and open items

The 01A production file reported on another machine is not present on this branch; obtain the exact branch and commit or file before review. The existing 01A.1 pilot and map are partial, and no independent review is asserted. Economy coaching-note PDFs were not present in this sandbox's `economy/resource/` during the last inspection. Requests to Chief, Auditor 1, Auditor 2, Implementor 3 and the researcher are prepared for the user to route; they are not already dispatched. Preserve substantive discussion records under communication threads. Disposable raw scratch belongs in the appropriate `temp` folder, but accepted decisions and replies must be durable so another AI can use them.

Clock note for this session: the sandbox system clock reported a date later than the session's stated current date. Event timestamps come from that clock and are therefore not reliable calendar evidence until the host clock is corrected or independently checked. The request and reply commit references remain the primary ordering mechanism.
