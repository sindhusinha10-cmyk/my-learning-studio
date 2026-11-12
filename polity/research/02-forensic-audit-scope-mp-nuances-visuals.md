# Polity Forensic Audit: Repository Coverage, MP Nuances and Visual Work Order

**Part 2 of 2.** This document records repository evidence, audit scope and a chapter-by-chapter verification plan. It does not claim a line-by-line audit of 42 completed chapters when 42 chapter files are not present in the inspected book source directory.

## Exact repository locators and coverage finding

At inspection, `polity/book/src/` contains 24 HTML files, while the top-level `polity/` contains 35 HTML files including index, figures, scenes and other non-chapter pages. `polity/src/` contains 34 files. These inventories do not establish the presence of 42 completed Polity chapter files. The master order's assertion “42 chapters produced by Implementor 1” therefore cannot be verified from the current repository inventory. This is a material provenance gap, not a finding that missing chapters have no content elsewhere.

**Production chapter locators currently visible:**

`polity/book/src/01a-historical-background.html`, `01b-crown-rule.html`, `02-making-of-constitution.html`, `03a-the-assembly.html`, `03b-the-charges.html`, `03c-the-legacy.html`, `05-preamble.html`, `06-citizenship.html`, `07-union-and-territories.html`, `08a-architecture-of-rights.html`, `08b-equality-and-freedom.html`, `08c-exploitation-religion-minorities.html`, `09-dpsp.html`, `10-amendment-basic-structure.html`, `11-system-of-government.html`, `12-union-executive.html`, `13-union-legislature.html`, `14-state-executive.html`, `15-state-legislature.html`, `16-supreme-court.html`, `17-high-courts.html`, `18-emergency.html`, `19-centre-state-relations.html`, and `README.md`.

The top-level numbered chapters 20 to 27 are present as `polity/20-inter-state-relations.html` through `polity/27-administration-governance.html`, but they are not under `polity/book/src/`. Reconcile canonical versus legacy surface before production. Chapter 04 appears at top level as `polity/04-mains-answer.html`. The book source sequence also skips 04 and 20 to 27. Do not infer that top-level pages are the same version as the production book source without comparing hashes/content.

## Forensic audit status and immediate actions

A truthful forensic audit requires comparing every canonical chapter to the official Constitution, current statutes, primary judgments and source citations. The inspected repository contains no 42-file deliverable set. This dossier therefore records a **coverage and risk audit**, not a fabricated pass/fail assessment of absent chapters. The following exact chapters are priority patch targets:

| Chapter or module | Target path | Audit action |
|---|---|---|
| Constitutional rights, privacy and equality | `polity/book/src/08a-architecture-of-rights.html`, `08b-equality-and-freedom.html` | Add Puttaswamy, DPDP status caveat and Electoral Bonds holding, with judgment citations |
| Amendments and basic structure | `polity/book/src/10-amendment-basic-structure.html` | Verify Amendments 103 to 106, Janhit Abhiyan result, women reservation commencement condition |
| Union executive | `polity/book/src/12-union-executive.html` | Verify appointment powers, current constitutional text and relevant judgments |
| State executive | `polity/book/src/14-state-executive.html` | Insert Article 200 doctrine and distinguish 2023 Punjab case from 2025 Presidential Reference opinion |
| State legislature | `polity/book/src/15-state-legislature.html` | Check legislative procedure, Speaker rules, anti-defection case law and state-specific references |
| Centre-state relations | `polity/book/src/19-centre-state-relations.html` | Update Article 370 judgment and fiscal/administrative federalism distinctions |
| Local government | `polity/book/src/21-local-government.html` | Add MP Panchayat law, 50 percent women reservation, statutory powers and local implementation caveat |
| Scheduled and tribal areas | `polity/book/src/22-uts-scheduled-tribal-areas.html` | Add MP PESA Rules 2022, exact Gram Sabha powers and Scheduled Area limits |
| Constitutional bodies and elections | `polity/book/src/23-constitutional-bodies.html`, `26-elections-rpa.html` | Update ECI appointment statute and distinguish it from interim Anoop Baranwal committee |
| Administration and governance | `polity/book/src/27-administration-governance.html` | Add MP Public Services Guarantee Act 2010, current service notifications and appeal mechanism |
| Supreme Court and judicial review | `polity/book/src/16-supreme-court.html` | Insert 2017 to 2026 decisions by holding, doctrine and limitation |
| High Courts | `polity/book/src/17-high-courts.html` | State MP High Court principal seat at Jabalpur and benches at Indore and Gwalior, sourced from official court portal |
| Criminal justice | `polity/book/src/08c-exploitation-religion-minorities.html` and relevant criminal justice passages | Cross-reference BNS, BNSS and BSA commencement, savings and scope accurately |

