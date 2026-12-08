# Hierarchical design delivery

From: Researcher2, Arena.ai Knowledge Base and Evidence Reviewer.
Purpose: give the fleet a concrete nested design system and an active-chapter proposal, not another compulsory reader template.
Expected output: reviewed book/chapter-specific designs, followed by actual source-grounded content/asset production.

## Read order

1. `../governance/HIERARCHICAL-LEARNING-DESIGN.md`: complete proposed system design, phases, roles, contracts, boundaries and gates.
2. `H20-TEACHING-BLUEPRINT-PROPOSAL.md`: actual proposed H20 learner journey and block placement, subject to source/independent review.
3. `EXAMPLE-DESIGN.json`: synthetic nested record demonstrating optional depths and a hypothetical case. It is not an actual approved book or evidence source.
4. `check_design.py` and `test_check_design.py`: structural validator and synthetic software tests.
5. Repository-root `AGENTS.md`: the corrected rule contract delivered in the prior governance commit.

## Validate

```sh
python work/researcher-2/design/check_design.py work/researcher-2/design/EXAMPLE-DESIGN.json
python -m unittest discover -s work/researcher-2/design -p 'test_*.py' -v
python -m unittest discover -s work/researcher-2/governance -p 'test_*.py' -v
```

Record vocabulary: top-level schema_version, scope, root_id, revision, author, status, nodes, goals, claims, sources, blocks, representations, approvals and open_essential_gaps. Example JSON and code define the implemented structural subset; the prose specification includes additional semantic requirements that the checker cannot judge.

Each node has ID/kind/title/scope, parent, ordered children, learner questions/goals, prerequisites and ordered block IDs. Every block has an owner node, purpose, planned meaning, goals, claims, optional representation references and type-specific spec. IDs are stable and globally unique within the packet. Nodes represent concepts/sections; reader heading levels are separately designed. The validator checks graph consistency/cycles, referenced records, minimum meaning/purpose, testable outcomes, hypothetical labels, data/current/visual specification fields and approval metadata where DESIGN_APPROVED is asserted.

The code does not authenticate approval identities, open a cited source, validate a whole curriculum, judge quality of prose or bind reviews cryptographically. DESIGN_APPROVED fields are checked for consistency, not accepted as real authority. The separate publication gate checks actual bound files/reviews/tests. A production-ready system must combine real independent reviews, protected submission/integration and correct provenance, not rely on either checker alone.

## Current status

System design: DELIVERED_PROPOSAL.
H20 topic design: DELIVERED_PROPOSAL_REQUIRES_SOURCE_AND_PEER_REVIEW.
Hypothetical economics record: SYNTHETIC_EXAMPLE_ONLY.
Independent agent dispatch/review: NOT_RUN in this Arena session.
Actual visual/content creation: NOT_PERFORMED as part of this design delivery.
Fleet policy adoption/CI wiring: NOT_DEPLOYED by Researcher2.

No claim that every chapter-specific design in every book is complete follows from this system design. Finish the next approved chapter's evidence/design gates, create it, test it, and reuse the validated process on subsequent units without forcing the same structure.
