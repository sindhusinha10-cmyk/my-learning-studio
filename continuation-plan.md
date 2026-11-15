# Whole-Book Blueprint Work: Continuation Plan
## MPPSC Polity - Branch: arena/fee670f7-mp at commit 9fe7c35

### Current State Assessment

**Successfully Completed:**
1. **Master Pre-1857 Inventory** (`subjects/polity/00-source-vault/master-pre-1857-topics-subtopics-inventory.md`):
   - 7 Modules (MOD-01 through MOD-07)
   - 24 Atomic Subtopics
   - 127 Fact IDs (F-01-001 through F-01-127)
   - Cross-book gap matrix identifying previous build omissions

2. **Chapter 01C: Crown Rule and Transfer of Power (1858 to 1950)** (`subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md`):
   - 8-atom architectural taxonomy
   - Canonical references (Laxmikanth 8e, D.D. Basu, Granville Austin, Bare Acts)
   - Zero-dash compliance verified
   - MP linkages (Sir Dinkar Rao, Central Provinces, Dr. Hari Singh Gour, etc.)
   - Model answers: 3-markers, 5-markers, 11-markers
   - Production HTML: `polity/book/01c-crown-and-transfer.html`
   - 8 accompanying SVGs (visual representations)

3. **Part 1 Practice Question Bank** (`subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md`):
   - 3-marker, 5-marker, and 11-marker questions
   - Model answers with word counts
   - Confidence ratings (Tier A)

**Identified Gaps (from master inventory and task directive):**

**Five Previously Omitted Gaps:**
1. **Bengal Regulation I of 1793 (Permanent Settlement)** - *Partially covered: Model answer exists in practice bank Q12, but blueprint integration needed*
2. **Charter Act 1793 Override** - *Not yet integrated into blueprint*
3. **Section 87 vs 1853 Civil Service Disambiguation** - *Not yet integrated into blueprint*
4. **Tribal Non-Regulation Tracts** - *Not yet integrated into blueprint*
5. **Dalhousie Doctrine of Lapse** - *Not yet fully integrated into blueprint*

**Other Gaps:**
- 32 absent syllabus topics across chapters 03, 04, 07, 08, 09, etc.
- Figure deficits in Chapters 19, 21, 24, 25, 26, 27, 28
- 7 chapters lack dedicated MP stations
- Zero-dash compliance needed across all files

### Continuation Plan

**Phase 1: Address the 5 Omitted Gaps**
- Integrate each gap into the Chapter 01C blueprint with proper source citations
- Create atom blueprints for each gap topic
- Add model answers (3-marker, 5-marker, 11-marker)
- Ensure zero-dash compliance
- Add MP linkages where applicable

**Phase 2: Complete Chapter 01C Atom Blueprints**
- Verify all 8 atoms (01C.1 through 01C.8) have complete blueprints
- Add missing SVGs where needed
- Ensure zero-dash compliance in all atom files
- Add accessible text equivalents (80-100 words)
- Add 45-second ballpoint sketch instructions

**Phase 3: Whole-Book Blueprint Inventory**
- Inventory all 32 chapters in the MPPSC Polity syllabus
- Identify coverage status for each chapter
- Map existing blueprints to syllabus topics
- Document gaps and assign owners

**Phase 4: Develop Remaining Chapter Blueprints**
- Prioritize chapters with most gaps
- Follow the 4-pillar pedagogical framework (Trigger, Mechanism, Outcome, Exam Trap)
- Specify visual representation options (Table, Primary SVG, Alternative SVG)
- Include 80-100 word accessible text twins
- Add 45-second ballpoint sketch instructions
- Write model answers (3/5/11 markers)

**Phase 5: Production HTML Assembly**
- Compile all chapter HTML files
- Verify zero-dash compliance using `python tools/nodash.py`
- Integrate SVGs and visual assets
- Deploy to `polity/book/` and `subjects/polity/02-production/`

**Phase 6: Validation and Review**
- Run `python tools/nodash.py` on all generated files
- Verify all source citations and locators
- Confirm MP linkages and regional examples
- Document open review issues for Auditor disposition

### Execution Priority

1. **Immediate**: Integrate the 5 omitted gaps into Chapter 01C blueprint
2. **High**: Complete missing atom blueprints for Chapter 01C
3. **High**: Inventory all 32 syllabus topics and their coverage status
4. **Medium**: Begin blueprint development for Chapters 02-05
5. **Medium**: Create production HTML for all chapters
6. **Low**: Fix figure deficits and MP station additions

### Verification Commands
- `python tools/nodash.py <filename>` - Check zero-dash compliance
- Verify all source citations have exact locators (edition, page, provision)
- Confirm all SVGs have accessible text twins (80-100 words)
- Ensure all model answers meet word count requirements