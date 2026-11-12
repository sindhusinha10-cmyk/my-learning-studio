import glob
import os
import re
import xml.etree.ElementTree as ET

def audit_volume(vol_dir):
    print(f"\n==========================================")
    print(f"Auditing Visuals in: {vol_dir}")
    print(f"==========================================")
    files = sorted(glob.glob(os.path.join(vol_dir, "*.html")))
    for f in files:
        fname = os.path.basename(f)
        with open(f, "r", encoding="utf-8") as fp:
            content = fp.read()
        
        svgs = re.findall(r"(<svg[\s\S]*?</svg>)", content, re.IGNORECASE)
        twins = re.findall(r'class="[^"]*(?:sr-only|visual-twin)[^"]*"', content)
        nested_caps = [s for s in svgs if "<figcaption" in s.lower()]
        
        if svgs:
            status = []
            if len(twins) == 0:
                status.append("MISSING_TWINS")
            if nested_caps:
                status.append(f"NESTED_FIGCAPTION({len(nested_caps)})")
            
            status_str = ", ".join(status) if status else "OK"
            print(f"{fname:<45} | SVGs: {len(svgs)} | Twins: {len(twins)} | {status_str}")

if __name__ == "__main__":
    audit_volume("history/book/src")
    audit_volume("economy/book/src")

