import os

out_path = "subjects/polity/01-blueprints/part-01/ch-02/02-001-demand-and-august-offer.md"

content = """# Atom 02-001: Demand Timeline and Imperial Concession (1934 to 1946)

**Atom ID:** POL-P01-C02-001  
**Part:** Part I: Constitutional Framework  
**Chapter:** 02: Making of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 38-39), D.D. Basu (Ch. 2), CAD Vol. 1, Granville Austin (Ch. 1)  
**Fact Coverage:** F-02-001, F-02-002, F-02-003, F-02-004, F-02-005, F-02-006, F-02-007, F-02-008, F-02-009  
**Punctuation Standard:** Strict Zero-Dash Rule (Verified)  

---

## 1. Pedagogical Scaffolding: Trigger, Mechanism, Outcome, Trap

### A. The Catalyst / Trigger
- Colonial refusal to concede representative constitutional sovereignty after the Government of India Act 1935.
- Indian national leadership realized that an externally dictated constitution would always retain colonial executive supremacy and emergency overrides.
- In 1934, M.N. Roy, a pioneer of the communist movement in India, first articulated the formal demand for an indigenous Constituent Assembly.

### B. The Statutory & Political Mechanism
- **1934 (M.N. Roy Initiative):** Explicit conception of a sovereign constituent assembly elected directly by Indian citizens to draft their own organic law.
- **1935 (Official INC Adoption):** The Indian National Congress officially adopted the resolution demanding an Indian Constituent Assembly without imperial vetoes.
- **1938 (Nehru Declaration):** Jawaharlal Nehru declared on behalf of the INC: "The Constitution of free India must be framed, without outside interference, by a Constituent Assembly elected on the basis of adult franchise."
- **1940 (August Offer):** Lord Linlithgow conceded the demand in principle during World War II, stating that framing of a new constitution would be primarily the responsibility of Indians themselves.
- **1942 (Cripps Mission):** Sir Stafford Cripps offered post-war Dominion constitution framed solely by an elected Indian body, with provincial opt-out clauses. Rejected by Congress (refused Dominion status and secession clauses) and Muslim League (demanded immediate partition).
- **1945 (Wavell Plan / Shimla):** Deadlocked over communal parity and League veto on Muslim nominations.

### C. The Institutional Outcome
- Rejection of Cripps proposals and failure of Shimla Conference forced Britain to send the high-powered Cabinet Mission in March 1946 (Pethick-Lawrence, Cripps, A.V. Alexander).
- On 16 May 1946, Cabinet Mission rejected two separate assemblies and framed the single-assembly blueprint that formed the basis of India's Constituent Assembly.

### D. The Exam Trap
- **Trap 1:** Candidates often confuse the year of INC official demand (1935) with Nehru's adult franchise declaration (1938) and M.N. Roy's initial formulation (1934).
- **Trap 2:** August Offer 1940 recognized the demand mainly in principle, but with a colonial caveat: power would not be transferred to any system whose authority is denied by powerful elements in India's national life (giving League a minority veto).
- **Trap 3:** Cripps Mission offered post-war creation, not immediate constituent authority. Gandhi described it as a post-dated cheque on a crashing bank.

---

## 2. Visual Blueprint: Evolution Stepper (1934 to 1946)

### A. Editorial Matte SVG Architecture
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 320" width="100%" height="100%">
  <rect width="920" height="320" fill="#f8fafc" rx="10" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="40" y="42" font-family="system-ui, sans-serif" font-size="18" font-weight="700" fill="#0f172a">Demand to Imperial Concession: Constitutional Milestones (1934 to 1946)</text>
  <text x="40" y="66" font-family="system-ui, sans-serif" font-size="13" fill="#475569">From M.N. Roy's radical concept to the Cabinet Mission Plan (Command Paper 6821)</text>

  <!-- Step 1: 1934 -->
  <g transform="translate(40, 95)">
    <rect width="150" height="185" rx="8" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
    <rect x="0" y="0" width="150" height="32" rx="8" fill="#dbeafe"/>
    <text x="15" y="22" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#1e40af">1934: Inception</text>
    <text x="15" y="55" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">M.N. Roy</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="11" fill="#334155">First mooted idea of</text>
    <text x="15" y="92" font-family="system-ui, sans-serif" font-size="11" fill="#334155">an Indian Constituent</text>
    <text x="15" y="109" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Assembly.</text>
    <text x="15" y="135" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#1e40af">F-02-001</text>
  </g>

  <!-- Arrow 1 -->
  <path d="M 195 187 L 215 187" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- Step 2: 1935-38 -->
  <g transform="translate(220, 95)">
    <rect width="150" height="185" rx="8" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
    <rect x="0" y="0" width="150" height="32" rx="8" fill="#dcfce7"/>
    <text x="15" y="22" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#166534">1935 to 1938: INC</text>
    <text x="15" y="55" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Nehru Formula</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Elected on adult</text>
    <text x="15" y="92" font-family="system-ui, sans-serif" font-size="11" fill="#334155">franchise without</text>
    <text x="15" y="109" font-family="system-ui, sans-serif" font-size="11" fill="#334155">outside interference.</text>
    <text x="15" y="135" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#166534">F-02-002, 003</text>
  </g>

  <!-- Arrow 2 -->
  <path d="M 375 187 L 395 187" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- Step 3: 1940 -->
  <g transform="translate(400, 95)">
    <rect width="150" height="185" rx="8" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
    <rect x="0" y="0" width="150" height="32" rx="8" fill="#fef3c7"/>
    <text x="15" y="22" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#92400e">1940: August Offer</text>
    <text x="15" y="55" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Linlithgow</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Accepted demand in</text>
    <text x="15" y="92" font-family="system-ui, sans-serif" font-size="11" fill="#334155">principle; gave veto</text>
    <text x="15" y="109" font-family="system-ui, sans-serif" font-size="11" fill="#334155">to minorities.</text>
    <text x="15" y="135" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#92400e">F-02-004</text>
  </g>

  <!-- Arrow 3 -->
  <path d="M 555 187 L 575 187" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- Step 4: 1942 -->
  <g transform="translate(580, 95)">
    <rect width="145" height="185" rx="8" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
    <rect x="0" y="0" width="145" height="32" rx="8" fill="#ffe4e6"/>
    <text x="15" y="22" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#9f1239">1942: Cripps</text>
    <text x="15" y="55" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">War Cabinet Draft</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Post-war body;</text>
    <text x="15" y="92" font-family="system-ui, sans-serif" font-size="11" fill="#334155">provincial opt-out;</text>
    <text x="15" y="109" font-family="system-ui, sans-serif" font-size="11" fill="#334155">rejected by all.</text>
    <text x="15" y="135" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#9f1239">F-02-005, 006</text>
  </g>

  <!-- Arrow 4 -->
  <path d="M 730 187 L 750 187" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- Step 5: 1946 -->
  <g transform="translate(755, 95)">
    <rect width="130" height="185" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <rect x="0" y="0" width="130" height="32" rx="8" fill="#e2e8f0"/>
    <text x="12" y="22" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#334155">1946: Cabinet</text>
    <text x="12" y="55" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Mission Plan</text>
    <text x="12" y="75" font-family="system-ui, sans-serif" font-size="11" fill="#334155">389 seats plan;</text>
    <text x="12" y="92" font-family="system-ui, sans-serif" font-size="11" fill="#334155">rejected 2 bodies;</text>
    <text x="12" y="109" font-family="system-ui, sans-serif" font-size="11" fill="#334155">formed Assembly.</text>
    <text x="12" y="135" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">F-02-008, 009</text>
  </g>
</svg>
```

### B. Accessible Text Twin
1. **1934 (M.N. Roy):** Pioneer communist leader first proposed a formal Constituent Assembly for framing India's sovereign organic law.
2. **1935 to 1938 (INC and Nehru):** INC adopted the demand in 1935. In 1938 Nehru formulated the adult franchise and no outside interference principle.
3. **1940 (August Offer):** Viceroy Linlithgow conceded demand in principle under wartime exigencies, but protected minority vetoes.
4. **1942 (Cripps Mission):** Sir Stafford Cripps brought post-war Dominion proposal with provincial secession clauses; rejected by both INC and Muslim League.
5. **1946 (Cabinet Mission):** Three ministers arrived (Pethick-Lawrence, Cripps, Alexander); rejected two assemblies; provided 389-seat scheme enacted in July 1946.

### C. 45-Second Exam Sketch (5-Marker & 11-Marker)
Draw a linear five-node horizontal chain with small boxes:
`[1934: Roy Proposal]` -> `[1935/38: INC/Nehru]` -> `[1940: August Offer]` -> `[1942: Cripps Draft]` -> `[1946: Cabinet Mission]`
Annotate each node with its primary legal milestone in 3 words.

---

## 3. MPPSC Examination Practice & Model Answers

### A. 3-Marker Model Question
**Question:** Mention the significance of the August Offer (1940) in Indian constitutional history.  
**Model Answer (30 words):**  
Promulgated by Viceroy Lord Linlithgow during World War II, it was the first official imperial concession recognizing in principle that framing India's future constitution was primarily the responsibility of Indians themselves.

### B. 5-Marker Model Question
**Question:** Explain Jawaharlal Nehru's 1938 declaration regarding the Constituent Assembly.  
**Model Answer (50 words):**  
In 1938, Jawaharlal Nehru articulated the formal stance of the Indian National Congress by stating that the Constitution of free India must be framed without outside interference by a Constituent Assembly elected on the basis of adult franchise. This declaration established two non-negotiable principles: complete indigenous sovereignty free from imperial dictation, and democratic legitimacy derived from universal adult franchise rather than restricted property qualifications.

### C. 11-Marker Model Question
**Question:** Trace the constitutional evolution of the demand for a Constituent Assembly from 1934 to the arrival of the Cabinet Mission in 1946. Analyze the imperial strategies of concession and delay during this phase. (200 words)  
**Model Answer Outline:**  
- **Introduction:** The demand for an indigenous Constituent Assembly represented the transition from colonial petitioning to sovereign self-determination.  
- **Chronological Genesis (1934 to 1938):** M.N. Roy's 1934 pioneering concept followed by official INC resolution (1935) and Nehru's 1938 declaration of universal adult franchise.  
- **Imperial Concessions under Wartime Pressure (1940 to 1945):**
  1. *August Offer (1940):* Formal imperial recognition in principle, qualified by imperial veto power granted to minorities.
  2. *Cripps Mission (1942):* Concrete draft declaration offering post-war constitution-making, but compromised by provincial non-accession clauses threatening Balkanization.
  3. *Wavell Plan (1945):* Breakdown at Shimla over executive council quotas.
- **The Cabinet Mission Resolution (1946):** Arrival of three British cabinet ministers; rejection of partition-based dual assemblies; formulation of the 389-seat proportional representation formula.
- **Conclusion:** How these successive stages stripped away colonial pretexts and forced the British Crown to concede the convening of the Assembly in December 1946.
"""

with open(out_path, "w", encoding="utf-8") as f:
    f.write(content.strip() + "\n")
print("Wrote 02-001 successfully!")

