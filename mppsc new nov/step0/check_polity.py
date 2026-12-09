import json
import sys
import os

base = r"C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\runtime\step1\polity"

# Read skeleton.json
with open(os.path.join(base, "skeleton.json"), 'r', encoding='utf-8') as f:
    skel = json.load(f)

print("=== SKELETON.JSON ===")
print("Type:", type(skel).__name__)
if isinstance(skel, dict):
    print("Keys:", list(skel.keys())[:20])
    for k in list(skel.keys())[:10]:
        v = skel[k]
        if isinstance(v, list):
            print(f"  {k}: list of {len(v)} items")
            if v:
                print(f"    first: {v[0]}")
        elif isinstance(v, dict):
            print(f"  {k}: dict with {len(v)} keys")
        else:
            print(f"  {k}: {type(v).__name__} = {v}")
elif isinstance(skel, list):
    print("Length:", len(skel))
    print("First 3 items:")
    for item in skel[:3]:
        print("  ", item)

print("\n" + "="*60 + "\n")

# Read toc.json
with open(os.path.join(base, "toc.json"), 'r', encoding='utf-8') as f:
    toc = json.load(f)

print("=== TOC.JSON ===")
print("Type:", type(toc).__name__)
if isinstance(toc, dict):
    print("Keys:", list(toc.keys())[:20])
    for k in list(toc.keys())[:10]:
        v = toc[k]
        if isinstance(v, list):
            print(f"  {k}: list of {len(v)} items")
            if v:
                print(f"    first: {v[0]}")
        elif isinstance(v, dict):
            print(f"  {k}: dict with {len(v)} keys")
        else:
            print(f"  {k}: {type(v).__name__} = {v}")
elif isinstance(toc, list):
    print("Length:", len(toc))
    print("First 3 items:")
    for item in toc[:3]:
        print("  ", item)