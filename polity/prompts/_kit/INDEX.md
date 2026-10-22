# Index of research briefs

One standalone prompt per chapter. Copy the whole file into any AI with web access; put the answer in `responses/` with the same filename.

| # | Chapter | The question it must answer | Prompt |
|---|---|---|---|
| 01 | Historical Background, 1773–1947 | Which colonial instruments actually survived into the 1950 Constitution, and through which article? | [`01-historical-background.md`](01-historical-background.md) |
| 02 | Making of the Constitution, 1946–50 | What did Partition cost the Constituent Assembly, and why does that explain the Preamble's explicit secularism? | [`02-making-of-constitution.md`](02-making-of-constitution.md) |
| 03 | “An Elite Document”? | Is the charge true in authorship and false in purpose? | [`03-elite-document.md`](03-elite-document.md) |
| 04 | Mains Answer Lab | What separates a 9-mark answer from a 13-mark answer on identical content? | [`04-mains-answer.md`](04-mains-answer.md) |
| 05 | The Preamble | Why is a non-justiciable text the most quoted part of the Constitution? | [`05-preamble.md`](05-preamble.md) |
| 06 | Citizenship | Why is Indian citizenship single and federal, and what does that forbid? | [`06-citizenship.md`](06-citizenship.md) |
| 07 | The Union and its Territory | Why must a State be consulted on its own boundaries but not obeyed? | [`07-union-and-territories.md`](07-union-and-territories.md) |
| 08a | Rights I · The Architecture | Who can be sued, which law dies, which court enforces it, and who may lawfully cut a right? | [`08a-architecture-of-rights.md`](08a-architecture-of-rights.md) |
| 08b | Rights II · Equality and Freedom | Is equality a sameness or a test? | [`08b-equality-and-freedom.md`](08b-equality-and-freedom.md) |
| 08c | Rights III · Exploitation, Religion, Minorities | Where does the State's power to reform religion end? | [`08c-exploitation-religion-minorities.md`](08c-exploitation-religion-minorities.md) |
| 09 | Directive Principles and Fundamental Duties | If the Directive Principles are not enforceable, why are they the most powerful part of the Constitution? | [`09-dpsp.md`](09-dpsp.md) |
| 10 | Amendment and Basic Structure | Who decides what cannot be amended? | [`10-amendment-basic-structure.md`](10-amendment-basic-structure.md) |
| 11 | System of Government | What single fact generates the entire parliamentary system? | [`11-system-of-government.md`](11-system-of-government.md) |
| 12 | Union Executive | How can the President hold all the executive power and have almost no discretion? | [`12-union-executive.md`](12-union-executive.md) |
| 13 | Union Legislature | Is Parliament real work done on the floor or in the committees? | [`13-union-legislature.md`](13-union-legislature.md) |
| 14 | State Executive | Why is the Governor structurally conflicted? | [`14-state-executive.md`](14-state-executive.md) |
| 15 | State Legislature | Is a second chamber worth its cost? | [`15-state-legislature.md`](15-state-legislature.md) |
| 16 | Supreme Court | Where do the five doors into the Court differ in who may knock? | [`16-supreme-court.md`](16-supreme-court.md) |
| 17 | High Courts | Why is Article 226 wider than Article 32, and why does that matter more? | [`17-high-courts.md`](17-high-courts.md) |
| 18 | Emergency Provisions | What did India learn from 1975, expressed as an amendment? | [`18-emergency.md`](18-emergency.md) |
| 19 | Centre-State Relations | When may Parliament legislate on a State subject, and how often has it? | [`19-centre-state-relations.md`](19-centre-state-relations.md) |
| 20 | Inter-State Relations | Who decides a river dispute when the States will not? | [`20-inter-state-relations.md`](20-inter-state-relations.md) |
| 21 | Local Government | Why did constitutional status not produce fiscal autonomy? | [`21-local-government.md`](21-local-government.md) |
| 22 | UTs and Scheduled and Tribal Areas | What is the difference between a Fifth and a Sixth Schedule area? | [`22-uts-scheduled-tribal-areas.md`](22-uts-scheduled-tribal-areas.md) |
| 23 | Constitutional Bodies | What makes a body constitutional: its appointment, its removal, or its function? | [`23-constitutional-bodies.md`](23-constitutional-bodies.md) |
| 24 | Non-Constitutional Bodies | What actually changed when the Planning Commission became NITI Aayog? | [`24-non-constitutional-bodies.md`](24-non-constitutional-bodies.md) |
| 25 | Regulatory and Quasi-Judicial Bodies | What makes a body "quasi-judicial", and why does the label matter? | [`25-regulatory-quasi-judicial.md`](25-regulatory-quasi-judicial.md) |
| 26 | Elections and the Representation of the People Act | Who draws the line between a candidate and a constituency, and how is it drawn? | [`26-elections-rpa.md`](26-elections-rpa.md) |
| 27 | Administration and Governance | Why does a well-designed scheme fail in implementation? | [`27-administration-governance.md`](27-administration-governance.md) |

**29 briefs.** Regenerate them with `python3 tools/make_prompts.py` (data in `tools/chapter_data_{a,b,c}.py`, protocol in `_TEMPLATE.md`).
