# tools/init_polity_new_structure.py
# Initializes the complete, standardized 8-pillar directory tree for polity-New/
# Strictly adheres to Universal Temp Folder Invariant (every subfolder has a temp/ folder).

import os

ROOT_DIR = "polity-New"

SUBFOLDERS = [
    # 00-specs
    "00-specs",
    "00-specs/temp",
    
    # 01-blueprints
    "01-blueprints",
    "01-blueprints/temp",
    "01-blueprints/parts",
    "01-blueprints/parts/temp",
    "01-blueprints/parts/part-01-constitutional-history",
    "01-blueprints/parts/part-01-constitutional-history/temp",
    "01-blueprints/parts/part-02-constituent-assembly",
    "01-blueprints/parts/part-02-constituent-assembly/temp",
    "01-blueprints/parts/part-03-citizenship-territory",
    "01-blueprints/parts/part-03-citizenship-territory/temp",
    "01-blueprints/parts/part-04-rights-and-principles",
    "01-blueprints/parts/part-04-rights-and-principles/temp",
    "01-blueprints/parts/part-05-system-and-executive",
    "01-blueprints/parts/part-05-system-and-executive/temp",
    "01-blueprints/parts/part-06-judiciary",
    "01-blueprints/parts/part-06-judiciary/temp",
    "01-blueprints/parts/part-07-federalism-emergency",
    "01-blueprints/parts/part-07-federalism-emergency/temp",
    "01-blueprints/parts/part-08-local-tribal-governance",
    "01-blueprints/parts/part-08-local-tribal-governance/temp",
    "01-blueprints/parts/part-09-constitutional-bodies",
    "01-blueprints/parts/part-09-constitutional-bodies/temp",
    "01-blueprints/parts/part-10-elections-and-labs",
    "01-blueprints/parts/part-10-elections-and-labs/temp",
    
    # 02-research-and-data
    "02-research-and-data",
    "02-research-and-data/temp",
    "02-research-and-data/statutory-acts",
    "02-research-and-data/statutory-acts/temp",
    "02-research-and-data/cad-debates",
    "02-research-and-data/cad-debates/temp",
    "02-research-and-data/supreme-court-precedents",
    "02-research-and-data/supreme-court-precedents/temp",
    "02-research-and-data/current-affairs-2020-2024",
    "02-research-and-data/current-affairs-2020-2024/temp",
    "02-research-and-data/mp-state-nuance",
    "02-research-and-data/mp-state-nuance/temp",
    
    # 03-visuals-pipeline
    "03-visuals-pipeline",
    "03-visuals-pipeline/temp",
    "03-visuals-pipeline/inline-svgs",
    "03-visuals-pipeline/inline-svgs/specs",
    "03-visuals-pipeline/inline-svgs/production",
    "03-visuals-pipeline/inline-svgs/temp",
    "03-visuals-pipeline/omni-plates",
    "03-visuals-pipeline/omni-plates/prompts",
    "03-visuals-pipeline/omni-plates/observation-guides",
    "03-visuals-pipeline/omni-plates/temp",
    "03-visuals-pipeline/hand-drawn-sketches",
    "03-visuals-pipeline/hand-drawn-sketches/models",
    "03-visuals-pipeline/hand-drawn-sketches/temp",
    
    # 04-analysis-and-audits
    "04-analysis-and-audits",
    "04-analysis-and-audits/temp",
    "04-analysis-and-audits/peer-reviews",
    "04-analysis-and-audits/peer-reviews/kilo",
    "04-analysis-and-audits/peer-reviews/cline",
    "04-analysis-and-audits/peer-reviews/temp",
    "04-analysis-and-audits/forensic-audits",
    "04-analysis-and-audits/forensic-audits/auditor-1",
    "04-analysis-and-audits/forensic-audits/auditor-2",
    "04-analysis-and-audits/forensic-audits/temp",
    "04-analysis-and-audits/reconciliations",
    "04-analysis-and-audits/reconciliations/temp",
    
    # 05-communication
    "05-communication",
    "05-communication/temp",
    "05-communication/threads",
    "05-communication/threads/chief-to-kilo",
    "05-communication/threads/chief-to-kilo/temp",
    "05-communication/threads/kilo-to-auditor2",
    "05-communication/threads/kilo-to-auditor2/temp",
    "05-communication/threads/auditor2-to-chief",
    "05-communication/threads/auditor2-to-chief/temp",
    "05-communication/threads/chief-to-auditor2",
    "05-communication/threads/chief-to-auditor2/temp",
    "05-communication/threads/next-steps",
    "05-communication/threads/next-steps/temp",
    
    # 06-production-src
    "06-production-src",
    "06-production-src/chapters",
    "06-production-src/css",
    "06-production-src/temp",
    
    # 07-exam-vault
    "07-exam-vault",
    "07-exam-vault/mains-model-answers",
    "07-exam-vault/prelims-master-bank",
    "07-exam-vault/temp"
]

def create_structure():
    created_count = 0
    for path in SUBFOLDERS:
        full_path = os.path.join(ROOT_DIR, path)
        if not os.path.exists(full_path):
            os.makedirs(full_path, exist_ok=True)
            # Create a .gitkeep in temp folders to preserve them in git
            if path.endswith("temp"):
                gitkeep = os.path.join(full_path, ".gitkeep")
                if not os.path.exists(gitkeep):
                    with open(gitkeep, "w", encoding="utf-8") as f:
                        f.write("# Preserved temporary directory for scratch files\n")
            created_count += 1
    print(f"Successfully initialized {created_count} directories under {ROOT_DIR}/")

if __name__ == "__main__":
    create_structure()

