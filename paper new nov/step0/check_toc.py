import json
import os

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

with open(os.path.join(base, "toc.json"), 'r', encoding='utf-8') as f:
    toc = json.load(f)

print("=== TOC.JSON ===")
print("Type:", type(toc).__name__)
if isinstance(toc, dict):
    print("Keys:", list(toc.keys())[:20])
    for k in list(toc.keys())[:10]:
        v = toc[k]
        if isinstance(v, list):
            print(f"  {k}: list[{len(v)}]")
            if v:
                print(f"    first: {v[0]}")
        elif isinstance(v, dict):
            print(f"  {k}: dict[{len(v)} keys]")
        else:
            print(f"  {k}: {type(v).__name__} = {v}")
elif isinstance(toc, list):
    print("Length:", len(toc))
    for item in toc[:5]:
        print("  ", item)