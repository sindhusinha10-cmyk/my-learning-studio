# Orchestrator Workspace and Folder Architecture 01

**Status:** Proposed architecture for review
**Product:** Multi-subject AI work orchestration studio
**Current operator branch:** `arena/fee670f7-mp`

## 1. Design decisions

1. Keep the application and its global orchestration rules in the root `orchestrator/` folder.
2. Keep every subject's research, blueprints, audits, communication, production source, and exam material inside that subject's own `<subject>-New/` workspace.
3. Use the same eight-pillar layout for every subject. Do not put Economy files in `polity-New/`, or Polity files in `economy-New/`.
4. Give every durable working directory its own direct `temp/` child. Put disposable drafts only in that local `temp/`. Move useful evidence or decisions into their durable home before deleting scratch work.
5. Keep shared application runtime state outside subject content. The web app may index subject workspaces, but it must not silently copy, rename, or rewrite their files.
6. Treat the current `orchestrator/MASTER-ORCHESTRATOR.html` as an existing prototype. This document does not claim it already implements the target architecture.

## 2. Repository level layout

```text
repository/
├── orchestrator/                         # Shared application, contracts, and operating docs
│   ├── MASTER-ORCHESTRATOR.html          # Existing single-page prototype
│   ├── docs/
│   │   ├── architecture/                 # System and workspace diagrams
│   │   ├── specs/                        # Orchestrator product specs and software ACs
│   │   ├── plans/                        # GSD plans, tasks, release notes
│   │   └── communications/               # Global AI collaboration protocol and prompt packets
│   ├── backend/                          # Planned API, persistence, and safe Git adapter
│   ├── frontend/                         # Planned three-pane application
│   ├── contracts/                        # Planned versioned JSON schemas and API contracts
│   ├── tests/                             # Planned application, API, and isolation tests
│   ├── templates/                         # Planned subject workspace generator templates
│   └── temp/                              # Disposable root-level app scratch only
├── polity-New/                            # Polity content workspace, governed by its own specs
├── economy-New/                           # Future Economy workspace, created from the same template
├── history-New/                           # Future History workspace, created from the same template
├── geography-New/                         # Future Geography workspace, created from the same template
└── tools/                                 # Repository-level checks and build scripts
```

The `templates/subject-workspace/` directory exists as a structural skeleton with local temp folders. It contains no subject content and has no generator yet. The planned `backend/`, `frontend/`, `contracts/`, and `tests/` directories are not implemented services. Each will receive its own `temp/` when created. The current application remains at its existing path until a reviewed migration plan authorizes a move.

## 3. Standard subject workspace

```text
<subject>-New/
├── 00-specs/                              # Subject rules, subject ACs, and versioned specs
├── 01-blueprints/                         # Subject inventory and modular blueprint parts
│   └── parts/part-NN-name/                # Exclusive work allocation boundary
├── 02-research-and-data/                  # Source ledgers and verified evidence
├── 03-visuals-pipeline/                   # SVG plans, image prompts, and exam sketches
├── 04-analysis-and-audits/                # Peer reviews, forensic audits, reconciliations
├── 05-communication/                      # Subject threads, dispatches, and next actions
├── 06-production-src/                     # Subject production HTML and print assets
└── 07-exam-vault/                         # Subject answer models and question banks
```

Every active pillar and working subfolder gets a direct `temp/` directory. A `temp/` directory is terminal for the isolation rule and does not get another `temp/temp/` child. The repository checker must verify this rule recursively, not only at pillar roots. Existing Auditor-owned directories remain Auditor-owned. A missing marker under an Auditor-owned folder is reported for that owner to repair, not patched by another role.

## 4. Communication placement

- Global application, schema, and release coordination lives in `orchestrator/docs/communications/`.
- Subject content discussions live in that subject's `05-communication/threads/`.
- The app's central inbox indexes durable thread IDs and file paths. It does not maintain a second copy of the message text.
- Each thread has a stable ID, subject ID, work item ID, participants, status, created and updated timestamps, and links to source and response files.
- Copy buttons copy the selected prompt packet to the clipboard. The user manually pastes it into an AI tool and pastes the response back into the response box. No provider connection or hidden agent call is assumed.

## 5. Directory ownership and review boundaries

| Area | Primary owner | Other agents may |
|---|---|---|
| `orchestrator/docs/specs/` | Chief as spec editor, with reviewers | Propose changes in review notes |
| `<subject>-New/01-blueprints/parts/part-NN/` | Assigned author for that part | Review without editing the author's allocation |
| `<subject>-New/04-analysis-and-audits/forensic-audits/<role>/` | Named Auditor | Read and cite; do not write another role's report |
| `<subject>-New/05-communication/threads/<sender>-to-<receiver>/` | Named sender | Reply in the matching receiver-to-sender thread |
| `<subject>-New/06-production-src/` | Production owner after gates | Review or provide a patch request |
| `<subject>-New/07-exam-vault/` | Exam content owner | Review according to subject ACs |

## 6. Temp and promotion lifecycle

1. Create a work item with a durable ID and declare its subject, owner, allowed paths, base commit, and expected outputs.
2. Keep disposable extraction output, prompt iterations, preview exports, and incomplete drafts in the nearest local `temp/`.
3. Verify and promote durable research to `02-research-and-data/`, reviews to `04-analysis-and-audits/`, and decisions or handoffs to `05-communication/`.
4. Run the recursive temp-isolation check and subject acceptance checks before integration.
5. Remove disposable files from `temp/` when their work item closes. Keep only a `.gitkeep` marker if the folder would otherwise disappear.

## 7. Related documents

- Product spec: `orchestrator/docs/specs/ORCHESTRATOR-WEBAPP-SPEC-01.md`
- Software acceptance criteria: `orchestrator/docs/specs/ORCHESTRATOR-WEBAPP-AC-01.md`
- GSD plan: `orchestrator/docs/plans/ORCHESTRATOR-WEBAPP-GSD-PLAN-01.md`
- AI collaboration protocol: `orchestrator/docs/communications/AI-COLLABORATION-PROTOCOL-01.md`
- Assessment of external platform proposals: `orchestrator/docs/architecture/PLATFORM-SUGGESTIONS-ASSESSMENT-01.md`
- Existing subject-level rules: `polity-New/00-specs/MASTER-SWARM-ORCHESTRATION-AND-CONSOLIDATION-SPEC-01.md`