### MP governance verification

- The Madhya Pradesh Public Services Guarantee portal lists the 2010 Act and subsequent amendments. It supports the statutory framework and claim of early enactment. For “first state in India,” cite a government source or contemporary authoritative comparative study and specify enactment date, 18 August 2010. Do not infer that every service is guaranteed: services become covered through notifications and designated officer/time-limit schedules. [MP Public Service Guarantee portal](https://mpedistrict.gov.in/MPL/Adhiniyam.aspx)
- The Madhya Pradesh Panchayat Raj Avam Gram Swaraj Adhiniyam is the state framework following the 73rd Amendment. The statute's current text provides at least half reservation for women in relevant seats/offices. Check amendments and reservation rotation for current language. Do not say MP was the first state to introduce 50 percent reservation without evidence; Bihar preceded several states in 2006. [India Code Act text](https://www.indiacode.nic.in/bitstream/123456789/12801/1/the_chhattisgarh_panchayat_raj_avam_gram_swaraj_adhiniyam,_1993_no._1_of_1994_date_24.01.1994.pdf)
- MP PESA Rules were notified in 2022. PESA applies in Fifth Schedule areas and authority is subject-specific. Do not repeat broad coaching claims that Gram Sabha controls “all natural resources.” Link each stated power to the Act and Rules. [Dhar district official PESA document index](https://dhar.nic.in/en/document-category/pesa-act/)
- The Madhya Pradesh High Court has its principal seat at Jabalpur and benches at Indore and Gwalior. Use the official High Court portal for current nomenclature and cause list. [MP High Court official portal](https://portal.mphc.gov.in/)
- Legislative Assembly procedure should be sourced to the MP Vidhan Sabha Rules of Procedure and Conduct of Business, not secondary coaching pages. Use Article 208 and the assembly's official publications for local procedure. [MP Vidhan Sabha](https://mpvidhansabha.nic.in/)

## Audit matrix for all visible canonical book chapters

The following is the minimum primary-source control list. “Check” does not mean a defect was confirmed; it signals the editor must locate and verify the treatment before assigning a pass.

| Existing chapter file | Required primary-source check | Visual / answer-writing scaffold |
|---|---|---|
| `01a-historical-background.html` | Official constitutional acts, chronology, source dates | Timeline of constitutional milestones |
| `01b-crown-rule.html` | Government of India Acts and official records | Crown administration change flow |
| `02-making-of-constitution.html` | Constituent Assembly Debates and Constitution text | Constituent Assembly timeline and committee map |
| `03a-the-assembly.html` | CAD records, membership and procedure facts | Assembly composition / process flow |
| `03b-the-charges.html` | Verify all charge, allegation and evidence claims against cited records | Evidence matrix and claim-source cards |
| `03c-the-legacy.html` | Separate documentary facts from historical interpretation | Legacy cause-effect tree |
| `05-preamble.html` | Official Preamble and Kesavananda jurisprudence | Values to constitutional provisions map |
| `06-citizenship.html` | Articles 5 to 11 and current citizenship statute/rules | Citizenship acquisition / termination tree |
| `07-union-and-territories.html` | Articles 1 to 4 and current reorganization acts | Union territory and state alteration process |
| `08a-architecture-of-rights.html` | Part III text, Puttaswamy, Electoral Bonds | Rights limitation ladder |
| `08b-equality-and-freedom.html` | Articles 14 to 19, reservation amendments and case law | Equality test and freedom restriction table |
| `08c-exploitation-religion-minorities.html` | Articles 23 to 30 and current criminal law references | Rights-holder / duty-bearer matrix |
| `09-dpsp.html` | Part IV text, amendment history and leading cases | Fundamental Rights versus DPSP matrix |
| `10-amendment-basic-structure.html` | Article 368 and Amendments 103 to 106 | Amendment process and impact cards |
| `11-system-of-government.html` | Parliamentary system and responsible government cases | Executive accountability chain |
| `12-union-executive.html` | Articles 52 to 78 and current appointment rules | President, PM and Council decision map |
| `13-union-legislature.html` | Articles 79 to 122, procedure and privileges | Bill-to-Act flow and session cycle |
| `14-state-executive.html` | Articles 153 to 167, Article 200, 2023/2025 developments | Governor bill decision tree |
| `15-state-legislature.html` | Articles 168 to 212 and MP Assembly rules | State bill and budget sequence |
| `16-supreme-court.html` | Articles 124 to 147 and current jurisdiction judgments | Jurisdiction radial diagram |
| `17-high-courts.html` | Articles 214 to 231, writs and MP court seats | Principal seat and bench map |
| `18-emergency.html` | Articles 352, 356, 360 and 44th Amendment safeguards | Proclamation, approval, review timeline |
| `19-centre-state-relations.html` | Articles 245 to 263, 280 to 281, Article 370 judgment | Legislative, administrative and fiscal federalism matrix |
| `README.md` | File index, canonical build path, version/provenance metadata | No teaching visual required |

## SmartArt and 45-second ballpoint sketch work order

Use static, print-safe SVG with legible labels and source footer. Every visual should have a text equivalent nearby.

| Topic | SVG layout | Fast mains sketch |
|---|---|---|
| Fundamental rights | Vertical test: right, restriction, legality, aim, proportionality, remedy | Six stacked boxes with one arrow |
| Amendment | Parliament special majority, state ratification where required, President assent | Three-stage horizontal flow |
| Parliament | Bill introduction, stages, other House, assent, exception routes | House-to-House arrow and President box |
| Governor assent | Three options under Article 200, return route, re-presentation | Three branches, loop for returned Bill |
| Finance Commission | President constitutes, Article 280 recommendation, Article 281 memorandum to Houses | Commission to Union-State split |
| Local government | Gram Sabha, Gram Panchayat, Janpad, Zila, State Election/Finance Commissions | Four-tier ladder |
| MP High Court | Jabalpur principal seat, Indore and Gwalior benches | Triangle connecting three locations, mark schematic |
| Election Commission | Article 324, statutory selection committee, tenure/removal safeguards | Selection committee three-member box |
| Criminal laws | BNS substantive, BNSS procedure, BSA evidence, 1 July 2024 transition | Three-column code bridge |
| Emergency | Proclamation, parliamentary approval, duration, review and safeguards | Timeline with approval checkpoints |
| PESA | Scheduled Area boundary, Gram Sabha roles, state rules and subject limits | Village circle plus authority boundary |
| Service guarantee | Notified service, designated officer, deadline, appeal, penalty | Citizen request to appeal ladder |

### ACTIONABLE HANDOFF NOTES FOR AUDITOR 2 & PROJECT LEAD

1. Reconcile the claimed 42 chapters against the canonical repository. Request the missing chapter manifest or source bundle before certifying full coverage.
2. Establish one authoritative production directory and compare top-level legacy HTML with `polity/book/src/` before migration.
3. For each chapter, record claim, primary source, pinpoint article/section/page, status and patch in the project fact ledger.
4. Add MP-specific law only from current official Act, Gazette, Rules or Assembly/High Court publications.
5. No chapter receives a “verified” mark until the actual file and its citations have been reviewed line by line.
