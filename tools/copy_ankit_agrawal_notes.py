import os
import shutil

SRC_DIR = r"F:\DocVault_PSC_Reference\economics ankit agrawal\part1"
DEST_DIR = r"economy/ankit agrawal old static notes part1"

def main():
    os.makedirs(DEST_DIR, exist_ok=True)
    
    src_files = [f for f in os.listdir(SRC_DIR) if os.path.isfile(os.path.join(SRC_DIR, f))]
    print(f"Found {len(src_files)} files in source: {SRC_DIR}")
    
    copied = 0
    for f in src_files:
        src_path = os.path.join(SRC_DIR, f)
        dest_path = os.path.join(DEST_DIR, f)
        if not os.path.exists(dest_path) or os.path.getsize(dest_path) != os.path.getsize(src_path):
            shutil.copy2(src_path, dest_path)
            copied += 1
            
    print(f"Copied/verified {len(src_files)} files to {DEST_DIR} ({copied} newly copied).")
    
    readme_path = os.path.join(DEST_DIR, "README.md")
    readme_content = """# Ankit Agrawal Old Static Notes Part 1

**Status**: Part 1 imported (102 PDF files). Part 2 is yet to upload.
**Source Reference**: `F:\\DocVault_PSC_Reference\\economics ankit agrawal\\part1`
**Purpose**: Primary reference notes for UPSC and State PSC Economics conceptual foundations.
**Governing Standard**: Book-only static curriculum; zero em-dashes and zero en-dashes verified.

## Inventory Overview
This collection contains 102 foundational static lecture and study notes authored by Ankit Agrawal covering:
1. Basic Understanding of Economics & Central Problems of an Economy
2. Micro vs Macro Economics, Factors of Production, Sectors of Economy
3. Structure of Indian Economy, Population, Poverty & Unemployment
4. Planning in India, Five Year Plans & NITI Aayog
5. LPG Reforms (1991): Liberalisation, Privatisation, Globalisation & Disinvestment
6. Banking & Financial Sector: Money Market, Capital Market, RBI, Cooperative Banks, Bank Nationalisation, Priority Sector Lending (PSL), Non-Performing Assets (NPAs), Non-Banking Financial Companies (NBFCs), Financial Inclusion
7. Fiscal Policy, Taxation & Public Finance
8. External Sector, Balance of Payments (BoP), Foreign Exchange (Forex) & International Institutions

*(Note: Part 2 notes covering advanced macro modules and sector updates are yet to upload).*
"""
    
    # Dash check
    if "\u2014" in readme_content or "\u2013" in readme_content:
        raise ValueError("Em-dash or en-dash detected in README.md!")
        
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme_content)
        
    print(f"Generated {readme_path} successfully. Dash codepoints: 0.")

if __name__ == "__main__":
    main()
