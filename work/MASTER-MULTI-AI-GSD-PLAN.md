# Master Multi-AI GSD Implementation Plan: Curriculum Partition, Cross-Agent Architecture, and H16 Delivery

## Goal Description
Establish a unified, high-velocity Get-Shit-Done (GSD) multi-agent operating framework across two physical environments (**AVD Machine** and **Legion Machine**), six AI agent nodes (Chief 2, DeepAI AVD, Kilo AVD, Researcher 2, Legion Chief 1, DeepAI Legion, and Kilo Legion), and nine Modern Indian History chapters (H16 to H24). 

This plan locks in the **Smart Friend Doctrine** (Sensory Imagination + Geopolitical Mechanism + 100% Fact Completeness), strictly enforces repository invariants (Zero-Dash Rule, Zero Citation Bloat, Real Visuals), activates autonomous background listeners for token preservation ($0.00 cost), and drives **Topic H16 (Advent of Europeans & British Expansion, 1498-1849)** to complete, end-to-end deployment in the Next.js WebApp.

---

## User Review Required

> [!IMPORTANT]
> **Token Preservation Strategy for Legion Chief 1:**
> Because Legion Chief 1 has limited token quota remaining, all bulk drafting and review loops on the Legion environment will run on **free model workhorses** (`deepseek-v4.1-flash`, `qwen-3.8-flash`, `glm-5.3-flash`). Legion Chief 1 will be reserved strictly for high-level architectural sign-offs.

> [!WARNING]
> **Zero Workspace Contention (Disjoint Streams):**
> DeepAI AVD and DeepAI Legion will operate on completely separate chapter directories. DeepAI AVD owns Chapters H16 to H19; DeepAI Legion owns Chapters H20 to H24. No agent will ever edit an active chapter owned by the other stream.

---

## Architecture and Multi-Agent Swarm Topology

```mermaid
flowchart TD
    subgraph OwnerControl ["Owner & Strategic Command"]
        Owner["User / Owner"]
        Chief2["Chief 2 (AVD Machine)<br>- Owns Omni Flow 20 Images<br>- Controls Local Swarm"]
        Chief1["Chief 1 (Legion Machine)<br>- Low Quota Reserved<br>- Gate F Sign-off"]
    end

    subgraph ResearchConsultant ["Cross-Questioning & Structuring"]
        R2["Researcher 2 (Claude / Arena AI)<br>- Independent Reviewer<br>- Cross-Questions Plans<br>- Supplies Legion Prompts"]
    end

    subgraph StreamA ["Stream A: AVD Environment (Early Modern)"]
        DeepAI_AVD["DeepAI AVD (Chapter Architect)<br>- Gemini Flash High (Control)<br>- DeepSeek Flash (Prose)<br>- Qwen Flash (Fact Audit)"]
        Kilo_AVD["Kilo AVD (In Antigravity)<br>- Free Models (RunCrate/OpenRouter/Cloudflare)<br>- Vector SVGs & Text Twins<br>- P12 Print & Zero-Dash Audit"]
        Chapters_A["Chapters H16, H17, H18, H19"]
    end

    subgraph StreamB ["Stream B: Legion Environment (Revolt & National Movement)"]
        DeepAI_Legion["DeepAI Legion (Chapter Architect)<br>- DeepSeek Flash / Qwen Flash<br>- Smart Friend Authoring<br>- 21-Stop Protocol Execution"]
        Kilo_Legion["Kilo Legion (Antigravity Legion)<br>- Mailbox Listener (Auto-triggers)<br>- Free Models ($0.00 Spend)<br>- SVG & Print Engine"]
        Chapters_B["Chapters H20, H21, H22, H23, H24"]
    end

    Owner --> Chief2
    Owner --> Chief1
    Chief2 <--> R2
    R2 -->|Supplies Plan & Prompts| DeepAI_Legion
    R2 -->|Supplies Directives| Chief1

    Chief2 <--> DeepAI_AVD
    Chief2 <--> Kilo_AVD
    DeepAI_AVD --> Chapters_A
    Kilo_AVD --> Chapters_A

    Chief1 <--> DeepAI_Legion
    Chief1 <--> Kilo_Legion
    DeepAI_Legion --> Chapters_B
    Kilo_Legion --> Chapters_B
```

