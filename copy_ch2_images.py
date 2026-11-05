import os
import shutil

src_dir = r"F:\Code by Akshat\mppsc\Oct 26 - 01_03"
dest_dir = r"F:\Code by Akshat\mppsc\image repo\02 chapter"

os.makedirs(dest_dir, exist_ok=True)

files = os.listdir(src_dir)
print(f"Found {len(files)} files in source.")

for f in files:
    src_file = os.path.join(src_dir, f)
    dest_file = os.path.join(dest_dir, f)
    shutil.copy2(src_file, dest_file)
    print(f"Copied: {f} -> {dest_file}")

print("All files successfully copied to image repo/02 chapter.")
