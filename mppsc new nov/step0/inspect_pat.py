import os
from pathlib import Path

pat_dir = Path("C:/Users/AkshatSinha/Documents/avd/pat avd")
print(f"Listing {pat_dir}:")
print(f"Exists: {pat_dir.exists()}")
print(f"Is dir: {pat_dir.is_dir()}")
print()

for f in sorted(pat_dir.iterdir()):
    print(f"=== {f.name} ===")
    try:
        content = f.read_text(encoding="utf-8", errors="replace")
        # Show first 200 chars, mask keys
        lines = content.split('\n')
        for line in lines[:5]:
            line_stripped = line.strip()
            if line_stripped and not line_stripped.startswith('#'):
                # Mask key values
                import re
                masked = re.sub(r'[A-Za-z0-9]{20,}', '***KEY***', line_stripped)
                print(f"  {masked[:120]}")
        print(f"  ... ({len(content)} bytes total)")
    except Exception as e:
        print(f"  Error reading: {e}")
    print()