---

## Modern Indian History Curriculum Partitioning (H16 to H24)

| Module ID | Approved Module Title | Assigned Stream | Responsible Nodes | Target File in `history/book/src/` |
| :--- | :--- | :--- | :--- | :--- |
| **H16** | **Advent of Europeans & British Expansion (1498-1849)** | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 | `16-advent-europeans-expansion-v2.html` (Complete & Verified) |
| **H17** | **Colonial Expansionist Machinery & Great Revolt of 1857** | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 | `17-great-revolt-1857.html` |
| **H18** | **Socio-Religious Reform Movements** | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 | `18-socio-religious-reform-movements.html` |
| **H19** | **Early Nationalism & Indian National Congress (1885-1907)** | **Stream A (AVD)** | DeepAI AVD + Kilo AVD + Chief 2 | `19-early-nationalism-inc.html` |
| **H20** | **The Gandhian Era & Mass Movements (1915-1942)** | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 | `20-gandhian-era-mass-movements.html` |
| **H21** | **Revolutionary Movements for Indian Independence** | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 | `21-revolutionary-movements.html` |
| **H22** | **Peasant, Tribal & Working Class Movements** | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 | `22-peasant-tribal-trade-union.html` |
| **H23** | **Subhas Chandra Bose, INA & the Final Surge** | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 | `23-subhas-bose-ina-final-surge.html` |
| **H24** | **Partition, Independence & Integration of Princely States** | **Stream B (Legion)** | DeepAI Legion + Kilo Legion + Chief 1 | `24-partition-independence-integration.html` |

---

## Proposed Changes and Technical Deliverables

### Component 1: Researcher 2 Sync and Legion Supply Pack
Create a comprehensive synchronization package so Researcher 2 (Claude / Arena AI) can formulate and refine master prompts for Legion Chief 1 and Legion DeepAI without needing non-existent subagent dispatchers.

#### `work/RESEARCHER2-LEGION-SYNC-PACK.md`
- Master intake summary of the 1,053-line Visual Architecture (`DEEPAI-VISUAL-PEDAGOGY-MASTER-ARCHITECTURE.md`) and the 21-Phase Protocol (`MASTER-UNIFIED-PHASE-PROTOCOL.md`).
- Explicit prompts and directives for Legion Chief 1 and DeepAI Legion for Chapters H20 through H24.

---

### Component 2: Legion Mailbox Listener Engine
Ensure Legion operates autonomously on verified free models without draining Legion Chief 1's low token balance.

#### `tools/legion_kilo_mailbox_listener.py`
- Monitors `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md`.
- Triggers local Kilo in Antigravity Legion upon file changes.
- Automatically executes SVG zero-dash checks and accessibility table verifications.
- Includes `--verify` mode for deterministic preflight validation.

---

### Component 3: H16 End-to-End Delivery on AVD (The Focal Chapter)
- Compiled manuscript: `history/book/src/16-advent-europeans-expansion-v2.html` (1,553 lines, 131,519 bytes).
- 6 standalone vector SVGs in `history/assets/svg/` and mirrored to `webapp/public/assets/svg/`.
- Zero em-dashes and zero en-dashes verified.
- Next.js WebApp production build verified with exit code 0.
- Phase 1 Gate F sign-off recorded in `.planning/phases/01-advent-europeans-expansion/01-VERIFICATION.md`.

---

## Invariant Guarantees
1. **Zero-Dash Rule:** Strictly 0 em-dashes and 0 en-dashes across all files.
2. **Zero Inline Citation Spam:** Citations retained exclusively in claim-evidence ledgers; student prose remains immersive and uninterrupted.
3. **Legion Cost Invariant:** All bulk drafting and review operations on Legion execute at $0.00 cost via free routes.
4. **Disjoint Ownership:** No cross-stream writes to active chapters.
