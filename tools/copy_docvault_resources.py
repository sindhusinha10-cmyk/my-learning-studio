import os
import shutil
import glob

REPO_ROOT = r"F:\Code by Akshat\mppsc"
DOCVAULT_E = r"E:\DocVault"
DOCVAULT_F = r"F:\DocVault_PSC_Reference"

# Define destination mapping
COPY_MAPPINGS = [
    # 1. Economy: Ankit Agrawal (102 PDFs)
    {
        "src": os.path.join(DOCVAULT_F, "economics ankit agrawal", "part1"),
        "dest": os.path.join(REPO_ROOT, "economy", "resource", "ankit_agrawal"),
        "pattern": "*.pdf"
    },
    # 2. Economy: StudyIQ Crux (16 PDFs)
    {
        "src": os.path.join(DOCVAULT_F, "economics study iq upsc crux"),
        "dest": os.path.join(REPO_ROOT, "economy", "resource", "studyiq_crux"),
        "pattern": "*.pdf"
    },
    # 3. MP GK and Special from E:\DocVault\MPPSC
    {
        "src": os.path.join(DOCVAULT_E, "MPPSC", "01_Madhya_Pradesh_GK_and_Special"),
        "dest": os.path.join(REPO_ROOT, "history", "resource", "mp_gk"),
        "pattern": "*.pdf"
    },
    # 4. Geography from E:\DocVault\UPSC\03_Geography_and_Environment
    {
        "src": os.path.join(DOCVAULT_E, "UPSC", "03_Geography_and_Environment"),
        "dest": os.path.join(REPO_ROOT, "geography", "resource"),
        "pattern": "*.pdf"
    },
    # 5. English from E:\DocVault\English
    {
        "src": os.path.join(DOCVAULT_E, "English"),
        "dest": os.path.join(REPO_ROOT, "language", "english", "resource", "docvault"),
        "pattern": "*.pdf"
    },
    # 6. MPPSC Mains Geography from E:\DocVault\MPPSC\02_Mains_Papers_and_Notes
    {
        "src": os.path.join(DOCVAULT_E, "MPPSC", "02_Mains_Papers_and_Notes"),
        "dest": os.path.join(REPO_ROOT, "geography", "resource", "mppsc_mains"),
        "pattern": "*भूगोल*.pdf"
    },
]

print("=== STARTING DOCVAULT COPY OPERATION ===")
total_copied = 0
total_skipped = 0

for mapping in COPY_MAPPINGS:
    src_dir = mapping["src"]
    dest_dir = mapping["dest"]
    pattern = mapping["pattern"]
    
    if not os.path.exists(src_dir):
        print(f"[WARN] Source directory not found: {src_dir}")
        continue
        
    os.makedirs(dest_dir, exist_ok=True)
    files = glob.glob(os.path.join(src_dir, pattern))
    print(f"Processing {len(files)} files from: {src_dir} -> {dest_dir}")
    
    for f in files:
        fname = os.path.basename(f)
        target = os.path.join(dest_dir, fname)
        if not os.path.exists(target):
            try:
                shutil.copy2(f, target)
                total_copied += 1
            except Exception as e:
                print(f"Error copying {fname}: {e}")
        else:
            total_skipped += 1

print(f"\n[DONE] Copied: {total_copied} files, Already existed: {total_skipped} files.")

