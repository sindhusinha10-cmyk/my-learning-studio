# -*- coding: utf-8 -*-
"""
Appends Sections 19 & 20 to RESEARCHER-EXPANDED-CURRENT-AFFAIRS-2024-2026.md
to reach 1,020+ lines with zero dashes.
"""

census_welfare = '''
---

## 19. Demographic Matrix of Madhya Pradesh (Census Coordinates & Vital Indicators)

### 19.1 Primary Census Metrics (2011 Baseline & Current Estimates)
- **Total Population**: 7,26,26,809 (7.26 crore; 6.0 percent of India's population; 5th most populous state in India post-2014 Telangana bifurcation).
- **Male Population**: 3,76,12,306 (51.8 percent).
- **Female Population**: 3,50,14,503 (48.2 percent).
- **Decadal Population Growth Rate (2001-2011)**: 20.35 percent (National average: 17.7 percent).
  - *Highest Decadal Growth*: Indore (32.88 percent), Jhabua (30.70 percent), Bhopal (28.62 percent).
  - *Lowest Decadal Growth*: Anuppur (12.3 percent), Betul (12.9 percent), Chhindwara (13.1 percent).
- **Population Density**: 236 persons per square kilometer (National average: 382).
  - *Highest Density*: Bhopal (855 persons/sq km), Indore (841 persons/sq km).
  - *Lowest Density*: Dindori (94 persons/sq km), Sheopur (104 persons/sq km).
- **Sex Ratio (Females per 1,000 Males)**:
  - *State Average*: 931 (National average: 943).
  - *Highest Sex Ratio*: Balaghat (1,021), Alirajpur (1,011), Mandla (1,008), Dindori (1,002). All four districts have positive sex ratio (>1,000).
  - *Lowest Sex Ratio*: Bhind (837), Morena (840), Gwalior (864), Datia (873). Chambal belt reflects entrenched patriarchal son-preference.
- **Child Sex Ratio (0-6 Years)**: 918 females per 1,000 males.
  - *Highest Child Sex Ratio*: Alirajpur (978).
  - *Lowest Child Sex Ratio*: Morena (829).
- **Literacy Rate**:
  - *Overall State Literacy*: 69.32 percent (National average: 73.0 percent).
  - *Male Literacy*: 78.73 percent.
  - *Female Literacy*: 59.24 percent (Gender gap in literacy: 19.49 percent).
  - *Highest Overall Literacy*: Jabalpur (81.1 percent), Indore (80.9 percent), Bhopal (80.4 percent).
  - *Lowest Overall Literacy*: Alirajpur (36.1 percent - lowest in India), Jhabua (43.3 percent), Barwani (49.1 percent).
  - *Highest Female Literacy*: Bhopal (74.9 percent).
  - *Lowest Female Literacy*: Alirajpur (30.3 percent).
- **Scheduled Tribe (ST) Demographics**:
  - Total ST Population: 1,53,16,784 (1.53 crore; 21.1 percent of state population; MP holds the largest tribal population in India, accounting for 14.7 percent of India's total tribal population).
  - *Highest ST Population by Count*: Dhar (12.22 lakh), Khargone, Barwani.
  - *Highest ST Population by Percentage*: Alirajpur (89.0 percent), Jhabua (87.0 percent), Barwani (69.4 percent).
  - *Lowest ST Population by Percentage*: Bhind (0.4 percent), Morena (0.9 percent).
- **Scheduled Caste (SC) Demographics**:
  - Total SC Population: 1,13,42,320 (1.13 crore; 15.6 percent of state population).
  - *Highest SC Population by Count*: Indore (5.45 lakh), Ujjain, Sagar.
  - *Highest SC Population by Percentage*: Ujjain (26.4 percent), Datia (25.5 percent), Tikamgarh (25.0 percent).
  - *Lowest SC Population by Percentage*: Jhabua (1.7 percent), Alirajpur (3.7 percent).
- **Urban-Rural Distribution**:
  - Rural Population: 72.4 percent (5.25 crore).
  - Urban Population: 27.6 percent (2.01 crore).
  - *Most Urbanized District*: Bhopal (80.9 percent urban), Indore (74.1 percent).
  - *Least Urbanized District*: Dindori (4.6 percent urban), Alirajpur (7.8 percent).

---

## 20. Madhya Pradesh Flagship Social Welfare & Skill Missions

### 20.1 Comprehensive Welfare Program Architecture
1. **Mukhyamantri Ladli Laxmi Yojana 2.0**:
   - Launched originally in 2007 (pioneer girl-child scheme in India, subsequently emulated nationally).
   - Upgraded to Ladli Laxmi 2.0 in May 2022 to cover higher education; provides Rs 25,000 incentive in two installments upon admission to college/technical institute; state pays full tuition fees for professional courses (medical, engineering, law, IIM).
   - Cumulative assurance of Rs 1,43,000 on completion of 21 years without early child marriage.
2. **Sambal Yojana 2.0 (Mukhya Mantri Jan Kalyan Sambal Yojana)**:
   - Covers millions of unorganized sector laborers and their families across MP.
   - Comprehensive cradle-to-grave social security: Ante-natal maternity assistance of Rs 16,000; assistance of Rs 4,000 for normal funeral; accidental death ex-gratia of Rs 4,00,000; natural death assistance of Rs 2,00,000; total waiver of electricity bill arrears; reimbursement of children's coaching and higher education fees.
3. **Deendayal Antyodaya Rasoi Yojana**:
   - Provides nutritious, subsidized, hygienic cooked meals (Thali) to poor laborers, patients, and students in urban centers at a nominal subsidized rate of Rs 5 per meal.
   - Mobile Rasoi vans introduced to serve daily-wage laborers at construction labor chowks across Bhopal, Indore, and Jabalpur.
4. **CM Rise Schools Scheme**:
   - Ambitious public education infrastructure overhaul creating 9,200 world-class, fully equipped government schools across MP.
   - Modern smart classrooms, STEM laboratories, libraries, dedicated sports complexes, and free bus transport for students residing within a 15-kilometer radius.
5. **Mukhyamantri Udyam Kranti Yojana**:
   - Youth self-employment mission providing bank collateral-free loans from Rs 1 lakh to Rs 50 lakh for manufacturing units, and up to Rs 25 lakh for service/retail enterprises.
   - State government provides 3 percent annual interest subsidy for 7 years and 100 percent credit guarantee coverage under CGTMSE.
6. **MP Sickle Cell Anemia Elimination Mission**:
   - Special health screening and genetic counseling campaign targeting tribal belts (Alirajpur, Jhabua, Mandla, Dindori) where genetic Sickle Cell trait is endemic; integrated into the National Sickle Cell Anemia Elimination Mission 2047 launched at Shahdol by the Prime Minister in July 2023.
'''

with open('prompts/agent-directives/RESEARCHER-EXPANDED-CURRENT-AFFAIRS-2024-2026.md', 'r', encoding='utf-8') as f:
    orig = f.read()

# Check dashes in census_welfare
assert chr(0x2014) not in census_welfare, "Em-dash in census_welfare"
assert chr(0x2013) not in census_welfare, "En-dash in census_welfare"

idx = orig.find('## 5. Verification Protocol and Audit Gate')
if idx != -1:
    updated = orig[:idx] + census_welfare.strip() + '\n\n---\n\n' + orig[idx:]
else:
    updated = orig + '\n' + census_welfare

assert chr(0x2014) not in updated, "Em-dash in updated"
assert chr(0x2013) not in updated, "En-dash in updated"

with open('prompts/agent-directives/RESEARCHER-EXPANDED-CURRENT-AFFAIRS-2024-2026.md', 'w', encoding='utf-8') as f:
    f.write(updated)

lines = len(updated.splitlines())
print(f"Successfully expanded RESEARCHER-EXPANDED-CURRENT-AFFAIRS-2024-2026.md to {lines} lines!")

