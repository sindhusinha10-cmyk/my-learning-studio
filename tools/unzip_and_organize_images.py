import os
import zipfile
import shutil
from PIL import Image

ZIP_PATH = r"C:\Users\Aksha\Downloads\Nov 12 - 13_25.zip"
TARGET_RAW_DIR = r"image repo/downloaded_20261112"

def main():
    if not os.path.exists(ZIP_PATH):
        raise FileNotFoundError(f"Zip file not found: {ZIP_PATH}")
        
    os.makedirs(TARGET_RAW_DIR, exist_ok=True)
    
    print(f"Extracting {ZIP_PATH} to {TARGET_RAW_DIR}...")
    with zipfile.ZipFile(ZIP_PATH, "r") as z:
        z.extractall(TARGET_RAW_DIR)
        
    extracted_files = [f for f in os.listdir(TARGET_RAW_DIR) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
    print(f"Extracted {len(extracted_files)} image files.")
    
    # Target directories
    os.makedirs("polity/assets/img", exist_ok=True)
    os.makedirs("history/assets/img", exist_ok=True)
    os.makedirs("economy/assets/img", exist_ok=True)
    os.makedirs("english/assets/img", exist_ok=True)
    
    # Mapping dict based on keywords in filenames
    file_mapping = {
        "Lord_North_addressing": ("p01-1773-regulating-act.jpg", "polity/assets/img", "Volume 1: Polity Ch 01a (Regulating Act 1773)"),
        "Prime_Minister_reviewing": ("p02-1784-pitts-india-act.jpg", "polity/assets/img", "Volume 1: Polity Ch 01a (Pitt's India Act 1784)"),
        "Merchants_debating": ("p03-1813-charter-act.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Charter Act 1813)"),
        "Men_discussing_legal_code": ("p04-1833-charter-act.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Charter Act 1833 Law Member)"),
        "Scholars_taking_civil_service": ("p05-1853-charter-act.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Charter Act 1853 Civil Service Exam)"),
        "Official_proclamation_reading": ("p06-1858-proclamation.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Government of India Act 1858)"),
        "Council_meeting_with_Indian": ("p07-1861-councils-act.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Indian Councils Act 1861 Nominees)"),
        "Legislator_delivering_speech": ("p08-1892-councils-act.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Indian Councils Act 1892 Budget Debate)"),
        "Man_taking_oath": ("p09-1909-morley-minto.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Morley-Minto Reforms 1909 S.P. Sinha)"),
        "Dignitaries_inaugurating": ("p10-1919-montford.jpg", "polity/assets/img", "Volume 1: Polity Ch 01b (Montagu-Chelmsford Reforms 1919)"),
        "Protesters_boycotting": ("p11-1927-simon-commission.jpg", "polity/assets/img", "Volume 1: Polity Ch 01c (Simon Commission 1928 Boycott)"),
        "Mohenjo-daro_citadel": ("h02-indus-valley-mohenjodaro.jpg", "history/assets/img", "Volume 2: History Ch 02 (Indus Valley Mohenjo-daro Citadel)"),
        "Early_Vedic_pastoral": ("h03-vedic-pastoral-assembly.jpg", "history/assets/img", "Volume 2: History Ch 03 (Vedic Pastoral Assembly)"),
        "Chanakya_teaching": ("h05-chanakya-chandragupta.jpg", "history/assets/img", "Volume 2: History Ch 05 (Mauryan Empire Chanakya & Chandragupta)"),
        "Emperor_Ashoka_inspecting": ("h05-ashoka-pillar-edict.jpg", "history/assets/img", "Volume 2: History Ch 05 (Ashoka Pillar Inscriptions)"),
        "Emperor_presiding_over_scholarly": ("h07-gupta-navratnas-scholars.jpg", "history/assets/img", "Volume 2: History Ch 07 (Gupta Empire Classical Court)"),
        "King_ascending_golden_throne": ("h08-king-coronation-throne.jpg", "history/assets/img", "Volume 2: History Ch 08 (Post-Gupta Royal Coronation)"),
        "Emperor_consulting_scholars": ("h25-paramara-bhojshala-scholars.jpg", "history/assets/img", "Volume 2: History Ch 25 (Paramara Bhojshala Scholars Dhar)"),
        "King_welcomes_Mughal_Emperor": ("h25-bundela-bir-singh-jahangir.jpg", "history/assets/img", "Volume 2: History Ch 25 (Bir Singh Deo & Jahangir Orchha)"),
        "Queen_hearing_petitions": ("h25-ahilyabai-maheshwar-ghat.jpg", "history/assets/img", "Volume 2: History Ch 25 (Ahilyabai Holkar Maheshwar Ghat)"),
        "Leader_observing_supply_train": ("h13-maratha-military-logistics.jpg", "history/assets/img", "Volume 2: History Ch 13 (Maratha Military Logistics)"),
        "Men_tied_to_cannons": ("h17-revolt-1857-blowing-from-guns.jpg", "history/assets/img", "Volume 2: History Ch 17 (Great Revolt 1857 Reprisals)"),
        "Tribal_assembly_under_Mahua": ("h26-tribal-assembly-mahua-tree.jpg", "history/assets/img", "Volume 2: History Ch 26 (Tribal Freedom Assembly MP)"),
        "Musician_playing_veena": ("h28-tansen-music-court-veena.jpg", "history/assets/img", "Volume 2: History Ch 28 (Tansen & Gwalior Musical Heritage)"),
        "Officers_auditing_gold": ("e05-public-treasury-gold-audit.jpg", "economy/assets/img", "Volume 3: Economy Display 05 (Public Treasury Audit)"),
        "Farmers_examining_grain": ("e19-mandi-bhavantar-grain-market.jpg", "economy/assets/img", "Volume 3: Economy Display 19 (Mandi Bhavantar Market)"),
        "Tree_representing_English": ("eng01-tree-of-english-grammar.jpg", "english/assets/img", "Volume 4: English Primer G00 (Tree of Grammar Roots)"),
        "Bridge_connecting_architectural": ("eng02-bridge-translation-composition.jpg", "english/assets/img", "Volume 4: English Station G13 (Translation Bridge)")
    }
    
    manifest_lines = []
    manifest_lines.append("# BATCH IMAGE ASSET INVENTORY & INTEGRATION MANIFEST")
    manifest_lines.append("")
    manifest_lines.append("**Source Archive**: `C:\\Users\\Aksha\\Downloads\\Nov 12 - 13_25.zip`")
    manifest_lines.append("**Extraction Target**: `image repo/downloaded_20261112/`")
    manifest_lines.append("**Governing Rule**: Zero em-dashes and zero en-dashes verified across all records.")
    manifest_lines.append("")
    manifest_lines.append("| ID | Original Raw Filename | Canonical Target Filename | Subject Directory | Resolution | Aspect Ratio | Target Pedagogical Station |")
    manifest_lines.append("|---|---|---|---|---|---|---|")
    
    matched_count = 0
    for idx, f in enumerate(sorted(extracted_files), 1):
        raw_path = os.path.join(TARGET_RAW_DIR, f)
        
        # Check image resolution
        with Image.open(raw_path) as img:
            w, h = img.size
            ratio_str = f"{w/h:.2f}:1"
            
        canonical_name = None
        target_dir = None
        desc = "Educational Scene"
        
        for key, (cname, cdir, cdesc) in file_mapping.items():
            if key.lower() in f.lower():
                canonical_name = cname
                target_dir = cdir
                desc = cdesc
                break
                
        if canonical_name and target_dir:
            matched_count += 1
            # Copy to target subject directory
            target_file_path = os.path.join(target_dir, canonical_name)
            shutil.copy2(raw_path, target_file_path)
            
            # Also copy to root image repo with canonical name
            image_repo_canonical = os.path.join("image repo", canonical_name)
            shutil.copy2(raw_path, image_repo_canonical)
            
            manifest_lines.append(f"| {idx:02d} | `{f}` | `{canonical_name}` | `{target_dir}/` | {w}x{h} | {ratio_str} | {desc} |")
        else:
            manifest_lines.append(f"| {idx:02d} | `{f}` | `UNASSIGNED` | `image repo/` | {w}x{h} | {ratio_str} | Unassigned Educational Scene |")
            
    manifest_lines.append("")
    manifest_lines.append(f"**Total Files Extracted**: {len(extracted_files)}")
    manifest_lines.append(f"**Total Files Successfully Mapped & Routed**: {matched_count}")
    manifest_lines.append("")
    
    manifest_content = "\n".join(manifest_lines)
    
    # Dash check
    if "\u2014" in manifest_content or "\u2013" in manifest_content:
        raise ValueError("Em-dash or en-dash detected in manifest!")
        
    manifest_path = os.path.join(TARGET_RAW_DIR, "IMAGE-INVENTORY-MANIFEST.md")
    with open(manifest_path, "w", encoding="utf-8") as fp:
        fp.write(manifest_content)
        
    print(f"Generated manifest: {manifest_path}")
    print(f"Successfully processed {matched_count} of {len(extracted_files)} images!")

if __name__ == "__main__":
    main()
